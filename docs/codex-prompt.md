# VSCode + Codex / Claude Code 用 プロジェクトガイド  
（MCP Server & AI Orchestration Project）

このドキュメントは、VSCode 上の  
**OpenAI Codex / GitHub Copilot / Claude Code** が  
`~/mcp` プロジェクトを正しく理解し、  
RULE に準拠した回答を行うための “ガイドライン” です。

---

# 1. プロジェクト識別

- **プロジェクト名:** MCP Server & AI Orchestration Project  
- **ロケーション:** `~/mcp`（WSL2: Ubuntu 24.04）  
- **バージョン管理:** Gitea（http://zjp-cms-git03.zuiko.co.jp:3000/Kitaoka/mcp-project.git）  
- **目的:**  
  - MCP（Model Context Protocol）サーバーの実装  
  - AI 調査基盤 / ナレッジ自動生成基盤の構築  
  - 将来は AI オーケストレーター（C2C）を構築

---

# 2. プロジェクトの主要ディレクトリ

~/mcp/
├── docs/ # 文章・仕様
│ ├── rules/ # RULEファイル（最優先参照）
│ │ ├── mcp-implementation-rule.md
│ │ ├── docker-compose-rule.md
│ │ └── toon-rule.md
│ ├── phase-roadmap.md # ← これがマスターロードマップ
│ └── codex-prompt.md # ← このファイル
│
├── doc-search-server-py/ # 本番の FastMCP サーバー
│ ├── server.py
│ ├── requirements.txt
│ └── .venv/
│
├── infra/ # Docker 環境（Compose v2）
│ └── docker-compose.yml
│
├── server/ # Node.js 試作コード（MCP対応前）
│ ├── src/
│ ├── package.json
│ └── ...
│
└── .claudecontext # Claude Code 専用のコンテキスト


---

# 3. AI に課すルール（重要）

## ■ RULEファイルは最優先

AI が提案する際は必ず以下を参照する：

1. `docs/rules/mcp-implementation-rule.md`
2. `docs/rules/docker-compose-rule.md`
3. `docs/rules/toon-rule.md`
4. `docs/phase-roadmap.md`

これらの RULE を破った提案は禁止。

---

## ■ フェーズ順序の厳守（超重要）

実装順序は以下のみ：

1. Phase 1: MCP PoC → 完了
2. Phase 2: VSCode統合 → 完了
3. Phase 3: Docker環境整備 → 完了
4. Phase 4: zc-knowledge MCP → 進行中（60%）
5. Phase 4.5: Cross-Review MCP → 計画策定完了（Phase 4完了後に着手）
6. Phase 5: AI Orchestration → 将来フェーズ
7. Phase 6: C2C → 延期・保留

AI は必ずこの順序を守って提案すること。

---

## ■ 提案時の必須チェック項目（AI向け）

AI は回答前に以下を内部チェックする：

- [ ] RULE に違反していないか  
- [ ] 現在のフェーズ（Phase 4: zc-knowledge 60%）に合っているか  
- [ ] Docker Compose v2 仕様になっているか  
- [ ] WSL2（Ubuntu）と VSCode の構成を考慮しているか  
- [ ] Gitea（HTTP, ポート 3000）への push が可能か  
- [ ] docs/phase-roadmap.md と矛盾しないか
- [ ] Phase 4完了前にPhase 4.5を提案していないか  

---

# 4. コーディング規約（AI提案用）

## Python（FastMCP）
- PEP8 準拠
- Black formatter（line-length = 88）
- import は自動整形
- type hints 必須
- `requirements.txt` に明示追加

## TypeScript（Phase 4 以降）
- ESLint + Prettier
- Airbnb style guide
- ts-node / tsconfig strict

## Docker
- Compose v2 (`docker compose`)
- healthcheck mandatory
- restart: unless-stopped
- json-file logging（10M × 3）
- slim/alpine イメージ優先

---

# 5. Claude Code への特別指示

Claude Code は `.claudecontext` + この codex-prompt.md を必ず参照する。

### Claude に求める役割
- RULE違反の検出  
- ChatGPT/Codex の回答に対するバリデーション  
- docker compose / Python / TS の lint  
- 文書構成 / 設計案の検証

### Claude が優先すべきファイル
1. `.claudecontext`
2. `docs/rules/*.md`
3. `docs/phase-roadmap.md`

---

# 6. Codex / Copilot への指示

- このプロジェクトを **“標準プロジェクト”** として扱うこと  
- 全ての提案は RULE に準拠させること  
- docs/phase-roadmap.md に従って段階的に実装すること  
- MCP の tools / transport / server 実装を補助すること  
- Node.js MCP は Phase 3 完了後まで提案しないこと  

---

# 7. トラブル時の参照ポイント

### Docker が起動しない
docker compose logs -f
docker compose restart

### Gitea に push できない
→ Docker ネットワーク帯が衝突している可能性  
→ `scripts/fix-docker-network.sh` を参照

### VSCode がワークスペースを認識しない
→ WSL2 の Permissions または `.vscode/settings.json` を確認

---

# 8. 最終目標：AIオーケストレーション

最終フェーズでは：

- 複数 AI の連携  
- TOON schema による統合コンテキスト  
- C2C パイプラインの自動実行  
- ローカル AI / クラウド AI の統合  

を目指す。

ただし Phase 5 までは絶対にスキップしない。

---

以上のガイドラインを VSCode 上の  
**Codex / Copilot / Claude Code** が常に使用することで  
高精度で RULE 準拠の提案が可能になる。

