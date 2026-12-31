#!/usr/bin/env bash
# Link the global agent instructions and skills into place. Safe to re-run; anything replaced is backed up.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

link() {
    local src="$1" dst="$2"
    if [[ -L "$dst" && "$(readlink "$dst")" == "$src" ]]; then
        printf 'ok   %s\n' "$dst"
        return
    fi
    mkdir -p "$(dirname "$dst")"
    if [[ -e "$dst" || -L "$dst" ]]; then
        local backup
        backup="$dst.backup.$(date +%Y%m%d%H%M%S)"
        mv "$dst" "$backup"
        printf 'back %s\n' "$backup"
    fi
    ln -s "$src" "$dst"
    printf 'link %s -> %s\n' "$dst" "$src"
}

link "$REPO/global/CLAUDE.md" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/CLAUDE.md"
link "$REPO/global/CLAUDE.md" "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"

for skill in "$REPO"/skills/*/; do
    skill="${skill%/}"
    link "$skill" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/${skill##*/}"
    link "$skill" "$HOME/.agents/skills/${skill##*/}"
done
