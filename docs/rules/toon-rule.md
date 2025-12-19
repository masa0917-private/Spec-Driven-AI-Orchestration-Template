# TOON RULE（Token-Oriented Object Notation 利用ルール）

## 1. 前提とバージョン

- 本プロジェクトでは、LLM プロンプトや MCP ツール I/O スキーマを表現する際に **TOON** を選択肢として採用する。
- TOON は「JSON データモデルを保ったまま、LLM 向けにトークン効率と構造理解を最適化したフォーマット」である。:contentReference[oaicite:13]{index=13}
- 2025-11 時点では **TOON Spec v3.0.0** を基準とする。:contentReference[oaicite:14]{index=14}
- TOON 文書は UTF-8 エンコードで、拡張子は `.toon`、MIME type は `text/toon` とする。:contentReference[oaicite:15]{index=15}

---

## 2. 本プロジェクトでの TOON の使いどころ

### 2.1 優先的に TOON を採用する場面

- LLM に渡すプロンプトテンプレートのうち、以下に該当するもの：
  - 何度も再利用される
  - トークン数削減のメリットが大きい
  - 構造が複雑で、JSON よりも TOON の方がモデルに読みやすい
- MCP ツールの入出力仕様を LLM に説明するための **スキーマ表現**：
  - 例: `c2c-orchestrator` が扱う SemanticHandle の構造
  - 例: PLC ロギング設定、ネットワーク構成テンプレートの構造

### 2.2 JSON との関係

- TOON は JSON データモデルと 1:1 で対応するため、**常に JSON 版との往復可能性を維持する**。
- 運用ルール：
  - 設計レベルでは `.json` と `.toon` をペアで管理することを推奨する。
    - 例: `schema/semantic-handle.json` と `schema/semantic-handle.toon`
  - テストや検証は JSON を基準に行い、TOON は「LLM に渡すための見た目とトークン最適化」として扱う。

---

## 3. TOON 記述ルール（MCP/C2C プロジェクト専用）

### 3.1 命名・構造

- キー名は JSON と同じルールを用いる（lowerCamelCase を基本とする）。
- 1 TOON ドキュメント = 1 JSON オブジェクト、を基本単位とする。
- 配列やネストが深くなりすぎる場合は、構造を分割・共通化し、複数 `.toon` ファイルとして管理する。

### 3.2 コメントとメタ情報

- TOON 仕様では、コメントやアノテーションに関する議論が進行中であり、仕様レベルで必ずしも安定していない。:contentReference[oaicite:16]{index=16}
- 本プロジェクトでは、**運用上の互換性を優先し、TOON 本体にコメント相当の情報は埋め込まない**。
  - 説明や注記は隣接する Markdown (`.md`) ファイルや JSON Schema で管理する。

### 3.3 運用上のディレクトリ構成例

- 将来、以下のような構成を想定する：

  - `c2c-orchestrator/schema/semantic-handle.json`
  - `c2c-orchestrator/schema/semantic-handle.toon`
  - `c2c-orchestrator/schema/plc-logging-config.json`
  - `c2c-orchestrator/schema/plc-logging-config.toon`

- Codex / Claude に設計支援させる際は：
  - `.toon` と `.json`、両方をコンテキストとして読み込ませることで、
    - 設計の厳密さ（JSON）
    - LLM にとってのわかりやすさ（TOON）
    両方を活かす。

---

## 4. MCP / C2C 設計への統合方針

- `c2c-orchestrator` 内で扱う **SemanticHandle** や **C2C セッション要求** は、将来的に TOON で記述したスキーマを持つことを目標とする。
- MCP サーバー（FastMCP や Node MCP SDK）側でツールの入出力を説明する際も、必要に応じて TOON 形式の例を提示する。
- ただし、MCP プロトコル自体は JSON ベースであるため：
  - プロトコルや API の wire-format は JSON を正とし、
  - TOON は「LLM に対する説明・プロンプト用の表現」として使用する。

---

## 5. メンテナンス

- TOON 仕様の新バージョンが出た場合：
  1. `toon-format/spec` リポジトリの Release ノートと SPEC を確認する。:contentReference[oaicite:17]{index=17}
  2. 互換性に影響する変更がある場合、この RULE を更新する。
  3. MCP / C2C 設計に影響がある場合、`docs/c2c_mcp_design.md` も同時に更新する。

