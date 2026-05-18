#!/usr/bin/env python3
"""
REST to GraphQL Converter
将REST API规范转换为GraphQL Schema
"""

import json
import re
from typing import Dict, List, Any, Optional


class RESTToGraphQLConverter:
    """REST API to GraphQL Schema Converter"""

    def __init__(self):
        self.type_definitions: Dict[str, str] = {}
        self.query_fields: List[str] = []
        self.mutation_fields: List[str] = []

    def convert(self, rest_spec: Dict[str, Any]) -> str:
        """
        Convert REST API specification to GraphQL schema

        Args:
            rest_spec: REST API specification (dict with paths, definitions, etc.)

        Returns:
            GraphQL schema string
        """
        schema_parts = []

        # Handle OpenAPI 3.x format
        if "paths" in rest_spec:
            self._convert_openapi_paths(rest_spec["paths"])

        # Handle definitions/schemas
        if "definitions" in rest_spec:
            self._convert_definitions(rest_spec["definitions"])
        elif "components" in rest_spec and "schemas" in rest_spec["components"]:
            self._convert_definitions(rest_spec["components"]["schemas"])

        # Build schema
        schema_parts.append("type Query {\n  " + "\n  ".join(self.query_fields) + "\n}")

        if self.mutation_fields:
            schema_parts.append("type Mutation {\n  " + "\n  ".join(self.mutation_fields) + "\n}")

        # Add type definitions
        for type_def in self.type_definitions.values():
            schema_parts.append(type_def)

        return "\n\n".join(schema_parts)

    def _convert_openapi_paths(self, paths: Dict[str, Any]) -> None:
        """Convert OpenAPI paths to Query/Mutation fields"""
        for path, methods in paths.items():
            if not isinstance(methods, dict):
                continue

            for method, details in methods.items():
                if method not in ["get", "post", "put", "delete", "patch"]:
                    continue

                operation_id = details.get("operationId", self._generate_operation_id(method, path))
                summary = details.get("summary", "")
                parameters = details.get("parameters", [])
                request_body = details.get("requestBody")
                responses = details.get("responses", {})

                # Extract input and output types
                input_type = self._extract_input_type(parameters, request_body)
                output_type = self._extract_output_type(responses)

                # Generate GraphQL field
                field = self._generate_graphql_field(
                    operation_id, method, path, parameters, input_type, output_type, summary
                )

                if method in ["post", "put", "delete", "patch"]:
                    self.mutation_fields.append(field)
                else:
                    self.query_fields.append(field)

    def _convert_definitions(self, definitions: Dict[str, Any]) -> None:
        """Convert REST definitions to GraphQL types"""
        for name, definition in definitions.items():
            type_name = self._sanitize_type_name(name)
            fields = []

            if "properties" in definition:
                for prop_name, prop_details in definition["properties"].items():
                    gql_type = self._openapi_to_graphql_type(prop_details)
                    fields.append(f"  {prop_name}: {gql_type}")

            if fields:
                self.type_definitions[type_name] = f"type {type_name} {{\n" + "\n".join(fields) + "\n}}"

    def _generate_graphql_field(
        self,
        operation_id: str,
        method: str,
        path: str,
        parameters: List[Dict],
        input_type: str,
        output_type: str,
        summary: str,
    ) -> str:
        """Generate GraphQL field definition"""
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

        field_name = self._camel_to_snake(operation_id)

        if args:
            return f"  {field_name}({', '.join(args)}): {output_type}  # {summary}"
        return f"  {field_name}: {output_type}  # {summary}"

    def _extract_input_type(self, parameters: List[Dict], request_body: Any) -> str:
        """Extract input type from parameters and request body"""
        if request_body:
            if "$ref" in request_body:
                return self._resolve_ref(request_body["$ref"])
            elif "content" in request_body:
                for content_type, content in request_body["content"].items():
                    if "schema" in content:
                        return self._openapi_to_graphql_type(content["schema"])
        return "JSON"

    def _extract_output_type(self, responses: Dict[str, Any]) -> str:
        """Extract output type from responses"""
        for status_code, response in responses.items():
            if status_code.startswith("2"):
                if "$ref" in response:
                    return self._resolve_ref(response["$ref"])
                elif "content" in response:
                    for content_type, content in response["content"].items():
                        if "schema" in content:
                            return self._openapi_to_graphql_type(content["schema"])
        return "JSON"

    def _openapi_to_graphql_type(self, schema: Dict[str, Any]) -> str:
        """Convert OpenAPI type to GraphQL type"""
        if "$ref" in schema:
            return self._resolve_ref(schema["$ref"])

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
            "object": "JSON",
            "file": "Upload",
        }

        return type_mapping.get(schema_type, "String")

    def _resolve_ref(self, ref: str) -> str:
        """Resolve $ref to type name"""
        parts = ref.split("/")
        type_name = parts[-1]
        return self._sanitize_type_name(type_name)

    def _sanitize_type_name(self, name: str) -> str:
        """Sanitize type name for GraphQL"""
        # Remove common prefixes
        name = re.sub(r"^(Schema|Model|Object|Data|Entity)$", "", name)
        return name or "UnknownType"

    def _generate_operation_id(self, method: str, path: str) -> str:
        """Generate operation ID from method and path"""
        clean_path = path.strip("/").replace("/", "_")
        return f"{method}_{clean_path}"

    def _camel_to_snake(self, name: str) -> str:
        """Convert CamelCase to snake_case"""
        s1 = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", name)
        return re.sub("([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def convert_file(input_path: str, output_path: str) -> None:
    """Convert REST spec file to GraphQL schema"""
    with open(input_path, "r", encoding="utf-8") as f:
        rest_spec = json.load(f)

    converter = RESTToGraphQLConverter()
    graphql_schema = converter.convert(rest_spec)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(graphql_schema)

    print(f"✅ Converted {input_path} to GraphQL schema: {output_path}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) >= 3:
        convert_file(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python rest_to_graphql.py <input.json> <output.graphql>")
