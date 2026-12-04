#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

EX_REPO="${1:-$(cd "$ROOT_DIR/../personal-assistant" && pwd)}"

if [ ! -d "$EX_REPO" ]; then
    echo "Error: Source repo directory not found at $EX_REPO" >&2
    exit 1
fi

echo "Pulling core docs..."
cp "$EX_REPO/PYTHON.md" "$ROOT_DIR/PYTHON.md"
cp "$EX_REPO/ASSISTANT.md" "$ROOT_DIR/ASSISTANT.md"
if [ -f "$EX_REPO/rules/learning.md" ]; then
    cp "$EX_REPO/rules/learning.md" "$ROOT_DIR/rules/learning.md"
fi
if [ -f "$EX_REPO/sops/cleanup-workspace.md" ]; then
    mkdir -p "$ROOT_DIR/sops"
    cp "$EX_REPO/sops/cleanup-workspace.md" "$ROOT_DIR/sops/cleanup-workspace.md"
fi

echo "Pulling maintenance scripts..."
mkdir -p "$ROOT_DIR/scripts"
cp "$EX_REPO/scripts/cleanup_assistant_workspace.py" "$ROOT_DIR/scripts/cleanup_assistant_workspace.py"
cp "$EX_REPO/scripts/validate_assistant_folder_links.py" "$ROOT_DIR/scripts/validate_assistant_folder_links.py"
chmod +x "$ROOT_DIR/scripts/"*.py

echo "Pulling tests..."
mkdir -p "$ROOT_DIR/tests"
cp "$EX_REPO/tests/test_assistant_maintenance.py" "$ROOT_DIR/tests/test_assistant_maintenance.py"
chmod +x "$ROOT_DIR/tests/"*.py

echo "Done copying portable files."
