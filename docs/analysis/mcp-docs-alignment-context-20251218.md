# MCP ドキュメント整合性作業コンテキスト（2025-12-18）

## 目的
MCP ディレクトリ配下の各種ドキュメント（設計資料、rules 配下、README 等）について、相互の主張・用語・参照関係・確定事項が矛盾しない状態に整合させる。

- 一次ソース（公式 docs / 実装 / 仕様書本文）で裏取りできた事項は、断定の強さを適切に保ちつつ横串で揃える。
- 未確定の事項は「要確認」として残し、断定を増やさない。

## 最重要制約（今回の作業ポリシー）
- Markdown 整形（markdownlint 警告を消す目的の変更）は **一切しない**。
  - 例: 表の整形、空行追加、箇条書き整形、タブ→スペース、行幅調整、コードフェンス言語指定追加、見出しレベルの調整、などは目的外。
- 変更は **内容のみ**、かつ **最小差分**。
- 本件と無関係な仕様追記・構成変更・“便利改善”はしない。

## 背景（本日確定した結論：一次ソース裏取り済み）
以下2点は「要確認」ではなく **OK 確定**（一次ソース docs + 実装で裏取り済み）。

### 1) Cline 互換ルール（Cursor/Windsurf）
- 読み込み対象（トグルで有効/無効）
  - `.cursorrules`（workspace root, 単一ファイル）
  - `.cursor/rules/`（workspace 配下ディレクトリ、`.mdc`）
  - `.windsurfrules`（workspace root, 単一ファイル）
- 一次ソース
  - docs: https://github.com/cline/cline/blob/main/docs/enterprise-solutions/configuration/infrastructure-configuration/rules.mdx#L126-L143
  - code: https://github.com/cline/cline/blob/main/src/core/context/instructions/user-instructions/external-rules.ts#L62-L159

### 2) Cline MCP設定
- MCP サーバー設定は `cline_mcp_settings.json`（VS Code 拡張の `globalStorage/<extension-id>/settings/` 配下）で管理され、UI（Configure MCP Servers）から編集される。
- OAuth 等の機密は VS Code Secret Storage（JSON には保存しない）。
- 一次ソース
  - docs: https://github.com/cline/cline/blob/main/docs/mcp/configuring-mcp-servers.mdx
  - docs: https://github.com/cline/cline/blob/main/docs/mcp/mcp-marketplace.mdx
  - code: https://github.com/cline/cline/blob/main/src/services/mcp/McpHub.ts
  - code: https://github.com/cline/cline/blob/main/src/services/mcp/McpOAuthManager.ts

## 反映状況（ローカルの現状）
- 仕様書本文（AIエージェントコンテキストファイル仕様書 v3.1）
  - §4.5 に Cline 互換ルール（Cursor/Windsurf）を明記
  - §4.8 に Cline MCP 設定（cline_mcp_settings.json / globalStorage / Secret Storage）を明記
- 検証マトリクス
  - 「Cline 互換ファイル（Cursor/Windsurf）」行: 判定 OK、一次ソース URL 明示
  - 「Cline MCP設定」行: 判定 OK、一次ソース URL 明示
  - 仕様書の主張欄も本文と一致するよう最小修正済み（`.cursor/rules/` と Secret Storage を明記）

## 対象ドキュメント（整合チェック対象）
このリポジトリでは、同じ事実が複数文書に分散しているため、以下を“参照元→派生”の関係で整理し、矛盾をなくす。

- ルート
  - README.md
  - ai-agent-context-specification-v3.1.md
- docs/
  - 00_overview.md
  - mcp_plan.md
  - mcp-operations.md
  - zc-architecture-overview.md
  - requirements/*
  - architecture/*
  - api/*
  - analysis/*（検証マトリクス含む）
  - rules/*（運用・ルール類）
  - templates/*（作業テンプレ）

## 整合性の観点（チェックリスト）
### A. 断定の整合
- 一次ソースがある断定は、対象文書間で内容が一致していること。
- 一次ソースが無い断定は増やさない（必要なら「要確認」「推奨」等に弱める）。

### B. 用語・ファイル名・パス表現
- ファイル名（例: cline_mcp_settings.json）やディレクトリ（例: globalStorage/<extension-id>/settings/）の表記が文書間で揺れていないこと。
- “スコープ”や“保存先”の語が混線していないこと（project/local/global/managed 等）。

### C. 参照関係
- README は詳細仕様の“断定”を持たず、詳細は本文/設計資料へ誘導する。
- 設計資料は、運用ルール（rules/）・仕様書本文と矛盾しない。
- 検証マトリクスは「断定の根拠」を担い、本文の断定と一致する。

### D. 変更の最小化
- 整合のために必要な箇所だけを直す。
- 表現の差異（言い回し）で意味が変わらないなら、無理に統一しない。

## 推奨手順（このコンテキストを使って作業する場合）
1. 対象文書から「断定」文（〜である、必須、保存される、読む、優先する等）を抽出して一覧化
2. “一次ソースあり/なし”を分類
3. 一次ソースありの項目は、本文・マトリクス・README・rules の記述が矛盾しないように **内容のみ** 最小修正
4. 一次ソースなしの項目は、断定を弱めるか「要確認」に揃える（ただし既存方針と矛盾しない範囲）
5. 最後に「変更した箇所」「未確定で残した箇所」を短くまとめる

## 受け入れ条件（完了定義）
- 少なくとも本日確定した 2 論点（Cline 互換ルール / Cline MCP設定）について、README・設計資料・rules・仕様書本文・検証マトリクスの主張が矛盾しない。
- 検証マトリクスの該当行は判定 OK のまま、一次ソース URL が明示されている。
- Markdown 整形目的の修正が入っていない。
