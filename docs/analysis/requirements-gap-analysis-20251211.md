# 要件差分分析レポート
> **更新情報（2025-12-19）**
> - 本レポートは v1.0（docs/requirements/zc-knowledge-requirements-v1.md）を前提にした差分分析です。
> - 現行の要件定義は v2.0（docs/requirements/zc-knowledge-requirements-v2.md）として整備済みのため、**本レポートの推奨アクション「v1→v2更新」は完了済み**です。
> - 以降の参照・実装は v2.0 を正として扱ってください。

**作成日:** 2025-12-11  
**分析対象:**
- docs/requirements/zc-knowledge-requirements-v1.md
- docs/00_overview.md
- docs/phase-roadmap.md
- docs/rules/ai-orchestration-rule.md
- AI_Development_Tools_Summary_2025_updated.md（プロジェクト外部参照）

---

## 1. エグゼクティブサマリー

### 1.1 主要発見事項

| 項目 | 状況 | 影響度 |
|------|------|--------|
| 00_overview.md の内容不足 | 3行のみで実態と乖離 | 高 |
| Cline/Gemini CLI導入計画の欠落 | OSS積極活用方針と不整合 | 中 |
| PLCデータロギング要件の未定義 | 00_overview.mdに記載あるが詳細なし | 中 |
| ツール使い分け指針の不足 | ai-orchestration-rule.mdに詳細がない | 低 |

### 1.2 推奨アクション概要

1. **00_overview.md の全面改訂**（優先度：高）
2. **zc-knowledge-requirements-v1.md → v2.0 更新**（優先度：高、※完了済み）
3. **phase-roadmap.md へのCline/Gemini CLI追加**（優先度：中）
4. **ai-orchestration-rule.md のツール詳細化**（優先度：低）

---

## 2. ドキュメント間の整合性分析

### 2.1 00_overview.md と他ドキュメントの乖離

**現行の00_overview.md内容:**
```markdown
# MCP サーバー / PLCデータロギング 調査プロジェクト 概要

## 目的
- PLC 高速データロギング方式の調査
- MCP サーバーによる AI ナレッジ基盤構築
- VSCode + WSL2 + Codex + Claude Code を標準基盤とする
```

**問題点:**

| # | 問題 | 詳細 |
|---|------|------|
| 1 | 「Codex」の記載 | 現行はGitHub Copilot Pro契約中、Codexは使用していない |
| 2 | PLCデータロギング要件の未詳細化 | 概要にあるが要件定義書に詳細なし |
| 3 | Phase構成の欠落 | phase-roadmap.mdで定義された6フェーズが未反映 |
| 4 | 環境条件の欠落 | Gitea運用、OSS方針等が未記載 |
| 5 | 成果物定義の欠落 | 具体的な成果物が不明 |

### 2.2 zc-knowledge-requirements-v1.md の評価

**充足している要件:**

| 要件ID | 内容 | 評価 |
|--------|------|------|
| FR-1 | search_knowledge全文検索 | ✅ 詳細定義済み |
| FR-2 | list_projects一覧取得 | ✅ 詳細定義済み |
| FR-3 | get_rule RULE参照 | ✅ 詳細定義済み |
| FR-4 | search_plc_docs PLC資料検索 | ✅ 詳細定義済み |
| NFR-1 | セキュリティ要件 | ✅ 詳細定義済み |
| NFR-2 | パフォーマンス要件 | ✅ 定義済み |
| NFR-3 | 可用性要件 | ✅ 定義済み |
| NFR-4 | 互換性要件 | ✅ 定義済み |

**不足している要件:**

| # | 不足項目 | 根拠 | 推奨対応 |
|---|---------|------|---------|
| 1 | Cline統合要件 | AI_Development_Tools_Summary推奨 | Phase 4タスクに追加 |
| 2 | Gemini CLI統合要件 | AI_Development_Tools_Summary推奨 | Phase 4タスクに追加 |
| 3 | API仕様（OpenAPI形式） | 業界標準 | 成果物に追加 |
| 4 | CI/CD要件 | 継続的デリバリー | Phase 5検討 |
| 5 | 単体テスト・統合テスト仕様 | 品質保証 | TEST要件に追加 |
| 6 | PLCデータロギング詳細要件 | 00_overview.md記載 | 別要件定義書作成 |

### 2.3 AI_Development_Tools_Summary_2025_updated.md との整合性

**参照ドキュメントの推奨構成（パターン1）:**
- GitHub Copilot Pro + Cline ハイブリッド構成

**現プロジェクトの状況:**

| 推奨項目 | 現状 | ギャップ |
|---------|------|---------|
| GitHub Copilot Pro | ✅ 契約中・活用中 | なし |
| Cline導入 | ❌ 未導入 | **要対応** |
| Gemini CLI導入 | ❌ 未導入 | **要対応** |
| MCP基盤構築 | ✅ Phase 1-3完了 | なし |
| OSS積極活用方針明文化 | ⚠️ 暗黙的 | 文書化推奨 |

**使い分け指針の整合性:**

| タスク | 参照ドキュメント推奨 | ai-orchestration-rule.md | 整合性 |
|--------|-------------------|-------------------------|--------|
| 日常のコード補完 | GitHub Copilot | Copilot Pro（インナーループ） | ✅ |
| 複雑な実装タスク | Cline | Claude Code | ⚠️ Cline未言及 |
| コードレビュー | Copilot Chat | Claude Code | ⚠️ 役割が異なる |
| 外部ツール連携 | Cline（MCP対応） | Claude Code + MCP | ⚠️ Cline未言及 |

---

## 3. 要件の最適化提案

### 3.1 00_overview.md 改訂案

```markdown
# MCP サーバー / AI開発環境 プロジェクト概要

**最終更新:** 2025-12-11  
**プロジェクトID:** mcp-project  
**リポジトリ:** Gitea (zjp-cms-git03.zuiko.co.jp:3000/Kitaoka/mcp-project.git)

---

## 1. プロジェクト目的

### 1.1 主目的
MCP（Model Context Protocol）サーバーを活用したAIナレッジ基盤を構築し、
PLC・組込み開発における知識検索・活用を効率化する。

### 1.2 副次目的
- PLCデータロギング方式の調査・実装基盤構築
- AI開発ツールの統合環境確立
- ChatGPT資産のMCP基盤への移行

---

## 2. 環境条件

| 項目 | 状況 | 備考 |
|------|------|------|
| GitHub Copilot Pro | 契約中 | $10/月、300 Premium Requests/月 |
| リポジトリ管理 | Giteaローカル | GitHubでのリポジトリ管理は行わない |
| OSS方針 | 積極的に活用 | ローカルファースト、プライバシー重視 |

---

## 3. 開発環境構成

### 3.1 標準基盤
- **IDE:** VS Code
- **仮想環境:** WSL2 (Ubuntu 24.04)
- **コンテナ:** Docker / Docker Compose
- **AIアシスタント:** GitHub Copilot Pro + Claude Code + Cline（推奨）

### 3.2 推奨ツール構成
パターン1（推奨）: GitHub Copilot Pro + Cline ハイブリッド構成

---

## 4. フェーズ概要

| Phase | 名称 | 状態 |
|-------|------|------|
| 1 | MCP PoC | ✅ 完了 |
| 2 | VSCode 統合 | ✅ 完了 |
| 3 | Docker 環境整備 | ✅ 完了 |
| 4 | zc-knowledge MCP | 🔄 60%進行中 |
| 4.5 | Cross-Review MCP | 🆕 計画策定完了 |
| 5 | AI Orchestration | ⏸ 将来 |
| 6 | C2C オーケストレーター | ⏸ 延期・保留 |

詳細は docs/phase-roadmap.md を参照。

---

## 5. 主要成果物

- zc-knowledge MCPサーバー（Windows側スタンドアロン）
- doc-search-server-py（WSL2 Docker）
- knowledge-hub（技術資料集約ディレクトリ）
- RULEドキュメント群（AIエージェント指針）

---

## 6. 関連ドキュメント

| ドキュメント | パス |
|-------------|------|
| フェーズロードマップ | docs/phase-roadmap.md |
| 要件定義書 | docs/requirements/zc-knowledge-requirements-v1.md |
| アーキテクチャ | docs/architecture/zc-knowledge-architecture.md |
| AIオーケストレーション方針 | docs/rules/ai-orchestration-rule.md |
| セキュリティポリシー | docs/security-policy.md |
```

### 3.2 zc-knowledge-requirements v2.0 更新項目

**追加すべき要件:**

#### FR-5: Cline統合要件（新規）

```markdown
### FR-5: Cline統合対応

#### FR-5.1: MCP設定の共存
- **ID:** FR-5.1
- **内容:** ClineのMCP設定でzc-knowledgeサーバーが利用可能
- **実装:**
  - ClineのMCP設定UI（Configure MCP Servers）経由（設定は `cline_mcp_settings.json` に保存）
  - stdio方式でzc-knowledgeに接続
- **受け入れ基準:**
  - Clineから4つのMCPツールが呼び出し可能

#### FR-5.2: 複雑タスクの自律実行
- **ID:** FR-5.2
- **内容:** Plan→Review→Run型の自律エージェント動作
- **連携:**
  - search_knowledge結果を基にした実装計画生成
  - get_rule参照による準拠確認
- **受け入れ基準:**
  - RULE準拠の実装タスクがCline経由で完了
```

#### FR-6: Gemini CLI統合要件（新規）

```markdown
### FR-6: Gemini CLI統合対応

#### FR-6.1: FastMCP経由のMCP統合
- **ID:** FR-6.1
- **内容:** Gemini CLIからzc-knowledgeツールが利用可能
- **設定:**
  - ~/.gemini/settings.json でMCPサーバー登録
  - stdio方式でzc-knowledgeに接続
- **受け入れ基準:**
  - gemini-cliから4つのMCPツールが呼び出し可能
```

### 3.3 ai-orchestration-rule.md 更新項目

**追加すべきセクション:**

```markdown
## 7. OSS積極活用方針

### 7-1. 基本方針
GitHub Copilot Pro契約を維持しつつ、OSSツールを積極的に活用する。
ローカルファースト・プライバシー重視のアプローチを採用。

### 7-2. 推奨ツール構成

| カテゴリ | 推奨ツール | 用途 |
|---------|-----------|------|
| コード補完 | GitHub Copilot Pro | 日常的な実装 |
| 自律エージェント | Cline（OSS） | 複雑なタスク自動化 |
| ターミナルエージェント | Gemini CLI（OSS） | CLIベースのAI操作 |
| MCP統合 | FastMCP | MCPサーバー実装 |

### 7-3. ツール使い分けマトリクス

| タスク | 主担当 | 副担当 | 理由 |
|--------|--------|--------|------|
| 日常のコード補完 | Copilot | - | 契約済み、高速 |
| 複雑な実装タスク | Cline | Claude Code | MCP統合、自律実行 |
| 複数ファイル横断レビュー | Claude Code | Cline | 長文コンテキスト |
| ドキュメント生成 | Claude Code | Copilot | 構造化出力 |
| 外部API連携 | Cline | Gemini CLI | MCP対応 |
| ターミナル操作 | Gemini CLI | Cline | CLIネイティブ |
```

---

## 4. 優先アクション計画

### 4.1 即時対応（本セッション）

| # | アクション | 成果物 | 優先度 |
|---|-----------|--------|--------|
| 1 | 本分析レポートの作成 | 本ドキュメント | ✅ 完了 |
| 2 | 00_overview.md改訂 | 改訂版overview | 高 |
| 3 | zc-knowledge-requirements更新方針確定 | 更新計画 | 高 |

### 4.2 短期対応（1週間以内）

| # | アクション | 成果物 | 優先度 |
|---|-----------|--------|--------|
| 4 | zc-knowledge-requirements-v2.0作成 | 要件定義書v2.0 | 高 |
| 5 | ai-orchestration-rule.md更新 | RULE更新版 | 中 |
| 6 | phase-roadmap.md更新 | Cline/Gemini CLI追加 | 中 |
| 7 | Clineセットアップ | VS Code拡張導入 | 中 |

### 4.3 中期対応（1ヶ月以内）

| # | アクション | 成果物 | 優先度 |
|---|-----------|--------|--------|
| 8 | Gemini CLI導入 | npm install完了 | 低 |
| 9 | PLCデータロギング要件定義書作成 | plc-logging-requirements-v1.md | 中 |
| 10 | API仕様書（OpenAPI）作成 | openapi.yaml | 低 |

---

## 5. 整合性確認チェックリスト

### 5.1 ドキュメント整合性

- [ ] 00_overview.md がphase-roadmap.mdと整合
- [ ] 00_overview.md が環境条件（Gitea、Copilot Pro）を反映
- [ ] zc-knowledge-requirements がCline/Gemini CLI対応を含む
- [ ] ai-orchestration-rule.md がOSS方針を明文化
- [ ] 全ドキュメントで「Codex」→「Copilot Pro」に統一

### 5.2 要件整合性

- [ ] FR-1〜FR-4が実装可能な粒度で定義
- [ ] FR-5（Cline）、FR-6（Gemini CLI）が追加
- [ ] NFR要件が測定可能な基準を持つ
- [ ] テスト要件が受け入れ基準と対応

---

## 6. 変更履歴

| 版 | 日付 | 作成者 | 内容 |
|---|------|--------|------|
| 1.0 | 2025-12-11 | Claude | 初版作成（差分分析完了） |

---

*本レポートはdocs/requirements/zc-knowledge-requirements-v1.mdとdocs/00_overview.mdの差分分析結果です。*
