from pathlib import Path

db_dir= Path.home() / ".chroma_db"
inbox_dir= Path.home() / "inbox"


db_dir.mkdir(parents=True,exist_ok=True)
inbox_dir.mkdir(parents=True,exist_ok=True)
print("----Init Completed----")
