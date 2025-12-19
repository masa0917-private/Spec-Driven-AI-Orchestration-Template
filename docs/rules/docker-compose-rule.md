# Docker / Docker Compose RULE（MCP プロジェクト用）

## 1. バージョンと前提

- 本プロジェクトでは **Docker Compose v2 系** を前提とする。
  - `docker-compose` コマンドは使用せず、**`docker compose`** を使用する。
  - Compose v1 は Docker 公式で非推奨・メンテナンス終了済みのため使用禁止。
- Compose ファイル形式は **Compose Specification** に従う。
  - `version: "2"` や `version: "3"` を明示しない書き方を基本とする。
- **ファイル名:** `compose.yml` を使用（Docker Compose v2推奨）
  - `docker-compose.yml` は旧形式のため使用しない。

### 1.1 バージョン確認
```bash
docker compose version
```

---

## 2. Compose ファイル設計ルール（Compose Specification 準拠）

### 2.1 ファイル配置

- MCP プロジェクト内の Compose ファイルは以下に置く：
  - 共通: `infra/compose.yml`
  - 将来サービス追加時: `infra/compose.<サービス名>.yml`（この場合も `compose.yml` をベース名とする）

### 2.2 基本方針

- すべての Compose ファイルは **単一の Compose Specification の書き方** に統一する。
- レガシーな `links` や v1 時代のキーワードは使用しない。
- サービス間の依存は `depends_on`、ネットワークは `networks`、ボリュームは `volumes` を明示的に定義する。

### 2.3 推奨の書き方

- ポート: 必要に応じて長い形式を使用。
- environment: 機密値や変更頻度の高い値は `.env` または `env_file` で外出し。
- restart: 本番相当サービスには `restart: unless-stopped` を必須設定。
- healthcheck: API サービスには `healthcheck` を可能な限り定義。
- networks: カスタムネットワークを明示的に定義し、subnet/gateway を指定。

### 2.4 ネットワーク設計（社内運用基準準拠）

**社内ネットワーク運用基準:**
- **Dockerコンテナ内**: `192.168.*.0/24`
- **社内ネットワーク**: Class B (`172.16.0.0/12` 範囲)

**MCPプロジェクトでの割り当て:**
- `infra/compose.yml`: `192.168.100.0/24`
- 将来のサービス追加時: `192.168.101.0/24`, `192.168.102.0/24` ... と順次割り当て

**注意事項:**
- `172.x.x.x` 範囲は社内ネットワークと競合するため使用禁止
- Docker の default bridge (`172.31.0.0/16`) は変更済みだが、カスタムネットワークは `192.168.x.0/24` を使用

---

## 3. 本プロジェクト固有ルール

### 3.1 MCP/C2C 関連サービス

- MCP サーバー（Python）のサービス名は `doc-search-py` とする。
- 将来追加される MCP サーバーは、役割が分かる service 名をつける。
  - 例: `zc-knowledge-py`, `zc-knowledge-node`, `plc-spec-mcp`

### 3.2 共通ポリシー

- エントリポイントは `CMD` でシンプルに記述。
- Build 時は BuildKit をデフォルトで利用。
- 開発用/本番用を分ける場合も、この RULE に従う。

---

## 4. メンテナンス

- Docker / Compose の大きなメジャー変更が出た場合：
  1. 公式ドキュメントと release notes を確認する。
  2. 影響がある場合は、この RULE ファイルを更新し、コミットログに「RULE 更新」を明記する。
  3. Codex / Claude に再インデックスさせ、設計・コード生成時の前提を最新化する。

---

## 5. チェックリスト

新規 Compose ファイル作成時の確認項目：

- [ ] ファイル名が `compose.yml` である
- [ ] `version:` フィールドを記載していない（Compose Specification準拠）
- [ ] すべてのサービスに `restart: unless-stopped` が設定されている
- [ ] カスタムネットワークに subnet/gateway が明示されている（`192.168.*.0/24` 範囲）
- [ ] healthcheck が定義されている（APIサービスの場合）
- [ ] ログ設定（`logging:`）が定義されている

---

## 6. ネットワーク割り当て管理

現在の割り当て状況：

| サービス | ネットワーク名 | Subnet | Gateway | 用途 |
|---------|--------------|--------|---------|------|
| doc-search-py | mcp-network | 192.168.100.0/24 | 192.168.100.1 | MCP Python サーバー |
| (予約) | zc-knowledge-network | 192.168.101.0/24 | 192.168.101.1 | zc-knowledge MCP |
| (予約) | plc-network | 192.168.102.0/24 | 192.168.102.1 | PLC関連サービス |
