from langchain_text_splitters import RecursiveCharacterTextSplitter
import yaml
from pathlib import Path

# Get project root
ROOT_DIR = Path(__file__).resolve().parents[3]
CONFIG_PATH = ROOT_DIR / "config.yaml"

with open(CONFIG_PATH,"r") as f:
    config=yaml.safe_load(f)


def chunk_text(text):
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=config["chunk_size"],
            chunk_overlap=config["chunk_overlap"]
    )
    chunks=splitter.split_text(text)
    return chunks
