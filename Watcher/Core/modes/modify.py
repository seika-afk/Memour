
from Core.helpers.chunker_helper import chunk_text
from Core.helpers.token_counter import total_tokens
from Core.helpers.client_helper import create_client,add_to_collection
from pathlib import Path

from Core.modes.add import mode_add
from Core.modes.delete import mode_delete

def mode_modify(text_,total_count,metadata_,usable_id,collection):
    # Delete changed file
    mode_delete(metadata_,collection)
    # add the content
    mode_add(text_,total_count,metadata_,usable_id,collection)
