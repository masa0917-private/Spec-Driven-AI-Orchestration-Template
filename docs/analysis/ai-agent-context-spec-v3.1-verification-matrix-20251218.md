# AIエージェントコンテキストファイル仕様書 v3.1 検証マトリクス（2025-12-18）

このファイルは、[ai-agent-context-specification-v3.1.md](../../ai-agent-context-specification-v3.1.md) の“断定”記述を一次ソースで裏取りし、**OK / 要修正 / 要確認**を整理する。

## 対象と一次ソース

- Claude Code: <https://code.claude.com/docs/en/settings> , <https://code.claude.com/docs/en/mcp>
- Kiro: <https://kiro.dev/docs/steering/>
- 参考（AGENTS.md一般仕様）: <https://agents.md/>
- Cline:
	- Rules: <https://docs.cline.bot/features/cline-rules>
	- Memory Bank: <https://docs.cline.bot/prompting/cline-memory-bank>
- Gemini CLI:
	- Configuration: <https://google-gemini.github.io/gemini-cli/docs/get-started/configuration.html>
	- Memory Import Processor: <https://google-gemini.github.io/gemini-cli/docs/core/memport.html>
- OpenAI Codex CLI:
	- AGENTS.md: <https://developers.openai.com/codex/guides/agents-md>
	- CLI reference: <https://developers.openai.com/codex/cli/reference>
	- Security: <https://developers.openai.com/codex/security>
	- MCP: <https://developers.openai.com/codex/mcp>
- GitHub Copilot:
	- Repository custom instructions: <https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions>
	- Organization custom instructions: <https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-organization-instructions>

---

## 判定表

| 対象 | 仕様書の主張（v3.1） | 判定 | 一次ソース（要点） | 修正方針（仕様書側の表現） |
|---|---|---|---|---|
| Claude Code 設定優先度 | `.claude/settings.json` と `settings.local.json` 等の階層（ファイル名/場所） | OK | Claude Code settings 公式に **Settings precedence** が明記：Managed(リモート) > managed-settings.json > CLI args > `.claude/settings.local.json` > `.claude/settings.json` > `~/.claude/settings.json` | v3.1本文に優先度リストを追記し、`.claude/settings.local.json` を明示した。 |
| Claude Code MCP 設定 | `.mcp.json` が project scope（共有）のMCPサーバー設定で、user/local は `~/.claude.json`、enterprise は managed-mcp.json | OK | Claude Code MCP 公式に scope と保存先が明記：project scope は **`.mcp.json`**、user/local は **`~/.claude.json`**（mcpServers）、enterprise は **managed-mcp.json**。同名競合時の優先度も明記（local→project→user） | 本文に保存先・スコープ・優先度を追記して整合を取った。 |
| Kiro steering 置き場 | `.kiro/steering/` と `~/.kiro/steering/` | OK | Kiro steering 公式：workspace は **`.kiro/steering/`**、global は **`~/.kiro/steering/`**。競合時は workspace 優先 | 断定維持。必要なら「workspace が global を上書き」を明記。 |
| Kiro steering frontmatter | `inclusion_mode` / `file_patterns` | OK | Kiro steering 公式：frontmatter は **`inclusion`**（always/fileMatch/manual）と **`fileMatchPattern`**（fileMatch時） | v3.1本文のキー名を公式に合わせて置換済み。 |
| Kiro の AGENTS.md | `~/.kiro/steering/AGENTS.md` と workspace root `AGENTS.md` を読む | OK | Kiro steering 公式：AGENTS.md は **`~/.kiro/steering/`** または **workspace root** に置ける。AGENTS.md は **inclusion modes非対応で常に含まれる** | v3.1本文に「常に含まれる」「inclusion modesの対象外」を追記済み。 |
| “必須”表現（Kiro） | `.kiro/steering/` / `.kiro/specs/` を **必須** | OK | 公式は“機能”として説明（foundation files は生成でき、デフォルトで含まれる）。プロジェクト運用上の必須性は組織方針次第 | v3.1本文の必須度を **推奨（Kiro利用時の標準）** に弱めた。 |
| Cline グローバルルール置き場 | OS別にグローバルルールディレクトリを記載（Linux/WSLは `~/Documents/Cline/Rules` が基本、環境により `~/Cline/Rules` の可能性） | OK | Cline Rules 公式：Windows は `Documents\\Cline\\Rules`、macOS は `~/Documents/Cline/Rules`。Linux/WSL も通常 `~/Documents/Cline/Rules` だが環境により `~/Cline/Rules` に落ちる場合あり | 本文の表記を OS別に修正し、Linux/WSL のフォールバック可能性も注記した。 |
| Cline `.clinerules` / `.clinerules/` | `.clinerules`単一 or `.clinerules/`フォルダを利用でき、フォルダ方式はMarkdownを自動結合 | OK | Cline Rules 公式：`.clinerules`（単一ファイル）と `.clinerules/`（中のMarkdownを自動結合）が記載されている。ファイル名の数値プレフィックスは任意 | 断定維持。ただし `.clinerules` と `.clinerules/` の優先関係は仕様書では断定しない方針を維持。 |
| Cline AGENTS.md フォールバック | `AGENTS.md` は workspace root にある場合のフォールバックとして検出される | OK | Cline Rules 公式：`AGENTS.md` は **workspace root** で fallback として自動検出される、と明記 | 本文を workspace root に限定して修正し、サブディレクトリ探索は断定しない表現にした。 |
| Cline 互換ファイル（Cursor/Windsurf） | `.cursorrules` / `.cursor/rules/` / `.windsurfrules` を読む | OK | Cline一次ソース（Rules）に互換フォーマットが明記：`.cursorrules`（workspace root）/ `.cursor/rules/`（`.mdc`）/ `.windsurfrules`（workspace root）。実装も `getLocalCursorRules` / `getLocalWindsurfRules` で読み込みが確認できる。<https://github.com/cline/cline/blob/main/docs/enterprise-solutions/configuration/infrastructure-configuration/rules.mdx#L126-L143> <https://github.com/cline/cline/blob/main/src/core/context/instructions/user-instructions/external-rules.ts#L62-L159> | v3.1本文（§4.5）の「要確認」を削除し、互換ファイル対応（`.cursorrules` / `.cursor/rules/` / `.windsurfrules`）を追記した。 |
| Cline Memory Bank | `memory-bank/` にコアファイル6種を置く運用（手法として） | OK | Cline Memory Bank 公式：Memory Bank は手法として説明され、一般的な格納先は `memory-bank/`。コアファイルは `projectbrief.md` / `productContext.md` / `systemPatterns.md` / `techContext.md` / `activeContext.md` / `progress.md` | 本文のディレクトリ名・ファイル一覧を公式に合わせ、「機能」ではなく「手法」として表現した。 |
| Cline MCP設定 | MCPサーバー設定は `cline_mcp_settings.json`（拡張ストレージ配下）で管理され、UIから編集される（OAuth等の機密は JSONではなく Secret Storage） | OK | Cline一次ソース（MCP docs）で設定ファイル名 `cline_mcp_settings.json` と編集フローが明記。Marketplace docs では VS Code `globalStorage/.../settings/cline_mcp_settings.json` の例が示される。実装でも `getMcpSettingsFilePath()` が設定JSONを作成/監視して読み書きし、OAuth secrets は Secret Storage に保存される。<https://github.com/cline/cline/blob/main/docs/mcp/configuring-mcp-servers.mdx> <https://github.com/cline/cline/blob/main/docs/mcp/mcp-marketplace.mdx> <https://github.com/cline/cline/blob/main/src/services/mcp/McpHub.ts> <https://github.com/cline/cline/blob/main/src/services/mcp/McpOAuthManager.ts> | v3.1本文（§4.8）の「VS Code設定内で管理（要確認）」を改め、`cline_mcp_settings.json`（`globalStorage/<extension-id>/settings/`配下）で管理される旨に最小修正した。 |
| Gemini CLI コンテキスト階層ロード | `~/.gemini/GEMINI.md` → 祖先ディレクトリ → サブディレクトリ | OK | Gemini CLI Configuration 公式：階層ロード順（global → project root/ancestors → sub-directories）が明記され、`/memory show` で最終コンテキストを確認できる | 断定維持（「上書き/補完」は“より具体が後段”程度に表現）。 |
| Gemini CLI `settings.json` キー | `settings.json` の階層キー（`ui.theme` / `context.fileName` / `mcpServers` 等）で例示 | OK | Gemini CLI Configuration 公式：`settings.json` はカテゴリ階層で定義され、`context.fileName` は string/array を受ける | 本文例を階層形式に修正し、不確かな旧キーは削除した。 |
| Gemini CLI import（@path） | `@./file.md` でモジュール化できる | OK | Memory Import Processor 公式：`@` による相対/絶対 import と安全機構（循環検知、深さ制限等）が明記 | 断定維持。 |
| Gemini CLI ignore | `.gitignore` と `.geminiignore` を尊重 | OK | Gemini CLI Configuration 公式：`context.fileFiltering.respectGitIgnore` / `respectGeminiIgnore` があり、探索時に尊重することが明記 | 仕様書本文に `.geminiignore` と尊重設定を追記。 |
| Codex AGENTS.md 探索/優先度 | `~/.codex`（or `CODEX_HOME`）→ repo root→ cwd の順に複数ファイルを連結、`AGENTS.override.md` 優先 | OK | Codex AGENTS.md 公式：global→project→merge order（root down）、各ディレクトリ最大1ファイル、global は最初の非空ファイルのみ、上限 `project_doc_max_bytes`（既定 32KiB） | v3.1本文の優先度表現をこの探索/連結ルールに合わせて整理（表の「低/高」より手続き記述が安全）。 |
| Codex `config.toml`（approval/sandbox） | `approval_policy` / `sandbox_mode` の値を公式の列挙に合わせて記載 | OK | Codex CLI reference / Security 公式：`--ask-for-approval` は `untrusted | on-failure | on-request | never`、`--sandbox` は `read-only | workspace-write | danger-full-access` | 本文の値リストを公式に合わせ、存在しない値を削除した。 |
| Codex MCP 設定キー | `mcp_servers.*` に `command/args/env`、または `url` など | OK | Codex MCP 公式：`[mcp_servers.<name>]` に STDIO（`command/args/env/...`）/HTTP（`url/bearer_token_env_var/...`）が明記。`[features].rmcp_client` で OAuth/streamable HTTP 対応も説明 | v3.1本文のMCP例を公式キーに合わせ、OAuth要件（rmcp_client）などは補足として追記。 |
| Copilot リポジトリ全体指示ファイル | `.github/copilot-instructions.md` が repo-wide instructions | OK | GitHub Docs：repo-wide instructions は `.github/copilot-instructions.md` と明記 | 断定維持。 |
| Copilot パス固有指示ファイル | `.github/instructions/NAME.instructions.md` + frontmatter `applyTo` | OK | GitHub Docs：`.github/instructions` 配下に `.instructions.md`、frontmatter `applyTo`（glob）を必須と明記。複数パターンはカンマ区切り | 断定維持（例の frontmatter を公式に合わせる）。 |
| Copilot `excludeAgent` | `excludeAgent` で code-review / coding-agent を除外できる | OK | GitHub Docs：`excludeAgent` は任意で、値は `"code-review"` または `"coding-agent"`。未指定なら両方で使用される | 断定維持。 |
| Copilot 指示の優先度/併用 | personal > repo > org の優先度だが全て併用される | OK | GitHub Docs：personal が最高優先、次に repo、最後に org。ただし **関連する指示は併用され、すべてが Copilot に提供される** | 仕様書本文に「優先度はあるが併用される」を明記。 |
| Copilot AGENTS.md | repo 内の任意場所に複数置け、**最寄りが優先** | OK | GitHub Docs：`AGENTS.md` は repo 内どこでも可。作業対象ファイルに対してディレクトリツリー上の **nearest** が他の agent instructions より優先 | 断定維持。 |

---

## 反映済み（v3.1最小修正の要点）

- Claude Code: 設定優先度（Managed → managed-settings.json → CLI → `.claude/settings.local.json` → `.claude/settings.json` → `~/.claude/settings.json`）を本文に追記。
- Claude Code: MCP 設定の保存先（project=`.mcp.json` / user=`~/.claude.json` / enterprise=`managed-mcp.json`）と優先度（local→project→user）を追記。
- Kiro: frontmatter キーを `inclusion` / `fileMatchPattern` に修正し、AGENTS.md が inclusion mode の対象外（常に含まれる）である点を追記。
- Cline: グローバルルールの OS別パス（Linux/WSL のフォールバック含む）を修正。
- Cline: AGENTS.md フォールバックを workspace root に限定して修正。
- Cline: 互換ルール（`.cursorrules` / `.cursor/rules/` / `.windsurfrules`）を追記。
- Cline: Memory Bank を手法として明記し、`memory-bank/` とコアファイル6種に修正。
- Cline: MCP設定は `cline_mcp_settings.json`（拡張ストレージ配下）で管理される旨に修正。
- Gemini CLI: `settings.json` の例を階層キー（`ui.theme` / `context.fileName` / `mcpServers`）に合わせて修正し、`.geminiignore` 尊重も追記。
- Codex: `approval_policy` / `sandbox_mode` の値を公式の列挙に合わせて修正。
- Copilot: 指示の優先度（personal→repo→org）と併用される点、および `CLAUDE.md`/`GEMINI.md` を代替として利用できる点を追記。
