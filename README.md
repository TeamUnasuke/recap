# recap

ターミナルの作業ログを AI（Claude Haiku）で要約し、「前回までのあらすじ」を瞬時に表示するCLIツール。

複数のターミナルペインで並列作業する際の、人間のコンテキストスイッチコストを削減します。

## 出力例

```
📜 前回までのあらすじ

• auth.go のリファクタリングに着手し、3つの関数に分割済み
• JWT トークン検証ロジックを別モジュールへ移動
• テストコードの雛形を作成

🔥 現在の課題
• token_test.go でポインタエラーが発生中

⏭ NEXT
• メモリ割り当ての箇所を見直してポインタエラーを修正
```

## インストール

```bash
git clone https://github.com/yourname/recap.git ~/recap
cd ~/recap
bash install.sh
```

API キーを設定（未設定の場合）:

```bash
echo 'export ANTHROPIC_API_KEY="your-api-key"' >> ~/.zshrc
source ~/.zshrc
```

## 使い方

```bash
# tmux 内で実行（推奨）
recap

# パイプで渡す
cat log.txt | recap

# Claude Code 上から
! recap
```

## 推奨環境

- **iTerm2 + tmux**: iTerm2内でtmuxを起動することで、コマンドと出力の両方を取得できます
  ```bash
  brew install tmux
  tmux  # セッション開始
  recap # 要約実行
  ```

- **tmux なし**: シェル履歴（コマンド名のみ）にフォールバックします（精度低め）

## 仕組み

1. `tmux capture-pane -p -S -3000` でスクロールバックバッファを取得
2. 直近 8000 文字を Claude Haiku に送信
3. 「あらすじ・課題・NEXT」の形式で要約を表示

## ロードマップ

- [ ] Phase 1: Python プロトタイプ（現在）
- [ ] Phase 2: 複数ペイン一覧表示
- [ ] Phase 3: Go 移植 + Homebrew 配布
