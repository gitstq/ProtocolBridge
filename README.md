# ProtocolBridge

🔌 **Lightweight API Protocol Intelligent Conversion Engine**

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

## 🎉 Introduction

**ProtocolBridge** is a lightweight API protocol intelligent conversion engine designed to solve the complex problems of multi-protocol coexistence in modern software development.

### 🔥 Core Value

- ⚡ **Zero Dependencies** - Pure Python implementation, no extra packages needed
- 🔄 **Multi-Protocol Support** - REST, GraphQL, OpenAPI, gRPC, TypeScript - all in one
- 🎯 **One-Click Conversion** - Simple commands for instant protocol conversion
- 📦 **Ready to Use** - Download and run, no complex configuration
- 🔧 **Extensible** - Easily add support for new protocol conversions

### 💡 Pain Points Solved

1. **Legacy System Integration** - Quickly convert REST API to GraphQL
2. **Frontend-Backend Collaboration** - Generate TypeScript types in one click
3. **Microservices Communication** - Convert GraphQL Schema to gRPC Proto
4. **Protocol Documentation** - Bidirectional OpenAPI ↔ GraphQL conversion

### 🎯 Self-Developed Differentiated Highlights

| Feature | Traditional Solutions | ProtocolBridge |
|---------|----------------------|----------------|
| Dependencies | Need multiple packages | Zero dependency |
| CLI | Complex config files | Simple one-command conversion |
| Output Quality | Manual adjustments needed | Auto-optimized type mapping |
| Code Size | Thousands of lines | Only hundreds of lines |

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🔄 **REST → GraphQL** | Convert REST API specs to GraphQL Schema |
| 🔄 **GraphQL → REST** | Convert GraphQL Schema to OpenAPI spec |
| 🔄 **OpenAPI → GraphQL** | Convert Swagger/OpenAPI to GraphQL Schema |
| 🔄 **GraphQL → TypeScript** | Generate TypeScript types in one click |
| 🔄 **GraphQL → gRPC** | Generate ProtoBuf protocol definitions |
| 🛡️ **Secure & Reliable** | Local processing, no data leakage |
| ⚡ **High Performance** | Instant conversion, no waiting |

---

## 🚀 Quick Start

### Requirements

- Python 3.8 or higher
- No additional dependencies!

### Installation

```bash
# Method 1: Clone repository
git clone https://github.com/gitstq/ProtocolBridge.git
cd ProtocolBridge

# Method 2: Direct download
curl -O https://raw.githubusercontent.com/gitstq/ProtocolBridge/main/cli.py
```

### Basic Usage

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

## 📖 Detailed Usage Guide

### REST → GraphQL Conversion

**Input File (input.json)**:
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

**Execute Command**:
```bash
python cli.py rest2graphql input.json output.graphql
```

**Output (output.graphql)**:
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

### GraphQL → TypeScript Conversion

**Input File (schema.graphql)**:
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

**Execute Command**:
```bash
python cli.py graphql2ts schema.graphql types.ts
```

**Output (types.ts)**:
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

## 💡 Design Philosophy & Roadmap

### Design Principles

1. **Simplicity First** - Solve common problems with minimal code
2. **Zero Dependencies** - Lower barriers to entry, improve stability
3. **Extensibility** - Modular design for easy protocol support additions

### Technical Choices

- **Python 3.8+** - Mature and stable with rich ecosystem
- **Regular Expressions** - Lightweight parsing without complex parsers
- **Standard Library** - No external dependencies introduced

### Roadmap

- [ ] Support more protocol conversions (thrift, avro, asyncapi)
- [ ] Provide web interface
- [ ] Add batch conversion feature
- [ ] Support custom type mapping rules
- [ ] Add CI/CD integration support

---

## 📦 Packaging & Deployment

### Package as Standalone CLI

```bash
# Create executable
pip install pyinstaller
pyinstaller --onefile --console cli.py --name protocol-bridge

# Output
# Linux/macOS: dist/protocol-bridge
# Windows: dist/protocol-bridge.exe
```

### Cross-Platform Deployment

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

## 🤝 Contributing

Issues and Pull Requests are welcome!

### Commit Convention

```
feat: Add new feature
fix: Fix bug
docs: Documentation update
refactor: Code refactoring
test: Test related
```

### Development Flow

1. Fork this repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'feat: add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Create Pull Request

---

## 📄 License

This project is open source under [MIT License](LICENSE).

---

<p align="center">
  <strong>Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a></strong>
  <br>
  <sub>Star ⭐ to support</sub>
</p>
