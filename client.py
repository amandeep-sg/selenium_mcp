import asyncio
import os
from fastmcp import Client
from fastmcp.client.auth import BearerAuth
from google import genai
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List


##internal modules
from utils.logger import logging

# Load environment variables
load_dotenv(".env")

# Get logger instances
logger = logging.getLogger(__name__)

# Get API keys and tokens from env variables
gemini_api_key = os.getenv("GEMINI_API_KEY")
static_token = os.getenv("AUTH_KEY")

import httpx
from fastmcp.client.transports.http import StreamableHttpTransport

## MCP client using HTTPS and Bearer Token
# Change this URL to your deployed server URL
mcp_server_url = "http://localhost:8080/api/mcp"

auth = BearerAuth(token=static_token) if static_token else None


# Custom factory to bypass SSL verification for self-signed certs (e.g., local testing)
def client_factory(**kwargs):
    return httpx.AsyncClient(verify=False, **kwargs)


transport = StreamableHttpTransport(
    mcp_server_url, httpx_client_factory=client_factory, auth=auth
)
mcp_client = Client(transport)
gemini_client = genai.Client(api_key=gemini_api_key)


class URLS(BaseModel):
    links: List[str] = Field(
        description='List of urls in json format. example: {"links": ["url1", "url2", "url3"]}'
    )


async def main():
    async with mcp_client:
        logger.info("MCP client connected")
        try:
            response = await gemini_client.aio.models.generate_content(
                model="gemini-3-pro-preview",
                contents="Open https://sbi.bank.in/web/sbi-in-the-news/procurement-news and return the all the pdf urls from the webpage",
                config=genai.types.GenerateContentConfig(
                    temperature=0,
                    tools=[mcp_client.session],  # Pass the FastMCP client session
                    automatic_function_calling=genai.types.AutomaticFunctionCallingConfig(
                        maximum_remote_calls=10  # Increase from default
                    ),
                    response_mime_type="application/json",
                    response_json_schema=URLS.model_json_schema(),
                ),
            )
            print(response.text)
        except Exception as e:
            print(e)
            logger.error(e)


asyncio.run(main())
