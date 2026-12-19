
from langchain.mcp import MCPAdapter
from agent.agent_.available_mcps import SERVERS
from agent.agent_.graph.llm import llm


async def connect_mcp():
    async with MCPAdapter(SERVERS) as adapter:
        tools = await adapter.list_tools()
        agent = llm.bind_tools(tools)
    return agent,tools
