# ディレクトリ構成

本テンプレートのディレクトリ構造と各ファイルの役割を説明します。

---

## ルートディレクトリ

| ファイル | 説明 |
|----------|------|
| `README.md` | テンプレート概要、使用方法、ワークフロー説明 |
| `ai-agent-context-specification-v3.1.md` | AIエージェントコンテキスト仕様書（v3.1） |
| `DIRECTORY-STRUCTURE.md` | 本ファイル。ディレクトリ構成の説明 |
| `.gitignore` | Git管理除外設定 |

---

## .github/

GitHub/Copilot関連の設定ファイル。

| ファイル | 説明 |
|----------|------|
| `copilot-instructions.md` | **司令塔ファイル**。Copilotへの共通指示（大前提、基本方針） |

### .github/agents/

カスタムエージェント定義。仕様駆動ワークフローの各フェーズに対応。

| ファイル | フェーズ | 説明 |
|----------|----------|------|
| `00-auto-ops.agent.md` | 自動判定 | タスク種別を判定し適切なエージェントへルーティング |
| `01-spec.agent.md` | 要件定義 | 仕様・要件・受け入れ条件を確定 |
| `02-design.agent.md` | 設計 | アーキテクチャ、データ/IF設計 |
| `02b-tasks.agent.md` | タスク分解 | 実装タスクを優先度付きで分解 |
| `03-implement.agent.md` | 実装 | コード実装、差分最小化 |
| `04-verify.agent.md` | 検証 | テスト実行、動作確認 |
| `05-review.agent.md` | レビュー | コードレビュー、リスク評価 |
| `05-review-deep.agent.md` | 深層レビュー | セキュリティ/影響範囲の詳細レビュー |
| `06-docs.agent.md` | 文書化 | ドキュメント作成・更新 |
| `98-long-context.agent.md` | 長文対応 | 大規模コンテキスト処理用 |
| `99-fast.agent.md` | 高速応答 | 軽量・高速な応答用 |

---

## .vscode/

VS Code固有の設定。

| ファイル | 説明 |
|----------|------|
| `settings.json` | エディタ設定、拡張機能設定 |

---

## docs/

プロジェクトドキュメント群。

| ファイル | 説明 |
|----------|------|
| `chatgpt-migration-plan.md` | ChatGPT移行計画（参考資料） |
| `dev-env-project.md` | 開発環境プロジェクト概要 |
| `resource-allocation.md` | リソース配分計画 |
| `security-policy.md` | セキュリティポリシー |

### docs/guides/

手順・ガイドドキュメント。

| ファイル | 説明 |
|----------|------|
| `external-tools-integration.md` | 外部ツール連携ガイド（API、サービス統合手順） |

### docs/rules/

運用ルール・規約。

| ファイル | 説明 |
|----------|------|
| `ai-orchestration-rule.md` | AIオーケストレーション運用ルール |
| `context-management-rule.md` | コンテキスト管理ルール |
| `docker-compose-rule.md` | Docker Compose運用ルール |
| `toon-rule.md` | Toon（トーン）ルール（出力スタイル規約） |

### docs/templates/

テンプレートファイル群。新規作業開始時に使用。

| ファイル | 説明 |
|----------|------|
| `checkpoint-template.md` | チェックポイント記録テンプレート |
| `prompt-zc-knowledge-subagent-revalidation.md` | サブエージェント再検証プロンプト |
| `quick-reference.md` | クイックリファレンス |
| `task-breakdown-guide.md` | タスク分解ガイド（標準タスクカード形式） |
| `task-continue-template.md` | タスク継続テンプレート（Handoff用） |
| `task-start-template.md` | タスク開始テンプレート |
| `zc-projects-overview-template.md` | プロジェクト概要テンプレート |

---

## scripts/

ユーティリティスクリプト。

| ファイル | 説明 |
|----------|------|
| `fix-docker-network.sh` | Dockerネットワーク修復スクリプト |

---

## 推奨: 新規プロジェクト開始時

1. 本テンプレートをクローン
2. `README.md` をプロジェクト固有の内容に書き換え
3. `.github/copilot-instructions.md` の大前提を確認・カスタマイズ
4. `docs/templates/task-start-template.md` を使って最初のタスクを定義
