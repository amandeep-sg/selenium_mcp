import os
import asyncio
from dotenv import load_dotenv
from pathlib import Path
from fastmcp import FastMCP
from fastmcp.server.providers import FileSystemProvider
import logging

# Load environment variables
load_dotenv(".env")

# Get Gemini API key from env variables
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Configure logging
logging.basicConfig(
    filename="test.log",
    filemode="w",
    format="%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s",
    level=logging.INFO,
    force=True,
)

# Get logger instances
logger = logging.getLogger(__name__)

# Configure selenium logger
selenium_logger = logging.getLogger("selenium")
selenium_logger.setLevel(logging.INFO)

# Configure mcp provider
provider = FileSystemProvider(root=Path(__file__).parent / "mcp_server", reload=True)

mcp_Server = FastMCP(
    "selenium_mcp",
    providers=[provider],
)
