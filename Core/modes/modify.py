
from Core.helpers.chunker_helper import chunk_text
from Core.helpers.token_counter import total_tokens
from Core.helpers.client_helper import create_client,add_to_collection
from pathlib import Path

def mode_modify(text_,total_count,metadata_,usable_id,collection):

    if len(text_)<total_count:
        chunks=chunk_text(text_)
        metadatas=[]
        ids=[]
        for i in range(len(chunks)):
            metadatas[i]=metadata_
            metadatas[i]["chunk_number"]=i
            ids[i]=usable_id+str(i)
        add_to_collection(collection,chunks,ids,metadatas)

    else:
        id=usable_id
        # add to collection
        add_to_collection(collection,[text_],[id],[metadata_])
