import os
import asyncio
from dotenv import load_dotenv
from pathlib import Path
from fastmcp import FastMCP
from fastmcp.server.providers import FileSystemProvider
from fastmcp.server.auth.providers.jwt import StaticTokenVerifier
from typing import List

##internal modules
from utils.logger import logging

# Load environment variables
load_dotenv(".env")

# Get logger instances
logger = logging.getLogger(__name__)

# STATIC_KEY for bearer token
static_token = os.getenv("AUTH_KEY")

if not static_token:
    logger.warning("AUTH_KEY not set in .env. Authentication may fail.")

# auth verifier
auth_verifier = StaticTokenVerifier(
    tokens={
        static_token: {
            "client_id": "selenium_mcp_client",
            "scopes": ["all"],
        }
    }
)

# Configure mcp provider. It discovers these files at startup, so you can add new tools without modifying your server file.
provider = FileSystemProvider(root=Path(__file__).parent / "mcp_server", reload=False)

mcp = FastMCP(
    "selenium_mcp",
    providers=[provider],
    auth=auth_verifier,
)

# For external deployment (e.g., Gunicorn/Uvicorn)
app = mcp.http_app(path="/api/mcp")
