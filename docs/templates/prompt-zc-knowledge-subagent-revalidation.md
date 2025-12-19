# Prompt: zc-knowledge / サブエージェント再検証（3軸）

## Intended Use
- zc-knowledge の仕様・設計・実装方針について、結論の偏り/見落としを減らすための再検証。
- 1つの提案をそのまま採用せず、短時間で「批判→統合」を回す。

## Inputs
- 前提（事実）:
- 対象成果物（いずれか）:
  - docs/requirements/zc-knowledge-requirements-v*.md
  - docs/architecture/zc-knowledge-architecture.md
  - 実装差分（git diff / 変更ファイル一覧）
- 方針案（1つ）:

## Output
- 出力先（推奨）:
  - docs/analysis/zc-knowledge-subagent-revalidation-{YYYYMMDD}.md
- 形式: Markdown

## Guardrails
- 不確かな点は「未確定」として分離し、断定しない
- 機微情報はプレースホルダ（例: [COMPANY_A], [SITE_1]）に置換
- 仕様（requirements）と Phase 定義を最優先

## Prompt
以下は「方針案の再検証」です。あなたは3つの役割を順番に実行してください。

### 入力
【前提（事実）】
- 

【方針案】
- 

【制約】
- 仕様の優先順位: requirements > architecture > 実装都合
- 評価軸: (1)仕様整合 (2)安全性/運用リスク (3)実装容易性/再現性

---

## Role 1: Critic（批判）
各評価軸ごとに、OK/NGを出し、理由を1〜3点で列挙してください。
- 仕様整合: OK/NG
- 安全性/運用リスク: OK/NG
- 実装容易性/再現性: OK/NG

次に「致命的な破綻がある場合のみ」代替案を1つ提示してください。

## Role 2: Pragmatist（現実解）
期限・工数・既存実装との整合を考慮し、最小変更で成立させる修正案を提案してください。
- 変更点（箇条書き3〜6点）
- 影響範囲（ファイル/機能）
- リスク（1〜3点）

## Role 3: Integrator（統合判断）
人間が判断できるように、結論を次のいずれか1つにしてください:
- 採用
- 条件付き採用（条件を列挙）
- 保留（追加調査/検証が必要）

最後に、次のアクションを最大3つだけ列挙してください。
