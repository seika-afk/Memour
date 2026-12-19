import asyncio
from agent.agent_.graph.main_graph import initiate_graph


async def chat():
    app, runtime_config = await initiate_graph()


if __name__ == "__main__":
    asyncio.run(chat())
