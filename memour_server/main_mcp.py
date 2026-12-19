import os

# removing the FASTAPI banner
_log = os.open("agent.log", os.O_WRONLY | os.O_CREAT | os.O_APPEND)
os.dup2(_log, 2)

import sys
from pathlib import Path

from fastmcp import FastMCP

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from memour_server.mcp_tools.health import register_health
from memour_server.mcp_tools.forget import register_forget
from memour_server.mcp_tools.remember import register_remember
from memour_server.mcp_tools.null import register_null


mcp = FastMCP(
    name="memour",
    instructions="""
    Memour MCP is a personal memory server backed by a vector database.

    Available capabilities:
    - Retrieve relevant memories.
    - Store memories.
    - Forget specific memories.
    - Remove all user memories.

    Use health to verify server availability.
    """
)

register_health(mcp)
register_forget(mcp)
register_remember(mcp)
register_null(mcp)


if __name__ == "__main__":
    mcp.run(transport="stdio",show_banner=False)
