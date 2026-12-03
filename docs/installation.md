# Installation

- **Status:** Active. The installer is the single distributor.
- **Last updated:** 2026-12-04

## The one-line install

macOS or Linux:

```
curl -fsSL https://raw.githubusercontent.com/eru123/vivarium/main/install.sh | bash
```

Windows (PowerShell):

```
irm https://raw.githubusercontent.com/eru123/vivarium/main/install.ps1 | iex
```

## What the installer does

1. Downloads the release zip from the repository.
2. Extracts it into `~/.soma-d`.
3. Downloads a self-contained Python into `~/.soma-d/python`.
4. Creates a virtual environment in `~/.soma-d/venv`.
5. Installs the soma package.
6. Creates the `soma` wrapper in `~/.soma-d/bin`.
7. Initializes `~/.soma-d` as a git repository.
8. Adds `~/.soma-d/bin` to the PATH.

The installer is idempotent. It updates the runtime files, keeps the user data, and commits the new state to the data home's git repository.

## The data home

```
~/.soma-d/
├── bin/         # wrappers (gitignored)
├── config/      # configuration
├── cortexes/    # cortex code
├── data/        # structured data
├── docs/        # the documentation
├── logs/        # the trace (gitignored)
├── python/      # self-contained Python (gitignored)
├── vivarium/    # the vivarium SDK
├── soma/        # the soma runtime
├── state/       # runtime state
├── tmp/         # temporary files (gitignored)
└── .git/        # the local git repository
```

## The gitignore

The data home is a git repository. It tracks the runtime files, the config, the cortexes, the memory, the skills, and the repair history. It ignores the binaries, the Python runtime, the venv, the logs, the caches, the secrets, and the runtime files.

## Next steps

After the install, configure a model in `~/.soma-d/config/models.json`. The first supported providers are custom base URLs (Anthropic-compatible), OpenAI chat completions, and OpenAI responses.

## Local test

The one-line install is live now that the repository is public. To test the installer from a local checkout, create a zip of the repo and point the installer at it.

PowerShell:

```powershell
cd C:\laragon\www\vivarium
git archive --format=zip --output=vivarium.zip HEAD
$env:VIVARIUM_ZIP_PATH = "C:\laragon\www\vivarium\vivarium.zip"
$env:SOMA_HOME = "C:\Users\Jericho\soma-test"
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

macOS or Linux:

```bash
cd /path/to/vivarium
git archive --format=zip --output=vivarium.zip HEAD
VIVARIUM_ZIP_PATH="$PWD/vivarium.zip" SOMA_HOME="$HOME/soma-test" bash install.sh
```

## Reinstall

The installer is idempotent. It updates the runtime files, keeps the user data, and commits the new state to the data home's git repository. To reinstall, run the one-line command again.
