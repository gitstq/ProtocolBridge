# ProtocolBridge

🔌 **轻量级API协议智能转换引擎**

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

## 🎉 项目介绍

**ProtocolBridge** 是一款轻量级API协议智能转换引擎，旨在解决现代软件开发中多协议共存的复杂问题。

### 🔥 核心价值

- ⚡ **零依赖** - 纯Python实现，无需安装额外依赖
- 🔄 **多协议支持** - REST、GraphQL、OpenAPI、gRPC、TypeScript一网打尽
- 🎯 **一键转换** - 简单命令即可完成协议转换
- 📦 **开箱即用** - 下载即可运行，无需复杂配置
- 🔧 **可扩展** - 轻松添加新的协议转换支持

### 💡 解决的痛点

1. **遗留系统对接** - 快速将REST API转换为GraphQL
2. **前后端协作** - 一键生成TypeScript类型定义
3. **微服务通信** - GraphQL Schema转换为gRPC Proto
4. **协议文档互通** - OpenAPI与GraphQL Schema互转

### 🎯 自研差异化亮点

| 特性 | 传统方案 | ProtocolBridge |
|------|----------|----------------|
| 安装依赖 | 需要安装多个包 | 零依赖 |
| 命令行 | 复杂的配置文件 | 简洁命令一键转换 |
| 输出质量 | 需要手动调整 | 自动优化类型映射 |
| 代码量 | 数千行 | 仅数百行核心代码 |

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔄 **REST → GraphQL** | 将REST API规范转换为GraphQL Schema |
| 🔄 **GraphQL → REST** | 将GraphQL Schema转换为OpenAPI规范 |
| 🔄 **OpenAPI → GraphQL** | 将Swagger/OpenAPI转换为GraphQL Schema |
| 🔄 **GraphQL → TypeScript** | 一键生成TypeScript类型定义 |
| 🔄 **GraphQL → gRPC** | 生成ProtoBuf协议定义 |
| 🛡️ **安全可靠** | 本地处理，数据不外传 |
| ⚡ **高性能** | 即时转换，无需等待 |

---

## 🚀 快速开始

### 环境要求

- Python 3.8 或更高版本
- 无需其他依赖！

### 安装

```bash
# 方式一：克隆仓库
git clone https://github.com/gitstq/ProtocolBridge.git
cd ProtocolBridge

# 方式二：直接下载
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

## 📖 详细使用指南

### REST → GraphQL 转换

**输入文件 (input.json)**:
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
  },
  "components": {
    "schemas": {
      "User": {
        "type": "object",
        "properties": {
          "id": {"type": "integer"},
          "name": {"type": "string"},
          "email": {"type": "string"}
        }
      }
    }
  }
}
```

**执行命令**:
```bash
python cli.py rest2graphql input.json output.graphql
```

**输出结果 (output.graphql)**:
```graphql
type User {
  id: Int
  name: String
  email: String
}

type Query {
  getUsers: [User]
}
```

### GraphQL → TypeScript 转换

**输入文件 (schema.graphql)**:
```graphql
type User {
  id: ID!
  name: String!
  email: String!
  createdAt: DateTime
}

type Query {
  users: [User]
  user(id: ID!): User
}
```

**执行命令**:
```bash
python cli.py graphql2ts schema.graphql types.ts
```

**输出结果 (types.ts)**:
```typescript
interface User {
  id: ID;
  name: String;
  email: String;
  createdAt?: DateTime;
}

interface Query {
  users?: [User];
  user(id: ID): User;
}

type JSON = string | number | boolean | null | JSONObject | JSONArray;
```

---

## 💡 设计思路与迭代规划

### 设计理念

1. **简洁至上** - 用最少的代码解决最常见的问题
2. **零依赖** - 降低使用门槛，提高稳定性
3. **可扩展** - 模块化设计，便于添加新协议支持

### 技术选型

- **Python 3.8+** - 成熟稳定，生态丰富
- **正则表达式** - 轻量级解析，无需复杂Parser
- **标准库** - 不引入外部依赖

### 后续规划

- [ ] 支持更多协议转换 (thrift, avro, asyncapi)
- [ ] 提供Web界面
- [ ] 增加批量转换功能
- [ ] 支持自定义类型映射规则
- [ ] 添加CI/CD集成支持

---

## 📦 打包与部署

### 打包为独立CLI工具

```bash
# 创建可执行文件
pip install pyinstaller
pyinstaller --onefile --console cli.py --name protocol-bridge

# 打包产物
# Linux/macOS: dist/protocol-bridge
# Windows: dist/protocol-bridge.exe
```

### 跨平台部署

```bash
# Linux
chmod +x dist/protocol-bridge
sudo mv dist/protocol-bridge /usr/local/bin/

# macOS
chmod +x dist/protocol-bridge
sudo mv dist/protocol-bridge /usr/local/bin/

# Windows
move dist\protocol-bridge.exe C:\Windows\System32\
```

---

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

### 提交规范

```
feat: 新增功能
fix: 修复问题
docs: 文档更新
refactor: 代码重构
test: 测试相关
```

### 开发流程

1. Fork本仓库
2. 创建特性分支 (`git checkout -b feature/amazing`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing`)
5. 创建Pull Request

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

<p align="center">
  <strong>Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a></strong>
  <br>
  <sub>Star ⭐ 支持一下</sub>
</p>
