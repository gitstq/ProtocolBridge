# ProtocolBridge

🔌 **경량 API 프로토콜 스마트 변환 엔진**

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

## 🎉 프로젝트 소개

**ProtocolBridge** 는 경량 API 프로토콜 스마트 변환 엔진으로, 현대 소프트웨어 개발에서 다중 프로토콜 공존의 복잡한 문제를 해결합니다.

### 🔥 핵심 가치

- ⚡ **零의존** - 순수 Python 구현, 추가 패키지 불필요
- 🔄 **멀티 프로토콜 지원** - REST, GraphQL, OpenAPI, gRPC, TypeScript 지원
- 🎯 **원클릭 변환** - 간단한 명령으로 즉시 프로토콜 변환
- 📦 **바로 사용** - 다운로드 후 즉시 실행, 복잡한 설정 불필요
- 🔧 **확장 가능** - 새로운 프로토콜 변환을 쉽게 추가

### 💡 해결하는 문제

1. **레거시 시스템 연동** - REST API를 GraphQL로 빠르게 변환
2. **프론트엔드/백엔드 협업** - TypeScript 타입 정의를 원클릭 생성
3. **마이크로서비스 통신** - GraphQL Schema를 gRPC Proto로 변환
4. **프로토콜 문서 호환** - OpenAPI ↔ GraphQL Schema 양방향 변환

---

## ✨ 핵심 기능

| 기능 | 설명 |
|------|------|
| 🔄 **REST → GraphQL** | REST API 사양을 GraphQL Schema로 변환 |
| 🔄 **GraphQL → REST** | GraphQL Schema를 OpenAPI 사양으로 변환 |
| 🔄 **OpenAPI → GraphQL** | Swagger/OpenAPI를 GraphQL Schema로 변환 |
| 🔄 **GraphQL → TypeScript** | TypeScript 타입 정의 원클릭 생성 |
| 🔄 **GraphQL → gRPC** | ProtoBuf 프로토콜 정의 생성 |
| 🛡️ **안전하고 신뢰할 수 있음** - 로컬 처리, 데이터 외부 유출 없음 |
| ⚡ **고성능** - 즉시 변환, 대기 불필요 |

---

## 🚀 빠른 시작

### 환경 요구사항

- Python 3.8 이상
- 추가 의존성 불필요!

### 설치

```bash
# 방법 1: 리포지토리 복제
git clone https://github.com/gitstq/ProtocolBridge.git
cd ProtocolBridge

# 방법 2: 직접 다운로드
curl -O https://raw.githubusercontent.com/gitstq/ProtocolBridge/main/cli.py
```

### 기본 사용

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

## 📖 자세한 사용 가이드

### REST → GraphQL 변환

**입력 파일 (input.json)**:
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

**명령 실행**:
```bash
python cli.py rest2graphql input.json output.graphql
```

**출력 결과 (output.graphql)**:
```graphql
type Query {
  getUsers: [User]
}
```

---

## 🤝 기여 가이드

Issue와 Pull Request를 환영합니다!

### 개발 흐름

1. 이 리포지토리를 Fork
2. 기능 브랜치 생성 (`git checkout -b feature/amazing`)
3. 변경 사항 커밋 (`git commit -m 'feat: add amazing feature'`)
4. 브랜치에 푸시 (`git push origin feature/amazing`)
5. Pull Request 생성

---

## 📄 라이선스

이 프로젝트는 [MIT License](LICENSE)로 공개되어 있습니다.

---

<p align="center">
  <strong>Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a></strong>
</p>
