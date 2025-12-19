# MCPプロジェクト フェーズロードマップ

本プロジェクトは、MCP（Model Context Protocol）サーバー実装、および AI 調査 / ナレッジ蓄積基盤の構築を目的とする。  
WSL2 + Ubuntu 24.04 上で VSCode / Codex / Claude Code を組み合わせ、生産性・再現性・継続性の高い開発スタックを確立する。

---

## ✅ Phase 1: MCP PoC（完了）

### 完了日
2024-11-27（MCP Inspector による動作確認完了）

### 検証者
- ChatGPT: PoC 動作確認
- Claude: RULE 準拠検証・出力バリデーション

### 完了内容
- FastMCP による Python MCP サーバーを実装（`doc-search-server-py/server.py`）
- MCP Inspector を用いて stdio 接続を確認
- `echo` / `search_docs` の MCP ツールを実装
- `docs/` 配下 Markdown の全文検索機能を実現
- MCP SDK（`mcp[cli]`）の依存関係を整備

### 成果物
- MCP ベースの AI 連携基盤の土台を確立
- Model Context Protocol の基本フローと開発サイクルを理解
- RULE 準拠の PoC 実装パターンを確立

---

## ✅ Phase 2: VSCode 統合（完了）

### 完了日
2024-11-27（Codex / Copilot のワークスペース認識確認）

### 完了内容
- VSCode + WSL2 で `~/mcp` ワークスペースを構築
- OpenAI Codex / GitHub Copilot によるプロジェクトの自動インデックス化を確認
- Gitea（`zjp-cms-git03.zuiko.co.jp:3000`）と接続し、Git 管理を開始
- プロジェクトの基本ドキュメントを整備  
  - `docs/00_overview.md`
  - `docs/mcp_plan.md`
  - `docs/dev-env-project.md`

### 本フェーズ以降に回した事項
- Claude Code の `.claudecontext` 設定の完全版
- `.vscode/settings.json` の最新化（Ruff / Claude / Copilot 統合）
- Docker Network の恒久対応（Phase 3 で実施）

---

## ✅ Phase 3: Docker 環境の整備（完了）

### 完了日
2025-12-01

### 完了内容
- `infra/compose.yml` による MCP Python サーバーのコンテナ化
- healthcheck を実装（必須要件）
- ログローテーション設定（`json-file`, `max-size=10m`, `max-file=3`）
- Docker Network 恒久対応完了（bridge: 172.31.0.0/16）
- Gitea接続確認（172.18.200.160 アクセス正常）
- カスタムネットワーク設定（192.168.100.0/24）
- コンテナ起動・動作確認（healthy状態で稼働中）
- `.claudecontext` v4.0 整備完了
- `.vscode/settings.json` 最新化完了

### 成果物
- Docker環境の安定運用基盤確立
- 社内ネットワークとの共存設定完了
- Phase 4実装のための環境整備完了


## 🔄 Phase 4: zc-knowledge MCPサーバー実装（進行中）

### 目的
ChatGPT資産とZUIKO技術資料をMCP経由で統合活用し、
PLC・組込み開発における知識検索基盤を構築する。

### 着手条件（すべて達成済み）
- ✅ Phase 1-3 完全完了
- ✅ Docker Network 恒久対応完了（172.31.0.0/16）
- ✅ Phase 4前半ドキュメント整備完了
  - ai-orchestration-rule.md 作成
  - security-policy.md 作成
  - zc-architecture-overview.md 作成
  - resource-allocation.md 作成

### 実装スコープ

#### 4-1. Windows側環境構築
- `C:\ZC-AI\knowledge-hub\` 構造作成
  - `public/` - MCPアクセス許可ディレクトリ
  - `private/` - 手動承認制ディレクトリ
  - `rules/` - RULE文書配置
  - `plc-docs\zuiko\` - ZUIKO PLC資料
  - `chatgpt-projects\` - ChatGPT資産移行先
- `C:\ZC-AI\mcp-servers\zc-knowledge\` 実装配置
  - `server.py` + `tools/` + `resources/` + `prompts/`

#### 4-2. zc-knowledge MCPサーバー実装
- 言語: Python 3.11+ / FastMCP
- 検索エンジン: ripgrep（初期実装）→ ChromaDB（Phase 5で拡張）
- セキュリティ: public自動許可、private手動承認制
- ネットワーク: Windows側スタンドアロン実行（WSL2との共存）

#### 4-3. MCP Tools実装
1. `search_knowledge(query, include_private, max_results)`: knowledge-hub全文検索
2. `list_projects()`: chatgpt-projects一覧取得
3. `get_rule(rule_name)`: RULE参照機能
4. `search_plc_docs(manufacturer, series, topic)`: ZUIKO PLC資料検索

#### 4-4. ZUIKO資料統合
- `plc-docs/zuiko/` に配置
  - 三菱電機: iQ-Rシリーズ仕様書
  - Siemens: SIMATIC S7-1500仕様書
  - Rockwell Automation PLC:
    - ControlLogix 5590
    - ControlLogix 5580
    - ControlLogix 5570
  - KEYENCE: KVシリーズPLC
    - KV-8000シリーズ
  - 通信プロトコル実装例:
    - SLMP（Seamless Message Protocol）- 三菱電機
    - CC-Link Control - 三菱電機
    - CC-Link IE TSN - 三菱電機
    - OPC UA - Siemens
    - Ethernet/IP - Rockwell Automation
    - 上位リンク通信 - KEYENCE
  - Motion CPU仕様・実装例
  - サーボアンプ通信仕様

#### 4-5. Claude Code MCP統合
- `.mcp.json` 設定（プロジェクト）または user/local（`~/.claude.json`）
- doc-search-server-py（WSL2 Docker）との共存確認
- 動作確認・性能検証

#### 4-6. ChatGPT資産移行（期限: 12/3 Must）
- `chatgpt-projects/zc-projects-overview.md` 作成
- 6プロジェクトの要約抽出と配置:
  1. 三菱電機PLCデータロギング手段検討
  2. 開発環境構築
  3. データ収集・可視化
  4. 社内教育
  5. 音声処理
  6. 画像処理
- 移行優先順位: PLC > 開発環境 > データ収集

### 完了条件（検証可能な合格基準）

#### 基盤構築
- [ ] Windows側ディレクトリ構築完了
  - `C:\ZC-AI\knowledge-hub\` の規定構造作成済み
    - `public/`, `private/`, `rules/`, `plc-docs\zuiko\`, `chatgpt-projects\`
  - `C:\ZC-AI\mcp-servers\zc-knowledge\` 実装配置済み
    - `server.py`, `requirements.txt`, `tools/`, `resources/`, `prompts/`

#### MCP接続・機能確認
- [ ] Claude Code MCP統合が動作
  - `.mcp.json`（プロジェクト）または user/local（`~/.claude.json`）で stdio起動設定済み
  - ツール一覧に以下4つが表示される:
    - `search_knowledge`
    - `list_projects`
    - `get_rule`
    - `search_plc_docs`
  - 各ツールの正常応答を確認（最低1件ずつ）

#### セキュリティ・アクセス制御
- [ ] public/private アクセス制御が動作
  - 既定で `public/` のみ許可
  - `include_private=false` で private拒否を確認
  - `include_private=true` で private参照可を確認（承認フロー有効化時）

- [ ] マスキング機能が動作
  - `config/masking-rules.json` に基づく置換が返却テキストへ適用
  - サンプル1件で確認（例: "ZUIKO CORPORATION" → "[COMPANY_A]"）

- [ ] 監査ログが機能
  - 全ツール呼び出しが `logs/access.log` に記録される
  - 記録内容: 時刻/ツール名/呼出元/引数要約/結果要約
  - ログローテーション方針を運用手順書に記載

#### ZUIKO資料検索
- [ ] ZUIKO資料が検索可能（方式Aを採用）
  - **方式A（Phase 4実装）**: PDF→テキスト抽出（`pdfplumber`）→ ripgrep検索
    - キーワード完全一致検索
    - ヒット箇所として文書名+ページ番号を返す
    - 高速・シンプル・ローカル完結
    - 用途: 型番検索、エラーコード検索
  - **方式B（Phase 5で拡張）**: ChromaDB + セマンティック検索
    - 意味的類似性を考慮した検索
    - 表記ゆれ・同義語に対応
    - 用途: 概念検索、トラブルシューティング
  - 受け入れ基準:
    - 三菱電機/Siemens/Rockwell/KEYENCE資料から指定キーワードでヒット
    - 例: "SLMP", "OPC UA", "Ethernet/IP", "Motion CPU", "上位リンク"

#### 運用・品質
- [ ] 運用手順書（mcp-operations.md）作成完了
  - 記載内容: セットアップ/起動/停止/ログ確認/トラブルシュート/権限制御/マスキング
  - 手順通りにE2E実施して成功

- [ ] 依存関係固定
  - `requirements.txt` がピン留めされている
  - Windowsでの `ripgrep` 導入手順または代替方式を明記

- [ ] パフォーマンス目標達成（軽量SLA）
  - public配下1,000ファイル規模で単語検索が概ね1秒未満（ローカル、初回キャッシュ除く）

#### ChatGPT資産移行
- [x] ChatGPT資産移行計画策定（期限: 12/3）✅
  - `docs/chatgpt-migration-plan.md` 作成済み
  - `chatgpt-projects/zc-projects-overview.md` 配置済み
  - 6プロジェクトの要約抽出完了

#### 失敗系・権限系検証
- [ ] エラーハンドリングが適切
  - 存在しないrule_nameでエラー整形を確認
  - private拒否時のエラーメッセージ確認
  - ログ/マスキングの併用動作確認

### 成果物
- zc-knowledge MCPサーバー（Windows側）
- docs/requirements/zc-knowledge-requirements-v2.md
- docs/architecture/zc-knowledge-architecture.md
- docs/mcp-operations.md
- `C:\ZC-AI\knowledge-hub\`（構築済みディレクトリ）
- `chatgpt-projects/zc-projects-overview.md`

---

## 🆕 Phase 4.5: Cross-Review MCP環境（新規追加）

### 目的
マルチAIプロバイダー対応の監査・レビュー環境を構築し、
コード品質向上とハルシネーション対策を実現する。
GitHub Copilot Agent ModeとMCPツールを統合したCross-Reviewワークフローを確立。

### 策定日・策定者
- 策定日: 2025-12-03
- 策定者: Claude Code（GitHub Copilot経由）
- 詳細: `docs/agent-hq-implementation-plan.md`

### 背景・経緯
- Claude Opus 4.5からCross-Review環境の提案を受領
- ハルシネーション検証（`@anthropic-ai/mcp-sdk`は存在せず、正しくは`@modelcontextprotocol/sdk`）
- GitHub Copilot Agent Modeの制約確認（Gitea非対応、GitHub Actions依存）
- ローカルMCPベースの代替設計を採用

### 着手条件
- Phase 4（zc-knowledge MCP）の基本機能が動作していること
- Node.js 18+ がインストールされていること
- AIプロバイダーAPIキーが取得済みであること（以下のいずれか1つ以上）
  - **Anthropic API Key**（推奨）: https://console.anthropic.com/
  - OpenAI API Key: https://platform.openai.com/
  - Gemini API Key: https://aistudio.google.com/
  - Ollama（ローカル）: https://ollama.ai/

### 実装スコープ

#### 4.5-1. Node.js MCPサーバー基盤構築（見積: 2h）
- `server/auditor/` ディレクトリ作成
  - `package.json`, `tsconfig.json`
  - `src/index.ts`, `src/providers/`, `src/prompts/`
- `server/github-local/` ディレクトリ作成
  - `package.json`, `tsconfig.json`
  - `src/index.ts`
- TypeScript + `@modelcontextprotocol/sdk` v1.24+ セットアップ
- 依存関係:
  - `@modelcontextprotocol/sdk` v1.24+
  - `@anthropic-ai/sdk` v0.52+
  - `openai` v4.76+
  - `@google/generative-ai` v0.21+ (オプション)
  - `zod` v3.24+

#### 4.5-2. auditor MCPサーバー実装（見積: 4h）
- **目的**: マルチAIプロバイダー対応のコード監査・ハルシネーション検知
- **対応プロバイダー**:
  - **Anthropic Claude**: claude-sonnet-4 / claude-haiku（推奨デフォルト）
  - **OpenAI**: gpt-4o / gpt-4o-mini
  - **Google Gemini**: gemini-1.5-pro / gemini-1.5-flash
  - **Ollama**: codellama / qwen2.5-coder（ローカルLLM）
- **提供ツール**:
  1. `audit_code`: コード品質監査（セキュリティ、パフォーマンス、可読性）
  2. `check_library`: ライブラリ実在性確認（ハルシネーション対策）
  3. `check_rule_compliance`: RULE準拠確認
  4. `deep_review`: 複雑な設計の深層レビュー
  5. `cross_review`: 複数AIによるクロスレビュー（新機能）
  6. `list_providers`: 利用可能AIプロバイダー一覧
- **コスト試算**（月間1000回監査、平均2000トークン/回）:
  - claude-haiku: 約$5/月
  - gpt-4o-mini: 約$1.5/月
  - gemini-1.5-flash: 約$0.75/月
  - Ollama（ローカル）: $0

#### 4.5-3. github-local MCPサーバー実装（見積: 3h）
- **目的**: GitHub/Gitea API連携（ローカル版、クラウド非依存）
- **対応API**:
  - GitHub API (api.github.com)
  - Gitea API (zjp-cms-git03.zuiko.co.jp:3000)
- **提供ツール**:
  1. `list_repositories`: リポジトリ一覧取得
  2. `get_repository`: リポジトリ詳細取得
  3. `list_issues`: Issue一覧取得
  4. `create_issue`: Issue作成
  5. `list_branches`: ブランチ一覧取得
  6. `get_file_content`: ファイル内容取得

#### 4.5-4. Cross-Review ワークフロー定義（見積: 1h）
- `docs/rules/cross-review-rule.md` 作成
- **ワークフローフェーズ**:
  1. 計画フェーズ（手動 + Copilot Chat）
     - #zc-knowledge で関連ドキュメント検索
     - SPEC.md 参照・更新提案
     - タスク分解・実装計画作成
  2. 実装フェーズ（Agent Mode自動実行）
     - コード生成・ファイル編集
     - テスト生成
     - 自己チェック（#auditor audit_code / check_library）
  3. 監査フェーズ（ユーザー指示 + MCP）
     - #auditor audit_code 呼び出し
     - #auditor check_rule_compliance 呼び出し
     - 問題発見時: `// FIXME: [Audit]` コメント追加
  4. コミット・プッシュフェーズ
     - FIXMEコメント有無確認
     - git add / commit / push 実行
     - #github-local create_issue でIssue作成（任意）
- **運用ルール**:
  - 監査必須: 新規ファイル作成時、外部ライブラリ追加時、RULE関連変更時
  - FIXMEコメントはコミット前に解消必須
  - 監査スキップ禁止

#### 4.5-5. Cline MCP設定（cline_mcp_settings.json）統合設定（見積: 1h）
- MCPサーバー統合設定:
  - `zc-knowledge` (Python/FastMCP) - 既存
  - `doc-search` (Python/FastMCP/Docker) - 既存
  - `auditor` (Node.js/マルチAI) - 新規
  - `github-local` (Node.js/Gitea対応) - 新規
- 環境変数設定:
  - `ANTHROPIC_API_KEY`: Claude API（推奨）
  - `OPENAI_API_KEY`: OpenAI API（オプション）
  - `AUDITOR_DEFAULT_PROVIDER`: デフォルトプロバイダー（anthropic）
  - `AUDITOR_DEFAULT_MODEL`: デフォルトモデル（claude-haiku）
  - `GITEA_URL`: GiteaベースURL
  - `GITEA_TOKEN`: Giteaアクセストークン
  - `GITHUB_TOKEN`: GitHubトークン（オプション）

### 完了条件

#### MCP接続・機能確認
- [ ] auditorサーバーが起動し、6つのツールが利用可能
  - `audit_code`, `check_library`, `check_rule_compliance`, `deep_review`, `cross_review`, `list_providers`
- [ ] github-localサーバーが起動し、6つのツールが利用可能
  - `list_repositories`, `get_repository`, `list_issues`, `create_issue`, `list_branches`, `get_file_content`
 - [ ] `cline_mcp_settings.json`（Cline UI: Configure MCP Servers）で4つのMCPサーバーが統合設定済み
- [ ] VS Code Agent Modeで各MCPツールが呼び出し可能

#### マルチAI動作確認
- [ ] 少なくとも1つのAIプロバイダー（Anthropic推奨）で監査が動作
- [ ] `list_providers` で利用可能なプロバイダーが確認できる
- [ ] `cross_review` で複数AIによるレビューが実行できる

#### Gitea連携確認
- [ ] `list_repositories` でGiteaリポジトリ一覧が取得できる
- [ ] `get_file_content` でGiteaのファイル内容が取得できる
- [ ] `create_issue` でGiteaにIssueが作成できる

#### ドキュメント整備
- [ ] `docs/rules/cross-review-rule.md` 作成完了
- [ ] `docs/agent-hq-implementation-plan.md` 最新版（マルチAI対応）
- [ ] `server/auditor/README.md` 作成（セットアップ手順）
- [ ] `server/github-local/README.md` 作成（セットアップ手順）

#### 運用・品質
- [ ] TypeScriptビルドが成功（`npm run build`）
- [ ] エラーハンドリングが適切（存在しないプロバイダー指定時など）
- [ ] 監査実行時間が許容範囲（claude-haiku: 3-10秒/回）

### 成果物
- `server/auditor/` - マルチAI対応監査MCPサーバー
- `server/github-local/` - GitHub/Gitea連携MCPサーバー
- `docs/rules/cross-review-rule.md` - Cross-Reviewルール定義
- `docs/agent-hq-implementation-plan.md` - Phase 4.5実装計画書
- `cline_mcp_settings.json`（VS Code globalStorage配下） - MCP統合設定（4サーバー）

### Claude Opus 4.5案からの主な修正点
- **修正1**: `@anthropic-ai/mcp-sdk` → `@modelcontextprotocol/sdk`（正しいパッケージ名）
- **修正2**: `.github/agents/*.agents.md` 形式を不採用（VS Code未サポート）
- **修正3**: Copilot Coding Agent依存を排除（Gitea非対応のため）
- **修正4**: ローカルMCPベースの監査フローに変更
- **採用**: マルチAIプロバイダー対応、Cross-Reviewフロー、SPEC.md形式

### 優先プロバイダー推奨
本プロジェクトがClaude Codeで開発されていることを考慮し、
**Anthropic Claude（haiku/sonnet）をメイン**とし、
コスト削減時やオフライン時の代替としてOpenAI/Ollamaを使用する構成を推奨。

---

## ⏸ Phase 5: 仕様駆動AIオーケストレーション環境（将来フェーズ）

### 目的
Requirements → Architecture → Implementation → Validation のワークフローを
Claude Code / Copilot Pro / ChatGPT の連携で自動化し、
仕様駆動開発環境を構築する。

### 着手条件（厳守）
- Phase 1-4 が全て完了し、1ヶ月以上安定運用されていること
- zc-knowledge MCPサーバーの運用基盤が安定
- Docker / ネットワーク / セキュリティ要件がクリア
- ChatGPT資産の活用実績が蓄積

### 想定構成
- AI Orchestration フレームワーク
- Claude Code: Requirements定義 → Architecture設計
- Copilot Pro: 実装支援（コード補完・テスト生成）
- ChatGPT: ドキュメント校正・妥当性検証
- knowledge-hub フィードバックループ（成果物を自動蓄積）

---

## ⏸ Phase 6: C2C オーケストレーター（延期・保留）

### 目的
複数の AI（ChatGPT, Claude, ローカル LLM など）を
TOON 準拠の Schema / Semantic Handle で統合し、
コンテキスト共有・相互検証・自動オーケストレーションを行う。

### 着手条件（厳守）
- Phase 1-5 が全て完了し、1か月以上安定運用されていること
- TOON schema 設計が完了していること
- ローカルLLM（Llama/Mistral）の検証完了

### 想定構成
- C2C カーネル層
- Provider Adapter（OpenAI / Anthropic / Local）
- Semantic Handle Registry
- TOON Schema Validation エンジン
- VSCode / MCP クライアント統合

---

## 現在のフェーズ状況（2025-12-03 時点）

```
Phase 1: PoC                ━━━━━━━━━━━━━━━━ 100% ✅ 完了
Phase 2: VSCode 統合        ━━━━━━━━━━━━━━━━ 100% ✅ 完了
Phase 3: Docker 環境整備    ━━━━━━━━━━━━━━━━ 100% ✅ 完了
Phase 4: zc-knowledge MCP   ━━━━━━━━▣━━━━━━━  60% 🔄 ChatGPT資産移行完了
Phase 4.5: Cross-Review MCP ━━━━━━━━━━━━━━━━   0% 🆕 計画策定完了
Phase 5: AI Orchestration   ━━━━━━━━━━━━━━━━   0% ⏸ 将来フェーズ
Phase 6: C2C                ━━━━━━━━━━━━━━━━   0% ⏸ 延期・保留
```


