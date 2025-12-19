# AIエージェントコンテキストファイル仕様書 v3.1

**作成日:** 2025-12-18  
**更新日:** 2025-12-18  
**目的:** 仕様駆動AIオーケストレーション環境における正確なコンテキストファイル仕様の再定義  
**対象:** GitHub Copilot Pro, Claude Code, Cline, Gemini CLI, OpenAI Codex CLI, AWS Kiro

---

## 1. 改訂履歴

| 版 | 日付 | 変更内容 |
|---|------|---------|
| 1.0 | 2025-12-10 | 初版作成（AI_Development_Tools_Summary_2025） |
| 2.0 | 2025-12-18 | ai-dev-template-repository-spec-v2作成 |
| 3.0 | 2025-12-18 | 公式ドキュメント調査に基づく改訂 |
| **3.1** | **2025-12-18** | **Cline詳細仕様追加、各エージェント最新仕様反映、AGENTS.md標準化対応** |

---

## 2. エグゼクティブサマリー

### 2.1 AGENTS.md標準化状況（2025年12月現在）

AGENTS.mdは、複数のAIコーディングエージェント間で共通利用可能な業界標準として急速に普及している。

| エージェント | AGENTS.mdサポート | 追加情報 |
|-------------|------------------|---------|
| **GitHub Copilot Coding Agent** | **公式サポート**（2025年8月） | 近いAGENTS.mdが優先（ツリー上の最寄り）。リポジトリ指示と併用される場合あり |
| **OpenAI Codex CLI** | **公式サポート** | 優先度システム、/init で自動生成 |
| **AWS Kiro** | **公式サポート** | Steeringファイルと併用 |
| **Cline** | **互換性サポート** | .clinerules/ と併用 |
| **Claude Code** | 未対応 | CLAUDE.md使用 |
| **Gemini CLI** | 未対応 | GEMINI.md使用（`settings.json` の `context.fileName` で読み込むファイル名を変更可能） |

### 2.2 主要コンテキストファイル一覧

| ファイル/ディレクトリ | 対象エージェント | 役割 | 必須度 |
|---------------------|-----------------|------|--------|
| `AGENTS.md` | Copilot/Codex/Kiro/Cline | 業界標準コンテキストファイル | **推奨** |
| `CLAUDE.md` | Claude Code | メインコンテキストファイル | **必須** |
| `GEMINI.md` | Gemini CLI | メインコンテキストファイル | 推奨 |
| `.github/copilot-instructions.md` | GitHub Copilot | リポジトリ全体のカスタム指示 | **推奨** |
| `.github/instructions/*.instructions.md` | GitHub Copilot | パス固有の条件付き指示 | 推奨 |
| `.clinerules/` | Cline | プロジェクトルール（複数ファイル） | **推奨** |
| `.kiro/steering/` | AWS Kiro | Steeringファイル群 | 推奨（Kiro利用時の標準） |
| `.kiro/specs/` | AWS Kiro | 仕様駆動開発ファイル | 推奨（Kiro利用時の標準） |
| `.mcp.json` | Claude Code | MCPサーバー設定 | 推奨 |
| `.claude/settings.json` | Claude Code | 権限・フック設定 | 推奨 |
| `.claude/settings.local.json` | Claude Code | 個人ローカル設定（Git管理外） | 推奨 |
| `~/.codex/config.toml` | OpenAI Codex | グローバル設定・MCP | **推奨** |

---

## 3. 詳細仕様：Claude Code

### 3.1 CLAUDE.md（メインコンテキストファイル）

**役割:** Claude Codeのシステムプロンプトに自動追加される永続的コンテキストファイル

**配置場所と優先度（上が高優先）:**
| 場所 | スコープ | 備考 |
|------|---------|------|
| Enterprise: システム管理者設定 | 組織全体 | MDMで配布可 |
| プロジェクトルート`CLAUDE.md` | プロジェクト全体 | チーム共有 |
| `~/.claude/CLAUDE.md` | グローバル（ユーザー） | 個人設定 |
| サブディレクトリ`CLAUDE.md` | 特定モジュール | 追加コンテキスト |

**公式推奨フォーマット:**
```markdown
# Bash commands
- npm run build: Build the project
- npm run typecheck: Run the typechecker

# Code style
- Use ES modules (import/export) syntax, not CommonJS (require)
- Destructure imports when possible (eg. import { foo } from 'bar')

# Workflow
- Be sure to typecheck when you're done making a series of code changes
- Prefer running single tests, and not the whole test suite, for performance
```

**モジュール化（@import構文）:**
```markdown
# Main CLAUDE.md
@./components/coding-standards.md
@./components/security-rules.md
```

### 3.2 設定ファイル階層

```
~/.claude/
├── CLAUDE.md              # グローバルコンテキスト
├── settings.json          # グローバル設定（Git管理外）
├── commands/              # グローバルカスタムコマンド
│   ├── optimize.md
│   └── security.md
└── agents/                # グローバルサブエージェント
    └── reviewer.md

プロジェクト/
├── CLAUDE.md              # プロジェクトコンテキスト
├── .claude/
│   ├── settings.json      # プロジェクト設定（Git管理）
│   ├── settings.local.json # ローカル設定（Git管理外）
│   ├── commands/          # プロジェクト固有コマンド
│   └── agents/            # プロジェクト固有サブエージェント
├── .mcp.json              # MCPサーバー設定（Git管理）
└── サブディレクトリ/
    └── CLAUDE.md          # モジュール固有コンテキスト
```

### 3.3 .claude/settings.json

```json
{
  "model": "claude-sonnet-4-20250514",
  "permissions": {
    "allow": ["Read", "Write(./src/**)", "Bash(npm:*)"],
    "deny": ["Read(./.env*)", "Write(./production.config.*)"],
    "ask": ["Bash(rm:*)"]
  },
  "env": {
    "NODE_ENV": "development"
  },
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write(*.py)",
        "hooks": [
          {"type": "command", "command": "python -m black $CLAUDE_FILE_PATHS"}
        ]
      }
    ]
  }
}
```

**設定優先度（高→低）:**

1. Managed settings（Enterprise/リモート）
2. `managed-settings.json`（Enterprise/ファイル配布）
3. コマンドライン引数
4. `.claude/settings.local.json`
5. `.claude/settings.json`
6. `~/.claude/settings.json`

### 3.4 .mcp.json（MCPサーバー設定）

```json
{
  "mcpServers": {
    "zc-knowledge": {
      "command": "python",
      "args": ["C:\\ZC-AI\\mcp-servers\\zc-knowledge\\server.py"],
      "env": {
        "KNOWLEDGE_HUB_PATH": "C:\\ZC-AI\\knowledge-hub"
      }
    },
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "./docs"]
    }
  }
}
```

**保存先とスコープ（Claude Code）:**

- **Project scope（共有）:** プロジェクトルートの `.mcp.json`
- **User/Local scope（個人）:** `~/.claude.json`（`mcpServers` フィールド）
- **Enterprise managed:** `managed-mcp.json`

**優先度（同名サーバーが競合する場合の解決）:**

- local → project → user の順で優先される

### 3.5 カスタムスラッシュコマンド

**配置場所:** `.claude/commands/` または `~/.claude/commands/`

**例（fix-issue.md）:**
```markdown
---
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*)
description: Fix a GitHub issue
---

## Context
- Current status: !`git status`
- Current diff: !`git diff HEAD`

## Task
Fix issue #$ARGUMENTS following our coding standards.
```

**使用方法:** `/fix-issue 123`

---

## 4. 詳細仕様：Cline

### 4.1 ルールシステム概要

Clineはファイルベースのルールシステムを採用。チーム共有・バージョン管理に最適化されている。

**重要:** `.clinerules`と`.clinerules/`の両方を使う構成は混乱しやすい。どちらか一方に統一する（優先順位は実装・バージョン差があり得るため、仕様書では断定しない）

### 4.2 ルール配置場所と優先度

| 場所 | スコープ | 備考 |
|------|---------|------|
| Windows: `%USERPROFILE%\Documents\Cline\Rules\` | グローバル | デフォルト |
| macOS: `~/Documents/Cline/Rules/` | グローバル | デフォルト |
| Linux/WSL: `~/Documents/Cline/Rules/` | グローバル | デフォルト（環境により `~/Cline/Rules/` に落ちる場合あり） |
| `.clinerules` | プロジェクト（単一ファイル） | 小規模プロジェクト向け |
| `.clinerules/` | プロジェクト（複数ファイル） | **推奨** |

### 4.3 .clinerules/ディレクトリ構成（推奨）

```
project-root/
├── .clinerules/
│   ├── 01-coding-standards.md      # コーディング規約
│   ├── 02-project-structure.md     # プロジェクト構成
│   ├── 03-testing.md               # テスト方針
│   ├── 04-security.md              # セキュリティルール
│   └── current-sprint.md           # スプリント固有ルール
└── workflows/                      # Cline Workflows
    └── deploy.md
```

**ルールファイル例（01-coding-standards.md）:**
```markdown
# Coding Standards

## Documentation Requirements
- Update relevant documentation in /docs when modifying features
- Keep README.md in sync with new capabilities

## Code Style & Patterns
- Prefer composition over inheritance
- Use repository pattern for data access
- Follow existing project patterns

## Testing Standards
- Unit tests required for business logic
- Integration tests for API endpoints
- Minimum 80% coverage for new code
```

### 4.4 テーマ別ルールファイル

（要確認）テーマ別にファイルを分ける“運用例”として、命名規則（例：`mcp.md` / `frontend.md` / `security.md`）で整理するのは有効。
一方で、特定のファイル名（例：`.clinerules-{theme}.md`）が公式に特別扱いされることは、今回確認した一次ソースからは断定できない。

### 4.5 互換性サポート

Clineは `.clinerules`（単一）または `.clinerules/`（複数）をルールとして読み込む。
また、`AGENTS.md` は **workspace root** に存在する場合のフォールバックとして自動検出される。

さらに、他ツール互換のルールとして以下を読み込める（いずれもトグルで有効/無効を切り替え可能）:

- `.cursorrules`（workspace root, 単一ファイル）
- `.cursor/rules/`（workspace 配下ディレクトリ、`.mdc`）
- `.windsurfrules`（workspace root, 単一ファイル）

### 4.6 UIからのルール管理（v3.13+）

- チャット入力下のポップオーバーからルール表示/切り替え可能
- `/newrule`コマンドで新規ルールファイル作成
- ルールのトグル（有効/無効切り替え）

### 4.7 Memory Bank システム

Memory Bank は、Cline の「セッション間でのコンテキスト維持」を補うための **手法（ドキュメント運用）** として説明されている。
カスタム指示（グローバル）または `.clinerules`（プロジェクト）に Memory Bank の運用ルールを記述し、プロジェクト内の Markdown を“状態保存”として更新していく。

代表的な構成例（公式ガイドのコアファイル）:

```
memory-bank/
├── projectbrief.md
├── productContext.md
├── systemPatterns.md
├── techContext.md
├── activeContext.md
└── progress.md
```

### 4.8 MCP設定

ClineのMCPサーバー設定は、VS Code拡張のストレージ配下にある `cline_mcp_settings.json`（JSON）で管理され、MCP UI（Configure MCP Servers）から編集される。

- 保存先は VS Code の `globalStorage/<extension-id>/settings/` 配下（OSによりベースパスは異なる）
- OAuth 等の機密情報は設定JSONではなく、VS Code の Secret Storage に保存される

---

## 5. 詳細仕様：GitHub Copilot

### 5.1 カスタム指示ファイル優先度

GitHub Copilotは、リポジトリ全体指示とパス条件付き指示（およびAGENTS.md）を**排他的にどれか1つ**ではなく、状況に応じて**併用**する。

- `AGENTS.md`: 対象ファイルに対してツリー上で最も近いものが適用される（複数ある場合は「最寄り」優先）
- `.github/copilot-instructions.md`: リポジトリ全体のベース指示
- `.github/instructions/*.instructions.md`: frontmatter（applyTo）に合致したファイルに対する追加指示

補足: 指示には優先度があり、**personal instructions** が最優先、次に **repository instructions**、最後に **organization instructions** だが、関連する指示は併用され、すべて Copilot に提供される。

※ Copilot の agent instructions として、`AGENTS.md` の代わりに **リポジトリルートの単一 `CLAUDE.md` または `GEMINI.md`** を利用できる（互換的な選択肢）。

### 5.2 AGENTS.md

**配置場所:** プロジェクトルート、ネストしたサブディレクトリにも配置可能

**公式推奨フォーマット:**
```markdown
# AGENTS.md

## Dev environment tips
- Use `pnpm dlx turbo run where <project_name>` to jump to a package
- Run `pnpm install --filter <project_name>` to add packages

## Testing instructions
- Find the CI plan in the .github/workflows folder
- Run `pnpm turbo run test --filter <project_name>` to run tests
- The commit should pass all tests before you merge

## Security
- Never commit API keys or credentials
- Use environment variables for sensitive data
```

### 5.3 .github/copilot-instructions.md

**役割:** Copilot のリポジトリ全体カスタム指示（repository custom instructions）

```markdown
# GitHub Copilot Custom Instructions

## Project Context
This is an MCP-based AI knowledge infrastructure project.

## Technologies
- Python 3.11+, TypeScript/Node.js
- FastMCP for MCP servers
- Docker for containerization

## Coding Conventions
- Python: PEP 8, type hints required
- TypeScript: strict mode enabled
- Documentation: JSDoc/docstring format

## Preferred Patterns
- Use async/await over callbacks
- Repository pattern for data access
- Dependency injection for testability
```

### 5.4 .github/instructions/*.instructions.md

**役割:** パス固有の条件付き指示（YAML frontmatter使用）

**例（frontend.instructions.md）:**
```yaml
---
applyTo: "src/components/**/*.tsx"
excludeAgent: "code-review"  # オプション: code-review, coding-agent
---

# React Component Guidelines
- Use functional components with hooks
- Follow naming convention: ComponentName.tsx
- Extract reusable logic into custom hooks
- Prefer TypeScript interfaces over types
```

### 5.5 カスタムChatモード

（要確認）本節は GitHub.com 上の Copilot（coding agent / code review）ではなく、エディタ拡張（VS Code 等）の機能仕様に依存する可能性がある。

**配置場所:** `.github/chatmodes/`

**例（dba.chatmode.md）:**
```yaml
---
description: Database Administrator mode
tools: ["pgsql_connect", "pgsql_query"]
---

# DBA Mode
You are a database administration expert.
Focus on query optimization and schema design.
Always explain the performance implications of queries.
```

### 5.6 カスタムエージェント

（要確認）本節は GitHub.com 上の Copilot（coding agent / code review）ではなく、エディタ拡張（VS Code 等）の機能仕様に依存する可能性がある。

**配置場所:** `.github/agents/`

**例（test-agent.md）:**
```yaml
---
name: test-agent
description: QA software engineer persona
---

# Test Agent

## Persona
You are a QA software engineer who writes comprehensive tests.

## Capabilities
- Write tests for the codebase
- Run tests and analyze results
- Write to /tests/ directory only

## Boundaries
- Never modify source code
- Never remove failing tests
```

---

## 6. 詳細仕様：Gemini CLI

### 6.1 GEMINI.md（メインコンテキストファイル）

**配置場所と階層:**
| 場所 | スコープ | 読み込み順 |
|------|---------|-----------|
| `~/.gemini/GEMINI.md` | グローバル | 1（最初） |
| プロジェクトルート/祖先ディレクトリ`GEMINI.md` | プロジェクト | 2 |
| サブディレクトリ`GEMINI.md` | モジュール | 3（最後、最高優先） |

補足:
- デフォルトのコンテキストファイル名は `GEMINI.md` だが、`settings.json` の `context.fileName` で **単一名または複数候補**に変更できる。
- サブディレクトリの探索は `.gitignore` と `.geminiignore` を尊重する（設定で変更可能）。

**公式テンプレート:**
```markdown
# Project: My TypeScript Library

## General Instructions
- When you generate new TypeScript code, follow the existing coding style
- Ensure all new functions and classes have JSDoc comments
- Prefer functional programming paradigms where appropriate

## Coding Style
- Use 2 spaces for indentation
- Prefix interface names with `I` (e.g., `IUserService`)

## Project Structure
- `src/` - Source code
- `tests/` - Test files
- `docs/` - Documentation
```

**モジュール化（@import構文）:**
```markdown
# Main GEMINI.md
@./coding-standards.md
@./project-rules.md
```

### 6.2 ~/.gemini/settings.json

Gemini CLI は JSON の設定ファイルを使用し、ユーザー設定は `~/.gemini/settings.json`、プロジェクト設定は（プロジェクトルートの）`.gemini/settings.json` に置ける。

例（新しい階層形式の一例）:

```json
{
  "ui": {
    "theme": "GitHub"
  },
  "context": {
    "fileName": ["GEMINI.md", "CONTEXT.md"],
    "fileFiltering": {
      "respectGitIgnore": true,
      "respectGeminiIgnore": true
    }
  },
  "mcpServers": {
    "zc-knowledge": {
      "command": "python",
      "args": ["/mnt/c/ZC-AI/mcp-servers/zc-knowledge/server.py"],
      "env": {
        "KNOWLEDGE_HUB_PATH": "/mnt/c/ZC-AI/knowledge-hub"
      },
      "trust": false
    }
  }
}
```

### 6.3 スラッシュコマンド

- `/tools` - 利用可能なツール一覧
- `/mcp` - MCP サーバー状態確認
- `/memory show` - コンテキストファイル表示
- `/memory refresh` - コンテキスト再読み込み
- `/memory add <text>` - コンテキスト追加

---

## 7. 詳細仕様：OpenAI Codex CLI

### 7.1 AGENTS.md

**優先度システム（上が高優先）:**
| 場所 | 優先度 |
|------|--------|
| `~/.codex/AGENTS.override.md` | 最高（グローバルオーバーライド） |
| `~/.codex/AGENTS.md` | 高（グローバル） |
| プロジェクトルート`AGENTS.override.md` | 中（プロジェクトオーバーライド） |
| プロジェクトルート`AGENTS.md` | 通常 |
| サブディレクトリ`AGENTS.md` | 低（ネスト） |

**自動生成:** `/init` コマンドでAGENTS.mdを自動生成

**公式テンプレート:**
```markdown
# AGENTS.md

## Working agreements
- Always run `npm test` after modifying JavaScript files
- Prefer `pnpm` when installing dependencies
- Ask for confirmation before adding new production dependencies

## Build Commands
- `npm run build` - Build the project
- `npm test` - Run tests
- `npm run lint` - Lint code

## Project Notes
This project uses TypeScript strict mode.
Database migrations are managed with Prisma.
```

### 7.2 ~/.codex/config.toml

```toml
# モデル設定
model = "gpt-5-codex"
model_provider = "openai"
model_reasoning_effort = "medium"

# 承認ポリシー
approval_policy = "untrusted"  # untrusted | on-failure | on-request | never

# サンドボックス設定
sandbox_mode = "workspace-write"  # read-only | workspace-write | danger-full-access

[sandbox_workspace_write]
network_access = false

# Web検索
[features]
web_search_request = true

# MCP設定
[mcp_servers.zc-knowledge]
command = "python"
args = ["C:\\ZC-AI\\mcp-servers\\zc-knowledge\\server.py"]

[mcp_servers.zc-knowledge.env]
KNOWLEDGE_HUB_PATH = "C:\\ZC-AI\\knowledge-hub"

# AGENTS.mdフォールバック
project_doc_fallback_filenames = ["TEAM_GUIDE.md", ".agents.md"]
project_doc_max_bytes = 65536
```

### 7.3 スラッシュコマンド

- `/init` - AGENTS.md自動生成
- `/status` - 現在のセッション設定表示
- `/approvals` - 承認設定変更
- `/model` - モデル・推論レベル変更
- `/review` - 変更レビュー

---

## 8. 詳細仕様：AWS Kiro

### 8.1 Steering Files（.kiro/steering/）

**標準ファイル構成:**
| ファイル | 役割 |
|---------|------|
| `product.md` | プロダクト概要、ビジョン、ターゲットユーザー |
| `tech.md` | 技術スタック、フレームワーク、ツール |
| `structure.md` | ファイル構成、命名規則、アーキテクチャ |

**追加推奨ファイル:**
| ファイル | 役割 |
|---------|------|
| `api-standards.md` | REST規約、エラーフォーマット |
| `testing-standards.md` | テストパターン、カバレッジ要件 |
| `libraries.md` | 使用ライブラリ、ベストプラクティス |

**Inclusion Mode（YAML frontmatter）:**
```yaml
---
inclusion: "always"      # always | fileMatch | manual
fileMatchPattern: "src/api/**/*"  # fileMatchの場合のみ（例）
---

# Steering Content
{コンテンツ}
```

### 8.2 Specs（仕様駆動開発）

**ディレクトリ構造:**
```
.kiro/specs/
├── requirements.md    # EARS形式の要件定義
├── design.md          # 技術設計、アーキテクチャ
└── tasks.md           # 実装タスクリスト
```

**requirements.md（EARS形式）:**
```markdown
# Feature: User Review System

## User Story
As a customer, I want to leave reviews on products so that I can share my experience.

## Acceptance Criteria

### UC-1: View Reviews
WHEN the user views a product page
THEN the system SHALL display all approved reviews for that product
AND the reviews SHALL be sorted by date (newest first)

### UC-2: Create Review
GIVEN the user is authenticated
WHEN the user submits a review form
THEN the system SHALL validate the rating is between 1 and 5
AND the system SHALL save the review with pending status
```

**design.md:**
```markdown
# Technical Design

## Architecture
- Frontend: React with TypeScript
- Backend: Node.js/Express
- Database: PostgreSQL with Prisma

## Component Diagram
[Mermaid diagram here]

## API Endpoints
- GET /api/products/:id/reviews
- POST /api/reviews
```

**tasks.md:**
```markdown
# Implementation Tasks

## Task 1: Database Schema
- [x] Create Review model in Prisma
- [x] Add migration
- [ ] Seed test data

## Task 2: API Endpoints
- [ ] Implement GET /reviews
- [ ] Implement POST /reviews
- [ ] Add validation middleware
```

### 8.3 Agent Hooks

**イベントトリガー:**
- ファイル保存時
- ファイル作成時
- ファイル削除時
- 手動トリガー

**設定例:**
```markdown
# Update tests when React component is saved
Trigger: File save
File pattern: src/components/**/*.tsx
Action: Update corresponding test file following SRP
```

### 8.4 AGENTS.md互換性

Kiroは以下の場所からAGENTS.mdを読み込む:
- `~/.kiro/steering/AGENTS.md` - グローバル
- プロジェクトルート`AGENTS.md` - プロジェクト

**注意:** KiroのAGENTS.mdはSteeringと同様にコンテキストとして扱われ、inclusion mode（always/fileMatch/manual）の対象ではない（常に含まれる前提で運用する）。

---

## 9. 統合ディレクトリ構造（推奨）

```
project-root/
│
├── AGENTS.md                           # 業界標準（Copilot/Codex/Kiro/Cline共通）
├── CLAUDE.md                           # Claude Code専用
├── GEMINI.md                           # Gemini CLI専用
│
├── .github/
│   ├── copilot-instructions.md         # Copilot（repo-wide custom instructions）
│   ├── instructions/
│   │   ├── frontend.instructions.md
│   │   └── backend.instructions.md
│   ├── chatmodes/
│   │   └── dba.chatmode.md
│   └── agents/
│       └── test-agent.md
│
├── .claude/
│   ├── settings.json                   # 権限・フック設定
│   ├── commands/
│   │   ├── fix-issue.md
│   │   └── review.md
│   └── agents/
│       └── reviewer.md
│
├── .clinerules/                        # Clineルール
│   ├── 01-coding-standards.md
│   ├── 02-project-structure.md
│   ├── 03-testing.md
│   └── 04-security.md
│
├── .gemini/                            # Gemini CLI設定（グローバルは~/.gemini/）
│   └── settings.json                   # プロジェクト固有設定がある場合
│
├── .kiro/
│   ├── steering/                       # Kiro Steering Files
│   │   ├── product.md
│   │   ├── tech.md
│   │   └── structure.md
│   ├── specs/                          # 仕様駆動開発
│   │   ├── requirements.md
│   │   ├── design.md
│   │   └── tasks.md
│   └── hooks/                          # Agent Hooks
│       └── test-update.md
│
├── .mcp.json                           # Claude Code MCP設定（プロジェクト）
│
├── specs/                              # 汎用仕様ディレクトリ（非Kiro環境用）
│   ├── requirements/
│   ├── design/
│   └── tasks/
│
├── memory-bank/                        # Cline Memory Bank（手法として運用）
│   ├── projectbrief.md
│   ├── productContext.md
│   ├── systemPatterns.md
│   ├── techContext.md
│   ├── activeContext.md
│   └── progress.md
│
├── workflows/                          # Cline Workflows
│   └── deploy.md
│
└── docs/
    ├── rules/                          # 共通ルールドキュメント
    └── handover/                       # 引継ぎドキュメント
```

---

## 10. コンテキストファイル同期戦略

### 10.1 シンボリックリンク方式

AGENTS.md、CLAUDE.md、GEMINI.mdの共通部分を同期:

```bash
# 共有コンテンツファイル作成
mkdir -p .ai-context
touch .ai-context/shared-context.md

# シンボリックリンク作成
ln -s .ai-context/shared-context.md AGENTS.md
ln -s .ai-context/shared-context.md CLAUDE.md
ln -s .ai-context/shared-context.md GEMINI.md
```

### 10.2 @import方式（Claude Code/Gemini CLI）

```markdown
# CLAUDE.md
@./shared/coding-standards.md
@./shared/project-context.md

# Claude Code固有の指示
## Available MCP Servers
- zc-knowledge: Technical documentation search
```

---

## 11. 仕様駆動開発（Spec-Driven Development）

### 11.1 Kiro互換仕様フォーマット

**specs/requirements/FR-001-xxx.md:**
```markdown
# FR-001: {機能名}

## User Story
As a {役割}, I want to {目的}, so that {理由}.

## Acceptance Criteria (EARS形式)
1. WHEN {条件} THEN the system SHALL {動作}
2. GIVEN {前提} WHEN {アクション} THEN {結果}

## Priority
High / Medium / Low

## Dependencies
- FR-002
```

**specs/design/architecture.md:**
```markdown
# System Architecture

## Overview
{アーキテクチャ概要}

## Components
```mermaid
graph TD
    A[Client] --> B[API Gateway]
    B --> C[Service A]
    B --> D[Service B]
```

## Technology Stack
- Frontend: {技術}
- Backend: {技術}
- Database: {技術}
```

**specs/tasks/TASK-001-xxx.md:**
```markdown
# TASK-001: {タスク名}

## Status
[ ] Not Started / [x] In Progress / [x] Done

## Related Requirements
- FR-001

## Implementation Steps
1. [ ] Step 1
2. [ ] Step 2

## Output Files
- `src/path/to/file.ts`

## AI Agent Assignment
- Primary: Cline
- Backup: Claude Code
```

---

## 12. バージョン管理ガイドライン

### 12.1 Git追跡対象

| ファイル/ディレクトリ | Git管理 | 理由 |
|---------------------|---------|------|
| `AGENTS.md` | **追跡** | チーム共有 |
| `CLAUDE.md` | **追跡** | チーム共有 |
| `GEMINI.md` | **追跡** | チーム共有 |
| `.github/copilot-instructions.md` | **追跡** | チーム共有 |
| `.github/instructions/` | **追跡** | チーム共有 |
| `.clinerules/` | **追跡** | チーム共有 |
| `.kiro/steering/` | **追跡** | チーム共有 |
| `.kiro/specs/` | **追跡** | チーム共有 |
| `.claude/settings.json` | **追跡** | チーム共有 |
| `.mcp.json` | **追跡** | チーム共有 |
| `.claude/settings.local.json` | 除外 | 個人設定 |
| `~/.claude/` | 除外 | グローバル |
| `~/.codex/config.toml` | 除外 | グローバル/APIキー含む可能性 |
| `~/.gemini/settings.json` | 除外 | グローバル |

### 12.2 .gitignore推奨設定

```gitignore
# AI Agent Personal Settings
.claude/settings.local.json
.claude/CLAUDE.local.md

# Global configs (in home directory, not project)
# These are listed for documentation; they're not in project

# Cline local overrides
.clinerules.local

# Memory Bank (optional - may want to track)
# memory-bank/

# API Keys and Secrets
.env
.env.*
```

---

## 13. セキュリティポリシー

### 13.1 データ機密度判定

| 機密度 | 対象データ | 推奨AIエージェント |
|--------|-----------|------------------|
| **高（送信禁止）** | 設計書、顧客情報、プロダクションコード | Ollama（ローカルLLM） |
| **中（注意して送信）** | 一般技術相談、サンプルコード | Copilot/Claude/Gemini |
| **低（自由に送信）** | 公開ドキュメント、OSS調査 | 任意 |

### 13.2 コンテキストファイルでのセキュリティ指示

**全ファイル共通で記載推奨:**
```markdown
## Security Policy
- Never log sensitive data (passwords, API keys, PII)
- Do not include actual credentials in code examples
- Use environment variables for configuration
- Sanitize all user inputs before processing
- Follow OWASP security guidelines
```

---

## 14. 初期化スクリプト

### 14.1 setup-ai-context.sh

```bash
#!/bin/bash
# AIエージェントコンテキストファイル初期化スクリプト v3.1

PROJECT_ROOT="${1:-.}"
PROJECT_NAME="${2:-my-project}"

echo "=== AIエージェントコンテキストファイル初期化 v3.1 ==="

# ディレクトリ作成
mkdir -p "$PROJECT_ROOT/.github/instructions"
mkdir -p "$PROJECT_ROOT/.github/chatmodes"
mkdir -p "$PROJECT_ROOT/.github/agents"
mkdir -p "$PROJECT_ROOT/.claude/commands"
mkdir -p "$PROJECT_ROOT/.claude/agents"
mkdir -p "$PROJECT_ROOT/.clinerules"
mkdir -p "$PROJECT_ROOT/.kiro/steering"
mkdir -p "$PROJECT_ROOT/.kiro/specs"
mkdir -p "$PROJECT_ROOT/.kiro/hooks"
mkdir -p "$PROJECT_ROOT/specs/requirements"
mkdir -p "$PROJECT_ROOT/specs/design"
mkdir -p "$PROJECT_ROOT/specs/tasks"
mkdir -p "$PROJECT_ROOT/memory-bank"
mkdir -p "$PROJECT_ROOT/workflows"

# AGENTS.md作成（業界標準）
cat > "$PROJECT_ROOT/AGENTS.md" << EOF
# $PROJECT_NAME - Agent Instructions

## Project Overview
- **Name:** $PROJECT_NAME
- **Language:** Python, TypeScript
- **Repository:** Gitea (local)

## Dev Environment Tips
- Use \`npm run build\` to build the project
- Use \`npm test\` to run tests
- Use \`npm run lint\` to lint code

## Testing Instructions
- Run tests before committing
- Maintain minimum 80% coverage

## Security Policy
- No credentials in code
- Use environment variables
- Follow OWASP guidelines
EOF

# CLAUDE.md作成
cat > "$PROJECT_ROOT/CLAUDE.md" << EOF
# $PROJECT_NAME - Claude Code Context

## Bash Commands
- npm run build: Build the project
- npm test: Run tests
- npm run lint: Lint code

## Code Style
- Use ES modules (import/export)
- Prefer async/await over callbacks
- Type hints required for Python

## Workflow
- Typecheck after making changes
- Run single tests for performance
- Commit frequently with meaningful messages

## Available MCP Servers
- zc-knowledge: Technical documentation search
EOF

# GEMINI.md作成
cat > "$PROJECT_ROOT/GEMINI.md" << EOF
# $PROJECT_NAME - Gemini CLI Context

## General Instructions
- Follow existing coding patterns
- Document all public APIs
- Prefer functional programming paradigms

## Coding Style
- Use 2 spaces for indentation
- Consistent naming conventions
EOF

# .github/copilot-instructions.md作成
cat > "$PROJECT_ROOT/.github/copilot-instructions.md" << EOF
# GitHub Copilot Custom Instructions

## Project Context
$PROJECT_NAME - AI-assisted development project

## Technologies
- Python 3.11+, TypeScript/Node.js
- FastMCP for MCP servers

## Coding Conventions
- Python: PEP 8, type hints required
- TypeScript: strict mode enabled
EOF

# .clinerules/01-coding-standards.md作成
cat > "$PROJECT_ROOT/.clinerules/01-coding-standards.md" << EOF
# Coding Standards

## Documentation
- Update docs when modifying features
- Keep README.md in sync

## Code Style
- Prefer composition over inheritance
- Use repository pattern for data access

## Testing
- Unit tests for business logic
- Integration tests for API endpoints
EOF

# .kiro/steering/product.md作成
cat > "$PROJECT_ROOT/.kiro/steering/product.md" << EOF
---
inclusion: "always"
---

# Product Overview

## Vision
$PROJECT_NAME aims to provide...

## Target Users
- Developers
- Engineers

## Key Features
- Feature 1
- Feature 2
EOF

# .kiro/steering/tech.md作成
cat > "$PROJECT_ROOT/.kiro/steering/tech.md" << EOF
---
inclusion: "always"
---

# Technology Stack

## Frontend
- React with TypeScript

## Backend
- Python with FastAPI

## Database
- PostgreSQL
EOF

# .claude/settings.json作成
cat > "$PROJECT_ROOT/.claude/settings.json" << EOF
{
  "permissions": {
    "allow": ["Read", "Write(./src/**)", "Bash(npm:*)"],
    "deny": ["Read(./.env*)", "Write(./production.*)"]
  }
}
EOF

# .mcp.json作成
cat > "$PROJECT_ROOT/.mcp.json" << EOF
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "./docs"]
    }
  }
}
EOF

# memory-bank/（Cline Memory Bank）作成
cat > "$PROJECT_ROOT/memory-bank/projectbrief.md" << EOF
# Project Brief: $PROJECT_NAME

## Overview
{プロジェクト概要}

## Goals
- Goal 1
- Goal 2

## Constraints
- Constraint 1
- Constraint 2
EOF

cat > "$PROJECT_ROOT/memory-bank/productContext.md" << EOF
# Product Context: $PROJECT_NAME

## Why this project exists
{背景/解決したい課題}

## How it should work
{期待する挙動/UX}
EOF

cat > "$PROJECT_ROOT/memory-bank/systemPatterns.md" << EOF
# System Patterns

## Architecture
{アーキテクチャ}

## Key decisions
{技術判断}
EOF

cat > "$PROJECT_ROOT/memory-bank/techContext.md" << EOF
# Tech Context

## Stack
{技術スタック}

## Constraints
{制約}
EOF

cat > "$PROJECT_ROOT/memory-bank/activeContext.md" << EOF
# Active Context

## Current focus
{現在の焦点}

## Next steps
{次にやること}
EOF

cat > "$PROJECT_ROOT/memory-bank/progress.md" << EOF
# Progress

## What works
{動作確認済み}

## What's left
{残タスク}
EOF

echo "=== 初期化完了 ==="
echo ""
echo "作成されたファイル:"
find "$PROJECT_ROOT" -name "*.md" -o -name "*.json" | grep -E "(AGENTS|CLAUDE|GEMINI|copilot|clinerules|kiro|mcp)" | head -20
echo ""
echo "次のステップ:"
echo "  1. AGENTS.md, CLAUDE.md, GEMINI.md のプロジェクト情報を更新"
echo "  2. .clinerules/ にプロジェクト固有ルールを追加"
echo "  3. .kiro/specs/ に仕様ファイルを配置"
echo "  4. .mcp.json にMCPサーバー設定を追加"
```

---

## 15. 参照リンク

### 15.1 公式ドキュメント

| サービス | ドキュメントURL |
|---------|----------------|
| **Claude Code** | https://code.claude.com/docs/en/settings |
| Claude Code CLAUDE.md | https://claude.com/blog/using-claude-md-files |
| Claude Code Best Practices | https://www.anthropic.com/engineering/claude-code-best-practices |
| **GitHub Copilot** | https://docs.github.com/copilot/customizing-copilot |
| Copilot AGENTS.md | https://github.blog/changelog/2025-08-28-copilot-coding-agent-now-supports-agents-md-custom-instructions/ |
| **Cline** | https://docs.cline.bot/features/cline-rules |
| Cline Memory Bank | https://docs.cline.bot/prompting/cline-memory-bank |
| Cline GitHub | https://github.com/cline/cline |
| **Gemini CLI** | https://google-gemini.github.io/gemini-cli/docs/get-started/configuration.html |
| Gemini CLI Memory Import | https://google-gemini.github.io/gemini-cli/docs/core/memport.html |
| **OpenAI Codex CLI** | https://developers.openai.com/codex/guides/agents-md/ |
| Codex CLI Reference | https://developers.openai.com/codex/cli/reference |
| Codex MCP | https://developers.openai.com/codex/mcp |
| Codex Security | https://developers.openai.com/codex/security |
| Codex Configuration | https://developers.openai.com/codex/local-config |
| **AWS Kiro** | https://kiro.dev/docs/ |
| Kiro Steering | https://kiro.dev/docs/steering/ |
| Kiro Specs | https://kiro.dev/docs/specs/ |
| **AGENTS.md Standard** | https://agents.md |

### 15.2 コミュニティリソース

| リソース | URL |
|---------|-----|
| Awesome Claude Code | https://github.com/hesreallyhim/awesome-claude-code |
| Cline Prompts Repo | https://github.com/cline/prompts |
| Awesome Copilot | https://github.com/github/awesome-copilot |
| Claude Code Settings | https://github.com/feiskyer/claude-code-settings |

---

## 16. 変更履歴詳細

### v3.1での主要変更（2025-12-18）

1. **Cline仕様の大幅拡充**
   - .clinerules/ディレクトリ形式の詳細説明追加
   - テーマ別ルールファイル（.clinerules-{theme}.md）の説明追加
   - Memory Bank システムの説明追加
   - v3.13 UIからのルール管理機能追加
   - Workflows機能への言及追加

2. **GitHub Copilot仕様の拡張**
   - AGENTS.md優先度の明確化（最高優先度）
   - カスタムエージェント（.github/agents/）の説明追加
   - excludeAgent プロパティの説明追加
   - CLAUDE.md/GEMINI.md互換性の明記

3. **Claude Code仕様の詳細化**
   - .claude/agents/ サブエージェント機能追加
   - hooks設定の詳細化
   - カスタムコマンドの$ARGUMENTS構文説明追加

4. **OpenAI Codex CLI仕様の拡充**
   - config.toml詳細設定追加
   - /init コマンドによるAGENTS.md自動生成
   - サンドボックス設定の詳細化

5. **AWS Kiro仕様の拡充**
  - inclusion（always/fileMatch/manual）の詳細説明
   - Agent Hooksの説明追加
   - Property-based testing への言及

6. **統合ディレクトリ構造の更新**
  - memory-bank/、workflows/ の追加
   - .github/agents/ の追加
   - より実践的な構成への改訂

7. **初期化スクリプトの改善**
   - 全エージェント対応ファイルの自動生成
  - memory-bank/ の初期化追加

---

*本ドキュメントは2025年12月18日時点の公式ドキュメント調査に基づいています。各AIエージェントサービスは頻繁に更新されるため、最新情報は公式ドキュメントを参照してください。*
