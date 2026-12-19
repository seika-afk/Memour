

from typing import Annotated
from typing_extensions import TypedDict

from langchain_core.messages import AnyMessage

from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver


from agent.agent_.available_mcps import SERVERS
from agent.agent_.graph.llm import llm
from agent.agent_.graph.mcp_connector import connect_mcp

class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]



async def initiate_graph():
    agent,tools=await connect_mcp()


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
    return app,runtime_config
