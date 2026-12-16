
import asyncio
import subprocess
from datetime import datetime
from Watcher.Core.create import create_memory
from Watcher.Daemon.files_helper import  gen_add, gen_delete, gen_modify


# MAIN WATCHER
async def catch_change(ROOT):
    print(f"[DAEMON][STATUS] Running git status in: {ROOT}")
    process = subprocess.run(
        ["git", "status", "--short"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )

    if process.returncode != 0:
        print(f"[DAEMON][STATUS] git status failed with exit code {process.returncode}")
        raise RuntimeError(process.stderr)

    files = []

    for line in process.stdout.splitlines():
        if len(line) < 4:
            print(f"[DAEMON][STATUS] Skipping unrecognized status line: {line!r}")
            continue

        status = line[:2]
        path = line[3:].strip()

        files.append({
            "status": status,
            "path": path,
        })
        print(f"[DAEMON][STATUS] Detected change: status={status!r}, path={path!r}")

    print(f"[DAEMON][STATUS] Found {len(files)} change(s)")
    return files



# PROCESS EACH
async def process_file(ROOT,path: str, status: str):

    print(f"[START] {path} | Status: {status}")
    status = status.strip()
    if status == "??" or "A" in status:
        print(f"[DAEMON][FILE] Reading added file: {path}")
        text,metadata,mode=gen_add(ROOT,path,status)
        print(f"[DAEMON][MEMORY] Creating memory for added file: {path}")
        create_memory(text,metadata,mode)
        print(f"[DAEMON][MEMORY] Created memory for added file: {path}")
        #added
    elif "M" in status:
        # modified
        print(f"[DAEMON][FILE] Reading modified file: {path}")
        text,metadata,mode=gen_modify(ROOT,path,status)
        print(f"[DAEMON][MEMORY] Updating memory for modified file: {path}")
        create_memory(text,metadata,mode)
        print(f"[DAEMON][MEMORY] Updated memory for modified file: {path}")
    elif "D" in status:
        # deleted
        print(f"[DAEMON][MEMORY] Deleting memory for file: {path}")
        metadata,mode=gen_delete(ROOT,path,status)
        create_memory("",metadata,mode)
        print(f"[DAEMON][MEMORY] Deleted memory for file: {path}")
    else:
        print(f"[DAEMON][FILE] No handler matched status={status!r} for: {path}")

    print(f"[DONE] {path}")


# HANDLE CHANGE -> send for processing concurrently
async def handle_changes(ROOT):
    print(f"[DAEMON][CYCLE] Checking for changes in: {ROOT}")
    files = await catch_change(ROOT)
    if not files:
        print("[DAEMON][CYCLE] No changes to process")
        return

    print(f"[DAEMON][CYCLE] Processing {len(files)} change(s)")
    await asyncio.gather(
        *(
            process_file(ROOT,file["path"], file["status"])
            for file in files
        )
    )

    print("[DAEMON][GIT] Staging processed changes")
    subprocess.run(["git", "add", "."], cwd=ROOT, check=True)
    print("[DAEMON][GIT] Creating commit for processed changes")
    subprocess.run(
        ["git", "commit", "-m", datetime.now().isoformat(timespec="seconds")],
        cwd=ROOT,
        check=True,
    )
    print("[DAEMON][CYCLE] Processing and commit completed")
