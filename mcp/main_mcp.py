from fastmcp import FastMCP

from mcp.mcp_tools.health import register_health

from mcp.mcp_tools.forget import register_forget

from mcp.mcp_tools.remember import register_remember

from mcp.mcp_tools.null import register_null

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
