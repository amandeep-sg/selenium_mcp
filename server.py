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
static_token = os.getenv("STATIC_KEY")
if not static_token:
    logger.warning("STATIC_KEY not set in .env. Authentication may fail.")

# Configure authentication
# StaticTokenVerifier expects a dict mapping token strings to token metadata
auth_verifier = None
if static_token:
    auth_verifier = StaticTokenVerifier(
        tokens={
            static_token: {
                "client_id": "selenium_client",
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
    ssl_config = {}
    if os.path.exists("key.pem") and os.path.exists("cert.pem"):
        ssl_config = {
            "ssl_keyfile": "key.pem",
            "ssl_certfile": "cert.pem",
        }
        logger.info("SSL certificates found. Starting server over HTTPS.")
    else:
        logger.info("SSL certificates not found. Starting server over HTTP.")

    mcp_server.run(
        transport="http",
        host="0.0.0.0",
        port=8000,
        path="/api/mcp",
        uvicorn_config=ssl_config,
    )
