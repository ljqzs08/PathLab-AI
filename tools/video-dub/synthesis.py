"""Local preset voices only. Never clone a speaker from the input video."""

import wave
from contextlib import chdir

# isort: split
from runtime import CACHE, MODEL

# isort: split
import numpy as np

from media import RATE, fit

VOICES = {
    "zh": ["中文女", "中文男"],
    "en": ["英文女", "英文男"],
    "ja": ["日语男"],
    "ko": ["韩语女"],
    "yue": ["粤语女"],
}


STYLES = {
    "自然": "Speak clearly in a natural conversational tone.",
    "温柔": "Speak gently in a soft, calm voice.",
    "活泼": "Speak with energy and lively emphasis.",
    "疑问": "Speak naturally with a questioning, curious tone.",
    "严肃": "Speak in a firm, serious and measured voice.",
    "悲伤": "Speak slowly in a sad, restrained voice.",
}


def instruction(value):
    # This Instruct checkpoint can read Chinese directions aloud as dialogue.
    result = STYLES.get(value, value)
    if not result.isascii() or "<|" in result or not result.strip():
        raise ValueError("语气请用英文描述或选择：" + "、".join(STYLES))
    return result


def translate(rows, source, target):
    if not target or target == source:
        return source
    if target not in VOICES:
        raise ValueError("目标语言没有匹配的预置音色。")
    if (source, target) not in (("zh", "en"), ("en", "zh")):
        raise ValueError("本地翻译仅支持中英互译。其他语言请直接提供目标语言讲稿。")
    model = CACHE / f"opus-mt-{source}-{target}"
    if not (model / "pytorch_model.bin").is_file():
        raise ValueError(
            f"缺少离线翻译模型 {model.name}；可使用目标语言讲稿并指定 --language {target}。"
        )
    from transformers import MarianMTModel, MarianTokenizer

    # SentencePiece on Windows cannot open an absolute path with Chinese characters.
    with chdir(model):
        tok = MarianTokenizer("source.spm", "target.spm", "vocab.json")
    mt = MarianMTModel.from_pretrained(str(model), local_files_only=True).eval()
    for row in rows:
        inputs = tok(row["text"], return_tensors="pt")
        result = mt.generate(**inputs, num_beams=4, max_new_tokens=256)
        text = tok.decode(result[0], skip_special_tokens=True).strip()
        if not text:
            raise ValueError("翻译结果为空，请复核原文。")
        row.update(original=row["text"], text=text)
    return target


def save_wav(path, samples):
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        out.writeframes(np.rint(np.clip(samples, -1, 1) * 32767).astype("<i2").tobytes())


def render(rows, language, duration, folder, args):
    if not (MODEL / "cosyvoice.yaml").is_file():
        raise ValueError("缺少本地 CosyVoice-300M-Instruct 模型。")
    if language not in VOICES and not args.voice:
        raise ValueError("未匹配音色。请指定 --target 翻译或 --voice 选择声音。")
    for row in rows:
        instruction(row.get("style") or args.style or row.get("expression") or "自然")
    import torch
    from cosyvoice.cli.cosyvoice import CosyVoice

    torch.set_num_threads(args.threads)
    engine = CosyVoice(str(MODEL))
    # WeText/kaldi on Windows cannot read English FSTs under a Unicode path.
    # CosyVoice's built-in fallback keeps paragraph splitting and number expansion.
    if not str(MODEL).isascii() and engine.frontend.text_frontend == "wetext":
        engine.frontend.text_frontend = ""
    presets = engine.list_available_spks()
    palette = VOICES.get(language, [args.voice])
    speakers = list(dict.fromkeys(row["speaker"] for row in rows))
    mapping = {speaker: args.voice or palette[i % len(palette)] for i, speaker in enumerate(speakers)}
    for spec in args.map_voice:
        key, tone = spec.split("=", 1)
        if key not in mapping:
            raise ValueError(f"没有说话人 {key}")
        mapping[key] = tone
    track = np.zeros(round(duration * RATE), dtype="float32")
    notes = []
    if len(set(mapping.values())) < len(speakers):
        notes.append("部分角色共用音色，可用 --map-voice 按角色重新指定。")
    for i, r in enumerate(rows, 1):
        voice = r.get("voice") or mapping[r["speaker"]]
        if voice not in presets:
            raise ValueError(f"未知音色 {voice}。可用：{presets}")
        style = instruction(r.get("style") or args.style or r.get("expression") or "自然")
        print(f"[{i}/{len(rows)}] {r['start']:.2f}s {r['speaker']} / {voice}", flush=True)
        audio = [
            x["tts_speech"].detach().cpu().numpy().reshape(-1)
            for x in engine.inference_instruct(r["text"], voice, style + "<|endofprompt|>", stream=False)
        ]
        if not audio:
            raise ValueError(f"第 {i} 句没有合成语音。")
        from scipy.signal import resample_poly

        samples = resample_poly(np.concatenate(audio), RATE, engine.sample_rate)
        first, last = round(r["start"] * RATE), min(round(r["end"] * RATE), len(track))
        speed = args.speed * float(r.get("speed", 1))
        if not 0.5 <= speed <= 2:
            raise ValueError(f"第 {i} 句有效语速须在 0.5–2.0 之间。")
        piece, factor = fit(samples, last - first, speed)
        if factor > args.max_tempo:
            notes.append(f"第 {i} 句需要 {factor}x，建议缩短文本或放宽窗口。")
            if args.strict:
                raise ValueError(notes[-1])
        # Sample-accurate absolute placements: overlaps sum, gaps stay silent.
        track[first : first + len(piece)] += piece
        r.update(
            voice=voice, style=style, tempo=factor, spoken_end=round((first + len(piece)) / RATE, 4)
        )
    track /= max(1, float(np.max(np.abs(track))) / 0.96)
    save_wav(folder / "dub.wav", track)
    return notes
