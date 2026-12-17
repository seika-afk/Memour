from Watcher.Core.modes import delete
from Watcher.Core.retriever import get_collection


def register_forget(mcp):
    @mcp.tool
    def forget(metadata: dict):
        """Delete a memory from the database using its metadata.

        This tool must be used AFTER `remember`. First call `remember` to find
        the memory you want to delete, then pass that result's metadata here.
        Do not guess or construct the metadata yourself.

        Warning: deletion is based on the metadata's "source" field, so ALL
        memories sharing that source will be removed, not just one entry.

        Args:
            metadata: The metadata dict taken directly from a `remember` result.
                It must contain a "source" key, e.g. {"source": "notes/todo.md"}.

        Returns:
            Confirmation of the deletion.
        """
        collection = get_collection()
        delete.mode_delete(metadata, collection)
        return "Memory deleted"
