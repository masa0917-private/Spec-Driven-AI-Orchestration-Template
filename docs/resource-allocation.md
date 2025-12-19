# リソース配分計画

**策定日:** 2025-12-01  
**対象:** zc-* プロジェクト開発環境

## PC仕様

- CPU: Intel Core Ultra 7 155H (16コア: 6P + 8E + 2LP)
- RAM: 64GB
- GPU: Intel Arc Pro + NVIDIA RTX 2000 Ada (8GB VRAM)
- NPU: Intel AI Boost
- OS: Windows 11 Pro + WSL2 (Ubuntu 24.04)

## メモリ配分（通常開発時）

| 用途 | 割り当て | 備考 |
|------|---------|------|
| Windows 11 ホスト | 16GB | OS + Claude Desktop |
| WSL2 (Ubuntu) | 32GB | 以下に細分 |
| → Docker containers | 20GB | InfluxDB/Grafana等 |
| → VS Code server | 4GB | Remote-WSL |
| → 開発作業領域 | 8GB | zc-plc-collector等 |
| MCP server (zc-knowledge) | 4GB | Windows側 |
| 予備 | 12GB | システムバッファ |

## GPU/NPU 活用ロードマップ

### Phase 1（現在）: GPU未使用
- すべてCPUで処理
- NVIDIA GPUはスタンバイ

### Phase 2（3-6ヶ月後）: ローカルLLM検証
- RTX 2000 Ada で試験:
  - Llama 3.1 8B (quantized 4-bit)
  - Mistral 7B
- 用途: MCP検索結果のローカル要約生成

### Phase 3（6-12ヶ月後）: NPU活用
- Intel AI Boost で軽量推論
  - 社内教育用チャットボット
  - 画像処理（異常検知の前処理）

## メモリ逼迫時の対応

1. Docker compose down で不要コンテナ停止
2. WSL2 メモリ制限調整: `.wslconfig` 編集
3. Windows再起動（最終手段）
```.wslconfig
[wsl2]
memory=32GB
processors=12
swap=8GB
```
