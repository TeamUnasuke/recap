#!/usr/bin/env python3
"""
recap - ターミナルの作業内容を AI で要約するツール

使い方:
  tmux内: recap
  パイプ: cat some_log.txt | recap
"""

import os
import sys
import subprocess


def get_terminal_log() -> tuple[str, bool]:
    """ターミナルログを取得する。tmux優先、なければシェル履歴にフォールバック。"""
    # tmuxセッション内かどうか確認
    if os.environ.get("TMUX"):
        result = subprocess.run(
            ["tmux", "capture-pane", "-p", "-S", "-3000"],
            capture_output=True,
            text=True,
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout, True

    # フォールバック: シェル履歴（コマンド名のみ）
    result = subprocess.run(
        ["bash", "-c", "fc -ln -100 2>/dev/null || history 100"],
        capture_output=True,
        text=True,
        shell=False,
    )
    return result.stdout, False


def summarize(log: str, is_tmux: bool) -> None:
    """Claude Haiku でターミナルログを要約して表示する。"""
    try:
        import anthropic
    except ImportError:
        print("エラー: anthropic パッケージがインストールされていません。")
        print("  pip install anthropic")
        sys.exit(1)

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("エラー: ANTHROPIC_API_KEY 環境変数が設定されていません。")
        print("  export ANTHROPIC_API_KEY='your-api-key'")
        sys.exit(1)

    # 直近 8000 文字に絞る
    log_excerpt = log[-8000:] if len(log) > 8000 else log

    fallback_note = ""
    if not is_tmux:
        fallback_note = "\n※ このログはシェル履歴のみです（tmux未使用のためコマンド名のみ取得）。精度が低い場合があります。\n"

    prompt = f"""以下のターミナルログを分析して、「前回までのあらすじ」を日本語で生成してください。

出力フォーマット（厳守）:
📜 前回までのあらすじ

• [これまでの作業の流れを箇条書きで3〜5点]

🔥 現在の課題
• [現在発生している問題・未解決の事項を箇条書きで1〜3点。なければ「特になし」]

⏭ NEXT
• [次に取るべきアクションを箇条書きで1〜3点]
{fallback_note}
---ターミナルログ---
{log_excerpt}
"""

    client = anthropic.Anthropic(api_key=api_key)

    print("要約を生成中...", end="\r", flush=True)

    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}],
    )

    # 生成中メッセージを消してから出力
    print(" " * 20, end="\r")
    print(message.content[0].text)


def main() -> None:
    # stdin がパイプ経由なら直接読む
    if not sys.stdin.isatty():
        log = sys.stdin.read()
        summarize(log, is_tmux=False)
        return

    log, is_tmux = get_terminal_log()

    if not log.strip():
        print("ログが取得できませんでした。tmux内で実行するか、パイプで渡してください。")
        print("  例: cat log.txt | recap")
        sys.exit(1)

    summarize(log, is_tmux)


if __name__ == "__main__":
    main()
