#!/usr/bin/env python3
"""
OpenAPI to GraphQL Converter
将OpenAPI/Swagger规范转换为GraphQL Schema
"""

import json
import re
from typing import Dict, Any, List


class OpenAPIToGraphQLConverter:
    """OpenAPI Specification to GraphQL Schema Converter"""

    def __init__(self):
        self.types: Dict[str, str] = {}
        self.queries: List[str] = []
        self.mutations: List[str] = []

    def convert(self, openapi_spec: Dict[str, Any]) -> str:
        """
        Convert OpenAPI specification to GraphQL schema

        Args:
            openapi_spec: OpenAPI specification dict

        Returns:
            GraphQL schema string
        """
        # Extract schemas
        if "components" in openapi_spec and "schemas" in openapi_spec["components"]:
            self._convert_schemas(openapi_spec["components"]["schemas"])

        # Extract paths
        if "paths" in openapi_spec:
            self._convert_paths(openapi_spec["paths"])

        return self._build_schema()

    def _convert_schemas(self, schemas: Dict[str, Any]) -> None:
        """Convert OpenAPI schemas to GraphQL types"""
        for name, schema in schemas.items():
            type_name = self._sanitize_name(name)

            if schema.get("type") == "object":
                fields = []
                for prop_name, prop_schema in schema.get("properties", {}).items():
                    gql_type = self._openapi_to_graphql_type(prop_schema)
                    fields.append(f"  {prop_name}: {gql_type}")

                if fields:
                    self.types[type_name] = f"type {type_name} {{\n" + "\n".join(fields) + "\n}}"

            elif schema.get("type") == "array":
                item_schema = schema.get("items", {})
                item_type = self._openapi_to_graphql_type(item_schema)
                self.types[type_name] = f"type {type_name} {{\n  items: [{item_type}]\n}}"

            elif "enum" in schema:
                values = [f'  {v.upper()} = "{v}"' for v in schema["enum"]]
                self.types[type_name] = f"enum {type_name} {{\n" + "\n".join(values) + "\n}}"

    def _convert_paths(self, paths: Dict[str, Any]) -> None:
        """Convert OpenAPI paths to GraphQL Query/Mutation fields"""
        for path, methods in paths.items():
            if not isinstance(methods, dict):
                continue

            for method, details in methods.items():
                if method not in ["get", "post", "put", "delete", "patch"]:
                    continue

                operation_id = details.get("operationId", f"{method}_{path.replace('/', '_')}")
                parameters = details.get("parameters", [])
                responses = details.get("responses", {})

                # Build arguments
                args = []
                for param in parameters:
                    param_name = param.get("name", "")
                    param_in = param.get("in", "query")
                    param_schema = param.get("schema", {})
                    gql_type = self._openapi_to_graphql_type(param_schema)

                    if param_in == "query":
                        args.append(f"{param_name}: {gql_type}")
                    elif param_in == "path":
                        args.append(f"{param_name}: {gql_type}!")

                # Extract response type
                response_type = "JSON"
                for status_code, response in responses.items():
                    if status_code.startswith("2"):
                        if "content" in response:
                            for content_type, content in response["content"].items():
                                if "schema" in content:
                                    response_type = self._openapi_to_graphql_type(content["schema"])
                                    break

                # Build field
                field_name = self._to_camel_case(operation_id)
                summary = details.get("summary", details.get("description", ""))
                arg_str = f"({', '.join(args)})" if args else ""
                field = f"  {field_name}{arg_str}: {response_type}  # {summary}"

                if method == "get":
                    self.queries.append(field)
                else:
                    self.mutations.append(field)

    def _build_schema(self) -> str:
        """Build final GraphQL schema"""
        parts = []

        if self.types:
            parts.extend(self.types.values())

        parts.append("type Query {\n" + "\n".join(self.queries) + "\n}")

        if self.mutations:
            parts.append("type Mutation {\n" + "\n".join(self.mutations) + "\n}")

        return "\n\n".join(parts)

    def _openapi_to_graphql_type(self, schema: Dict) -> str:
        """Convert OpenAPI type to GraphQL type"""
        if "$ref" in schema:
            ref = schema["$ref"]
            type_name = ref.split("/")[-1]
            return self._sanitize_name(type_name)

        schema_type = schema.get("type", "string")

        if schema_type == "array":
            items = schema.get("items", {})
            item_type = self._openapi_to_graphql_type(items)
            return f"[{item_type}]"

        type_mapping = {
            "string": "String",
            "integer": "Int",
            "number": "Float",
            "boolean": "Boolean",
            "file": "Upload",
        }

        return type_mapping.get(schema_type, "JSON")

    def _sanitize_name(self, name: str) -> str:
        """Sanitize name for GraphQL"""
        name = re.sub(r"^(Schema|Model|Object|Data|Entity)$", "", name)
        return name or "UnknownType"

    def _to_camel_case(self, name: str) -> str:
        """Convert snake_case to camelCase"""
        components = name.split("_")
        return components[0] + "".join(x.title() for x in components[1:])


def convert_file(input_path: str, output_path: str) -> None:
    """Convert OpenAPI spec file to GraphQL schema"""
    with open(input_path, "r", encoding="utf-8") as f:
        openapi_spec = json.load(f)

    converter = OpenAPIToGraphQLConverter()
    graphql_schema = converter.convert(openapi_spec)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(graphql_schema)

    print(f"✅ Converted {input_path} to GraphQL schema: {output_path}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) >= 3:
        convert_file(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python openapi_to_graphql.py <input.json> <output.graphql>")
