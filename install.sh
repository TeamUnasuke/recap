#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RECAP_PY="$SCRIPT_DIR/recap.py"
LINK_PATH="/usr/local/bin/recap"

echo "=== recap インストーラー ==="

# tmux の確認
if ! command -v tmux &>/dev/null; then
    echo "⚠️  tmux が見つかりません。高精度な要約のためにインストールを推奨します。"
    echo "   brew install tmux"
    echo ""
fi

# anthropic パッケージのインストール
echo "📦 anthropic パッケージをインストール中..."
pip install -q anthropic
echo "✅ anthropic インストール完了"

# 実行権限の付与
chmod +x "$RECAP_PY"

# シンボリックリンクの作成
if [ -L "$LINK_PATH" ] || [ -f "$LINK_PATH" ]; then
    echo "🔗 既存のリンクを上書き中..."
    sudo ln -sf "$RECAP_PY" "$LINK_PATH"
else
    echo "🔗 /usr/local/bin/recap にリンクを作成中..."
    sudo ln -s "$RECAP_PY" "$LINK_PATH"
fi

echo "✅ インストール完了！"
echo ""
echo "使い方:"
echo "  tmux内で実行:    recap"
echo "  パイプで渡す:    cat log.txt | recap"
echo "  Claude Codeから: ! recap"
echo ""

# API キーの確認
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "⚠️  ANTHROPIC_API_KEY が設定されていません。~/.zshrc に追加してください:"
    echo "   export ANTHROPIC_API_KEY='your-api-key'"
fi
