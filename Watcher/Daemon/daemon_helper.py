
import asyncio
import subprocess
from datetime import datetime
from Watcher.Core.create import create_memory
from Watcher.Daemon.files_helper import  gen_add, gen_delete, gen_modify


# MAIN WATCHER
async def catch_change(ROOT):
    process = subprocess.run(
        ["git", "status", "--short"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )

    if process.returncode != 0:
        raise RuntimeError(process.stderr)

    files = []

    for line in process.stdout.splitlines():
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
async def process_file(ROOT,path: str, status: str):

    status = status.strip()
    if status == "??" or "A" in status:
        text,metadata,mode=gen_add(ROOT,path,status)
        create_memory(text,metadata,mode)
        #added
    elif "M" in status:
        # modified
        text,metadata,mode=gen_modify(ROOT,path,status)
        create_memory(text,metadata,mode)
    elif "D" in status:
        # deleted
        metadata,mode=gen_delete(ROOT,path,status)
        create_memory("",metadata,mode)


# HANDLE CHANGE -> send for processing concurrently
async def handle_changes(ROOT):
    files = await catch_change(ROOT)
    if not files:
        return

    await asyncio.gather(
        *(
            process_file(ROOT,file["path"], file["status"])
            for file in files
        )
    )

    subprocess.run(["git", "add", "."], cwd=ROOT, check=True)
    subprocess.run(
        ["git", "commit", "-m", datetime.now().isoformat(timespec="seconds")],
        cwd=ROOT,
        check=True,
    )
