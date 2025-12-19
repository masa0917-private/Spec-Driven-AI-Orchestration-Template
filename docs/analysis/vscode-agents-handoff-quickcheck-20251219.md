# VS Code: Custom Agents / Handoff 最短確認チェックリスト

日付: 2025-12-19

## 目的
- VS Code の Copilot Chat UI で、ワークスペースの Custom agents（`.github/agents/*.agent.md`）が表示されること
- Handoff ボタンでエージェント間遷移ができること

## 前提
- VS Code が Custom agents に対応していること（新しめのバージョン）
- Copilot / Copilot Chat が有効であること
- このリポジトリ（workspace root）を開いていること
  - 目安: `code --version` で 1.106+（未満なら更新）

## チェック（最短）
### 1) Agents ドロップダウン表示
- Copilot Chat を開く
- Agent picker を開く
- 次が表示されることを確認
  - 00-intake
  - 00-rules
  - Auto Ops
  - 01-spec
  - 02-design
  - 02b-tasks
  - 03-implement
  - 04-verify
  - 05-review
  - 05-review-deep
  - 06-docs
  - 07-devin-spec
  - 98-long-context
  - 99-fast

### 2) Handoff ボタン表示と遷移
- Agent を `Auto Ops` にする
- プロンプトを1つ送る（短文でOK）
- 応答の末尾に Handoff ボタンが出ることを確認
- Handoff をクリックし、対象エージェントに切り替わることを確認
- 切替先で1回送信し、同様に Handoff が出ることを確認

## 確認結果（このリポジトリ）
- 2025-12-19 時点で Agents ドロップダウンに上記一覧が表示されることを確認
- `Auto Ops` 実行後に Handoff ボタンが表示されることを確認

## うまくいかない場合（最短トラブルシュート）
1. Reload Window（VS Code を再読み込み）
2. ワークスペースの開き方を確認（サブフォルダではなく repo root を開いているか）
3. `.github/agents/` が存在するか確認
4. Copilot Chat が有効か確認
5. Command Palette → `Configure Custom Agents` で Workspace agents が見えるか確認
6. VS Code を更新

## 関連ファイル
- `.github/agents/`（Custom agents）
- `.github/copilot-instructions.md`（共通指示）
- `.vscode/settings.json`（instruction file の自動適用を有効化）