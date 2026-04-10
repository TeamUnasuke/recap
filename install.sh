#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p ~/.claude/commands

if [ -e ~/.claude/commands/recap.md ]; then
    echo "既存の recap スキルを上書きします..."
fi

ln -sf "$SCRIPT_DIR/recap.md" ~/.claude/commands/recap.md

echo "インストール完了！Claude Code で /recap を使えます 🎉"
echo "（git pull するだけで自動的に最新版が反映されます）"
