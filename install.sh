#!/usr/bin/env bash
# Claude Skills Bundle — macOS / Linux / Git Bash installer
# Usage: bash install.sh

set -e

BUNDLE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_SKILLS="$BUNDLE_ROOT/skills"
TARGET_SKILLS="$HOME/.claude/skills"

echo ""
echo "=== Claude Skills Bundle Installer ==="
echo ""

if [ ! -d "$SOURCE_SKILLS" ]; then
    echo "[ERROR] skills/ folder not found next to install.sh"
    exit 1
fi

mkdir -p "$TARGET_SKILLS"

installed=0
skipped=0

for skill_path in "$SOURCE_SKILLS"/*/; do
    name="$(basename "$skill_path")"
    dest="$TARGET_SKILLS/$name"

    if [ -d "$dest" ]; then
        echo "[=] $name  (already exists, skipping — delete it first to reinstall)"
        skipped=$((skipped + 1))
    else
        cp -R "$skill_path" "$dest"
        echo "[+] $name"
        installed=$((installed + 1))
    fi
done

echo ""
echo "Done. Installed: $installed  |  Skipped: $skipped"
echo "Restart Claude Code so skills are picked up."
echo ""
