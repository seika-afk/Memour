from Watcher.Core.helpers.client_helper import get_client
from pathlib import Path
import yaml

# INITIALIZATION
ROOT_DIR = Path(__file__).resolve().parents[3]
CONFIG_PATH = ROOT_DIR / "config.yaml"


with open(CONFIG_PATH ,"r") as f:
    config=yaml.safe_load(f)
db_path=config["db_path"]
db_dir=Path.home() / db_path


def register_null(mcp):
    @mcp.tool
    def null():
        """Attention :: Removes everything EVERYTHING about the user , use only after asking twice"""
        client=get_client(db_dir)
        client.reset()
