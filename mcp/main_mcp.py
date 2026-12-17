from fastmcp import FastMCP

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



if __name__=="__main__":
    mcp.run()
