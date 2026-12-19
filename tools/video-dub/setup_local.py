"""Rebuild the local Windows CPU environment on a clean copy; no media upload."""

import argparse
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

HOME = Path(__file__).resolve().parent
CACHE = HOME / ".cache"
REPOS = {
    "CosyVoice": ("FunAudioLLM", "06becc8476ae40d1cb9afe8143e7311e650a301c", "cosyvoice"),
    "Matcha-TTS": ("shivammehta25", "bd4d90d93214b37f7a159cf205ae85762c2c10aa", "matcha"),
}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def fetch_code(repo, org, revision, module):
    url = f"https://codeload.github.com/{org}/{repo}/zip/{revision}"
    dest = CACHE / repo
    with urlopen(url, timeout=90) as response, ZipFile(io.BytesIO(response.read())) as archive:
        if archive.comment.decode() != revision:
            raise RuntimeError("Unexpected code revision: " + repo)
        for item in archive.namelist():
            name = item.partition("/")[2]
            path = (dest / name).resolve()
            if item.endswith("/") or not path.is_relative_to(dest):
                continue
            if name.startswith(module + "/") or name in (
                "README.md",
                "LICENSE",
                "requirements.txt",
                "example.py",
                ".gitmodules",
            ):
                path.parent.mkdir(exist_ok=True, parents=True)
                path.write_bytes(archive.read(item))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--verify", action="store_true", help="offline weight integrity check; no downloads"
    )
    args = parser.parse_args()
    if os.name != "nt" or sys.version_info[:2] != (3, 12) or HOME.drive.upper() == "C:":
        raise SystemExit("Requires Windows x64 Python 3.12 on a non-C: project.")
    if not CACHE.resolve().is_relative_to(HOME):
        raise SystemExit("Cache outside project")
    tmp = CACHE / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    for key in ("TMP", "TEMP", "TMPDIR", "PIP_CACHE_DIR", "XDG_CACHE_HOME"):
        os.environ[key] = str(tmp)
    os.environ.update(PYTHONDONTWRITEBYTECODE="1", PIP_DISABLE_PIP_VERSION_CHECK="1")
    if not args.verify:
        if (CACHE / "voice").exists() or (CACHE / "extra").exists():
            raise SystemExit("Existing local environment: use --verify instead of installing over it.")
        subprocess.run(
            [
                sys.executable,
                "-B",
                "-m",
                "pip",
                "install",
                "--target",
                str(CACHE / "packages"),
                "--no-deps",
                "--no-compile",
                "--no-cache-dir",
                "-r",
                str(HOME / "requirements.lock"),
            ],
            check=True,
        )
        for repo, parts in REPOS.items():
            fetch_code(repo, *parts)
    for name, entry in json.loads((HOME / "models.json").read_text(encoding="utf8")).items():
        folder = CACHE / name
        for filename, expected in entry["files"].items():
            path = folder / filename
            if not path.resolve().is_relative_to(CACHE):
                raise ValueError("Invalid model path")
            if path.is_file() and digest(path) == expected:
                continue
            if args.verify:
                raise RuntimeError(f"Missing or invalid model asset: {path}")
            folder.mkdir(exist_ok=True)
            url = f"https://modelscope.cn/models/{entry['repo']}/resolve/master/{filename}"
            pending = path.with_suffix(path.suffix + ".part")
            with urlopen(url, timeout=120) as stream, pending.open("wb") as output:
                shutil.copyfileobj(stream, output, 1 << 20)
            if digest(pending) != expected:
                raise RuntimeError(f"Model revision mismatch: {filename}")
            pending.replace(path)
        print(name, "verified")


if __name__ == "__main__":
    main()
