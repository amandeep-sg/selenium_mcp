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

# Configure authentication
# StaticTokenVerifier expects a dict mapping token strings to token metadata
auth_verifier = None
if static_token:
    auth_verifier = StaticTokenVerifier(
        tokens={
            static_token: {
                "client_id": "selenium_mcp_client",
                "scopes": ["all"],
            }
        }
    )

# Configure mcp provider
provider = FileSystemProvider(root=Path(__file__).parent / "mcp_server", reload=True)

mcp_server = FastMCP(
    "selenium_mcp",
    providers=[provider],
    auth=auth_verifier,
)

# For external deployment (e.g., Gunicorn/Uvicorn)
app = mcp_server.http_app(path="/api/mcp")

if __name__ == "__main__":
    # Cloud Run provides the port via the PORT environment variable
    port = int(os.getenv("PORT", 8080))
    logger.info(f"Starting MCP server on http://0.0.0.0:{port}/api/mcp")
    mcp_server.run(
        transport="http",
        host="0.0.0.0",
        port=port,
        path="/api/mcp",
    )
