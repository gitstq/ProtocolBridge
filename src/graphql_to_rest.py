#!/usr/bin/env python3
"""
GraphQL to REST Converter
将GraphQL Schema转换为REST API规范
"""

import json
import re
from typing import Dict, List, Any, Optional


class GraphQLToRESTConverter:
    """GraphQL Schema to REST API Specification Converter"""

    def __init__(self):
        self.types: Dict[str, Dict] = {}
        self.queries: List[Dict] = []
        self.mutations: List[Dict] = []

    def convert(self, graphql_schema: str) -> Dict[str, Any]:
        """
        Convert GraphQL schema to OpenAPI specification

        Args:
            graphql_schema: GraphQL schema string

        Returns:
            OpenAPI specification dict
        """
        self._parse_schema(graphql_schema)
        return self._generate_openapi()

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

            fields = {}
            for line in fields_str.split("\n"):
                line = line.strip()
                if not line:
                    continue

                field_match = re.match(r"(\w+)(?::\s*|\s+)(.+?)(?:\s*\(|$)", line)
                if field_match:
                    field_name = field_match.group(1)
                    field_type = field_match.group(2).strip()
                    fields[field_name] = field_type

            if type_name not in ["Query", "Mutation"]:
                self.types[type_name] = {"type": "object", "properties": fields}

        # Parse Query type
        query_pattern = r"type\s+Query\s*\{([^}]+)\}"
        for match in re.finditer(query_pattern, schema):
            fields_str = match.group(1)
            self._parse_operation_fields(fields_str, "get")

        # Parse Mutation type
        mutation_pattern = r"type\s+Mutation\s*\{([^}]+)\}"
        for match in re.finditer(mutation_pattern, schema):
            fields_str = match.group(1)
            self._parse_operation_fields(fields_str, "post")

    def _parse_operation_fields(self, fields_str: str, default_method: str) -> None:
        """Parse operation fields"""
        for line in fields_str.split("\n"):
            line = line.strip()
            if not line:
                continue

            # Extract operation details
            parts = line.split(":")
            if len(parts) < 2:
                continue

            field_name = parts[0].strip()
            rest = ":".join(parts[1:]).strip()

            # Parse arguments
            args = {}
            args_match = re.search(r"\(([^)]+)\)", rest)
            if args_match:
                args_str = args_match.group(1)
                for arg in args_str.split(","):
                    arg = arg.strip()
                    if ":" in arg:
                        name, type_ = arg.split(":")
                        args[name.strip()] = type_.strip().replace("!", "")

            # Extract return type
            return_type = re.sub(r"\([^)]*\)", "", rest).strip()

            operation = {
                "name": field_name,
                "args": args,
                "returnType": return_type.replace("!", ""),
                "method": "post" if "create" in field_name or "update" in field_name or "delete" in field_name else default_method,
            }

            if default_method == "get":
                self.queries.append(operation)
            else:
                self.mutations.append(operation)

    def _generate_openapi(self) -> Dict[str, Any]:
        """Generate OpenAPI specification"""
        paths = {}

        # Convert queries to GET endpoints
        for query in self.queries:
            path = f"/{self._to_kebab_case(query['name'])}"
            paths[path] = {
                "get": {
                    "operationId": query["name"],
                    "summary": f"Query: {query['name']}",
                    "parameters": self._convert_args_to_params(query["args"]),
                    "responses": {
                        "200": {
                            "description": "Successful response",
                            "content": {
                                "application/json": {
                                    "schema": {"$ref": f"#/components/schemas/{query['returnType']}"}
                                }
                            }
                        }
                    }
                }
            }

        # Convert mutations to POST endpoints
        for mutation in self.mutations:
            path = f"/{self._to_kebab_case(mutation['name'])}"
            method = mutation["method"]
            paths[path] = {
                method: {
                    "operationId": mutation["name"],
                    "summary": f"Mutation: {mutation['name']}",
                    "parameters": self._convert_args_to_params(mutation["args"]),
                    "requestBody": {
                        "content": {
                            "application/json": {
                                "schema": {"$ref": f"#/components/schemas/{mutation['returnType']}"}
                            }
                        }
                    },
                    "responses": {
                        "200": {
                            "description": "Successful response",
                            "content": {
                                "application/json": {
                                    "schema": {"$ref": f"#/components/schemas/{mutation['returnType']}"}
                                }
                            }
                        }
                    }
                }
            }

        # Generate schemas
        schemas = {}
        for type_name, type_def in self.types.items():
            schema = {"type": "object", "properties": {}}
            for field_name, field_type in type_def.get("properties", {}).items():
                schema["properties"][field_name] = self._graphql_to_openapi_type(field_type)
            schemas[type_name] = schema

        return {
            "openapi": "3.0.0",
            "info": {
                "title": "GraphQL to REST API",
                "version": "1.0.0",
                "description": "Generated from GraphQL Schema by ProtocolBridge"
            },
            "paths": paths,
            "components": {"schemas": schemas}
        }

    def _convert_args_to_params(self, args: Dict[str, str]) -> List[Dict]:
        """Convert GraphQL arguments to OpenAPI parameters"""
        params = []
        for name, type_ in args.items():
            param = {
                "name": name,
                "in": "query",
                "schema": self._graphql_to_openapi_type(type_)
            }
            if "!" in type_:
                param["required"] = True
            params.append(param)
        return params

    def _graphql_to_openapi_type(self, gql_type: str) -> Dict:
        """Convert GraphQL type to OpenAPI schema"""
        if gql_type.startswith("["):
            # Array type
            inner = gql_type.strip("[]")
            return {"type": "array", "items": self._graphql_to_openapi_type(inner)}

        type_mapping = {
            "String": {"type": "string"},
            "Int": {"type": "integer"},
            "Float": {"type": "number"},
            "Boolean": {"type": "boolean"},
            "ID": {"type": "string"},
            "DateTime": {"type": "string", "format": "date-time"},
        }

        if gql_type in type_mapping:
            return type_mapping[gql_type]

        return {"$ref": f"#/components/schemas/{gql_type}"}

    def _to_kebab_case(self, name: str) -> str:
        """Convert CamelCase to kebab-case"""
        s1 = re.sub("(.)([A-Z][a-z]+)", r"\1-\2", name)
        return re.sub("([a-z0-9])([A-Z])", r"\1-\2", s1).lower()


def convert_file(input_path: str, output_path: str) -> None:
    """Convert GraphQL schema file to OpenAPI specification"""
    with open(input_path, "r", encoding="utf-8") as f:
        graphql_schema = f.read()

    converter = GraphQLToRESTConverter()
    openapi_spec = converter.convert(graphql_schema)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(openapi_spec, f, indent=2, ensure_ascii=False)

    print(f"✅ Converted {input_path} to OpenAPI spec: {output_path}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) >= 3:
        convert_file(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python graphql_to_rest.py <input.graphql> <output.json>")
