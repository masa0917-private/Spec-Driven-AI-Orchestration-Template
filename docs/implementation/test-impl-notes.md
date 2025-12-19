# Phase 4 テストソフトウェア実装メモ

**作成日:** 2025-12-12  
**対象:** zc-knowledge MCPサーバー テスト実装

---

## 1. 実装概要

### 1.1 作成ファイル一覧

| ファイル | 種別 | 説明 |
|---------|------|------|
| tests/conftest.py | フィクスチャ | pytest共通フィクスチャ定義 |
| tests/unit/test_search_knowledge.py | 単体テスト | search_knowledgeツールテスト |
| tests/unit/test_list_projects.py | 単体テスト | list_projectsツールテスト |
| tests/unit/test_get_rule.py | 単体テスト | get_ruleツールテスト |
| tests/unit/test_search_plc_docs.py | 単体テスト | search_plc_docsツールテスト |
| tests/integration/test_mcp_integration.py | 統合テスト | MCP統合テスト |
| pytest.ini | 設定 | pytest設定 |
| requirements-test.txt | 依存関係 | テスト用パッケージ |

### 1.2 テストケース数

| カテゴリ | テストクラス数 | テストケース数 |
|---------|--------------|--------------|
| search_knowledge | 4 | 14 |
| list_projects | 3 | 9 |
| get_rule | 3 | 9 |
| search_plc_docs | 4 | 11 |
| 統合テスト | 4 | 9 |
| **合計** | **18** | **52** |

---

## 2. テストフィクスチャ設計

### 2.1 セッションスコープフィクスチャ

`test_knowledge_hub`フィクスチャは、セッションスコープで一度だけ作成される
テスト用knowledge-hubディレクトリを提供します。

**作成されるディレクトリ構造:**
```
{tmp_path}/knowledge-hub/
├── public/test/
│   ├── test-doc-1.md      # 基本検索テスト用
│   ├── test-doc-2.md      # 日本語検索テスト用
│   └── masking-test.md    # マスキングテスト用
├── private/test/
│   └── confidential.md    # アクセス制御テスト用
├── rules/
│   ├── test-rule.md       # 基本RULE取得テスト用
│   └── ai-orchestration-rule.md  # 実形式RULEテスト用
├── plc-docs/zuiko/
│   ├── mitsubishi/iQ-R/slmp-guide.md
│   ├── siemens/S7-1500/
│   ├── rockwell/CompactLogix/
│   └── keyence/KV-8000/
├── chatgpt-projects/
│   ├── test-project/README.md
│   └── plc-logging/README.md
└── config/
    └── masking-rules.json
```

### 2.2 派生フィクスチャ

| フィクスチャ名 | 提供パス |
|---------------|---------|
| knowledge_hub | セッションフィクスチャのエイリアス |
| public_dir | knowledge_hub/public |
| private_dir | knowledge_hub/private |
| rules_dir | knowledge_hub/rules |
| plc_docs_dir | knowledge_hub/plc-docs/zuiko |
| chatgpt_projects_dir | knowledge_hub/chatgpt-projects |
| masking_rules_path | knowledge_hub/config/masking-rules.json |
| empty_dir | 空のディレクトリ（各テスト用） |
| nonexistent_dir | 存在しないパス |

---

## 3. テスト仕様との対応

### 3.1 単体テスト対応表

| テスト仕様ID | 実装テスト | 状態 |
|-------------|-----------|------|
| UT-1.1.1 | test_search_public_basic | 実装済み |
| UT-1.1.2 | test_search_with_private | 実装済み |
| UT-1.1.3 | test_search_max_results | 実装済み |
| UT-1.1.4 | test_search_empty_query | 実装済み |
| UT-1.1.5 | test_search_no_results | 実装済み |
| UT-1.1.6 | test_search_masking_company_name | 実装済み |
| UT-1.2.1 | test_list_projects_basic | 実装済み |
| UT-1.2.2 | test_list_projects_readme_extraction | 実装済み |
| UT-1.2.3 | test_list_projects_no_readme | 実装済み |
| UT-1.3.1 | test_get_rule_basic | 実装済み |
| UT-1.3.2 | test_get_rule_no_extension | 実装済み |
| UT-1.3.3 | test_get_rule_not_found | 実装済み |
| UT-1.3.4 | test_get_rule_empty_name | 実装済み |
| UT-1.4.1 | test_search_plc_mitsubishi_list | 実装済み |
| UT-1.4.2 | test_search_plc_with_series | 実装済み |
| UT-1.4.4 | test_search_plc_invalid_manufacturer | 実装済み |
| UT-1.4.5 | test_search_plc_invalid_series | 実装済み |

### 3.2 統合テスト対応表

| テスト仕様ID | 実装テスト | 状態 |
|-------------|-----------|------|
| IT-2.1.1 | test_mcp_server_module_import | 実装済み |
| IT-2.1.2 | test_mcp_tools_available | 実装済み |
| IT-2.2.1 | test_workflow_search_to_rule | 実装済み |
| IT-2.2.2 | test_workflow_list_to_search | 実装済み |

### 3.3 未実装テスト

| テスト仕様ID | 理由 |
|-------------|------|
| UT-1.4.3 (topic未指定一覧) | 基本機能テストでカバー |
| PT-3.x.x (パフォーマンス) | 実環境でのテスト推奨 |
| ST-3.2.4 (監査ログ) | ログファイル依存のため実環境テスト推奨 |

---

## 4. テスト実行方法

### 4.1 依存関係インストール

```powershell
cd C:\Users\m-kitaoka\Documents\Project\mcp\server\zc-knowledge
.\.venv\Scripts\Activate.ps1  # 仮想環境有効化
pip install -r requirements-test.txt
```

### 4.2 テスト実行

```powershell
# 全テスト実行
pytest -v

# 単体テストのみ
pytest tests/unit/ -v

# 統合テストのみ
pytest tests/integration/ -v -m integration

# カバレッジ付き
pytest --cov=tools --cov-report=html

# 特定ツールのテスト
pytest tests/unit/test_search_knowledge.py -v

# 失敗したテストのみ再実行
pytest --lf -v
```

### 4.3 カバレッジレポート確認

```powershell
# HTMLレポート生成
pytest --cov=tools --cov-report=html

# レポート確認
start htmlcov\index.html
```

---

## 5. 設計判断

### 5.1 フィクスチャ設計

**判断:** セッションスコープでテストディレクトリを一度だけ作成
**理由:** 
- テスト実行時間の短縮
- ファイルシステム操作の最小化
- テスト間の独立性は十分に確保（読み取り専用テスト）

### 5.2 モジュールインポート方式

**判断:** sys.pathに直接追加してツールモジュールをインポート
**理由:**
- テスト実行環境の柔軟性確保
- 仮想環境外からのテスト実行サポート
- パッケージインストール不要

### 5.3 マスキングテスト

**判断:** conftest.pyでテスト用masking-rules.jsonを動的生成
**理由:**
- テスト環境の自己完結性
- 本番マスキングルールとの分離
- テストケースの明確化

---

## 6. 今後の課題

### 6.1 追加テスト候補

| テスト種別 | 内容 | 優先度 |
|-----------|------|--------|
| パフォーマンステスト | 1,000ファイル検索性能 | 中 |
| メモリテスト | メモリ使用量4GB未満確認 | 低 |
| 監査ログテスト | ログ記録の確認 | 中 |
| PDF検索テスト | PDFインデックス生成・検索 | 中 |

### 6.2 CI/CD統合

- GitHub Actions / Gitea Actions でのテスト自動実行
- カバレッジレポートの自動生成
- テスト結果のバッジ表示

---

## 変更履歴

| 版 | 日付 | 変更者 | 内容 |
|---|------|--------|------|
| 1.0 | 2025-12-12 | Claude | 初版作成 |

---

*本ドキュメントはPhase 4テスト実装の記録です。*
