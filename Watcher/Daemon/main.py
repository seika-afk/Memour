import asyncio
import subprocess
from pathlib import Path
import yaml
from watchfiles import awatch
from Watcher.Daemon.daemon_helper import handle_changes


ROOT_DIR = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT_DIR / "config.yaml"

with open(CONFIG_PATH,"r") as f:
    config=yaml.safe_load(f)
ROOT="~"+"/"+config["inbox_path"]+"/"
ROOT= Path(ROOT).expanduser().resolve()

async def main():
    print(f"[WATCHER] Watching: {ROOT}")

    async for changes in awatch(ROOT):
        await handle_changes(ROOT)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[WATCHER] Daemon stopped.")
