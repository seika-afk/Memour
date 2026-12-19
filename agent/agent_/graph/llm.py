from langchain_openai import ChatOpenAI
from pathlib import Path
import yaml
import os
from dotenv import load_dotenv
load_dotenv()


root_dir = Path(__file__).resolve().parents[3]
config_path = root_dir / "config.yaml"

with open(config_path, "r") as f:
    config = yaml.safe_load(f)

llm = ChatOpenAI(
    model=config["model"],
    base_url=config["base_url"],
    api_key=os.environ["API_KEY"],
    max_completion_tokens=512
)
