from ..main_mcp import mcp

@mcp.tool
def health()->int:
    "Returns the health of the mcp , whether its working well or not"
    return 200
