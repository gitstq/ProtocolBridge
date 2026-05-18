#!/usr/bin/env python3
"""
ProtocolBridge - Lightweight API Protocol Intelligent Conversion Engine
轻量级API协议智能转换引擎

Supported conversions:
- REST JSON <-> GraphQL
- REST JSON <-> gRPC Proto
- OpenAPI/Swagger <-> GraphQL Schema
- GraphQL Schema <-> TypeScript Types

Author: gitstq
License: MIT
"""

__version__ = "1.0.0"
__author__ = "gitstq"

from .rest_to_graphql import RESTToGraphQLConverter
from .graphql_to_rest import GraphQLToRESTConverter
from .openapi_to_graphql import OpenAPIToGraphQLConverter
from .graphql_to_typescript import GraphQLToTypeScriptConverter
from .proto_generator import ProtoGenerator

__all__ = [
    "RESTToGraphQLConverter",
    "GraphQLToRESTConverter",
    "OpenAPIToGraphQLConverter",
    "GraphQLToTypeScriptConverter",
    "ProtoGenerator",
]
