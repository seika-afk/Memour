import chromadb
from chromadb.api.types import Documents
import yaml
from pathlib import Path

# CLIENT / DB HELPER
# Get project root
ROOT_DIR = Path(__file__).resolve().parents[3]
CONFIG_PATH = ROOT_DIR / "config.yaml"

with open(CONFIG_PATH,"r") as f:
    config=yaml.safe_load(f)

def get_client(d):
    client=chromadb.PersistentClient(str(d))
    return client
def create_client(dir):
    client=chromadb.PersistentClient(str(dir))
    collection= client.get_or_create_collection(
        name=config["collection_name"]
    )
    return collection

def add_to_collection(collection,text,id,metadata):
    try:
        collection.add(
        documents=text,
        ids=id,
        metadatas=metadata
        )
    except Exception as e:
        raise RuntimeError(f"Unexpected error: {e}") from e
