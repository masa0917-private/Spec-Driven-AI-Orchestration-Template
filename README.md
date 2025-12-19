# 仕様駆動開発AIエージェントオーケストレーション開発環境テンプレート

**作成日:** 2025-12-19  
**目的:** 仕様駆動開発を実践するAIエージェントオーケストレーション環境のテンプレート

## コンポーネント
- .github: Copilot指示・カスタムエージェント
- docs: 仕様・ルール・テンプレート（MCP関連除外）
- scripts: 汎用スクリプト
- .vscode/settings.json: VS Code設定
- ai-agent-context-specification-v3.1.md: コンテキスト仕様

## セットアップ
1. `.github/copilot-instructions.md` を必要に応じて調整
2. `docs/rules` と `docs/templates` をプロジェクトに合わせて整備
3. 必要に応じて `CLAUDE.md` / `.clinerules/` を追加

## MCP統合（任意）
本テンプレートはMCPと切り離されています。統合時は `.mcp.json` を新規作成し、MCPサーバーを別途配置してください。

