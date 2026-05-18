#!/usr/bin/env python3
"""
Proto Generator
从GraphQL Schema生成gRPC Protobuf定义
"""

import re
from typing import Dict, List, Any


class ProtoGenerator:
    """GraphQL Schema to gRPC Proto Generator"""

    def __init__(self):
        self.messages: Dict[str, str] = {}
        self.services: Dict[str, List[str]] = {}

    def convert(self, graphql_schema: str, service_name: str = "ProtocolBridge") -> str:
        """
        Convert GraphQL schema to gRPC Proto definition

        Args:
            graphql_schema: GraphQL schema string
            service_name: Name for the gRPC service

        Returns:
            Proto file content
        """
        self._parse_schema(graphql_schema)
        return self._generate_proto(service_name)

    def _parse_schema(self, schema: str) -> None:
        """Parse GraphQL schema"""
        # Remove comments
        schema = re.sub(r'"""[\s\S]*?"""', "", schema)
        schema = re.sub(r"#.*$", "", schema, flags=re.MULTILINE)

        # Parse types
        type_pattern = r"type\s+(\w+)\s*\{([^}]+)\}"
        for match in re.finditer(type_pattern, schema):
            type_name = match.group(1)
            fields_str = match.group(2)

            if type_name in ["Query", "Mutation"]:
                continue

            fields = []
            for line in fields_str.split("\n"):
                line = line.strip()
                if not line:
                    continue

                field_match = re.match(r"(\w+)(?::\s*|\s+)(.+?)(?:\s*\(|$)", line)
                if field_match:
                    field_name = field_match.group(1)
                    field_type = field_match.group(2).strip().replace("!", "")
                    proto_field = self._graphql_to_proto_field(field_name, field_type)
                    fields.append(proto_field)

            if fields:
                self.messages[type_name] = fields

    def _generate_proto(self, service_name: str) -> str:
        """Generate Proto file"""
        lines = [
            'syntax = "proto3";',
            "",
            "package protocolbridge;",
            "",
            "option go_package = \"github.com/gitstq/protocolbridge/gen/go;protocolbridge\";",
            "",
        ]

        # Add messages
        for msg_name, fields in self.messages.items():
            lines.append(f"message {msg_name} {{")
            for idx, field in enumerate(fields, 1):
                lines.append(f"  {field} {idx>0};")
            lines.append("}")

            # Add request/response messages for RPC
            lines.append(f"message {msg_name}Request {{")
            for idx, field in enumerate(fields, 1):
                lines.append(f"  {field} {idx>0};")
            lines.append("}")

            lines.append(f"message {msg_name}Response {{")
            lines.append(f"  {msg_name} data = 1;")
            lines.append("  bool success = 2;")
            lines.append("  string message = 3;")
            lines.append("}")
            lines.append("")

        # Add service
        lines.append(f"service {service_name}Service {{")
        for msg_name in self.messages.keys():
            rpc_name = self._to_camel_case(msg_name)
            lines.append(f"  rpc {rpc_name}({msg_name}Request) returns ({msg_name}Response);")
        lines.append("}")

        return "\n".join(lines)

    def _graphql_to_proto_field(self, field_name: str, field_type: str) -> str:
        """Convert GraphQL field to Proto field"""
        proto_type = self._graphql_to_proto_type(field_type)
        proto_field_name = self._to_snake_case(field_name)
        return f"{proto_type} {proto_field_name} = 1;"

    def _graphql_to_proto_type(self, gql_type: str) -> str:
        """Convert GraphQL type to Proto type"""
        if gql_type.startswith("["):
            inner = gql_type.strip("[]")
            proto_inner = self._graphql_to_proto_type(inner)
            return f"repeated {proto_inner}"

        type_mapping = {
            "String": "string",
            "Int": "int32",
            "Float": "double",
            "Boolean": "bool",
            "ID": "string",
            "DateTime": "string",
        }

        return type_mapping.get(gql_type, "string")

    def _to_snake_case(self, name: str) -> str:
        """Convert CamelCase to snake_case"""
        s1 = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", name)
        return re.sub("([a-z0-9])([A-Z])", r"\1_\2", s1).lower()

    def _to_camel_case(self, name: str) -> str:
        """Convert snake_case to camelCase"""
        components = name.split("_")
        return components[0] + "".join(x.title() for x in components[1:])


def convert_file(input_path: str, output_path: str) -> None:
    """Convert GraphQL schema file to Proto file"""
    with open(input_path, "r", encoding="utf-8") as f:
        graphql_schema = f.read()

    generator = ProtoGenerator()
    proto_content = generator.convert(graphql_schema)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(proto_content)

    print(f"✅ Converted {input_path} to Proto: {output_path}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) >= 3:
        convert_file(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python proto_generator.py <input.graphql> <output.proto>")
