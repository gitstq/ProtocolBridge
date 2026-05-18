#!/usr/bin/env python3
"""
ProtocolBridge CLI
轻量级API协议智能转换引擎命令行工具

Author: gitstq
License: MIT
"""

import sys
import argparse
from pathlib import Path

from src.rest_to_graphql import RESTToGraphQLConverter
from src.graphql_to_rest import GraphQLToRESTConverter
from src.openapi_to_graphql import OpenAPIToGraphQLConverter
from src.graphql_to_typescript import GraphQLToTypeScriptConverter
from src.proto_generator import ProtoGenerator

__version__ = "1.0.0"


def create_parser():
    """Create argument parser"""
    parser = argparse.ArgumentParser(
        prog="protocol-bridge",
        description="🔌 ProtocolBridge - Lightweight API Protocol Intelligent Conversion Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # REST JSON to GraphQL Schema
  protocol-bridge rest2graphql input.json output.graphql

  # GraphQL Schema to REST OpenAPI
  protocol-bridge graphql2rest input.graphql output.json

  # OpenAPI to GraphQL
  protocol-bridge openapi2graphql input.json output.graphql

  # GraphQL to TypeScript
  protocol-bridge graphql2ts input.graphql output.ts

  # GraphQL to gRPC Proto
  protocol-bridge graphql2proto input.graphql output.proto

Supported conversions:
  ↔ REST JSON <-> GraphQL Schema
  ↔ OpenAPI/Swagger <-> GraphQL Schema
  ↔ GraphQL Schema <-> TypeScript Types
  ↔ GraphQL Schema -> gRPC Proto
        """
    )

    parser.add_argument("--version", action="version", version=f"ProtocolBridge {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Conversion commands")

    # REST to GraphQL
    subparsers.add_parser("rest2graphql", help="Convert REST JSON to GraphQL Schema")
    subparsers.add_parser("graphql2rest", help="Convert GraphQL Schema to REST OpenAPI")
    subparsers.add_parser("openapi2graphql", help="Convert OpenAPI/Swagger to GraphQL")
    subparsers.add_parser("graphql2ts", help="Convert GraphQL Schema to TypeScript Types")
    subparsers.add_parser("graphql2proto", help="Convert GraphQL Schema to gRPC Proto")

    return parser


def convert_rest_to_graphql(input_path: str, output_path: str) -> None:
    """Convert REST JSON to GraphQL"""
    import json

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    converter = RESTToGraphQLConverter()
    result = converter.convert(data)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"✅ Converted REST to GraphQL: {output_path}")


def convert_graphql_to_rest(input_path: str, output_path: str) -> None:
    """Convert GraphQL to REST OpenAPI"""
    with open(input_path, "r", encoding="utf-8") as f:
        schema = f.read()

    converter = GraphQLToRESTConverter()
    result = converter.convert(schema)

    import json
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(f"✅ Converted GraphQL to REST: {output_path}")


def convert_openapi_to_graphql(input_path: str, output_path: str) -> None:
    """Convert OpenAPI to GraphQL"""
    import json

    with open(input_path, "r", encoding="utf-8") as f:
        spec = json.load(f)

    converter = OpenAPIToGraphQLConverter()
    result = converter.convert(spec)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"✅ Converted OpenAPI to GraphQL: {output_path}")


def convert_graphql_to_ts(input_path: str, output_path: str) -> None:
    """Convert GraphQL to TypeScript"""
    with open(input_path, "r", encoding="utf-8") as f:
        schema = f.read()

    converter = GraphQLToTypeScriptConverter()
    result = converter.convert(schema)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"✅ Converted GraphQL to TypeScript: {output_path}")


def convert_graphql_to_proto(input_path: str, output_path: str) -> None:
    """Convert GraphQL to gRPC Proto"""
    with open(input_path, "r", encoding="utf-8") as f:
        schema = f.read()

    generator = ProtoGenerator()
    result = generator.convert(schema)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"✅ Converted GraphQL to Proto: {output_path}")


def main():
    """Main entry point"""
    parser = create_parser()

    if len(sys.argv) < 3:
        parser.print_help()
        print("\n[Shorthand Usage]")
        print("  protocol-bridge rest2graphql <input.json> <output.graphql>")
        print("  protocol-bridge graphql2rest <input.graphql> <output.json>")
        print("  protocol-bridge openapi2graphql <input.json> <output.graphql>")
        print("  protocol-bridge graphql2ts <input.graphql> <output.ts>")
        print("  protocol-bridge graphql2proto <input.graphql> <output.proto>")
        sys.exit(1)

    command = sys.argv[1] if len(sys.argv) > 1 else None
    input_path = sys.argv[2] if len(sys.argv) > 2 else None
    output_path = sys.argv[3] if len(sys.argv) > 3 else None

    try:
        if command == "rest2graphql" and input_path and output_path:
            convert_rest_to_graphql(input_path, output_path)
        elif command == "graphql2rest" and input_path and output_path:
            convert_graphql_to_rest(input_path, output_path)
        elif command == "openapi2graphql" and input_path and output_path:
            convert_openapi_to_graphql(input_path, output_path)
        elif command == "graphql2ts" and input_path and output_path:
            convert_graphql_to_ts(input_path, output_path)
        elif command == "graphql2proto" and input_path and output_path:
            convert_graphql_to_proto(input_path, output_path)
        else:
            parser.print_help()
            sys.exit(1)

    except FileNotFoundError as e:
        print(f"❌ File not found: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
