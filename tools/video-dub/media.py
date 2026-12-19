"""Probe the video clock, clean an analysis track and mux without changing shot timing."""

import subprocess

# isort: split
from runtime import FFMPEG

# isort: split
import av
import numpy as np

RATE = 24000


def ff(*args, data=None, cwd=None):
    cmd = [
        str(FFMPEG),
        "-hide_banner",
        "-loglevel",
        "error",
        "-nostdin",
        "-xerror",
        "-n",
        *map(str, args),
    ]
    proc = subprocess.run(cmd, input=data, capture_output=True, cwd=cwd, check=False)
    if proc.returncode:
        raise RuntimeError(proc.stderr.decode("utf-8", "replace")[-1800:])
    return proc.stdout


def probe(path):
    with av.open(str(path)) as f:
        if not f.streams.video:
            raise ValueError("输入没有视频流")
        video = f.streams.video[0]
        start = float((video.start_time or 0) * video.time_base)
        duration = (
            float(video.duration * video.time_base)
            if video.duration
            else (f.duration or 0) / av.time_base
        )
        if duration <= 0:
            raise ValueError("无法获取时长，请先封装为带时长的 MP4。")
        return {
            "start": start,
            "duration": duration,
            "audio": bool(f.streams.audio),
            "width": video.cctx.width,
            "height": video.cctx.height,
        }


def extract(video, info, denoise):
    # Keep initial audio offsets and gaps; never concatenate VAD regions.
    filters = "aresample=16000:async=1:first_pts=0"
    if denoise:
        filters += ",highpass=f=75,afftdn=nr=10:nf=-40:tn=1"
    pcm = ff(
        "-copyts",
        "-itsoffset",
        -info["start"],
        "-i",
        video,
        "-map",
        "0:a:0",
        "-af",
        filters,
        "-ac",
        1,
        "-ar",
        16000,
        "-t",
        info["duration"],
        "-f",
        "f32le",
        "-",
    )
    return np.frombuffer(pcm, dtype="<f4").copy()


def stretch(samples, ratio):
    # Bound each time-stretch filter to avoid FFmpeg skipping samples above 2x.
    filters = []
    while ratio > 2:
        filters.append("atempo=2")
        ratio /= 2
    filters.append(f"atempo={ratio:.8f}")
    raw = ff(
        "-f",
        "f32le",
        "-ar",
        RATE,
        "-ac",
        1,
        "-i",
        "-",
        "-af",
        ",".join(filters),
        "-f",
        "f32le",
        "-",
        data=samples.astype("<f4").tobytes(),
    )
    return np.frombuffer(raw, "<f4").copy()


def fit(samples, length, speed):
    if length < RATE // 10 or not np.isfinite(samples).all():
        raise ValueError("时间窗过短或语音无效。")
    peak = np.max(np.abs(samples), initial=0.0)
    edges = np.flatnonzero(np.abs(samples) > max(0.001, 0.01 * peak))
    if not len(edges):
        raise ValueError("合成返回静音，请检查文本和音色。")
    # Remove only leading/trailing silence, not pauses within the sentence.
    samples = samples[max(0, edges[0] - 480) : edges[-1] + 721]
    rate = len(samples) / length
    # Neutral speed follows the original cue. Explicit speed can leave extra silence,
    # but may never push a word past its cue boundary.
    factor = max(rate, 0.80 if speed == 1 else speed)
    # A little tail room compensates for overlap-add rounding. Retry on overruns.
    factor = max(0.5, factor)
    for _ in range(4):
        result = stretch(samples, factor) if abs(factor - 1) > 0.001 else samples.copy()
        if 0 < len(result) <= length:
            break
        factor *= 1.015 * max(1, len(result) / length)
    else:
        raise ValueError("语句无法完整放入时间窗，请缩短文本或放宽时间。")
    ramp = min(160, len(result) // 2)
    if not ramp:
        raise ValueError("语音太短。")
    result[:ramp] *= np.linspace(0, 1, ramp)
    result[-ramp:] *= np.linspace(1, 0, ramp)
    rms = np.sqrt(np.mean(result**2))
    result *= min(0.095 / max(rms, 1e-6), 0.94 / max(abs(result).max(), 1e-6))
    return result, round(factor, 3)


def mux(video, info, folder, args):
    out = folder / ("dubbed." + args.format)
    cmd = ["-copyts", "-itsoffset", -info["start"], "-i", video, "-i", "dub.wav"]
    if args.sub == "soft":
        cmd += ["-i", "captions.ass" if args.format == "mkv" else "captions.srt"]
    af = f"[1:a]aresample=48000,volume={args.gain}dB[voice];"
    if args.mix == "overlay" and info["audio"]:
        af += (
            f"[0:a:0]aresample=48000:async=1:first_pts=0,volume={args.bed}dB,apad[bed];"
            "[voice]asplit=2[side][dub];[bed][side]sidechaincompress=threshold=0.036:ratio=5:attack=12:release=260[duck];"
            "[duck][dub]amix=inputs=2:normalize=0:duration=shortest"
        )
    else:
        af += "[voice]anull"
    af += ",alimiter=limit=0.95:level=0:latency=1,apad[mix]"
    cmd += ["-filter_complex", af, "-map", "0:v:0", "-map", "[mix]"]
    if args.sub == "soft":
        cmd += [
            "-map",
            "2:s:0",
            "-c:s",
            "mov_text" if args.format == "mp4" else "ass",
            "-disposition:s:0",
            "default",
        ]
    if args.sub == "burn" or args.reencode:
        if args.sub == "burn":
            cmd += ["-vf", "ass=captions.ass"]
        cmd += [
            "-c:v",
            "libx264",
            "-crf",
            "16",
            "-preset",
            "fast",
            "-pix_fmt",
            "yuv420p",
            "-fps_mode",
            "passthrough",
        ]
    else:
        cmd += ["-c:v", "copy"]
    if args.format == "mp4":
        cmd += ["-movflags", "+faststart"]
    cmd += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", info["duration"], out.name]
    ff(*cmd, cwd=folder)
    after = probe(out)
    if not after["audio"] or abs(after["duration"] - info["duration"]) > 0.10:
        raise ValueError("成片长度或音轨异常，请检查源文件时间戳。")
    return out
