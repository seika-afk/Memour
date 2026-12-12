from pathlib import Path
import yaml

with open("config.yaml","r") as f :
    config=yaml.safe_load(f)


db_path=config["db_path"]
inbox_dir=config["inbox_path"]

db_dir= Path.home() / db_path
inbox_dir= Path.home() / inbox_dir


db_dir.mkdir(parents=True,exist_ok=True)
inbox_dir.mkdir(parents=True,exist_ok=True)
print("----Init Completed----")
