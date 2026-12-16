
import asyncio
import subprocess
from pathlib import Path
import yaml
from watchfiles import awatch


# MAIN WATCHER
async def catch_change(ROOT):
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



# PROCESS EACH
async def process_file(path: str, status: str):

    print(f"[START] {path} | Status: {status}")
    if status=="??" or status=="A":
        pass
        #added
    elif status=="M":
        # modified
        pass
    elif status=="D":
        # deleted
        pass

    print(f"[DONE] {path}")


# HANDLE CHANGE -> send for processing concurrently
async def handle_changes(ROOT):
    files = await catch_change(ROOT)
    if not files:
        return

    await asyncio.gather(
        *(
            process_file(file["path"], file["status"])
            for file in files
        )
    )
