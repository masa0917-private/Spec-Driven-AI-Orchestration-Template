# AI Orchestration RULE（AIエージェント連携方針）

**策定日:** 2025-12-01  
**改訂日:** 2025-12-11  
**適用範囲:** すべてのzc-*プロジェクト

---

## 改訂履歴

| 版 | 日付 | 変更者 | 変更内容 |
|---|------|--------|---------|
| v1.0 | 2025-12-01 | Claude Code | 初版作成 |
| v2.0 | 2025-12-11 | Claude | OSS積極活用方針追加、Cline/Gemini CLI統合、ツール使い分けマトリクス詳細化 |

---

## 1. AIエージェントの役割分担

### 1-1. Claude Code（司令塔）

**役割:** 仕様→設計→実装→検証の横断タスク

**主な用途:**
- Requirements定義書の作成
- Architecture設計書の作成
- API仕様書の生成
- コード全体レビュー・リファクタリング
- ドキュメント生成
- MCP経由のナレッジ検索・活用

**特徴:**
- 長文コンテキスト理解
- 複数ファイル横断分析
- MCP経由で knowledge-hub 参照可能
- 高精度な推論・設計判断

**コスト:** 従量課金（API利用時）

### 1-2. GitHub Copilot Pro（インナーループ）

**役割:** VS Code実装・デバッグの日常タスク

**主な用途:**
- コード補完（無制限）
- テストコード生成
- デバッグ支援
- リファクタリング提案
- Copilot Chat（300 Premium Requests/月）

**特徴:**
- リアルタイム補完
- エディタ統合
- 単一ファイル最適化
- 契約済み（$10/月）

**Gitea環境での制限:**
- GitHub Issue/PR連携は利用不可
- Copilot Coding Agentは利用不可（GitHubワークフロー依存）
- コード補完・Chat機能は完全動作

### 1-3. Cline（自律エージェント）【v2.0追加】

**役割:** 複雑タスクの自律的実行

**主な用途:**
- Plan→Review→Run型の自律エージェント
- 複数ファイルにまたがる実装タスク
- MCP統合による外部ツール連携
- ターミナル操作の自動化

**特徴:**
- VS Code拡張機能（OSS）
- 任意のモデル選択可能（Claude, GPT, Gemini, ローカルLLM）
- MCP完全対応
- ファイル操作・ターミナル実行の許可制御
- GitHubに依存しないローカルファースト設計

**コスト:** 無料（モデルAPI費用のみ）

**インストール:**
```bash
# VS Code拡張機能からインストール
# 拡張機能ID: saoudrizwan.claude-dev
```

### 1-4. Gemini CLI（ターミナルエージェント）【v2.0追加】

**役割:** CLIベースのAI操作・自動化

**主な用途:**
- ターミナルからのAI呼び出し
- シェルコマンド実行支援
- ファイル操作の自動化
- Google Search grounding

**特徴:**
- CLIエージェント（OSS、Apache-2.0）
- Gemini 2.5 Pro（1Mトークンコンテキスト）
- MCP完全対応（FastMCP統合）
- 無料枠: 60 req/分、1,000 req/日

**コスト:** 無料（無料枠内）

**インストール:**
```bash
npm install -g @google/gemini-cli@latest
```

**MCP設定（~/.gemini/settings.json）:**
```json
{
  "mcpServers": {
    "zc-knowledge": {
      "command": "python",
      "args": ["C:\\ZC-AI\\mcp-servers\\zc-knowledge\\server.py"]
    }
  }
}
```

### 1-5. ChatGPT（バリデータ）

**役割:** 非コード領域の検証・校正

**主な用途:**
- 日本語ドキュメント校正
- 設計書の第三者レビュー
- 要件定義の妥当性検証

**特徴:**
- 無償範囲で利用
- 長文の整合性チェック
- コード以外の領域に注力

**コスト:** 無料（無償版利用）

---

## 2. OSS積極活用方針【v2.0追加】

### 2-1. 基本方針

GitHub Copilot Pro契約を維持しつつ、OSSツールを積極的に活用する。ローカルファースト・プライバシー重視のアプローチを採用。

**原則:**
1. **ローカルファースト:** データはローカルに保持、クラウド依存を最小化
2. **プライバシー重視:** 機微情報の外部送信を制限
3. **コスト最適化:** 契約済みサービスを最大活用しつつ、OSS で補完
4. **柔軟性確保:** 特定ベンダーへのロックインを回避

### 2-2. 環境条件

| 項目 | 状況 | 備考 |
|------|------|------|
| GitHub Copilot Pro | 契約中 | $10/月、300 Premium Requests/月 |
| リポジトリ管理 | Giteaローカル | GitHubでのリポジトリ管理は行わない |
| OSS方針 | 積極的に活用 | ローカルファースト、プライバシー重視 |

### 2-3. 推奨ツール構成

**パターン1: GitHub Copilot Pro + Cline ハイブリッド構成（推奨）**

```
┌─────────────────────────────────────────────────────────────┐
│                    VS Code 統合環境                         │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────────────────────┐ │
│  │ GitHub Copilot  │    │        Cline (OSS)              │ │
│  │     Pro         │    │   自律型エージェント            │ │
│  │ ・コード補完    │    │ ・Plan/Act/Review               │ │
│  │ ・Copilot Chat  │    │ ・MCP統合                       │ │
│  │ ・インライン    │    │ ・複雑タスク自動化              │ │
│  │   サジェスト    │    │ ・モデル選択自由                │ │
│  └─────────────────┘    └─────────────────────────────────┘ │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────────────────────┐ │
│  │  Claude Code    │    │      Gemini CLI (OSS)           │ │
│  │   司令塔        │    │   ターミナルエージェント        │ │
│  │ ・仕様→設計    │    │ ・CLIベース操作                 │ │
│  │ ・MCP統合       │    │ ・MCP統合                       │ │
│  └─────────────────┘    └─────────────────────────────────┘ │
├─────────────────────────────────────────────────────────────┤
│                    Gitea ローカルリポジトリ                 │
└─────────────────────────────────────────────────────────────┘
```

### 2-4. OSS選定基準

| 基準 | 説明 |
|------|------|
| ライセンス | MIT, Apache-2.0, BSD-3-Clause, ISC を優先 |
| メンテナンス | 直近6ヶ月以内に更新があること |
| コミュニティ | GitHub Stars 1,000以上を目安 |
| ドキュメント | 英語または日本語のドキュメントが整備されていること |
| MCP対応 | MCP対応または統合可能であること |

### 2-5. 推奨OSSツール一覧

| カテゴリ | ツール | ライセンス | 用途 |
|---------|--------|-----------|------|
| 自律エージェント | Cline | Apache-2.0 | 複雑タスク自動化 |
| CLIエージェント | Gemini CLI | Apache-2.0 | ターミナルAI操作 |
| MCP実装 | FastMCP | MIT | Python MCPサーバー |
| コード補完 | Continue | Apache-2.0 | カスタムAI構築（代替） |
| セルフホスト | Tabby | Apache-2.0 | オンプレミス補完（将来） |
| ローカルLLM | Ollama | MIT | ローカルモデル実行（将来） |

---

## 3. ツール使い分けマトリクス【v2.0強化】

### 3-1. タスク別推奨ツール

| タスク | 主担当 | 副担当 | 理由 |
|--------|--------|--------|------|
| **日常のコード補完** | Copilot Pro | - | 契約済み、高速、安定 |
| **複雑な実装タスク** | Cline | Claude Code | 自律実行、MCP統合 |
| **複数ファイル横断レビュー** | Claude Code | Cline | 長文コンテキスト |
| **仕様・設計書作成** | Claude Code | - | 構造化出力、高精度 |
| **ドキュメント生成** | Claude Code | Copilot | テンプレート活用 |
| **日本語ドキュメント校正** | ChatGPT | Claude Code | 自然な日本語 |
| **外部API連携実装** | Cline | Gemini CLI | MCP対応 |
| **ターミナル操作自動化** | Gemini CLI | Cline | CLIネイティブ |
| **技術選定・比較** | Claude Code + MCP | - | knowledge-hub検索 |
| **テストコード生成** | Copilot Pro | Cline | エディタ統合 |
| **デバッグ支援** | Copilot Pro | Claude Code | リアルタイム |
| **RULE準拠確認** | Claude Code + MCP | Cline | get_rule参照 |

### 3-2. 状況別選択ガイド

| 状況 | 選択ツール | 根拠 |
|------|-----------|------|
| プロジェクト開始時 | Claude Code | 全体設計・要件定義が必要 |
| 日常的な実装（単一ファイル） | Copilot Pro | エディタ内で完結、高速 |
| 日常的な実装（複数ファイル） | Cline | 自律的なファイル操作 |
| 複雑なリファクタリング | Claude Code | 複数ファイル横断分析 |
| 外部ライブラリ調査 | Cline + MCP | search_knowledge活用 |
| シェルスクリプト作成 | Gemini CLI | CLIネイティブ |
| CI/CD設定 | Cline | 自律的な設定生成 |
| ドキュメント校正 | ChatGPT | 日本語の自然さ優先 |
| 技術選定・比較 | Claude Code + MCP | knowledge-hub検索が有効 |
| エラー調査 | Copilot Pro → Claude Code | 段階的エスカレーション |

### 3-3. MCP統合時の選択

| MCPツール | 推奨クライアント | 理由 |
|-----------|-----------------|------|
| search_knowledge | Claude Code, Cline | 検索結果の活用が得意 |
| list_projects | Claude Code | プロジェクト概要把握 |
| get_rule | Claude Code, Cline | RULE準拠実装 |
| search_plc_docs | Claude Code | 技術仕様の理解 |

### 3-4. コスト最適化ガイド

| 予算状況 | 推奨構成 | 月額目安 |
|---------|---------|---------|
| 最小構成 | Copilot Pro + ChatGPT（無料） | $10 |
| 標準構成 | Copilot Pro + Cline + Gemini CLI | $10 + API費用 |
| フル構成 | 標準 + Claude Code API | $10 + $20-50 |

**API費用目安（月間）:**
- Claude API（Cline経由）: $10-50（使用量による）
- Gemini API: $0（無料枠内）
- OpenAI API（代替時）: $5-20

---

## 4. 仕様駆動ワークフロー

### 4-1. 基本フロー

```
1. Requirements定義
   担当: Claude Code + MCP(zc-knowledge)
   成果物: docs/requirements/{project}-requirements-v2.md
   
   ↓

2. Architecture設計
   担当: Claude Code
   参照: MCP search_knowledge("技術比較")
   成果物: docs/architecture/{project}-architecture.md
   
   ↓

3. 実装（反復）
   主担当: Copilot Pro（単一ファイル）/ Cline（複数ファイル）
   補助: Claude Code（複雑な設計判断時）
   成果物: src/ 配下のコード
   
   ↓

4. バリデーション
   担当: Claude Code（コードレビュー）
         Cline + MCP（RULE準拠確認）
         ChatGPT（ドキュメント校正）
   成果物: レビュー指摘事項、修正提案
   
   ↓

5. ドキュメント化
   担当: Claude Code
   成果物: API仕様書、運用手順
   フィードバック: knowledge-hub へ追加
```

### 4-2. Cline統合ワークフロー【v2.0追加】

```
1. タスク受領
   ユーザー → Cline にタスク指示
   
   ↓

2. 計画フェーズ（Plan）
   Cline: search_knowledge で関連情報検索
   Cline: get_rule でRULE参照
   Cline: 実装計画を生成・提示
   
   ↓

3. 確認フェーズ（Review）
   ユーザー: 計画を確認・承認
   
   ↓

4. 実行フェーズ（Run）
   Cline: ファイル作成・編集
   Cline: ターミナルコマンド実行
   Cline: テスト実行
   
   ↓

5. 完了報告
   Cline: 成果物の報告
   ユーザー: 確認・追加指示
```

### 4-3. 意思決定の再検証（サブエージェント活用）【v2.1追加】

仕様・設計・方針決定の「結論の偏り」や「見落とし」を減らすため、1つの結論をそのまま採用せず、異なる役割の視点で短い再検証を行う。

**基本手順（最小構成）:**
1. **提案（Builder）**: まず素案を作る
2. **批判（Critic）**: 破綻・矛盾・リスク・代替案を指摘
3. **統合（Integrator）**: 評価軸に基づき採用案を決め、トレードオフを明記

**推奨ロール（例）:**
- **Pragmatist**: 実装コスト・納期・運用現実性
- **Safety/Security**: 破壊的操作・漏えい・権限・監査観点
- **Spec-Guardian**: docs/requirements と Phase 定義への整合

**運用上の注意:**
- ロール設計で結論が変わり得るため、最終判断は人間が評価軸（例: 速度/品質/安全/再現性）を明示して統合する
- 争点が大きい場合は「前提（事実）」「仮定」「未確定」を分離して再質問する

**短い依頼テンプレート（例）:**
```text
以下の方針案を、(1)仕様整合 (2)安全性 (3)実装容易性 の3軸で再検証して。
各軸: OK/NG と理由を1-3点。
最後に統合案（採用/保留/要追加調査）を1つ。
```

---

## 5. コンテキスト共有ポリシー

### 5-1. Claude Code へのコンテキスト提供

**必須情報:**
- .claudecontext（ワークスペース概要）
- docs/rules/（全RULEファイル）
- docs/phase-roadmap.md（Phase定義）

**推奨情報:**
- 過去の設計判断（docs/decisions/）
- 既存コードの構造（src/）

### 5-2. Cline へのコンテキスト提供【v2.0追加】

**方法:**
- MCP設定（cline_mcp_settings.json）
- プロジェクトルートのREADME.md
- .clinerules ファイル（プロジェクト固有ルール）

**MCP設定例（cline_mcp_settings.json）:**
```json
{
  "mcpServers": {
    "zc-knowledge": {
      "command": "python",
      "args": ["C:\\ZC-AI\\mcp-servers\\zc-knowledge\\server.py"]
    }
  }
}
```

### 5-3. Gemini CLI へのコンテキスト提供【v2.0追加】

**方法:**
- MCP設定（~/.gemini/settings.json）
- カレントディレクトリのコンテキスト
- 明示的なファイル指定

### 5-4. Copilot へのコンテキスト提供

**方法:**
- VS Code ワークスペース設定
- README.md の充実
- コード内コメント

### 5-5. ChatGPT へのコンテキスト提供

**方法:**
- 会話冒頭で要約を提示
- 必要最小限のコード断片のみ共有
- セキュリティポリシー遵守

---

## 6. Phase順序の厳守ルール

**原則:** Phase 1 → 2 → 3 → 4 → 5 →（6）の順序を厳守

**理由:**
- 前Phaseの成果物が次Phaseの前提条件
- 環境未整備での実装は手戻りリスク大

**例外:**
- ドキュメント作成は並行実施可
- 調査・PoC は Phase外で実施可

---

## 7. セキュリティ配慮

### 7-1. 機微情報の扱い

**禁止事項:**
- 実在の顧客名・工場名をAIに直接入力
- 生産数量・不良率などの実績値を共有

**推奨手法:**
- プレースホルダ使用（[COMPANY_A]、[FACTORY_1]）
- 最終化時のみ実名に置換

### 7-2. ツール別セキュリティ考慮【v2.0追加】

| ツール | データ送信先 | 機微情報の扱い |
|--------|-------------|---------------|
| Claude Code | Anthropic API | マスキング必須 |
| Copilot Pro | GitHub/Microsoft | マスキング必須 |
| Cline | 選択モデルによる | ローカルLLM推奨（機微情報時） |
| Gemini CLI | Google API | マスキング必須 |
| ChatGPT | OpenAI | 機微情報共有禁止 |

詳細は docs/security-policy.md を参照。

### 7-3. 固有名詞・誘導語のマスキング（推奨）【v2.1追加】

LLMは入力に含まれる固有名詞・製品名・社名・ベンダー名・特定手法名により、検索・推論の方向性が強く誘導される場合がある。

**原則:**
- 初期検討（方針/設計/原因推定）では、固有名詞をプレースホルダに置換して入力する
- 最終化（手順書/設定値/実装）に入る段階で、必要な固有名詞のみ復元する

**置換例:**
- 実名: `○○社` → `[COMPANY_A]`
- 製品: `製品X` → `[PRODUCT_X]`
- 環境: `工場A` → `[SITE_1]`

---

## 8. トラブルシューティング

### 8-1. Claude Code が期待通り動作しない

**チェック項目:**
1. .claudecontext が最新か
2. docs/rules/ を読み込んでいるか
3. MCP接続が有効か

### 8-2. Copilot が不適切な提案をする

**対応:**
- README.md にコーディング規約を明記
- VS Code設定で言語・フレームワーク指定

### 8-3. Cline が期待通り動作しない【v2.0追加】

**チェック項目:**
1. MCP設定（cline_mcp_settings.json）が正しいか
2. APIキーが設定されているか
3. ファイル操作の許可設定

**対応:**
- Cline設定パネルでMCPサーバー接続確認
- ログ出力でエラー内容確認

### 8-4. Gemini CLI が期待通り動作しない【v2.0追加】

**チェック項目:**
1. ~/.gemini/settings.json が正しいか
2. GOOGLE_API_KEY が設定されているか
3. MCP サーバーが起動可能か

**対応:**
```bash
# 設定確認
cat ~/.gemini/settings.json

# API キー確認
echo $GOOGLE_API_KEY

# MCPサーバー手動起動テスト
python C:\ZC-AI\mcp-servers\zc-knowledge\server.py
```

### 8-5. AIエージェント間で矛盾する提案

**判断基準:**
1. docs/rules/ の内容を最優先
2. Phase定義に従う
3. 不明時は Claude Code に統合判断を依頼

### 8-6. ツール選択に迷った場合【v2.0追加】

**判断フロー:**
```
タスクを受け取る
    │
    ├─ 単一ファイル・短時間？ → Copilot Pro
    │
    ├─ 複数ファイル・自律実行？ → Cline
    │
    ├─ 設計・仕様・レビュー？ → Claude Code
    │
    ├─ ターミナル操作？ → Gemini CLI
    │
    └─ 日本語校正？ → ChatGPT
```

---

## 9. 参考リンク【v2.0追加】

### 9-1. OSS AIツール

| ツール | URL |
|--------|-----|
| Cline | https://github.com/cline/cline |
| Gemini CLI | https://github.com/google-gemini/gemini-cli |
| Continue | https://continue.dev/ |
| FastMCP | https://github.com/jlowin/fastmcp |
| Ollama | https://ollama.ai/ |

### 9-2. 公式ドキュメント

| ドキュメント | URL |
|-------------|-----|
| MCP公式仕様 | https://modelcontextprotocol.io |
| GitHub Copilot | https://github.com/features/copilot |
| VS Code Agent Mode | https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode |

### 9-3. プロジェクト内参照

| ドキュメント | パス |
|-------------|------|
| AI開発ツール要約 | AI_Development_Tools_Summary_2025_updated.md |
| セキュリティポリシー | docs/security-policy.md |
| フェーズロードマップ | docs/phase-roadmap.md |
| 要件定義書 | docs/requirements/zc-knowledge-requirements-v2.md |

### 9-4. 運用参考（外部）【v2.1追加】

| トピック | URL |
|--------|-----|
| Claude Code運用（サブエージェント活用） | https://asken.tech/claude-code-subagent/ |
| VS Code/Copilot運用ノウハウ（外部連携） | https://developers.gnavi.co.jp/entry/introduce_github_copilot_and_vscode/ |
| Agentic AI標準化動向（AAIF） | https://ainow.ai/20251029/ainow-news-aaif/ |
| VS Code Agent HQ/Agent Sessions | https://zenn.dev/beijaflor/articles/94b791b120d23f |

---

*本RULEはAIエージェント連携の基本方針を定める。詳細な技術選定はAI_Development_Tools_Summary_2025_updated.mdを参照のこと。*
