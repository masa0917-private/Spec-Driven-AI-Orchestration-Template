# 外部ツール連携ガイド

**最終更新:** 2025-12-19  
**目的:** 本テンプレートに外部ツール（AIプロトコル、APIサーバー、データソース等）を後から統合する際の設計指針

---

## 1. 概要

本ドキュメントは、仕様駆動開発テンプレートに外部ツール連携を追加する際の**最小限のルールと推奨パターン**を定義します。

### 1.1 対象読者
- 本テンプレートを使って新規プロジェクトを開始し、外部ツール（検索API、知識ベース、AIプロトコル等）を統合したい開発者

### 1.2 非対象
- 特定プロトコル（例：旧バージョンのModel Context Protocol等）の詳細仕様（それらは公式ドキュメントを参照）
- 本テンプレートのコア機能（エージェント定義、ルール体系）の変更

---

## 2. 統合パターン（概略）

外部ツールを統合する際、以下の4つのパターンから選択します：

### 2.1 パターンA: スタンドアロンサーバー（別プロセス）

```
[本プロジェクト] ←→ stdio/HTTP ←→ [外部サーバー]
```

**適用例:**
- AIツール連携プロトコル（stdio経由）
- REST APIサーバー（HTTP経由）
- データベース・検索エンジン（gRPC/HTTP）

**推奨ディレクトリ:**
```
external-servers/
  └── <server-name>/
      ├── server.py (or server.js/server.go)
      ├── requirements.txt (or package.json/go.mod)
      ├── config/
      └── README.md
```

**設定ファイル例:**
- `.external-tools.json` (プロジェクトルート)
- または `config/external-tools.yaml`

### 2.2 パターンB: ライブラリ統合（プロセス内）

```
[本プロジェクト] → import/require → [外部ライブラリ]
```

**適用例:**
- Python/Node.js SDKの利用（例: OpenAI SDK, Anthropic SDK）
- 既存ライブラリの拡張

**推奨管理:**
- `requirements.txt` / `package.json` に依存追加
- `docs/external-libraries.md` に利用目的・制約を記載

### 2.3 パターンC: Docker Compose統合

```
docker-compose.yml:
  - app (本プロジェクト)
  - external-service (データベース/検索エンジン等)
```

**適用例:**
- データベース（PostgreSQL, MongoDB）
- 検索エンジン（Elasticsearch, Meilisearch）
- キャッシュ（Redis）

**推奨ディレクトリ:**
```
infra/
  ├── compose.yml
  └── configs/
      └── <service-name>.conf
```

### 2.4 パターンD: 外部SaaS連携

```
[本プロジェクト] → HTTPS → [外部SaaS API]
```

**適用例:**
- GitHub API
- Slack API
- 社内APIゲートウェイ

**推奨管理:**
- APIキー・トークンは環境変数で管理（`.env` / Secret Manager）
- `docs/external-saas.md` にエンドポイント・認証方式・レート制限を記載

---

## 3. 設定ファイルの置き場（推奨）

| パターン | 設定ファイル | 管理方法 |
|---------|-------------|---------|
| A: スタンドアロンサーバー | `.external-tools.json` | Git管理（機密除く） |
| B: ライブラリ | `requirements.txt` / `package.json` | Git管理 |
| C: Docker Compose | `infra/compose.yml` | Git管理 |
| D: 外部SaaS | `.env.example` (テンプレ) | `.env` は `.gitignore` |

**補足:**
- 機密情報（APIキー、パスワード）は `.env` または環境変数で管理し、`.env.example` でキーのみ示す
- 本番環境では Secret Manager（AWS Secrets Manager, GCP Secret Manager 等）を推奨

---

## 4. セキュリティ考慮事項

### 4.1 認証・認可
- **原則:** 外部ツールへのアクセスには認証を必須とする
- **推奨:** トークンベース認証（Bearer Token / API Key）
- **禁止:** 平文パスワードのハードコード

### 4.2 通信経路
- **原則:** HTTPS/TLS通信を使用（HTTP許容は開発環境のみ）
- **推奨:** 証明書検証を有効化（`verify=True` 等）

### 4.3 ログ・監査
- **原則:** 外部ツール呼び出しをログに記録（タイムスタンプ、ユーザー、操作）
- **推奨:** ログファイルは定期ローテーション（logrotate / 類似ツール）
- **禁止:** ログに機密情報（トークン、個人情報）を出力

### 4.4 エラーハンドリング
- **原則:** 外部ツールの障害時は、本プロジェクトが適切にエラーを返す（500/503等）
- **推奨:** リトライロジック（指数バックオフ）
- **推奨:** タイムアウト設定（無限待機を避ける）

---

## 5. 実装チェックリスト

外部ツールを統合する際、以下を確認してください：

- [ ] **要件定義** (`@workspace /agent 01-spec`)
  - [ ] 外部ツールの目的・非目的を明記
  - [ ] 受け入れ条件（レスポンス時間、可用性）を定義

- [ ] **設計** (`@workspace /agent 02-design`)
  - [ ] 統合パターン（A/B/C/D）を選択
  - [ ] IF設計（入力・出力・エラーレスポンス）
  - [ ] セキュリティ設計（認証、通信経路、ログ）

- [ ] **実装** (`@workspace /agent 03-implement`)
  - [ ] 設定ファイル作成（`.external-tools.json` 等）
  - [ ] 機密情報の環境変数化（`.env.example` 作成）
  - [ ] エラーハンドリング・リトライロジック実装

- [ ] **検証** (`@workspace /agent 04-verify`)
  - [ ] 正常系テスト（外部ツールが正常応答）
  - [ ] 異常系テスト（タイムアウト、401/403/500エラー）
  - [ ] セキュリティテスト（不正トークンで拒否されるか）

- [ ] **レビュー** (`@workspace /agent 05-review`)
  - [ ] セキュリティリスク確認（機密情報漏洩、通信経路）
  - [ ] 運用リスク確認（障害時の影響範囲、復旧手順）

- [ ] **文書化** (`@workspace /agent 06-docs`)
  - [ ] `docs/external-tools-integration.md` の更新（具体的な統合内容）
  - [ ] README の更新（セットアップ手順に外部ツール設定を追記）
  - [ ] `docs/rules/` に運用ルール追加（必要なら）

---

## 6. サンプルディレクトリ構造

以下は、パターンA（スタンドアロンサーバー）を採用した場合の例です：

```
.
├── .external-tools.json        # 外部ツール接続設定
├── .env.example                # 環境変数テンプレート
├── .gitignore                  # .env を除外
├── external-servers/
│   └── knowledge-server/
│       ├── server.py           # サーバー実装
│       ├── requirements.txt    # 依存関係
│       ├── config/
│       │   └── logging.yaml    # ログ設定
│       └── README.md           # セットアップ手順
├── docs/
│   ├── external-tools-integration.md  # 本ドキュメント（更新）
│   └── rules/
│       └── external-tools-rule.md     # 運用ルール（新規作成）
└── README.md                   # セットアップ手順に追記
```

---

## 7. 参考資料

### 7.1 AIプロトコル・SDK
- **Model Context Protocol (MCP):** https://modelcontextprotocol.io/
- **OpenAI SDK (Python):** https://github.com/openai/openai-python
- **Anthropic SDK (Python):** https://github.com/anthropics/anthropic-sdk-python

### 7.2 API設計
- **REST API設計:** https://restfulapi.net/
- **gRPC:** https://grpc.io/
- **GraphQL:** https://graphql.org/

### 7.3 セキュリティ
- **OWASP API Security Top 10:** https://owasp.org/www-project-api-security/
- **OAuth 2.0:** https://oauth.net/2/

---

## 8. 改訂履歴

| 版 | 日付 | 変更内容 |
|---|------|---------|
| 1.0 | 2025-12-19 | 初版作成（外部ツール統合の推奨パターン・チェックリスト） |

---

**次のステップ:**
- 外部ツールを統合する際は、まず `@workspace /agent 01-spec` で要件を定義してください
- 具体的な実装は、本ドキュメントのチェックリストに従って段階的に進めてください

