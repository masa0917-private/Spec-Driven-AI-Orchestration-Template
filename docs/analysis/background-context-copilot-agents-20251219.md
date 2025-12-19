# バックグラウンドコンテキスト（結論以降）: Copilot主運用のモデル切替 + VS Code Custom Agents

日付: 2025-12-19

## 目的
コンテキストが長くなったため、本チャットの「結論（Copilot主運用でのモデル切替・自律運用）」以降に行った内容と成果物を、次の新しいチャットへ引き継げる形で整理する。

## 結論（前提）
- VS Code / GitHub Copilot には「Auto model selection（Auto）」があり、可用性・性能劣化・レート制限等を考慮して自動的にモデルが切り替わる。
- ただし「内容に応じて自分のルールでモデルを完全自動切替」は、公式機能としては基本できない。
- 代替として、VS Code の公式機能「Custom agents + Handoffs（エージェント定義と手渡し）」で、フェーズごとにモデル固定のエージェントへ遷移させると“ほぼ自律的”に運用できる。

## 実装した運用アプローチ
### 1) Instruction files（共通指示）
- 目的: 仕様駆動（要件→設計→タスク→実装→検証→レビュー→文書化）を常に適用し、変更最小・再現性・MCP活用を徹底する。
- 実装:
  - `.github/copilot-instructions.md` を追加
  - VS Code が instruction files を自動適用する設定を追加

### 2) Custom agents（フェーズ別エージェント）
- 目的: フェーズごとに「役割・出力フォーマット・使うツール・使うモデル」を固定し、Handoff で次フェーズへ流せるようにする。
- 実装: `.github/agents/*.agent.md` を追加

## モデル割り当て（運用ルール）
> VS Code のモデルピッカーに表示されるモデル（キャプチャの範囲）を前提。

- 通常運転（迷ったら）: Auto
- 仕様（要件/受け入れ条件）: GPT-5.2
- 設計（整合性・論点整理）: Claude Sonnet 4.5
- タスク分解: GPT-5.2
- 実装（複数ファイル編集・ツール実行前提）: GPT-5.1-Codex-Max
- 検証（テスト生成・失敗解析の反復）: GPT-5.1-Codex
- レビュー（バランス）: Claude Sonnet 4.5
- 深掘りレビュー（高リスク局面のみ）: Claude Opus 4.5
- 速さ優先（軽い調査/小さな質問）: Claude Haiku 4.5
- 長文整理（巨大仕様/長ログ）: Raptor mini (Preview)

## 追加/変更したファイル（成果物）
- VS Code設定
  - `.vscode/settings.json`
    - `github.copilot.chat.codeGeneration.useInstructionFiles: true` を追加
- 共通指示
  - `.github/copilot-instructions.md`
- Custom Agents
  - `.github/agents/00-auto-ops.agent.md`（Auto + Handoff入口）
  - `.github/agents/01-spec.agent.md`（仕様: GPT-5.2）
  - `.github/agents/02-design.agent.md`（設計: Sonnet 4.5）
  - `.github/agents/02b-tasks.agent.md`（タスク分解: GPT-5.2）
  - `.github/agents/03-implement.agent.md`（実装: GPT-5.1-Codex-Max）
  - `.github/agents/04-verify.agent.md`（検証: GPT-5.1-Codex）
  - `.github/agents/05-review.agent.md`（レビュー: Sonnet 4.5）
  - `.github/agents/05-review-deep.agent.md`（深掘りレビュー: Opus 4.5）
  - `.github/agents/06-docs.agent.md`（文書: Sonnet 4.5）
  - `.github/agents/98-long-context.agent.md`（長文: Raptor mini）
  - `.github/agents/99-fast.agent.md`（高速: Haiku 4.5）

## 既知の注意点
- Custom agents は VS Code のバージョン要件がある（Custom agents 自体は 1.106+ が前提）。
- Auto model selection は VS Code 1.104+ が前提。
- エージェントが表示されない場合は、VS Code の再読み込み（Reload Window）や Copilot Chat の有効化確認が必要。

## 次にやること（新チャットで実施）
- VS Code 上で「Agents ドロップダウンに `.github/agents` のエージェントが表示されること」を最短で確認
- 任意のエージェントを選択して1回会話し、Handoffボタンが表示されることを確認
- 表示されない場合の最短トラブルシュート手順を確定

