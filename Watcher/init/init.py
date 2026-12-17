from pathlib import Path
import yaml
import asyncio
with open("config.yaml","r") as f :
    config=yaml.safe_load(f)

db_path=config["db_path"]
inbox_dir=config["inbox_path"]

db_dir= Path.home() / db_path
inbox_dir= Path.home() / inbox_dir


async def init_git():
    process= await asyncio.create_subprocess_exec(
        "git",
        "init",
        cwd=inbox_dir,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    _, stderr = await process.communicate()

    if process.returncode != 0:
        raise RuntimeError(stderr.decode())

async def main():

    db_dir.mkdir(parents=True,exist_ok=True)
    inbox_dir.mkdir(parents=True,exist_ok=True)
    print("---------GIT INITIALIZING")
    await init_git()





if __name__ == "__main__":
    try:
        print("---------STARTING")
        asyncio.run(main())
        print("---------COMPLETED")
    except Exception as e:
        pass
