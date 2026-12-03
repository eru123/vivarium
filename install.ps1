# Project Vivarium installer for Windows.
# Downloads the release zip and a self-contained Python, extracts them into
# %USERPROFILE%\.soma-d, initializes the data home as a git repo, and sets up PATH.
# Bins and runtimes are gitignored.

$ErrorActionPreference = "Stop"

$SomaHome = if ($env:SOMA_HOME) { $env:SOMA_HOME } else { Join-Path $env:USERPROFILE ".soma-d" }
$VivariumZipUrl = if ($env:VIVARIUM_ZIP_URL) { $env:VIVARIUM_ZIP_URL } else { "https://github.com/eru123/vivarium/archive/refs/heads/main.zip" }
$PythonVersion = if ($env:PYTHON_VERSION) { $env:PYTHON_VERSION } else { "3.12.7" }
$PythonTag = if ($env:PYTHON_TAG) { $env:PYTHON_TAG } else { "20241016" }
$PythonUrlOverride = $env:PYTHON_URL_OVERRIDE

function Log($msg) { Write-Host "[soma] $msg" }
function Fail($msg) { Write-Host "[soma] error: $msg" -ForegroundColor Red; exit 1 }

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  Fail "missing required command: git"
}
$TarExe = Join-Path $env:SystemRoot "System32\tar.exe"
if (-not (Test-Path $TarExe)) {
  Fail "Windows tar.exe not found at $TarExe"
}

$arch = $env:PROCESSOR_ARCHITECTURE
if ($env:PROCESSOR_ARCHITEW6432) { $arch = $env:PROCESSOR_ARCHITEW6432 }
switch ($arch) {
  "AMD64" { $ArchKey = "x86_64" }
  "ARM64" { $ArchKey = "aarch64" }
  default { Fail "unsupported architecture: $arch" }
}

$PythonUrl = $PythonUrlOverride
if (-not $PythonUrl) {
  if ($ArchKey -eq "x86_64") {
    $PythonUrl = "https://github.com/astral-sh/python-build-standalone/releases/download/$PythonTag/cpython-$PythonVersion+$PythonTag-x86_64-pc-windows-msvc-install_only.tar.gz"
  } else {
    Fail "unsupported architecture for the pinned Python build: $ArchKey"
  }
}

Log "installing soma to $SomaHome"
foreach ($dir in @("bin", "config", "cortexes", "data", "logs", "state", "tmp")) {
  New-Item -ItemType Directory -Force -Path (Join-Path $SomaHome $dir) | Out-Null
}

$TempDir = Join-Path ([System.IO.Path]::GetTempPath()) ("soma-install-" + [System.Guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Force -Path $TempDir | Out-Null
try {
  Log "preparing release zip"
  $ZipPath = Join-Path $TempDir "vivarium.zip"
  if ($env:VIVARIUM_ZIP_PATH) {
    Copy-Item -Path $env:VIVARIUM_ZIP_PATH -Destination $ZipPath -Force
  } else {
    Invoke-WebRequest -Uri $VivariumZipUrl -OutFile $ZipPath -UseBasicParsing
  }

  Log "extracting release zip"
  $ReleaseRoot = Join-Path $TempDir "release"
  Expand-Archive -Path $ZipPath -DestinationPath $ReleaseRoot -Force
  $ReleaseDir = $null
  if (Test-Path (Join-Path $ReleaseRoot "soma")) {
    $ReleaseDir = Get-Item $ReleaseRoot
  } else {
    $TopDirs = @(Get-ChildItem $ReleaseRoot -Directory)
    if ($TopDirs.Count -eq 1 -and (Test-Path (Join-Path $TopDirs[0].FullName "soma"))) {
      $ReleaseDir = $TopDirs[0]
    }
  }
  if (-not $ReleaseDir) { Fail "could not find the soma runtime in the release zip" }

  Log "copying runtime files"
  foreach ($dir in @("soma", "vivarium", "cortexes")) {
    $src = Join-Path $ReleaseDir.FullName $dir
    if (Test-Path $src) {
      $dst = Join-Path $SomaHome $dir
      New-Item -ItemType Directory -Force -Path $dst | Out-Null
      Copy-Item -Path (Join-Path $src "*") -Destination $dst -Recurse -Force
    }
  }
  foreach ($file in @("README.md", "AGENTS.md", "CLAUDE.md", "LICENSE")) {
    $src = Join-Path $ReleaseDir.FullName $file
    if (Test-Path $src) { Copy-Item -Path $src -Destination (Join-Path $SomaHome $file) -Force }
  }
  $docsSrc = Join-Path $ReleaseDir.FullName "docs"
  if (Test-Path $docsSrc) {
    $docsDst = Join-Path $SomaHome "docs"
    New-Item -ItemType Directory -Force -Path $docsDst | Out-Null
    Copy-Item -Path (Join-Path $docsSrc "*") -Destination $docsDst -Recurse -Force
  }

  Log "downloading self-contained Python"
  $PyArchive = Join-Path $TempDir "python.tar.gz"
  Invoke-WebRequest -Uri $PythonUrl -OutFile $PyArchive -UseBasicParsing
  $PyExtract = Join-Path $TempDir "python"
  New-Item -ItemType Directory -Force -Path $PyExtract | Out-Null
  & $TarExe -xzf $PyArchive -C $PyExtract
  $PyDir = Get-ChildItem $PyExtract -Directory | Select-Object -First 1
  if (-not $PyDir) { Fail "could not find the extracted Python directory" }
  $PyHome = Join-Path $SomaHome "python"
  New-Item -ItemType Directory -Force -Path $PyHome | Out-Null
  Copy-Item -Path (Join-Path $PyDir.FullName "*") -Destination $PyHome -Recurse -Force

  Log "creating virtual environment"
  $PythonExe = Join-Path $PyHome "python.exe"
  & $PythonExe -m venv (Join-Path $SomaHome "venv")
  $Pip = Join-Path $SomaHome "venv\Scripts\pip.exe"
  & $Pip install --upgrade pip | Out-Null
  if (Test-Path (Join-Path $SomaHome "soma\pyproject.toml")) {
    & $Pip install -e (Join-Path $SomaHome "soma") | Out-Null
  }

  Log "creating the soma wrapper"
  $SomaCmd = Join-Path $SomaHome "bin\soma.cmd"
  @"
@echo off
if "%SOMA_HOME%"=="" set SOMA_HOME=%USERPROFILE%\.soma-d
"%SOMA_HOME%\venv\Scripts\python.exe" -P -m soma %*
"@ | Set-Content -Path $SomaCmd -Encoding ASCII

  Log "initializing the data home as a git repo"
  if (-not (Test-Path (Join-Path $SomaHome ".git"))) {
    git -C $SomaHome init | Out-Null
  }
  $GitIgnore = @"
# Binaries and runtimes
bin/
python/
venv/

# Logs, caches, and temporary files
logs/
cache/
tmp/
*.log

# Secrets
config/secrets.*
config/*.key
config/*.env
.env

# Runtime files
*.sock
*.pid
*.lock

# OS files
.DS_Store
Thumbs.db
"@
  Set-Content -Path (Join-Path $SomaHome ".gitignore") -Value $GitIgnore -Encoding ASCII
  git -C $SomaHome add .
  git -C $SomaHome -c user.name="soma" -c user.email="soma@local" commit -m "chore: initial soma state" 2>$null

  Log "adding $SomaHome\bin to PATH"
  $BinPath = Join-Path $SomaHome "bin"
  $UserPath = [Environment]::GetEnvironmentVariable("Path", "User")
  if (-not ($UserPath -split ";" | Where-Object { $_ -eq $BinPath })) {
    [Environment]::SetEnvironmentVariable("Path", "$BinPath;$UserPath", "User")
  }

  Log "install complete"
  Log "  data home: $SomaHome"
  Log "  python:    $PyHome"
  Log "  venv:      $(Join-Path $SomaHome 'venv')"
  Log "  bin:       $BinPath"
  Log "next: configure a model in $(Join-Path $SomaHome 'config\models.json')"
}
finally {
  Remove-Item -Path $TempDir -Recurse -Force -ErrorAction SilentlyContinue
}
