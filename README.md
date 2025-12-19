# 仕様駆動開発AIエージェントオーケストレーション開発環境テンプレート

**最終更新:** 2025-12-19  
**目的:** 仕様駆動開発（要件→設計→タスク分解→実装→検証→レビュー→文書化）を実践するためのAIエージェント連携テンプレート  
**対象:** GitHub Copilot Chat（カスタムエージェント）, Claude Code, Cline（任意）

---

## 概要

このテンプレートは、AIコーディングエージェントを役割分担して連携させることで、仕様駆動の開発プロセスを標準化します。MCP（Model Context Protocol）との統合は本テンプレートから切り離しており、必要に応じて「オプション節」で後から追加できます。

---

## 特長
- 仕様駆動ワークフローの標準化（設計〜検証までの段階エージェント）
- Copilot用カスタムエージェント群（`.github/agents/*`）を同梱
- ルール／テンプレートの体系化（`docs/rules`, `docs/templates`）
- VS Codeの最低限設定（`.vscode/settings.json`）
- Giteaでの運用を前提にした手順（クローン、ブランチ、プッシュ）

---

## 前提条件
- OS: Linux（WSL2含む）
- ツール: VS Code（Copilot Chat有効）
- リポジトリ: Giteaアカウント（例: `Kitaoka`）
- 任意: Claude Code / Cline を併用可能（必要に応じて）

---

## クイックスタート

### 1. 取得
```bash
# 既存リポジトリから取得（例）
git clone http://zjp-cms-git03.zuiko.co.jp:3000/Kitaoka/spec-driven-ai-orchestration-template.git
cd spec-driven-ai-orchestration-template
```

### 2. エージェントの使い分け（Copilot Chat）
- 設計系: `@workspace /agent 02-design`
- 要件定義: `@workspace /agent 01-spec`
- タスク分解: `@workspace /agent 02b-tasks`
- 実装: `@workspace /agent 03-implement`
- 検証: `@workspace /agent 04-verify`
- レビュー（通常/深度）: `@workspace /agent 05-review` / `@workspace /agent 05-review-deep`
- ドキュメント: `@workspace /agent 06-docs`
- 自律運用（緊急・包括対応）: `@workspace /agent 00-auto-ops`

補足: `.github/agents/*.agent.md` に各エージェントの行動指針が定義されています。

### 3. 初期設定
- `.github/copilot-instructions.md` をプロジェクト方針に合わせて調整
- `docs/rules/*` を必要に応じて拡張（ルール追加・修正）
- `docs/templates/*` のテンプレートをプロジェクト用にカスタマイズ

### 4. 変更の反映（Gitea）
```bash
# 変更のコミット
git add .
git commit -m "docs: 初期テンプレート整備"

# リモート確認（存在しない場合は追加）
git remote -v || true
# 例: git remote add origin http://zjp-cms-git03.zuiko.co.jp:3000/Kitaoka/spec-driven-ai-orchestration-template.git

# プッシュ
git push -u origin main
```

---

## ディレクトリ構造（抜粋）
```
.
├── .github/
│   ├── copilot-instructions.md     # Copilot共通指示
│   └── agents/                     # カスタムエージェント群
├── .vscode/
│   └── settings.json               # VS Code最小設定
├── docs/
│   ├── rules/                      # 開発ルール
│   ├── templates/                  # ドキュメントテンプレート
│   ├── analysis/                   # 分析ノート（例）
│   └── implementation/             # 実装ノート（例）
├── scripts/                        # 汎用スクリプト
└── ai-agent-context-specification-v3.1.md
```

---

## 仕様駆動ワークフロー（標準）
1. 要件定義（`01-spec`）: 目的/非目的/用語/受入条件を定義
2. 設計（`02-design`）: アーキテクチャ、IF、エラー/セキュリティ、運用
3. タスク分解（`02b-tasks`）: 実装タスクの粒度調整、依存関係明示
4. 実装（`03-implement`）: 最小差分、既存スタイル尊重、再現性重視
5. 検証（`04-verify`）: 変更範囲に絞ったテスト→広範囲へ段階的拡張
6. レビュー（`05-review` / `05-review-deep`）: リスク/回帰/代替案提示
7. 文書化（`06-docs`）: README/ルール/テンプレ更新

---

## 運用ガイド（Gitea）
- ブランチ戦略: `main` を安定版、`feature/*` を機能開発
- リリースタグ: `vX.Y.Z` を付与し、変更点を簡潔に記述
- プロテクト: 必要に応じて `main` を保護（レビュー必須）

---

## オプション: MCP再統合の進め方（テンプレート外）
本テンプレートはMCPを含みません。再統合する場合の推奨ステップ：
1. 別ディレクトリでMCPサーバーを管理（例: `~/mcp`）
2. クライアント設定ファイル（`.mcp.json`）を本プロジェクトに作成
3. サーバー起動コマンド・依存関係を `docs/` に記載（必要に応じて）
4. セキュリティ指針（アクセス制御/ログ）を `docs/rules/` に追加

※ MCP統合時は、本テンプレートのコード/ドキュメントからMCP依存を分離して運用してください。

---

## トラブルシュート
- Copilotエージェントが反応しない: VS CodeでCopilot Chatの有効化と権限を確認
- プッシュできない: `git remote -v` と認証情報設定を確認
- ルールが反映されない: `.github/copilot-instructions.md` の最新化を確認

---

## 改訂履歴（テンプレート）
- 1.0.0 (2025-12-19): 初版（MCP依存の除外、仕様駆動テンプレ化）
