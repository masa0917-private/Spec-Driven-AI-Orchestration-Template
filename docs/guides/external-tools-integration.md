# 外部ツール連携ガイド

**作成日:** 2025-12-19  
**目的:** 本テンプレートを基にした開発環境に、外部ツール・サービスを統合する際の標準手順を定義する

---

## 1. 概要

本ドキュメントは、仕様駆動開発テンプレートに対して、外部API・プロトコル・サービスを追加統合する際の設計・実装・検証の標準フローを示します。

**対象となる統合例:**
- 外部知識ベースやドキュメント検索API
- コード解析・静的解析サービス
- CI/CD連携（テスト実行、デプロイ自動化）
- チャット/通知サービス（Slack, Teams, Discord等）
- データベース・ストレージサービス

---

## 2. 統合の検討段階

### 2.1 目的の明確化
- **何を達成するか**: 外部ツールで解決したい課題（例: 知識検索の高速化、コードレビュー自動化）
- **何をしないか**: 本テンプレートの仕様駆動ワークフローに影響しない範囲を明示
- **受け入れ条件**: 統合後の動作検証項目（接続確認、基本操作、エラーハンドリング）

### 2.2 技術選定
- ツール/サービスの比較（機能、コスト、保守性、セキュリティ）
- 認証方式（API Key, OAuth, Bearer Token, mTLS等）
- 依存関係（SDK、ライブラリ、ランタイム要件）
- ライセンス・利用規約の確認

---

## 3. 設計（標準テンプレート）

### 3.1 アーキテクチャ
```
┌─────────────────┐       ┌──────────────────┐
│  開発環境       │       │  外部ツール/API  │
│  (本テンプレ)   │ ───→  │  (統合対象)      │
│                 │ ←───  │                  │
└─────────────────┘       └──────────────────┘
     ↓
 仕様駆動ワークフロー
 (要件→設計→実装→検証)
```

- 統合レイヤー: 専用ディレクトリ（例: `integrations/`, `connectors/`）に配置
- 設定ファイル: 環境変数 or 専用設定ファイル（例: `config/external-tools.yaml`）
- 疎結合: 既存のエージェント動作に影響を与えない設計

### 3.2 データ/IF
- 入力: リクエストパラメータ（クエリ、フィルタ、ページング）
- 出力: レスポンス形式（JSON, XML, plain text等）
- エラー: ステータスコード、リトライポリシー、タイムアウト

### 3.3 セキュリティ
- **秘密情報**: 環境変数またはシークレット管理ツール（例: `.env`, `secrets.yaml`）に保存
  - 設定ファイルに直書き禁止
  - Git管理対象外（`.gitignore` に追加）
- **権限**: 最小権限原則（必要なスコープ・アクセス範囲のみ許可）
- **ログ**: 機密情報（API Key, Token）のマスキング

### 3.4 運用
- ログ出力先（例: `logs/external-tools.log`）
- 監査ログ（いつ、誰が、何を呼び出したか）
- リトライ/フォールバック戦略（外部サービス障害時の挙動）

---

## 4. 実装ガイドライン

### 4.1 ディレクトリ構造（推奨）
```
.
├── integrations/              # 外部ツール統合コード
│   ├── <tool-name>/
│   │   ├── client.py          # クライアントライブラリ
│   │   ├── config.yaml        # 設定テンプレート
│   │   └── README.md          # 統合手順
├── config/
│   └── external-tools.yaml    # 全体設定（Git管理対象）
├── .env.example               # 環境変数テンプレート
└── docs/guides/
    └── integration-<tool-name>.md  # ツール固有の詳細手順
```

### 4.2 設定ファイル例
```yaml
# config/external-tools.yaml
external_tools:
  example_api:
    enabled: true
    base_url: "https://api.example.com/v1"
    timeout: 30
    retry_count: 3
    # API Key は環境変数 EXAMPLE_API_KEY から取得
```

### 4.3 環境変数例
```bash
# .env (Git管理対象外)
EXAMPLE_API_KEY=your-secret-key-here
EXAMPLE_API_ENDPOINT=https://api.example.com/v1
```

### 4.4 コード例（Python）
```python
import os
from pathlib import Path

class ExternalToolClient:
    def __init__(self):
        self.api_key = os.getenv("EXAMPLE_API_KEY")
        if not self.api_key:
            raise ValueError("EXAMPLE_API_KEY not set")
        self.base_url = os.getenv("EXAMPLE_API_ENDPOINT")
    
    def call_api(self, query: str) -> dict:
        # 外部API呼び出しロジック
        pass
```

---

---

## 4.5 推奨タスク分割（標準化向け）

統合作業を標準化しやすくするため、実装前に `docs/templates/task-breakdown-guide.md` の「標準タスクカード」と「外部ツール連携の分割パターン」に沿ってタスクを切る。

**最小セット（MVP）例（カード形式）**
- ID: T1
  タイトル: 連携要件の確定
  優先度: P0
  依存: -
  成果物: docs/spec/integration-requirements.md
  Done: 目的/非目的/入力/出力/受け入れ条件が埋まっている
  検証コマンド: -

- ID: T2
  タイトル: 設定テンプレ追加
  優先度: P0
  依存: T1
  成果物: config/external-tools.yaml, .env.example
  Done: 変数名が確定し、設定手順が文書化されている
  検証コマンド: -

- ID: T3
  タイトル: 接続確認の実装
  優先度: P1
  依存: T2
  成果物: integrations/<tool-name>/client.py
  Done: 正常系で疎通が成立し、失敗時に理由が分かるエラーになる
  検証コマンド: -


## 5. 検証手順

### 5.1 接続テスト
```bash
# 疎通確認（curl例）
curl -H "Authorization: Bearer $EXAMPLE_API_KEY" \
     https://api.example.com/v1/health

# 期待: HTTP 200 OK
```

### 5.2 機能テスト
- 基本操作（CRUD）が正常に動作すること
- エラーハンドリング（認証失敗、タイムアウト、レート制限）

### 5.3 統合テスト
- 仕様駆動ワークフロー（要件→設計→実装→検証）と連携できること
- 既存のエージェント動作に影響しないこと

---

## 6. 運用・保守

### 6.1 監査ログ
```
[2025-12-19 10:00:00] INFO: ExternalTool call: query="example" user="alice" status=200
[2025-12-19 10:00:05] WARN: ExternalTool timeout: query="slow" retry=1/3
```

### 6.2 トラブルシュート
| 問題 | 原因 | 対処 |
|------|------|------|
| 認証失敗 | API Key誤り or 期限切れ | 環境変数を再設定 |
| タイムアウト | ネットワーク遅延 or API負荷 | timeout/retry設定を調整 |
| レート制限 | API呼び出し頻度超過 | リトライ間隔を延長 |

### 6.3 依存関係の更新
- 定期的にSDK/ライブラリのバージョンを確認
- セキュリティパッチの適用
- 互換性テストの実施

---

## 7. チェックリスト（統合完了時）

- [ ] 設計ドキュメント作成（アーキテクチャ、IF、セキュリティ、運用）
- [ ] 設定ファイル・環境変数テンプレート作成
- [ ] 接続テスト・機能テスト・統合テスト実施
- [ ] セキュリティレビュー（秘密情報の扱い、権限設定）
- [ ] 監査ログ・エラーハンドリングの動作確認
- [ ] ドキュメント更新（README、運用手順書）
- [ ] チーム共有（設定手順、トラブルシュート）

---

## 8. 参考資料
- 本テンプレートの仕様駆動ワークフロー: [README.md](../../README.md)
- セキュリティポリシー: [docs/security-policy.md](../security-policy.md)
- コンテキスト管理ルール: [docs/rules/context-management-rule.md](../rules/context-management-rule.md)

---

*本ガイドは汎用的なテンプレートです。具体的なツール統合時は、本ドキュメントをベースに、ツール固有のドキュメント（`docs/guides/integration-<tool-name>.md`）を作成してください。*
