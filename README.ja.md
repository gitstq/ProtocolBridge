# ProtocolBridge

🔌 **軽量APIプロトコル智能変換エンジン**

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![GitHub Stars](https://img.shields.io/github/stars/gitstq/ProtocolBridge?style=social)](https://github.com/gitstq/ProtocolBridge)

---

## 🌐 Language

- [简体中文](README.zh-CN.md)
- [繁體中文](README.zh-TW.md)
- [English](README.md)
- [日本語](README.ja.md)
- [한국어](README.ko.md)

---

## 🎉 プロジェクト紹介

**ProtocolBridge** は軽量なAPIプロトコル智能変換エンジンで、現代ソフトウェア開発におけるマルチプロトコル共存の問題を解決します。

### 🔥 コアバリュー

- ⚡ **ゼロ依存** - ピュアPython実装、追加パッケージ不要
- 🔄 **マルチプロトコル対応** - REST、GraphQL、OpenAPI、gRPC、TypeScript対応
- 🎯 **ワンクリック変換** - シンプルなコマンドで即座に変換
- 📦 **すぐ使える** - ダウンロードして即実行、複雑な設定不要
- 🔧 **拡張可能** - 新しいプロトコル変換を簡単に追加

### 💡 解決する課題

1. **レガシーシステム連携** - REST APIをGraphQLに素早く変換
2. **フロントエンド/バックエンド協力** - TypeScript型定義をワンクリック生成
3. **マイクロサービス通信** - GraphQL SchemaをgRPC Protoに変換
4. **プロトコルドキュメント互通** - OpenAPI ↔ GraphQL Schema的双方向変換

---

## ✨ コア機能

| 機能 | 説明 |
|------|------|
| 🔄 **REST → GraphQL** | REST API仕様をGraphQL Schemaに変換 |
| 🔄 **GraphQL → REST** | GraphQL SchemaをOpenAPI仕様に変換 |
| 🔄 **OpenAPI → GraphQL** | Swagger/OpenAPIをGraphQL Schemaに変換 |
| 🔄 **GraphQL → TypeScript** | TypeScript型定義をワンクリック生成 |
| 🔄 **GraphQL → gRPC** | ProtoBufプロトコル定義を生成 |
| 🛡️ **安全確実** - ローカル処理、データ外部流出なし |
| ⚡ **高性能** - 即時変換、待つ必要なし |

---

## 🚀 クイックスタート

### 環境要件

- Python 3.8 以上
- 追加の依存関係は不要！

### インストール

```bash
# 方法1：リポジトリをクローン
git clone https://github.com/gitstq/ProtocolBridge.git
cd ProtocolBridge

# 方法2：直接ダウンロード
curl -O https://raw.githubusercontent.com/gitstq/ProtocolBridge/main/cli.py
```

### 基本使用

```bash
# REST JSON → GraphQL Schema
python cli.py rest2graphql input.json output.graphql

# GraphQL Schema → REST OpenAPI
python cli.py graphql2rest input.graphql output.json

# OpenAPI/Swagger → GraphQL
python cli.py openapi2graphql input.json output.graphql

# GraphQL → TypeScript Types
python cli.py graphql2ts input.graphql output.ts

# GraphQL → gRPC Proto
python cli.py graphql2proto input.graphql output.proto
```

---

## 📖 詳細な使い方

### REST → GraphQL 変換

**入力ファイル (input.json)**:
```json
{
  "paths": {
    "/users": {
      "get": {
        "operationId": "getUsers",
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {"$ref": "#/components/schemas/User"}
              }
            }
          }
        }
      }
    }
  }
}
```

**コマンド実行**:
```bash
python cli.py rest2graphql input.json output.graphql
```

**出力結果 (output.graphql)**:
```graphql
type Query {
  getUsers: [User]
}
```

---

## 🤝 コントリビュート

IssueとPull Requestを歓迎します！

### 開発フロー

1. このリポジトリをFork
2. フィーチャーブランチを作成 (`git checkout -b feature/amazing`)
3. 変更をコミット (`git commit -m 'feat: add amazing feature'`)
4. ブランチにプッシュ (`git push origin feature/amazing`)
5. Pull Requestを作成

---

## 📄 ライセンス

このプロジェクトは [MIT License](LICENSE) で公開されています。

---

<p align="center">
  <strong>Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a></strong>
</p>
