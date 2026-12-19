
def register_health(mcp):
    @mcp.tool
    def health() -> int:
        """Checks whether Memour MCP is operational."""
        return 200
