from mcp import ClientSession
from mcp.client.sse import sse_client
from mcp.client.streamable_http import streamablehttp_client

# ============================================================
# MCP Server Configuration
# ============================================================
# Transport types:
#   "sse"  -> for servers running SSE transport (e.g. your local FastMCP server)
#   "http" -> for servers running Streamable HTTP transport (e.g. public servers)
#
# Your local MCP server (SSE):
#   MCP_URL = "http://127.0.0.1:8000/sse"
#   TRANSPORT = "sse"
#
# Public servers (Streamable HTTP):
#   MCP_URL = "https://echo.mcp.inevitable.fyi/mcp"
#   MCP_URL = "https://time.mcp.inevitable.fyi/mcp"
#   MCP_URL = "https://everything.mcp.inevitable.fyi/mcp"
# ============================================================

MCP_URL = "https://everything.mcp.inevitable.fyi/mcp"
TRANSPORT = "http"


def _get_client():
    """Returns the appropriate MCP client context manager based on transport type."""
    if TRANSPORT == "sse":
        return sse_client(url=MCP_URL)
    else:
        return streamablehttp_client(url=MCP_URL)


async def list_mcp_tools():
    """Fetch available tools from the MCP server."""
    async with _get_client() as (read_stream, write_stream, *_):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            tools = await session.list_tools()
            return tools


async def call_mcp_tool(tool_name: str, arguments: dict):
    """Call a specific tool on the MCP server."""
    async with _get_client() as (read_stream, write_stream, *_):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool(tool_name, arguments)
            return result