## 再開タスク: VS CodeでCustom Agents/Handoff確認（最短チェック）

### 状況
前回チャットで、Copilot主運用のために `.github/agents/*.agent.md`（Custom agents）と `.github/copilot-instructions.md`（Instruction files）を追加した。
新しいチャットでは、VS Code UI 上で「Agents ドロップダウンに出る」「Handoffボタンで遷移できる」を最短で確認し、手順を確定する。

### 前回の最終出力
- 参照: `docs/analysis/background-context-copilot-agents-20251219.md`
- 追加物: `.github/agents/*.agent.md`, `.github/copilot-instructions.md`, `.vscode/settings.json` の instruction file 有効化

### 今回の目標
1. Agents ドロップダウンにエージェントが表示されることを確認
2. Handoff ボタンが表示され、フェーズ遷移（Spec→Design→Implement等）ができることを確認
3. 失敗時の最短トラブルシュートをチェックリスト化

### 出力
- 出力先: `docs/analysis/vscode-agents-handoff-quickcheck-20251219.md`
- 形式: Markdown

### 制約
- UI操作手順は“最短”のみ（冗長な解説は省く）
- 追加の機能提案はしない（確認手順とトラブルシュートに限定）

---

## 最短チェックリスト（ドラフト）

### 前提
- VS Code のバージョンが十分新しいこと（Custom agents が利用可能なバージョン）
- Copilot / Copilot Chat が有効化されていること
- ワークスペース直下に `.github/agents/` が存在すること

### A. Agents ドロップダウン表示確認
1. VS Code をこのリポジトリ（workspace）で開く
2. Copilot Chat ビューを開く（Chat view）
3. Agent picker（Agents ドロップダウン）を開く
4. 以下が一覧に出ることを確認
   - Auto Ops
   - 01-spec
   - 02-design
   - 02b-tasks
   - 03-implement
   - 04-verify
   - 05-review
   - 05-review-deep
   - 06-docs
   - 98-long-context
   - 99-fast

### B. Handoff 表示/遷移確認
1. Agents で `Auto Ops` を選択
2. 短いプロンプトを送る（例: 「このリポジトリの目的を1行で」）
3. 応答後に Handoff ボタンが表示されることを確認（例: 「仕様を書く（Spec）」等）
4. Handoff をクリックして、対象エージェントへ切り替わることを確認
5. 切り替わったエージェントで1回だけ送信し、同様に次の Handoff が出ることを確認

### C. 表示されない場合の最短トラブルシュート
- 1) Reload Window を実行（Command Palette → Reload Window）
- 2) Copilot Chat が有効化されているか確認
- 3) `.github/agents/` の場所がワークスペース直下か確認（サブフォルダを開いていないか）
- 4) `Configure Custom Agents` 画面で Workspace agents が表示されるか確認
- 5) VS Code を最新版に更新（Custom agents のバージョン要件を満たす）

---

## 新チャット開始用プロンプト（コピペ用）

以下を新しいチャットの最初のメッセージに貼り付ける。

```markdown
## 再開タスク: VS CodeでCustom Agents/Handoff確認（最短チェック）

### 前回の引継ぎ
- ドキュメント: docs/analysis/background-context-copilot-agents-20251219.md

### 今回の目標
- VS Codeで Agents ドロップダウンにカスタムエージェントが出ることを確認
- Handoffボタンでフェーズ遷移できることを確認
- 失敗時の最短トラブルシュートを docs/analysis/vscode-agents-handoff-quickcheck-20251219.md に確定版として出力

### 制約
- UI手順は最短のみ
- 追加機能は作らない
```
