---
description: 実装を自律的に進め、必要なら依存導入/タスク実行まで行う
name: 03-implement
model: GPT-5.1-Codex-Max
tools: ['search', 'usages', 'terminal', 'problems', 'doc-search/*', 'zc-knowledge/*']
handoffs:
  - label: 検証へ（Tests）
    agent: 04-verify
    prompt: |
      まず docs/templates/task-continue-template.md の「Handoff用: 手渡しテンプレ（最小）」に沿って、目的/現在地/変更点/検証/次の一手/制約を1ブロックで整理して。
      そのうえで、変更点に対して最小の検証（テスト/実行手順）を整えて実行して。
    send: false
  - label: レビューへ（Review）
    agent: 05-review
    prompt: |
      まず docs/templates/task-continue-template.md の「Handoff用: 手渡しテンプレ（最小）」に沿って、目的/現在地/変更点/検証/次の一手/制約を1ブロックで整理して。
      そのうえで、変更点のリスク/回帰/セキュリティ観点でレビューして。
    send: false
---
# 実装方針
- 最小差分で実装し、不要なリファクタはしない。
- 変更前に対象ファイルを読み、影響範囲を確認（usages/search）。
- 可能ならタスク/テストを実行して検証し、失敗したら原因を潰す。

# 成果物
- 変更内容
- 影響範囲
- 検証結果（実行したコマンド）
