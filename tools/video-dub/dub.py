"""Run the local transcription / review / dubbing pipeline."""

import argparse
import sys
from datetime import datetime
from pathlib import Path

import captions
import media
import speech
import synthesis
from runtime import HOME, ROOT


def options(argv=None):
    p = argparse.ArgumentParser(
        description="本地视频配音与字幕 · CosyVoice",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("video", type=Path, help="输入视频，只读")
    p.add_argument("--out", type=Path, help="新建结果目录，限定当前项目内")
    p.add_argument("--script", type=Path, help="用带时间戳的 JSON 或 SRT 代替语音识别")
    p.add_argument("--captions-only", action="store_true", help="只生成字幕、时间轴，不合成语音")
    p.add_argument("--language", default="auto", help="源语言，讲稿默认 zh；ASR 默认自动检测")
    p.add_argument("--prompt", help="识别领域词提示，例如：简体中文，寻路、补学、证书。")
    p.add_argument("--target", choices=["zh", "en"], help="目标语言；默认不翻译，内置中英互译")
    p.add_argument("--asr", choices=["small", "tiny"], default="small")
    p.add_argument("--denoise", action="store_true", help="仅轻度降噪识别轨")
    p.add_argument("--vad", type=float, default=0.55, help="语音阈值，音乐误触发可提高")
    p.add_argument("--pause", type=float, default=0.47, help="断句停顿秒数")
    p.add_argument("--speakers", default="auto", help="auto 或指定人数；讲稿按 speaker 字段")
    p.add_argument("--cluster", type=float, default=0.51, help="说话人余弦距离阈值，调大合并更多角色")
    p.add_argument("--voice", help="统一音色，如 中文女")
    p.add_argument(
        "--map-voice", action="append", default=[], help="按角色设音色，如 S2=中文男，可多次指定"
    )
    p.add_argument("--style", help="自然、温柔、活泼、疑问、严肃、悲伤或英文描述，可逐句覆盖")
    p.add_argument("--speed", type=float, default=1.0, help="期望语速倍数，窗口时长优先")
    p.add_argument("--max-tempo", type=float, default=1.65, help="压缩超出此倍数时警告")
    p.add_argument("--strict", action="store_true", help="超过压缩阈值则停止，先修改讲稿")
    p.add_argument("--gain", type=float, default=0.0, help="配音增益 dB")
    p.add_argument("--bed", type=float, default=-12.0, help="叠加时原声增益 dB，讲话时额外压低")
    p.add_argument("--mix", choices=["replace", "overlay"], default="replace")
    p.add_argument("--sub", choices=["external", "soft", "burn"], default="external")
    p.add_argument("--labels", action="store_true", help="字幕标注说话人")
    p.add_argument("--font", default="Microsoft YaHei")
    p.add_argument("--size", type=int, default=52)
    p.add_argument("--color", default="FFFFFF", help="RRGGBB")
    p.add_argument("--position", type=int, choices=[2, 5, 8], default=2, help="底部/居中/顶部")
    p.add_argument("--width", type=int, default=54, help="每行宽度，汉字计 2")
    p.add_argument("--format", choices=["mp4", "mkv"], default="mp4")
    p.add_argument("--reencode", action="store_true", help="视频编码不兼容时转 H.264")
    p.add_argument("--threads", type=int, default=6)
    a = p.parse_args(argv)
    if not (
        0.05 <= a.vad <= 0.99
        and 0.15 <= a.pause <= 3
        and 0.05 <= a.cluster <= 1.8
        and 1 <= a.threads <= 64
        and 0.5 <= a.speed <= 2
        and 1 <= a.max_tempo <= 5
        and 10 <= a.size <= 160
        and 10 <= a.width <= 160
        and -90 <= a.gain <= 18
        and -90 <= a.bed <= 12
    ):
        p.error("参数超出范围：检查 VAD、音量、语速、停顿、字幕大小和线程数。")
    if a.speakers != "auto" and (not a.speakers.isdecimal() or int(a.speakers) < 1):
        p.error("--speakers 应为 auto 或正整数。")
    return a


def main(argv=None):
    a = options(argv)
    video = a.video.resolve(strict=True)
    if not video.is_file():
        raise ValueError("请指定视频文件。")
    info = media.probe(video)
    folder = (a.out or HOME / "results" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")).resolve()
    if (
        not folder.is_relative_to(ROOT)
        or folder == ROOT
        or folder.exists()
        or folder.is_relative_to(ROOT / ".git")
    ):
        raise ValueError("输出目录必须是项目内尚不存在的新目录，不能覆盖旧结果。")
    print(f"视频 {info['duration']:.3f}s → {folder}", flush=True)
    if a.script:
        rows = captions.validate(captions.read_script(a.script), info["duration"])
        language = "zh" if a.language == "auto" else a.language
    else:
        if not info["audio"]:
            raise ValueError("视频没有音轨，请指定 --script 导入讲稿。")
        wave = media.extract(video, info, a.denoise)
        rows, language = speech.recognize(wave, a)
        rows = captions.validate(rows, info["duration"])
        speech.assign_speakers(wave, rows, a.speakers, a.cluster)
        speech.expression(wave, rows)
        del wave
    folder.mkdir(parents=True)
    captions.save(folder / "source.json", rows)
    target = synthesis.translate(rows, language, a.target)
    captions.save(folder / "timeline.json", rows)
    captions.write(rows, folder, a)
    report = {
        "source": language,
        "target": target,
        "video": info,
        "lines": len(rows),
        "speakers": sorted({r["speaker"] for r in rows}),
        "warnings": [],
    }
    if not a.captions_only:
        report["warnings"] = synthesis.render(rows, target, info["duration"], folder, a)
        captions.save(folder / "aligned.json", rows)
        for warning in report["warnings"]:
            print("注意：" + warning, file=sys.stderr)
        report["output"] = media.mux(video, info, folder, a).name
    captions.save(folder / "report.json", report)
    print(f"完成 {len(rows)} 句，角色：{report['speakers']}，结果：{folder}")
    return folder


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError, OSError, KeyError, TypeError, IndexError, ImportError) as exc:
        print(f"处理停止：{exc}", file=sys.stderr)
        sys.exit(1)
