# zc-* プロジェクト アーキテクチャ概要

**最終更新:** 2025-12-01  
**Phase:** 3完了、Phase 4準備中

## システム構成図

### 全体構成（Windows + WSL2）
```
┌─────────────────────────────────────────────────────────┐
│ Windows 11 Pro (64GB RAM / Core Ultra 7 155H)          │
│                                                         │
│  C:\ZC-AI\                    ← Phase 4で構築         │
│    ├── knowledge-hub\                                  │
│    │     ├── public\      ← MCPアクセス可             │
│    │     ├── private\     ← 手動承認制                │
│    │     ├── rules\                                    │
│    │     ├── plc-docs\zuiko\                          │
│    │     └── chatgpt-projects\                        │
│    │                                                    │
│    └── mcp-servers\                                    │
│          └── zc-knowledge\   ← Phase 4で実装          │
│                ├── server.py (FastMCP/Python 3.11)    │
│                ├── tools\                              │
│                ├── resources\                          │
│                └── prompts\                            │
│                                                         │
│  [Claude Code] ←──MCP──→ [zc-knowledge]              │
│  [Copilot Pro] ←──MCP──→ [zc-knowledge]              │
└─────────────────────────────────────────────────────────┘
                           │
                           │ Remote-WSL
                           ↓
┌─────────────────────────────────────────────────────────┐
│ WSL2 Ubuntu 24.04 (32GB allocated)                     │
│                                                         │
│  ~/mcp/                   ← Phase 1-3完了             │
│    ├── docs/                                           │
│    ├── infra/compose.yml                               │
│    ├── doc-search-server-py/                           │
│    └── .vscode/                                        │
│                                                         │
│  ~/zc-workspace/          ← Phase 4以降               │
│    └── zc-plc-collector/  (未作成)                    │
│                                                         │
│  [Docker Engine]                                       │
│    └── Containers: mcp-doc-search-py (healthy)        │
└─────────────────────────────────────────────────────────┘
```

## AIエージェント連携フロー（Phase 5で実装）

1. Requirements定義: Claude Code + MCP(zc-knowledge)
2. Architecture設計: Claude Code
3. 実装: Copilot Pro
4. バリデーション: Claude Code + ChatGPT
5. ドキュメント化: Claude Code → knowledge-hub

詳細は docs/rules/ai-orchestration-rule.md を参照。

## ネットワーク設計

### Docker カスタムネットワーク

| サービス | ネットワーク名 | Subnet | Gateway | 用途 |
|---------|--------------|--------|---------|------|
| doc-search-py | mcp-network | 192.168.100.0/24 | 192.168.100.1 | MCP Python サーバー |
| (予約) | zc-knowledge-network | 192.168.101.0/24 | 192.168.101.1 | zc-knowledge MCP |
| (予約) | plc-network | 192.168.102.0/24 | 192.168.102.1 | PLC関連サービス |

### 社内ネットワーク統合

- Docker bridge: 172.31.0.0/16（社内NW衝突回避用）
- Gitea: zjp-cms-git03.zuiko.co.jp (172.18.200.160)
- 社内ネットワーク: Class B (172.16.0.0/12)

## Phase別実装状況

### Phase 1-3（完了）
- MCP PoC
- VS Code統合
- Docker環境整備

### Phase 4（次Phase）
- Windows側 C:\ZC-AI\ 構築
- zc-knowledge MCPサーバー実装
- ChatGPT資産移行

### Phase 5（計画中）
- 仕様駆動AIオーケストレーション環境
- Claude/Copilot/ChatGPT統合運用

### Phase 6（保留）
- C2C Orchestrator
- TOON Schema対応
