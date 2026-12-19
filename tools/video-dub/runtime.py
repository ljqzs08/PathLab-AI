"""Local-only runtime. Run before importing any model libraries."""

import os
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
ROOT = HOME.parents[1]
CACHE = HOME / ".cache"
MODEL = CACHE / "CosyVoice-300M-Instruct"
if os.name == "nt" and ROOT.drive.lower() == "c:":
    raise SystemExit("请将工具放在非 C 盘项目目录下。")
if not CACHE.resolve().is_relative_to(ROOT):
    raise SystemExit("缓存目录不能指向工作区外。")
CACHE.mkdir(exist_ok=True)
sys.dont_write_bytecode = True
for key in [
    "TEMP",
    "TMP",
    "TMPDIR",
    "XDG_CACHE_HOME",
    "HF_HOME",
    "TORCH_HOME",
    "MODELSCOPE_CACHE",
    "NUMBA_CACHE_DIR",
    "MPLCONFIGDIR",
    "PIP_CACHE_DIR",
    "CUDA_CACHE_PATH",
    "TRITON_CACHE_DIR",
    "TORCHINDUCTOR_CACHE_DIR",
    "TIKTOKEN_CACHE_DIR",
]:
    path = CACHE / ("tmp" if key in ("TEMP", "TMP", "TMPDIR") else key.lower())
    path.mkdir(exist_ok=True)
    os.environ[key] = str(path)
os.environ.update(
    HF_HUB_OFFLINE="1",
    HF_HUB_DISABLE_TELEMETRY="1",
    DO_NOT_TRACK="1",
    TRANSFORMERS_OFFLINE="1",
    PYTHONDONTWRITEBYTECODE="1",
    MPLBACKEND="Agg",
    TOKENIZERS_PARALLELISM="false",
    PYTHONUTF8="1",
)
sys.path[:0] = [str(CACHE / p) for p in ("extra", "voice", "packages", "CosyVoice", "Matcha-TTS")]
FFMPEG = next((CACHE / "packages/imageio_ffmpeg/binaries").glob("ffmpeg*.exe"), None)
if not FFMPEG:
    from imageio_ffmpeg import get_ffmpeg_exe

    FFMPEG = Path(get_ffmpeg_exe())
