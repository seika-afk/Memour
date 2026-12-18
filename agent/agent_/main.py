import os
import asyncio

from pathlib import Path
from typing import Annotated
from typing_extensions import TypedDict

import yaml
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import AnyMessage

from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver

from langchain.mcp import MCPAdapter


load_dotenv()


root_dir = Path(__file__).resolve().parents[2]
config_path = root_dir / "config.yaml"

with open(config_path, "r") as f:
    config = yaml.safe_load(f)


class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


llm = ChatOpenAI(
    model=config["model"],
    base_url=config["base_url"],
    api_key=os.environ["API_KEY"],
    max_completion_tokens=1024
)


SERVERS = {
    "mcpServers": {
        "memour": {
            "command": "/home/seika/.local/bin/uv",
            "args": [
                "run",
                "fastmcp",
                "run",
                "/home/seika/dread_space/AI_PROJECTS/localagentone/mcp/main_mcp.py",
            ],
        }
    }
}


async def main():

    async with MCPAdapter(SERVERS) as adapter:

        tools = await adapter.list_tools()
        agent = llm.bind_tools(tools)

        async def chatbot(state: AgentState):
            response = await agent.ainvoke(state["messages"])
            return {"messages": [response]}

        graph = StateGraph(AgentState)

        graph.add_node("chatbot", chatbot)
        graph.add_node("tools", ToolNode(tools))

        graph.add_edge(START, "chatbot")
        graph.add_conditional_edges("chatbot", tools_condition)
        graph.add_edge("tools", "chatbot")

        app = graph.compile(
            checkpointer=InMemorySaver()
        )

        runtime_config = {
            "configurable": {
                "thread_id": "user-123"
            }
        }

        while True:

            user_input = input("> ")

            if user_input.strip().lower() == "q":
                break

            if not user_input.strip():
                continue

            result = await app.ainvoke(
                {
                    "messages": [
                        {"role": "user", "content": user_input}
                    ]
                },
                config=runtime_config,
            )

            print("AI:", result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
