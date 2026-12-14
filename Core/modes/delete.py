
from Core.helpers.chunker_helper import chunk_text
from Core.helpers.token_counter import total_tokens
from Core.helpers.client_helper import create_client,add_to_collection
from pathlib import Path

def mode_delete(metadata_,collection):
    collection.delete(
        where={"source":metadata_["filename"]}
    )
