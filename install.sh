#!/usr/bin/env bash
set -euo pipefail

# Project Vivarium installer for macOS and Linux.
# Downloads the release zip and a self-contained Python, extracts them into
# ~/.soma-d, initializes the data home as a git repo, and sets up the PATH.
# Bins and runtimes are gitignored.

SOMA_HOME="${SOMA_HOME:-$HOME/.soma-d}"
VIVARIUM_ZIP_URL="${VIVARIUM_ZIP_URL:-https://github.com/eru123/vivarium/archive/refs/heads/main.zip}"
PYTHON_VERSION="${PYTHON_VERSION:-3.12.7}"
PYTHON_TAG="${PYTHON_TAG:-20241016}"
PYTHON_URL_OVERRIDE="${PYTHON_URL_OVERRIDE:-}"

log() { printf '[soma] %s\n' "$*"; }
fail() { printf '[soma] error: %s\n' "$*" >&2; exit 1; }

for cmd in curl tar git; do
  command -v "$cmd" >/dev/null 2>&1 || fail "missing required command: $cmd"
done
if ! command -v unzip >/dev/null 2>&1 && ! command -v bsdtar >/dev/null 2>&1; then
  fail "need unzip or bsdtar to extract the release zip"
fi

OS="$(uname -s)"
ARCH="$(uname -m)"
case "$OS" in
  Darwin) OS_KEY="darwin" ;;
  Linux) OS_KEY="linux" ;;
  *) fail "unsupported OS: $OS" ;;
esac
case "$ARCH" in
  x86_64|amd64) ARCH_KEY="x86_64" ;;
  aarch64|arm64) ARCH_KEY="aarch64" ;;
  *) fail "unsupported architecture: $ARCH" ;;
esac

PYTHON_URL="$PYTHON_URL_OVERRIDE"
if [ -z "$PYTHON_URL" ]; then
  case "$OS_KEY-$ARCH_KEY" in
    darwin-x86_64)
      PYTHON_URL="https://github.com/astral-sh/python-build-standalone/releases/download/${PYTHON_TAG}/cpython-${PYTHON_VERSION}+${PYTHON_TAG}-x86_64-apple-darwin-install_only.tar.gz"
      ;;
    darwin-aarch64)
      PYTHON_URL="https://github.com/astral-sh/python-build-standalone/releases/download/${PYTHON_TAG}/cpython-${PYTHON_VERSION}+${PYTHON_TAG}-aarch64-apple-darwin-install_only.tar.gz"
      ;;
    linux-x86_64)
      PYTHON_URL="https://github.com/astral-sh/python-build-standalone/releases/download/${PYTHON_TAG}/cpython-${PYTHON_VERSION}+${PYTHON_TAG}-x86_64-unknown-linux-gnu-install_only.tar.gz"
      ;;
    linux-aarch64)
      PYTHON_URL="https://github.com/astral-sh/python-build-standalone/releases/download/${PYTHON_TAG}/cpython-${PYTHON_VERSION}+${PYTHON_TAG}-aarch64-unknown-linux-gnu-install_only.tar.gz"
      ;;
    *)
      fail "unsupported platform: $OS_KEY-$ARCH_KEY"
      ;;
  esac
fi

log "installing soma to $SOMA_HOME"
mkdir -p "$SOMA_HOME/bin" "$SOMA_HOME/config" "$SOMA_HOME/cortexes" \
         "$SOMA_HOME/data" "$SOMA_HOME/logs" "$SOMA_HOME/state" "$SOMA_HOME/tmp"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

log "preparing release zip"
if [ -n "${VIVARIUM_ZIP_PATH:-}" ]; then
  cp "$VIVARIUM_ZIP_PATH" "$TMP_DIR/vivarium.zip"
else
  curl -fsSL "$VIVARIUM_ZIP_URL" -o "$TMP_DIR/vivarium.zip"
fi

log "extracting release zip"
mkdir -p "$TMP_DIR/release"
if command -v unzip >/dev/null 2>&1; then
  unzip -q "$TMP_DIR/vivarium.zip" -d "$TMP_DIR/release"
else
  bsdtar -xf "$TMP_DIR/vivarium.zip" -C "$TMP_DIR/release"
fi

RELEASE_DIR=""
if [ -d "$TMP_DIR/release/soma" ]; then
  RELEASE_DIR="$TMP_DIR/release"
else
  SINGLE_DIR="$(find "$TMP_DIR/release" -mindepth 1 -maxdepth 1 -type d | head -n 1)"
  if [ -n "$SINGLE_DIR" ] && [ -d "$SINGLE_DIR/soma" ]; then
    RELEASE_DIR="$SINGLE_DIR"
  fi
fi
[ -n "$RELEASE_DIR" ] || fail "could not find the soma runtime in the release zip"

log "copying runtime files"
for dir in soma vivarium cortexes; do
  if [ -d "$RELEASE_DIR/$dir" ]; then
    mkdir -p "$SOMA_HOME/$dir"
    cp -R "$RELEASE_DIR/$dir/." "$SOMA_HOME/$dir/"
  fi
done
for file in README.md AGENTS.md CLAUDE.md LICENSE; do
  if [ -f "$RELEASE_DIR/$file" ]; then
    cp "$RELEASE_DIR/$file" "$SOMA_HOME/$file"
  fi
done
if [ -d "$RELEASE_DIR/docs" ]; then
  mkdir -p "$SOMA_HOME/docs"
  cp -R "$RELEASE_DIR/docs/." "$SOMA_HOME/docs/"
fi

log "downloading self-contained Python"
curl -fsSL "$PYTHON_URL" -o "$TMP_DIR/python.tar.gz"
tar -xzf "$TMP_DIR/python.tar.gz" -C "$TMP_DIR"
PYTHON_DIR="$(find "$TMP_DIR" -mindepth 1 -maxdepth 1 -type d -name 'python*' | head -n 1)"
[ -n "$PYTHON_DIR" ] || fail "could not find the extracted Python directory"
mkdir -p "$SOMA_HOME/python"
cp -R "$PYTHON_DIR/." "$SOMA_HOME/python/"

log "creating virtual environment"
"$SOMA_HOME/python/bin/python3" -m venv "$SOMA_HOME/venv"
"$SOMA_HOME/venv/bin/pip" install --upgrade pip >/dev/null 2>&1 || true
if [ -f "$SOMA_HOME/soma/pyproject.toml" ]; then
  "$SOMA_HOME/venv/bin/pip" install -e "$SOMA_HOME/soma" >/dev/null 2>&1 || true
fi

log "creating the soma wrapper"
cat > "$SOMA_HOME/bin/soma" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
SOMA_HOME="${SOMA_HOME:-$HOME/.soma-d}"
exec "$SOMA_HOME/venv/bin/python" -P -m soma "$@"
EOF
chmod +x "$SOMA_HOME/bin/soma"

log "initializing the data home as a git repo"
if [ ! -d "$SOMA_HOME/.git" ]; then
  git -C "$SOMA_HOME" init >/dev/null
fi

cat > "$SOMA_HOME/.gitignore" <<'EOF'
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
EOF

git -C "$SOMA_HOME" add .
git -C "$SOMA_HOME" -c user.name="soma" -c user.email="soma@local" \
  commit -m "chore: initial soma state" >/dev/null 2>&1 || true

log "adding $SOMA_HOME/bin to PATH"
PATH_LINE='export PATH="$HOME/.soma-d/bin:$PATH"'
for rc in "$HOME/.zshrc" "$HOME/.bashrc"; do
  if [ -f "$rc" ] && ! grep -qF '.soma-d/bin' "$rc"; then
    printf '\n# Project Vivarium\n%s\n' "$PATH_LINE" >> "$rc"
  fi
done

log "install complete"
log "  data home: $SOMA_HOME"
log "  python:    $SOMA_HOME/python"
log "  venv:      $SOMA_HOME/venv"
log "  bin:       $SOMA_HOME/bin"
log "next: configure a model in $SOMA_HOME/config/models.json"
