import sys
from pathlib import Path

from fastmcp import FastMCP

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from mcp_tools.health import register_health

from mcp_tools.forget import register_forget

from mcp_tools.remember import register_remember

from mcp_tools.null import register_null

mcp = FastMCP(
    name="memour",
    instructions="""
    Memour MCP is a personal memory server, it contains vectorDB and brings back information from DB related to user

    It provides tools that allow an AI assistant to:
    - remember any information from DB
    - forget any memory
    - remove everything about user

    Use the health tool to verify server availability.
    """
)

register_health(mcp)
register_forget(mcp)
register_remember(mcp)
register_null(mcp)

if __name__=="__main__":
    mcp.run()
