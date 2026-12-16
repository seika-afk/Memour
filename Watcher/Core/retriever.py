import logging
from pathlib import Path
import yaml
from Watcher.Core.helpers.client_helper import create_client

# INITIALIZATION
ROOT_DIR = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT_DIR / "config.yaml"

logger = logging.getLogger(__name__)

with open(CONFIG_PATH ,"r") as f:
    config=yaml.safe_load(f)
db_path=config["db_path"]
db_dir=Path.home() / db_path

collection = None


def get_collection():
    global collection
    if collection is None:
        logger.info("Opening memory collection at %s", db_dir)
        collection = create_client(db_dir)
    return collection

def retrieve(query: str, n_results: int = 5):
    if not query.strip():
        raise ValueError("query must not be empty")
    if n_results < 1:
        raise ValueError("n_results must be at least 1")

    logger.info("Retrieving up to %s memories for query", n_results)
    results = get_collection().query(
        query_texts=[query],
        n_results=n_results
    )
    # returns -> id ,documents,metadatas[fileinfo]
    return results
    #return results["documents"][0] if results["documents"] else []
