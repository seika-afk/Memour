## check if its modifed - delete - add
## if modified remove the data having same "source"
## then
## split it into chunks ,
##    - keep a separate function to allow different chunking for md separately
## create ids, attach metadata to chunks
## if delete : just remove the chunks
## if add : just chunk and save




import chromadb
import time
from pathlib import Path
from numpy._core.numeric import size
import yaml
from Core.helpers.chunker_helper import chunk_text
from Core.helpers.token_counter import total_tokens
from Core.helpers.client_helper import create_client,add_to_collection
from pathlib import Path

from Core.modes.add import mode_add
from Core.modes.delete import mode_delete
from Core.modes.modify import mode_modify
# INITIALIZATION
ROOT_DIR = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT_DIR / "config.yaml"

with open(CONFIG_PATH ,"r") as f:
    config=yaml.safe_load(f)
db_path=config["db_path"]
db_dir=Path.home() / db_path


# mode -> modify,delete,add
# 0 -> add
# 1 -> modify
# 2 -> delete
def create_memory(text_:str,metadata_:dict ,mode:int):
    total_count=total_tokens(text_)
    collection=create_client(db_dir) #create client

    usable_id=f"entry_{time.time()}"
    metadata_["timestamp"]=time.time()

    if mode==0:
        mode_add(text_,total_count,metadata_,usable_id,collection)
    elif mode==1:
        mode_modify(text_,total_count,metadata_,usable_id,collection)
        # for modify
    else:
        # for deletion
        mode_delete(metadata_,collection)
