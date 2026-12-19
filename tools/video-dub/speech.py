"""Speech-only transcription, independent clocked utterances and speaker clustering."""

# isort: split
from runtime import CACHE, MODEL

# isort: split
import re

import numpy as np


def split_words(words, pause=0.47):
    rows = []
    current = None
    for token, start, end in words:
        if not token.strip():
            continue
        if current and (
            start - current["end"] >= pause
            or end - current["start"] > 12
            or re.search(r"[。？！!?;；.][”’\"]?$", current["text"].rstrip())
        ):
            rows.append(current)
            current = None
        if not current:
            current = {"start": max(0, start), "end": end, "text": token.lstrip()}
        else:
            current["end"] = max(current["end"], end)
            current["text"] += token
    if current:
        rows.append(current)
    return rows


def recognize(wave, args):
    if wave.size == 0 or np.max(np.abs(wave)) < 0.0001:
        raise ValueError("音轨为静音，请使用 --script 指定讲稿。")
    from faster_whisper import WhisperModel

    path = CACHE / ("whisper-" + args.asr)
    if not (path / "model.bin").is_file():
        raise ValueError("缺少本地识别模型 " + str(path))
    from faster_whisper.vad import VadOptions, get_speech_timestamps

    windows = get_speech_timestamps(
        wave,
        VadOptions(
            threshold=args.vad,
            min_speech_duration_ms=150,
            min_silence_duration_ms=round(args.pause * 1000),
            speech_pad_ms=180,
            max_speech_duration_s=26,
        ),
    )
    if not windows:
        raise ValueError("未检测到人声，请使用 --script 或调整 --vad 阈值。")
    model = WhisperModel(
        str(path), device="cpu", compute_type="int8", cpu_threads=args.threads, local_files_only=True
    )
    language = None if args.language == "auto" else args.language
    if language is None:
        sample = np.concatenate([wave[w["start"] : w["end"]] for w in windows[:10]])[:480000]
        language = model.detect_language(audio=sample)[0]
    prompt = args.prompt or ("以下是普通话的简体中文口语对话。" if language == "zh" else None)
    rows = []
    # Transcribe on individual speech islands: concatenating islands can shift a
    # speaker's first word into the preceding speaker's final caption.
    for window in windows:
        first, last = window["start"], window["end"]
        result, _ = model.transcribe(
            wave[first:last],
            language=language,
            word_timestamps=True,
            initial_prompt=prompt,
            condition_on_previous_text=False,
            beam_size=5,
            temperature=0,
        )
        words = []
        for seg in result:
            if seg.no_speech_prob > 0.6 and seg.avg_logprob < -0.7:
                continue
            if seg.words:
                words.extend((w.word, w.start, w.end) for w in seg.words)
            else:
                words.append((seg.text, seg.start, seg.end))
        for row in split_words(words, args.pause):
            row["start"] = first / 16000 + row["start"]
            row["end"] = min(last / 16000, first / 16000 + row["end"])
            if rows:
                row["start"] = max(row["start"], rows[-1]["end"])
            if row["end"] - row["start"] < 0.1:
                if rows and row["start"] - rows[-1]["end"] < 0.15:
                    rows[-1]["text"] += " " + row["text"]
                continue
            rows.append(row)
    return rows, language


def samples(wave, row):
    return wave[round(row["start"] * 16000) : round(row["end"] * 16000)]


def assign_speakers(wave, rows, count, threshold):
    if count == "1" or len(rows) < 2:
        if count not in ("1", "auto"):
            raise ValueError("可分配的句子数少于指定说话人数。")
        for r in rows:
            r["speaker"] = "S1"
        return
    import onnxruntime as ort
    import torch
    from scipy.cluster.hierarchy import cut_tree, fcluster, linkage
    from torchaudio.compliance.kaldi import fbank

    opts = ort.SessionOptions()
    opts.intra_op_num_threads = 2
    encoder = ort.InferenceSession(
        str(MODEL / "campplus.onnx"), sess_options=opts, providers=["CPUExecutionProvider"]
    )
    vectors = []
    for r in rows:
        x = samples(wave, r)[:160000]
        if len(x) < 1600:
            raise ValueError("说话人分析片段太短，请复核时间戳。")
        if len(x) < 12800:
            x = np.tile(x, int(np.ceil(12800 / len(x))))
        feats = fbank(
            torch.from_numpy(x).reshape(1, -1), num_mel_bins=80, dither=0, sample_frequency=16000
        )
        features = (feats - feats.mean(0)).unsqueeze(0).numpy()
        vec = encoder.run(None, {encoder.get_inputs()[0].name: features})[0].ravel()
        vectors.append(vec)
    tree = linkage(np.stack(vectors), metric="cosine", method="average")
    if count == "auto":
        ids = fcluster(tree, t=threshold, criterion="distance")
    else:
        if not 1 <= int(count) <= len(rows):
            raise ValueError("说话人数应在 1 和句子总数之间。")
        ids = cut_tree(tree, n_clusters=[int(count)]).ravel()
    labels = {}
    for row, key in zip(rows, ids):
        row["speaker"] = labels.setdefault(int(key), f"S{len(labels) + 1}")


def expression(wave, rows):
    # Relative loudness is a weak delivery cue, not an emotion classifier.
    levels = [20 * np.log10(max(1e-6, np.sqrt(np.mean(samples(wave, r) ** 2)))) for r in rows]
    median = np.median(levels)
    for r, level in zip(rows, levels):
        if r["text"].rstrip("。").endswith(("?", "？", "吗", "么", "呢")):
            mood = "Speak naturally with a questioning, curious tone."
        elif r["text"].endswith(("!", "！")) or level > median + 5:
            mood = "Speak with energy and lively emphasis."
        elif level < median - 5:
            mood = "Speak gently in a soft, calm voice."
        else:
            mood = "Speak clearly in a natural conversational tone."
        r["expression"] = mood
