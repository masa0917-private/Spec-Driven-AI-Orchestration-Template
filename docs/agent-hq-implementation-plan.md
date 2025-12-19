# Agent HQ 実装計画書

**策定日:** 2025-12-03  
**策定者:** Claude Code（GitHub Copilot経由）  
**対象Phase:** Phase 4.5（新規追加）  
**ステータス:** Draft

---

## 1. Claude Opus 4.5 出力内容の精査結果

### 1.1 検出されたハルシネーション・問題点

| 問題 | 内容 | 深刻度 | 対応 |
|------|------|--------|------|
| **SDKパッケージ名の誤り** | `@anthropic-ai/mcp-sdk` は存在しない。正しくは `@modelcontextprotocol/sdk` | Critical | 修正必須 |
| **カスタムエージェント形式** | `.github/agents/*.agents.md` 形式はVS Codeで未サポート | Critical | 代替方式採用 |
| **MCP Server API** | `Server` クラスの使い方が最新SDK（v1.24+）と異なる | High | 最新API準拠に修正 |
| **Agent HQ概念の誤解** | Agent HQはGitHub Copilot coding agent（リモート）の管理機能であり、ローカルカスタムエージェントではない | High | 設計変更 |

### 1.2 正しいVS Code AI拡張オプション（2025-12時点）

| オプション | 説明 | 用途 | 本プロジェクトでの採用 |
|-----------|------|------|----------------------|
| **MCP Tool** | Cline UI（Configure MCP Servers）でMCPサーバー登録（設定は `cline_mcp_settings.json` に保存） | Agent Modeでの外部ツール呼び出し | ✅ 採用 |
| **Language Model Tool** | VS Code拡張として実装 | エディタ統合ツール | ⏸ 将来検討 |
| **Chat Participant** | VS Code拡張として実装（@メンション） | 専門アシスタント | ⏸ 将来検討 |
| **Copilot Coding Agent** | GitHub Actions上で動作するリモートエージェント | 自律的なPR作成 | ⚠️ 制約あり（後述） |

---

## 2. 実現可能性の検討結果

### 2.1 結論

**GitHub Copilotのエージェント切り替えだけでAgent HQ環境を構築することは可能だが、Claude Opus 4.5が提案した形式とは異なる方式が必要。**

### 2.2 実現可能な構成

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     Cross-Review 環境（修正版）                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  【ローカル実行】                                                            │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │ VS Code Agent Mode                                                   │    │
│  │  ┌─────────────┐                                                     │    │
│  │  │ GitHub      │ ←─ MCPツール呼び出し                               │    │
│  │  │ Copilot Pro │                                                     │    │
│  │  └──────┬──────┘                                                     │    │
│  │         │                                                            │    │
│  │         │ cline_mcp_settings.json（globalStorage配下）                │    │
│  │         ↓                                                            │    │
│  │  ┌──────────────────────────────────────────────────────────────┐   │    │
│  │  │                    MCPサーバー群                              │   │    │
│  │  │  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐ │   │    │
│  │  │  │zc-knowledge│ │doc-search  │ │ auditor    │ │ github-    │ │   │    │
│  │  │  │  (Python)  │ │  (Python)  │ │  (Node)    │ │ local(Node)│ │   │    │
│  │  │  └────────────┘ └────────────┘ └────────────┘ └────────────┘ │   │    │
│  │  └──────────────────────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  【リモート実行（GitHub Actions）】                                          │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │ Copilot Coding Agent                                                 │    │
│  │  - Issue割り当て → 自動実装 → PR作成                               │    │
│  │  - 制約: GitHub.comリポジトリのみ（Gitea非対応）                    │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.3 Copilot Coding Agentの制約

| 制約 | 影響 | 対応策 |
|------|------|--------|
| **GitHub.comのみ対応** | Gitea（zjp-cms-git03）では使用不可 | ローカルMCPでの代替フロー構築 |
| **GitHub Actions依存** | 社内ネットワーク制限の可能性 | MCPサーバーでの監査機能実装 |
| **PRベースの出力** | 即時編集には不向き | Agent Modeでのローカル編集を主軸に |

### 2.4 推奨構成

**Giteaリポジトリを使用する場合、Copilot Coding Agentは使用せず、MCPサーバーによる監査・バリデーション機能を強化する方式を採用。**

---

## 3. 詳細実装計画

### 3.1 新規Phase定義

```
Phase 4.5: Cross-Review MCP環境（新規追加）
├── 4.5-1: Node.js MCPサーバー基盤構築
├── 4.5-2: auditor-gemini MCPサーバー実装
├── 4.5-3: github-local MCPサーバー実装（Gitea対応）
├── 4.5-4: Cross-Review ワークフロー定義
└── 4.5-5: Cline MCP設定（cline_mcp_settings.json）統合設定
```

### 3.2 ディレクトリ構造

```
~/mcp/
├── server/
│   ├── zc-knowledge/           # 既存（Python/FastMCP）
│   │   ├── server.py
│   │   └── tools/
│   │
│   ├── doc-search-server-py/   # 既存（Python/FastMCP）→ 移動検討
│   │
│   ├── auditor/                # 新規（Node.js/@modelcontextprotocol/sdk）
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   └── src/
│   │       └── index.ts
│   │
│   └── github-local/           # 新規（Node.js/@modelcontextprotocol/sdk）
│       ├── package.json
│       ├── tsconfig.json
│       └── src/
│           └── index.ts
│
├── .mcp.json                   # Claude Code MCP設定（プロジェクト）
├── .vscode/
│   └── settings.json           # ワークスペース設定
│
├── docs/
│   └── rules/
│       └── cross-review-rule.md # 新規：Cross-Reviewルール
│
└── SPEC.md                     # 新規：仕様書テンプレート
```

### 3.3 MCPサーバー詳細設計

#### 3.3.1 auditor MCPサーバー（Node.js版）

**目的:** マルチAIプロバイダー対応のコード監査・ハルシネーション検知

**対応AIプロバイダー:**

| プロバイダー | モデル | コスト（1M tokens） | 用途 | 優先度 |
|-------------|--------|-------------------|------|--------|
| **Anthropic** | claude-sonnet-4 | $3.00/$15.00 | 高精度監査 | 推奨 |
| **Anthropic** | claude-haiku | $0.25/$1.25 | 日常監査 | デフォルト |
| **OpenAI** | gpt-4o-mini | $0.15/$0.60 | 軽量監査 | 代替 |
| **Google** | gemini-1.5-flash | $0.075/$0.30 | 大量処理 | 代替 |
| **Ollama** | codellama/qwen2.5-coder | 無料 | オフライン | ローカル |

**提供ツール:**

| ツール名 | 説明 | 入力 | 出力 |
|---------|------|------|------|
| `audit_code` | コードの品質監査 | `code`, `language`, `provider?`, `model?`, `spec?`, `rules?` | 監査結果（Markdown） |
| `check_library` | ライブラリ実在性確認 | `packageName`, `ecosystem` | JSON（exists, alternatives） |
| `check_rule_compliance` | RULE準拠確認 | `code`, `ruleContent`, `ruleName`, `provider?` | JSON（compliant, violations） |
| `deep_review` | 複雑な設計の深層レビュー | `context`, `question`, `provider?` | レビュー結果 |
| `cross_review` | 複数AIによるクロスレビュー | `code`, `language`, `providers[]` | 複合監査結果 |

**技術スタック:**
- `@modelcontextprotocol/sdk` v1.24+
- `@anthropic-ai/sdk` v0.52+ （Claude API）
- `openai` v4.76+ （OpenAI API、Ollama互換）
- `@google/generative-ai` v0.21+ （Gemini API、オプション）
- TypeScript 5.0+
- Node.js 18+

**環境変数:**
```bash
# 必須（いずれか1つ以上）
ANTHROPIC_API_KEY=sk-ant-...     # Claude API（推奨）
OPENAI_API_KEY=sk-...            # OpenAI API

# オプション
GEMINI_API_KEY=...               # Gemini API
OLLAMA_BASE_URL=http://localhost:11434  # Ollama（ローカルLLM）

# デフォルト設定
AUDITOR_DEFAULT_PROVIDER=anthropic  # デフォルトプロバイダー
AUDITOR_DEFAULT_MODEL=claude-haiku  # デフォルトモデル
```

**コスト試算（月間1000回監査、平均2000トークン/回）:**

| プロバイダー | 月間コスト | 年間コスト |
|-------------|-----------|-----------|
| claude-haiku | 約$5 | 約$60 |
| gpt-4o-mini | 約$1.5 | 約$18 |
| gemini-1.5-flash | 約$0.75 | 約$9 |
| Ollama（ローカル） | $0 | $0 |

#### 3.3.2 github-local MCPサーバー（Node.js版）

**目的:** GitHub/Gitea API連携（ローカル版、クラウド非依存）

**提供ツール:**

| ツール名 | 説明 | 入力 | 出力 |
|---------|------|------|------|
| `list_repositories` | リポジトリ一覧取得 | `source`, `owner?` | リポジトリ一覧 |
| `get_repository` | リポジトリ詳細取得 | `source`, `owner`, `repo` | リポジトリ情報 |
| `list_issues` | Issue一覧取得 | `source`, `owner`, `repo`, `state?` | Issue一覧 |
| `create_issue` | Issue作成 | `source`, `owner`, `repo`, `title`, `body?` | 作成結果 |
| `list_branches` | ブランチ一覧取得 | `source`, `owner`, `repo` | ブランチ一覧 |
| `get_file_content` | ファイル内容取得 | `source`, `owner`, `repo`, `path`, `ref?` | ファイル内容 |

**対応API:**
- GitHub API（api.github.com）
- Gitea API（zjp-cms-git03.zuiko.co.jp:3000）

### 3.4 Cline設定（cline_mcp_settings.json）

```json
{
  "mcpServers": {
    "zc-knowledge": {
      "command": "python",
      "args": ["server/zc-knowledge/server.py"],
      "env": {
        "KNOWLEDGE_HUB_PATH": "C:\\ZC-AI\\knowledge-hub"
      }
    },
    "doc-search": {
      "command": "docker",
      "args": ["exec", "-i", "mcp-doc-search-py", "python", "/app/server.py"]
    },
    "auditor": {
      "command": "node",
      "args": ["${workspaceFolder}/server/auditor/dist/index.js"],
      "env": {
        "ANTHROPIC_API_KEY": "${input:anthropic_api_key}",
        "OPENAI_API_KEY": "${input:openai_api_key}",
        "AUDITOR_DEFAULT_PROVIDER": "anthropic",
        "AUDITOR_DEFAULT_MODEL": "claude-haiku"
      }
    },
    "github-local": {
      "command": "node",
      "args": ["${workspaceFolder}/server/github-local/dist/index.js"],
      "env": {
        "GITEA_URL": "http://zjp-cms-git03.zuiko.co.jp:3000",
        "GITEA_TOKEN": "${input:gitea_token}",
        "GITHUB_TOKEN": "${input:github_token}"
      }
    }
  },
  "inputs": [
    {
      "id": "anthropic_api_key",
      "type": "promptString",
      "description": "Anthropic API Key（Claude用、推奨）",
      "password": true
    },
    {
      "id": "openai_api_key",
      "type": "promptString",
      "description": "OpenAI API Key（オプション）",
      "password": true
    },
    {
      "id": "gitea_token",
      "type": "promptString",
      "description": "Gitea Access Token（zjp-cms-git03用）",
      "password": true
    },
    {
      "id": "github_token",
      "type": "promptString",
      "description": "GitHub Personal Access Token（オプション）",
      "password": true
    }
  ]
}
```

### 3.5 Cross-Reviewワークフロー（修正版）

Claude Opus 4.5提案のカスタムエージェント形式は使用不可のため、以下のワークフローを採用：

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     Cross-Review ワークフロー（修正版）                      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  1. 計画フェーズ（手動 + Copilot Chat）                                     │
│     ┌─────────────────────────────────────────────────────────────────┐    │
│     │ ユーザー: 「新機能Xを実装したい」                               │    │
│     │                     ↓                                           │    │
│     │ Copilot (Agent Mode):                                          │    │
│     │   - #zc-knowledge で関連ドキュメント検索                        │    │
│     │   - SPEC.md 参照・更新提案                                      │    │
│     │   - タスク分解・実装計画作成                                    │    │
│     └─────────────────────────────────────────────────────────────────┘    │
│                              ↓                                              │
│  2. 実装フェーズ（Agent Mode自動実行）                                      │
│     ┌─────────────────────────────────────────────────────────────────┐    │
│     │ Copilot (Agent Mode):                                          │    │
│     │   - コード生成・ファイル編集                                    │    │
│     │   - テスト生成                                                  │    │
│     │   - リファクタリング                                            │    │
│     │                     ↓                                           │    │
│     │ 自己チェック（MCPツール呼び出し）:                             │    │
│     │   - #auditor audit_code で監査                                  │    │
│     │   - #auditor check_library でライブラリ確認                     │    │
│     └─────────────────────────────────────────────────────────────────┘    │
│                              ↓                                              │
│  3. 監査フェーズ（ユーザー指示 + MCP）                                      │
│     ┌─────────────────────────────────────────────────────────────────┐    │
│     │ ユーザー: 「実装内容を監査して」                                 │    │
│     │                     ↓                                           │    │
│     │ Copilot:                                                        │    │
│     │   - #auditor audit_code 呼び出し                                │    │
│     │   - #auditor check_rule_compliance 呼び出し                     │    │
│     │   - 問題発見時: // FIXME: [Audit] コメント追加                  │    │
│     └─────────────────────────────────────────────────────────────────┘    │
│                              ↓                                              │
│  4. コミット・プッシュフェーズ                                              │
│     ┌─────────────────────────────────────────────────────────────────┐    │
│     │ ユーザー: 「Giteaにプッシュして」                                │    │
│     │                     ↓                                           │    │
│     │ Copilot:                                                        │    │
│     │   - FIXMEコメント有無確認                                       │    │
│     │   - git add / commit / push 実行                                │    │
│     │   - #github-local create_issue でIssue作成（任意）              │    │
│     └─────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 4. 実装スケジュール

### 4.1 Phase 4.5 タイムライン

| タスク | 見積 | 依存関係 | 成果物 |
|--------|------|----------|--------|
| 4.5-1: Node.js MCP基盤 | 2h | Phase 4完了 | `server/auditor/`, `server/github-local/` 骨格 |
| 4.5-2: auditor実装 | 4h | 4.5-1 | `auditor/src/index.ts` |
| 4.5-3: github-local実装 | 3h | 4.5-1 | `github-local/src/index.ts` |
| 4.5-4: Cross-Reviewルール | 1h | - | `docs/rules/cross-review-rule.md` |
| 4.5-5: MCP統合設定 | 1h | 4.5-2, 4.5-3 | `cline_mcp_settings.json`（VS Code globalStorage配下） |
| テスト・検証 | 2h | 4.5-5 | 動作確認レポート |

**合計:** 約13時間

### 4.2 着手条件

- Phase 4（zc-knowledge MCP）の基本機能が動作すること
- Node.js 18+ がインストールされていること
- AIプロバイダーAPIキーが取得済みであること（以下のいずれか1つ以上）
  - **Anthropic API Key**（推奨）: https://console.anthropic.com/
  - OpenAI API Key: https://platform.openai.com/
  - Gemini API Key: https://aistudio.google.com/
  - Ollama（ローカル）: https://ollama.ai/

---

## 5. Claude Opus 4.5 出力からの採用項目

### 5.1 採用するもの

| 項目 | 内容 | 採用理由 |
|------|------|----------|
| **SPEC.md形式** | 仕様駆動開発のための仕様書テンプレート | KIRO風アプローチとして有効 |
| **CLAUDE.md形式** | Claude Code向けプロジェクトコンテキスト | 既存の.claudecontextと統合 |
| **Cross-Reviewフロー概念** | 計画→実装→監査→修正のフロー | ワークフロー標準化に有効 |
| **auditor MCPの機能設計** | ハルシネーション検知、RULE準拠確認 | 監査機能として有効 |
| **github-local MCPの機能設計** | Gitea対応、ローカル実行 | 社内環境対応に有効 |
| **settings.json設定** | Agent Mode有効化設定 | 必要な設定項目 |

### 5.2 修正が必要なもの

| 項目 | 問題 | 修正内容 |
|------|------|----------|
| **SDKパッケージ名** | `@anthropic-ai/mcp-sdk` は存在しない | `@modelcontextprotocol/sdk` に修正 |
| **Server APIの使い方** | 古いAPI形式 | `McpServer`クラス使用に修正 |
| **カスタムエージェント** | `.github/agents/` 形式は未サポート | MCPツール + プロンプトテンプレートで代替 |
| **package.json依存関係** | `@anthropic-ai/mcp-sdk` | `@modelcontextprotocol/sdk` に修正 |

### 5.3 不採用のもの

| 項目 | 理由 |
|------|------|
| **カスタムエージェント形式**（`.github/agents/*.agents.md`） | VS Code未サポート。将来の公式対応を待つ |
| **Copilot Coding Agent依存設計** | Gitea非対応のため、ローカルMCPで代替 |
| **Agent HQという名称** | 正式機能名は「Agent Sessions View」 |

---

## 6. 運用ルール（採用・修正版）

### 6.1 Cross-Review RULE（新規追加）

```markdown
# Cross-Review RULE

## 1. ワークフロー原則

### 1.1 フェーズ順序
1. 計画 → 2. 実装 → 3. 監査 → 4. 修正 → 5. コミット

### 1.2 監査必須
- 新規ファイル作成時: `#auditor audit_code` 必須
- 外部ライブラリ追加時: `#auditor check_library` 必須
- RULE関連変更時: `#auditor check_rule_compliance` 必須

### 1.3 FIXMEコメント
- 監査で問題発見時: `// FIXME: [Audit] カテゴリ: 内容` を追加
- FIXMEコメントはコミット前に解消必須
- 解消不可の場合: Issue作成で追跡

## 2. MCPツール使用規約

### 2.1 zc-knowledge
- 用途: ナレッジ検索、RULEファイル取得
- タイミング: 計画フェーズ、実装中の技術調査

### 2.2 auditor
- 用途: コード監査、ハルシネーション検知
- タイミング: 実装完了後、コミット前

### 2.3 github-local
- 用途: Gitea操作、Issue管理
- タイミング: コミット・プッシュフェーズ

## 3. 禁止事項

1. 監査スキップ（`#auditor` 未使用でのコミット）
2. FIXMEコメント残存でのプッシュ
3. RULE準拠確認なしのRULE関連変更
```

### 6.2 settings.json（修正版）

```json
{
    "git.autofetch": true,
    "git.confirmSync": false,
    "git.enableSmartCommit": true,
    "remote.SSH.remotePlatform": {
        "zjp-cms-git03.zuiko.co.jp": "linux",
        "zjp-cms-git03": "linux"
    },
    "files.autoSave": "afterDelay",
    "editor.formatOnSave": true,
    "github.copilot.enable": {
        "*": true,
        "markdown": true,
        "plaintext": true,
        "yaml": true,
        "json": true
    },
    "github.copilot.nextEditSuggestions.enabled": true,
    "chat.agent.enabled": true,
    "chat.mcp.enabled": true,
    "chat.mcp.gallery.enabled": true,
    "chat.agentSessionsViewLocation": "view",
    "chat.agent.thinkingStyle": "fixedScrolling",
    "chat.agent.thinking.collapsedTools": "all",
    "chat.openEditedFilesAutomatically": false,
    "chat.tools.terminal.outputLocation": "chat",
    "chat.tools.terminal.blockDetectedFileWrites": true,
    "[python]": {
        "editor.defaultFormatter": "ms-python.black-formatter",
        "editor.formatOnSave": true
    },
    "[typescript]": {
        "editor.defaultFormatter": "esbenp.prettier-vscode"
    },
    "[javascript]": {
        "editor.defaultFormatter": "esbenp.prettier-vscode"
    }
}
```

---

## 7. 次のステップ

### 7.1 即時実行タスク

1. 本実装計画書の承認確認
2. Phase 4.5の正式追加（phase-roadmap.md更新）
3. Gemini API キー取得（Google AI Studio）

### 7.2 実装開始条件

- Phase 4（zc-knowledge）の基本動作確認完了
- 本実装計画書の承認

### 7.3 実装優先順位

1. **auditor MCPサーバー** - ハルシネーション対策として最優先
2. **github-local MCPサーバー** - Gitea連携
3. **Cross-Review RULE** - 運用ルール策定
4. **mcp.json統合** - 全体統合

---

## 8. 変更履歴

| 版数 | 日付 | 変更者 | 変更内容 |
|------|------|--------|---------|
| v1.0 | 2025-12-03 | Claude Code | 初版作成 - Claude Opus 4.5出力の精査・修正版実装計画 |
