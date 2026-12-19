$ErrorActionPreference = 'Stop'
$python = Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
if ($env:VIDEO_DUB_PYTHON) { $python = $env:VIDEO_DUB_PYTHON }
if (-not (Test-Path -LiteralPath $python)) { throw 'Set VIDEO_DUB_PYTHON to a Python 3.12 executable.' }
& $python -X utf8 -B (Join-Path $PSScriptRoot 'dub.py') @args
exit $LASTEXITCODE
