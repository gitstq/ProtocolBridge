# ProtocolBridge

🔌 **輕量級API協議智能轉換引擎**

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

## 🎉 專案介紹

**ProtocolBridge** 是一款輕量級API協議智能轉換引擎，旨在解決現代軟體開發中多協議共存的複雜問題。

### 🔥 核心價值

- ⚡ **零依賴** - 純Python實現，無需安裝額外套件
- 🔄 **多協議支援** - REST、GraphQL、OpenAPI、gRPC、TypeScript一網打盡
- 🎯 **一鍵轉換** - 簡單命令即可完成協議轉換
- 📦 **開箱即用** - 下載即可執行，無需複雜配置
- 🔧 **可擴展** - 輕鬆添加新的協議轉換支援

### 💡 解決的痛點

1. **遺留系統對接** - 快速將REST API轉換為GraphQL
2. **前後端協作** - 一鍵生成TypeScript類型定義
3. **微服務通訊** - GraphQL Schema轉換為gRPC Proto
4. **協議文檔互通** - OpenAPI與GraphQL Schema互轉

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔄 **REST → GraphQL** | 將REST API規範轉換為GraphQL Schema |
| 🔄 **GraphQL → REST** | 將GraphQL Schema轉換為OpenAPI規範 |
| 🔄 **OpenAPI → GraphQL** | 將Swagger/OpenAPI轉換為GraphQL Schema |
| 🔄 **GraphQL → TypeScript** | 一鍵生成TypeScript類型定義 |
| 🔄 **GraphQL → gRPC** | 生成ProtoBuf協議定義 |
| 🛡️ **安全可靠** | 本地處理，資料不外傳 |
| ⚡ **高效能** - 即時轉換，無需等待 |

---

## 🚀 快速開始

### 環境要求

- Python 3.8 或更高版本
- 無需其他依賴！

### 安裝

```bash
# 方式一：克隆倉庫
git clone https://github.com/gitstq/ProtocolBridge.git
cd ProtocolBridge

# 方式二：直接下載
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

## 📖 詳細使用指南

### REST → GraphQL 轉換

**輸入檔案 (input.json)**:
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

**執行命令**:
```bash
python cli.py rest2graphql input.json output.graphql
```

**輸出結果 (output.graphql)**:
```graphql
type Query {
  getUsers: [User]
}
```

---

## 🤝 貢獻指南

歡迎提交Issue和Pull Request！

### 開發流程

1. Fork本倉庫
2. 建立特性分支 (`git checkout -b feature/amazing`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing`)
5. 建立Pull Request

---

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

<p align="center">
  <strong>Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a></strong>
</p>
