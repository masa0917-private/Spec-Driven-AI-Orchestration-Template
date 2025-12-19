# ChatGPT資産移行計画

**策定日:** 2025-12-01
**期限:** 2025-12-03 (Must)
**完了日:** 2025-12-03 ✅
**対象:** 6プロジェクトの要約抽出と配置

---

## 1. 移行対象プロジェクト

| No | プロジェクト名 | 優先度 | 移行先ディレクトリ | 備考 |
|----|---------------|--------|-------------------|------|
| 1 | 三菱電機PLCデータロギング手段検討 | 最高 | `chatgpt-projects/plc-logging/` | zc-plc-collector と直結 |
| 2 | 開発環境構築 | 高 | `chatgpt-projects/dev-env/` | 環境セットアップの前提 |
| 3 | データ収集・可視化 | 高 | `chatgpt-projects/data-collection/` | PLCプロジェクトの後段処理 |
| 4 | 社内教育 | 中 | `chatgpt-projects/education/` | 並行プロジェクト |
| 5 | 音声処理 | 低 | `chatgpt-projects/voice/` | 並行プロジェクト |
| 6 | 画像処理 | 低 | `chatgpt-projects/image/` | 並行プロジェクト |

---

## 2. 移行手順

### 2.1 ChatGPT側での情報整理

各プロジェクトチャットで以下のプロンプトを実行:

```
以下の形式で、このプロジェクトの要約を生成してください:

## {プロジェクト名}

### 目的
（1-2文で記述）

### 検討済み内容
（箇条書き3-5項目）

### 主要な設計判断
（箇条書き3-5項目）

### 未解決課題
（箇条書き3-5項目）

### 次のステップ
（箇条書き3-5項目）

### 関連技術・ツール
（箇条書き）
```

### 2.2 knowledge-hub への配置

1. **Windows側ディレクトリ作成**
   ```powershell
   # Windows PowerShellで実行
   cd C:\ZC-AI\knowledge-hub\chatgpt-projects
   mkdir plc-logging, dev-env, data-collection, education, voice, image
   ```

2. **要約の配置**
   - ChatGPTから生成された要約を各プロジェクトのREADME.mdとして保存
   - 例: `C:\ZC-AI\knowledge-hub\chatgpt-projects\plc-logging\README.md`

3. **統合要約（zc-projects-overview.md）の作成**
   - 6プロジェクトすべての要約を1ファイルに集約
   - `C:\ZC-AI\knowledge-hub\chatgpt-projects\zc-projects-overview.md`

### 2.3 Claude での検証

```bash
# WSL側から、Claude Code起動後
# MCP tool: read_text("C:/ZC-AI/knowledge-hub/chatgpt-projects/zc-projects-overview.md")
# Validate completeness and consistency of project summaries
# Identify missing context or ambiguous decisions
```

---

## 3. 各プロジェクト詳細

### 3.1 三菱電機PLCデータロギング手段検討

**想定内容:**
- MC Protocol / SLMP通信の実装方法
- サンプリング周期の設計
- バッファリング戦略
- エラーハンドリング

**移行優先度:** 最高
- zc-plc-collector実装の直接的な前提
- ZUIKO資料との照合が必要

### 3.2 開発環境構築

**想定内容:**
- VSCode + WSL2 設定
- Docker環境設定
- Git/Gitea連携
- Copilot/Claude統合

**移行優先度:** 高
- 環境セットアップの再現性確保
- 新メンバー向けオンボーディング資料

### 3.3 データ収集・可視化

**想定内容:**
- InfluxDB設計
- Grafanaダッシュボード設計
- データ保持ポリシー
- アラート設定

**移行優先度:** 高
- PLCデータロギングの後段処理
- Phase 4完了後にPhase 5で実装

### 3.4 社内教育

**想定内容:**
- AI活用研修プラン
- ハンズオン資料
- トラブルシューティングFAQ

**移行優先度:** 中
- 並行プロジェクトとして後回し可

### 3.5 音声処理

**想定内容:**
- 音声認識モデル選定
- 前処理パイプライン
- リアルタイム処理設計

**移行優先度:** 低
- 並行プロジェクトとして後回し可

### 3.6 画像処理

**想定内容:**
- 異常検知モデル選定
- エッジ処理vs クラウド処理
- 前処理パイプライン

**移行優先度:** 低
- 並行プロジェクトとして後回し可

---

## 4. 移行スケジュール

| 日付 | タスク | 担当 | 成果物 |
|------|--------|------|--------|
| 12/1 | 移行計画策定 | Claude Code | chatgpt-migration-plan.md |
| 12/1 | zc-projects-overview.md雛形作成 | Claude Code | 雛形ファイル |
| 12/2 | プロジェクト1-3要約抽出 | ZCMK + ChatGPT | README.md x 3 |
| 12/3 | プロジェクト4-6要約抽出 | ZCMK + ChatGPT | README.md x 3 |
| 12/3 | 統合要約完成 | ZCMK | zc-projects-overview.md |
| 12/3 | Claude検証 | Claude Code | 検証レポート |

---

## 5. 品質基準

### 5.1 各プロジェクト要約の必須項目
- [ ] 目的（1-2文）
- [ ] 検討済み内容（3-5項目）
- [ ] 主要な設計判断（3-5項目）
- [ ] 未解決課題（3-5項目）
- [ ] 次のステップ（3-5項目）
- [ ] 関連技術・ツール（箇条書き）

### 5.2 zc-projects-overview.md の必須項目
- [ ] 6プロジェクトすべての要約が含まれる
- [ ] プロジェクト間の関連性が明記される
- [ ] 優先順位が明記される
- [ ] 最終更新日が記載される

---

## 6. 完了条件

- [ ] 6プロジェクトすべてのREADME.mdが作成済み
- [ ] zc-projects-overview.mdが完成
- [ ] Claude Codeによる検証が完了
- [ ] 不整合・欠落事項がゼロ
- [ ] Windows側 `C:\ZC-AI\knowledge-hub\chatgpt-projects\` に配置完了

---

## 7. リスクと対応

| リスク | 影響 | 確率 | 対応策 |
|--------|------|------|--------|
| ChatGPT会話ログが見つからない | 高 | 低 | 記憶ベースで再構成 |
| 要約抽出に時間がかかる | 中 | 中 | 優先度1-3を先行実施 |
| 技術用語の不統一 | 低 | 中 | Claude検証で修正 |
| 期限超過 | 高 | 低 | 最優先タスクとして集中 |

---

## 8. 参考資料

- [phase-roadmap.md](phase-roadmap.md) - Phase 4定義
- [chatgpt-validation-gaps.md](chatgpt-validation-gaps.md) - 欠落事項一覧
- [zc-architecture-overview.md](zc-architecture-overview.md) - システム全体像

---

## 9. 変更履歴

| 版数 | 日付 | 変更者 | 変更内容 |
|------|------|--------|---------|
| v1.0 | 2025-12-01 | Claude Code | 初版作成 |
