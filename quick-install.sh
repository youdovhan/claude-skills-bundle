#!/usr/bin/env bash
# Claude Skills Bundle — one-liner installer
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/youdovhan/claude-skills-bundle/main/quick-install.sh | bash

set -e

REPO="https://github.com/youdovhan/claude-skills-bundle.git"
TARGET="$HOME/.claude/skills"
TMP="$(mktemp -d)"

echo ""
echo "=== Claude Skills Bundle Installer ==="
echo ""

command -v git >/dev/null 2>&1 || { echo "[ERROR] git is required. Install git first."; exit 1; }

echo "[*] Cloning bundle..."
git clone --depth 1 "$REPO" "$TMP/bundle" >/dev/null 2>&1

mkdir -p "$TARGET"

installed=0
skipped=0

for skill_path in "$TMP/bundle/skills"/*/; do
    name="$(basename "$skill_path")"
    dest="$TARGET/$name"

    if [ -d "$dest" ]; then
        echo "[=] $name  (exists, skipping)"
        skipped=$((skipped + 1))
    else
        cp -R "$skill_path" "$dest"
        echo "[+] $name"
        installed=$((installed + 1))
    fi
done

rm -rf "$TMP"

echo ""
echo "Done. Installed: $installed  |  Skipped: $skipped"
echo "Target: $TARGET"
echo "Restart Claude Code to load skills."
echo ""
