from Watcher.Core.retriever import retrieve


def register_remember(mcp):
    @mcp.tool
    def remember(query: str, n: int = 5):
        """Retrieve stored memories that are semantically similar to a query.

        Use this tool to recall past information, context, or facts that were
        previously saved to the memory database.

        Args:
            query: A natural-language description of what to recall. Results are
                matched by semantic similarity, so describe the topic or
                question rather than using exact keywords.
            n: Maximum number of memories to return (e.g. 3-10). Fewer
                results are returned if the database has fewer matches.

        Returns:
            The top `n` memories most relevant to the query, ordered by
            similarity.
        """
        return retrieve(query, n)
