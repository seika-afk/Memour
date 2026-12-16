import asyncio
import subprocess
from pathlib import Path
import yaml
from watchfiles import awatch


ROOT_DIR = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT_DIR / "config.yaml"

with open(CONFIG_PATH,"r") as f:
    config=yaml.safe_load(f)
ROOT="~"+"/"+config["inbox_path"]+"/"
ROOT= Path(ROOT).expanduser().resolve()
async def catch_change():
    process= await asyncio.create_subprocess_exec(
        "git",
        "status",
        "--short",
        cwd=ROOT,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE

    )
    stdout, stderr = await process.communicate()

    if process.returncode != 0:
        raise RuntimeError(stderr.decode())

    files = []

    for line in stdout.decode().splitlines():
        if len(line) < 4:
            continue

        status = line[:2]
        path = line[3:].strip()

        files.append({
            "status": status,
            "path": path,
        })

    return files




async def process_file(path: str, status: str):

    print(f"[START] {path} | Status: {status}")

    await asyncio.sleep(2)

    print(f"[DONE] {path}")



async def handle_changes():

    files = await catch_change()

    if not files:
        return


    await asyncio.gather(
        *(
            process_file(file["path"], file["status"])
            for file in files
        )
    )


async def main():
    print(f"[WATCHER] Watching: {ROOT}")

    async for changes in awatch(ROOT):
        await handle_changes()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[WATCHER] Daemon stopped.")
