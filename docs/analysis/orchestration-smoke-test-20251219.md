# 仕様駆動AIエージェント・オーケストレーション環境 スモークテスト（2025-12-19）

## 対象
- doc-search-server-py（MCP stdio）
- zc-knowledge（MCP stdio / 開発版）
- Docker compose（doc-search-py コンテナ）

## 実行コマンド

### 1) ドキュメント整合チェック（再現用）
- VS Code Task: `Docs: Replay 2025-12-18`

期待: `PASS: all required markers found.`

### 2) MCP stdio スモークテスト
```bash
./.venv-doc-search/bin/python scripts/smoke_test_mcp_stdio.py
```

期待（要点）:
- doc-search-server-py:
  - `list_tools` に `echo`, `search_docs`
  - `echo("hello")` が `echo: hello` を返す
  - `search_docs("MCP")` が docs 配下の複数ファイルを返す
- zc-knowledge:
  - `list_tools` に `search_knowledge_tool`, `list_projects_tool`, `get_rule_tool`, `search_plc_docs_tool`
  - `list_projects_tool` で `sample-project` が出る
  - `get_rule_tool("ai-orchestration-rule")` が RULE 本文を返す
  - `search_knowledge_tool("SLMP")` がサンプル/ルールをヒットする

### 3) Docker（任意）
- VS Code Task: `Docker: Up`
- VS Code Task: `Docker: PS`

期待: `mcp-doc-search-py` が `healthy`。

## 依存/注意
- `zc-knowledge` は `fastmcp` を使用するため、`.venv-doc-search` に `fastmcp` を追加インストールしている。
- `rg` (ripgrep) が未導入の場合、検索は Python フォールバックで動作（ログに警告が出るが致命ではない）。

## ローカルテスト用データ
- `knowledge-hub/` は Linux/WSL での実運用スモークテスト用の最小構成。
- `knowledge-hub/rules` は `docs/rules` へのシンボリックリンク。
