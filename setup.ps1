# setup.ps1 - one-time setup for the LinkedIn workflow in this folder.
# Run from this folder in PowerShell:
#   powershell -ExecutionPolicy Bypass -File .\setup.ps1
# Safe to rerun. Does not touch your .env if it already exists.

Set-Location -Path $PSScriptRoot

function Say($msg) { Write-Host $msg }

# 1. Find Python 3
$pyExe = $null
$pyArgs = @()
if (Get-Command py -ErrorAction SilentlyContinue) {
    $pyExe = "py"
    $pyArgs = @("-3")
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $pyExe = "python"
}
if (-not $pyExe) {
    Say "Python 3 not found. Install it from https://www.python.org/downloads/ (tick 'Add python.exe to PATH'), then rerun this script."
    exit 1
}
& $pyExe @pyArgs --version
if ($LASTEXITCODE -ne 0) {
    Say "Python did not run. Install Python 3 from https://www.python.org/downloads/ and rerun."
    exit 1
}

# 2. Virtual environment
if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Say "Creating virtual environment (.venv) ..."
    & $pyExe @pyArgs -m venv .venv
    if ($LASTEXITCODE -ne 0) { Say "Could not create .venv."; exit 1 }
}
$venvPy = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

# 3. Dependencies (requests, python-dotenv; PyYAML is needed only for the selftest)
Say "Installing dependencies ..."
& $venvPy -m pip install --quiet -r requirements.txt -r requirements-dev.txt
if ($LASTEXITCODE -ne 0) { Say "pip install failed. Check your internet connection and rerun."; exit 1 }

# 4. .env
if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Say "Created .env from template."
}

# 5. Author memory + workflow folders
if (-not (Test-Path "linkedin-memory")) { Copy-Item -Recurse "memory.example" "linkedin-memory" }
foreach ($d in @("drafts", "published", "calendar", "inbox")) {
    if (-not (Test-Path $d)) { New-Item -ItemType Directory -Path $d | Out-Null }
}

# The selftest's credential check needs a git repo (nothing is committed or pushed).
if ((-not (Test-Path ".git")) -and (Get-Command git -ErrorAction SilentlyContinue)) {
    git init --quiet
}

# 6. Checks (informational; do not stop the script)
Say ""
Say "=== selftest ==="
& $venvPy scripts\selftest.py
Say ""
Say "=== check_config ==="
& $venvPy scripts\check_config.py

Say ""
Say "Done. Next:"
Say "  1. Open .env and add keys you have: PUBLORA_API_KEY + LINKEDIN_PLATFORM_ID (auto-post), APIFY_TOKEN (read posts), PIXFARO_TOKEN (images). All optional."
Say "  2. Open Claude Code in this folder:  cd $PSScriptRoot ; claude"
Say "  3. Ask in plain words, e.g. 'run the linkedin-humanizer rubric setup' or 'draft a LinkedIn post about <topic>'."
