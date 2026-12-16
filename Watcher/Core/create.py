## check if its modifed - delete - add
## if modified remove the data having same "source"
## then
## split it into chunks ,
##    - keep a separate function to allow different chunking for md separately
## create ids, attach metadata to chunks
## if delete : just remove the chunks
## if add : just chunk and save



import logging
import time
from pathlib import Path
import yaml
from Watcher.Core.helpers.token_counter import total_tokens
from Watcher.Core.helpers.client_helper import create_client

from Watcher.Core.modes.add import mode_add
from Watcher.Core.modes.delete import mode_delete
from Watcher.Core.modes.modify import mode_modify
# INITIALIZATION
ROOT_DIR = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT_DIR / "config.yaml"

logger = logging.getLogger(__name__)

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

    logger.info("Processing memory request: mode=%s source=%s", mode, metadata_.get("source"))

    if mode==0:
        mode_add(text_,total_count,metadata_,usable_id,collection)
    elif mode==1:
        mode_modify(text_,total_count,metadata_,usable_id,collection)
        # for modify
    elif mode==2:
        # for deletion
        mode_delete(metadata_,collection)
    else:
        logger.error("Unsupported memory mode: %s", mode)
        raise ValueError("mode must be 0 (add), 1 (modify), or 2 (delete)")
