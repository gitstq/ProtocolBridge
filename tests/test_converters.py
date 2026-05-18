#!/usr/bin/env python3
"""
ProtocolBridge Test Suite
"""

import unittest
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.rest_to_graphql import RESTToGraphQLConverter
from src.graphql_to_rest import GraphQLToRESTConverter
from src.openapi_to_graphql import OpenAPIToGraphQLConverter
from src.graphql_to_typescript import GraphQLToTypeScriptConverter
from src.proto_generator import ProtoGenerator


class TestRESTToGraphQL(unittest.TestCase):
    """Test REST to GraphQL conversion"""

    def setUp(self):
        self.converter = RESTToGraphQLConverter()

    def test_convert_simple_rest(self):
        """Test simple REST spec conversion"""
        rest_spec = {
            "paths": {
                "/users": {
                    "get": {
                        "operationId": "getUsers",
                        "responses": {"200": {"content": {"application/json": {"schema": {"type": "array"}}}}}
                    }
                }
            }
        }
        result = self.converter.convert(rest_spec)
        self.assertIn("getUsers", result)
        self.assertIn("Query", result)

    def test_convert_with_definitions(self):
        """Test REST spec with definitions"""
        rest_spec = {
            "paths": {
                "/user": {
                    "get": {
                        "operationId": "getUser",
                        "responses": {"200": {"content": {"application/json": {"schema": {"$ref": "#/definitions/User"}}}}}
                    }
                }
            },
            "definitions": {
                "User": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer"},
                        "name": {"type": "string"}
                    }
                }
            }
        }
        result = self.converter.convert(rest_spec)
        self.assertIn("type User", result)


class TestGraphQLToREST(unittest.TestCase):
    """Test GraphQL to REST conversion"""

    def setUp(self):
        self.converter = GraphQLToRESTConverter()

    def test_convert_simple_graphql(self):
        """Test simple GraphQL schema conversion"""
        schema = """
        type User {
            id: ID!
            name: String!
        }

        type Query {
            users: [User]
        }
        """
        result = self.converter.convert(schema)
        self.assertIn("openapi", result)
        self.assertIn("paths", result)


class TestOpenAPIToGraphQL(unittest.TestCase):
    """Test OpenAPI to GraphQL conversion"""

    def setUp(self):
        self.converter = OpenAPIToGraphQLConverter()

    def test_convert_openapi(self):
        """Test OpenAPI spec conversion"""
        openapi_spec = {
            "paths": {
                "/users": {
                    "get": {
                        "operationId": "getUsers",
                        "summary": "Get all users"
                    }
                }
            },
            "components": {
                "schemas": {
                    "User": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer"},
                            "name": {"type": "string"}
                        }
                    }
                }
            }
        }
        result = self.converter.convert(openapi_spec)
        self.assertIn("type User", result)
        self.assertIn("getUsers", result)


class TestGraphQLToTypeScript(unittest.TestCase):
    """Test GraphQL to TypeScript conversion"""

    def setUp(self):
        self.converter = GraphQLToTypeScriptConverter()

    def test_convert_simple_schema(self):
        """Test simple GraphQL schema to TypeScript"""
        schema = """
        type User {
            id: ID!
            name: String!
            email: String
        }

        type Query {
            users: [User]
        }
        """
        result = self.converter.convert(schema)
        self.assertIn("interface User", result)
        self.assertIn("id: ID", result)

    def test_convert_with_enum(self):
        """Test GraphQL enum to TypeScript"""
        schema = """
        enum UserRole {
            ADMIN
            USER
            GUEST
        }

        type User {
            id: ID!
            role: UserRole
        }
        """
        result = self.converter.convert(schema)
        self.assertIn("enum UserRole", result)
        self.assertIn("ADMIN", result)


class TestProtoGenerator(unittest.TestCase):
    """Test GraphQL to Proto conversion"""

    def setUp(self):
        self.generator = ProtoGenerator()

    def test_generate_proto(self):
        """Test Proto generation from GraphQL"""
        schema = """
        type User {
            id: ID!
            name: String!
            age: Int
        }

        type Query {
            users: [User]
        }
        """
        result = self.generator.convert(schema)
        self.assertIn("syntax", result)
        self.assertIn("message User", result)
        self.assertIn("service", result)


if __name__ == "__main__":
    unittest.main()
