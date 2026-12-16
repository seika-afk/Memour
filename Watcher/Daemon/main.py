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
print(f"[DAEMON][CONFIG] Loaded configuration from: {CONFIG_PATH}")
print(f"[DAEMON][CONFIG] Resolved inbox path: {ROOT}")

async def main():
    print(f"[WATCHER] Watching: {ROOT}")

    async for changes in awatch(ROOT):
        print(f"[DAEMON][WATCH] Filesystem event received: {changes}")
        print("[DAEMON][WATCH] Starting change-processing cycle")
        await handle_changes(ROOT)
        print("[DAEMON][WATCH] Change-processing cycle finished")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[WATCHER] Daemon stopped.")
