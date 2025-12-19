# 仕様駆動開発AIエージェントオーケストレーション開発環境テンプレート

**最終更新:** 2025-12-19  
**目的:** 仕様駆動開発（要件→設計→タスク分解→実装→検証→レビュー→文書化）を実践するためのAIエージェント連携テンプレート

---

## 概要

このテンプレートは、AIコーディングエージェントを役割分担して連携させ、仕様駆動の開発プロセスを標準化します。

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
- リポジトリ: Gitea

---

## クイックスタート

補助資料:
- タスク分割: `docs/templates/task-breakdown-guide.md`
- タスク開始/継続: `docs/templates/task-start-template.md`, `docs/templates/task-continue-template.md`


### 1. 取得
```bash
git clone http://zjp-cms-git03.zuiko.co.jp:3000/Kitaoka/spec-driven-ai-orchestration-template.git
cd spec-driven-ai-orchestration-template
```

### 2. エージェントの使い分け（Copilot Chat）
- 要件定義: `@workspace /agent 01-spec`
- 設計: `@workspace /agent 02-design`
- タスク分解: `@workspace /agent 02b-tasks`
- 実装: `@workspace /agent 03-implement`
- 検証: `@workspace /agent 04-verify`
- レビュー: `@workspace /agent 05-review` / `@workspace /agent 05-review-deep`
- ドキュメント: `@workspace /agent 06-docs`
- 自律運用（緊急・包括対応）: `@workspace /agent 00-auto-ops`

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

## プロジェクト固有設定チェックリスト
テンプレートから新規プロジェクトを開始する際、最低限ここを埋めると迷いが減ります。

- リポジトリ
  - リポジトリ名 / 説明 / 可視性（公開・非公開）
  - ブランチ戦略（例: `main` + `feature/*`）
  - レビュー要否（`main`保護、マージ条件）

- 開発方針
  - 目的・非目的（`@workspace /agent 01-spec` で確定）
  - 用語集（命名規則、略語、ドメイン用語）
  - 受け入れ条件（テスト可能な表現）

- 技術スタック
  - 言語/ランタイム（Python/Node/その他）
  - 依存管理（pip/uv/poetry, npm/pnpm など）
  - フォーマッタ/リンタ（例: ruff/black, eslint/prettier）

- 実行・検証
  - ローカル実行手順（`make` / `npm scripts` / `python -m ...` など）
  - テストコマンド（ユニット→統合の順）
  - CI（必要なら：テスト/静的解析/ビルド）

- セキュリティ/運用
  - 機密（環境変数、シークレット保管）
  - ログ出力（保存先、個人情報マスキング）
  - 監査・変更履歴（タグ運用、リリースノート方針）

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
│   └── templates/                  # ドキュメントテンプレート
└── ai-agent-context-specification-v3.1.md
```

---

## トラブルシュート
- Copilotエージェントが反応しない: VS CodeでCopilot Chatの有効化と権限を確認
- プッシュできない: `git remote -v` と認証情報設定を確認

---

## 改訂履歴（テンプレート）
- 1.0.1 (2025-12-19): 言及の整理、チェックリスト追加
- 1.0.0 (2025-12-19): 初版（仕様駆動テンプレ化）

---

## 外部ツール統合（オプション）

本テンプレートは、外部ツール連携なしで仕様駆動開発を実践できます。  
将来、外部ツール（AIプロトコル、APIサーバー、データソース等）を統合したい場合は、以下を参照してください：

**[外部ツール連携ガイド](docs/external-tools-integration.md)**

このガイドには、統合パターン（スタンドアロンサーバー / ライブラリ / Docker Compose / SaaS）、セキュリティ考慮事項、実装チェックリストが含まれています。


---

## 外部ツール連携
外部API・サービスを統合する場合は、以下のガイドを参照してください：
- [外部ツール連携ガイド](docs/guides/external-tools-integration.md)

