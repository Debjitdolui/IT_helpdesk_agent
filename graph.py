"""LangGraph workflow for the IT Helpdesk Agent."""

from langchain_core.messages import SystemMessage
from langgraph.graph import START, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from llm import get_llm
from prompts import SYSTEM_PROMPT
from state import AgentState
from tools import tools


def build_graph():
    """Build and compile the LangGraph agent workflow."""
    llm_with_tools = get_llm().bind_tools(tools)

    def agent_node(state: AgentState) -> dict:
        messages = [SystemMessage(content=SYSTEM_PROMPT), *state["messages"]]
        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}

    builder = StateGraph(AgentState)
    builder.add_node("agent", agent_node)
    builder.add_node("tools", ToolNode(tools))

    builder.add_edge(START, "agent")
    builder.add_conditional_edges("agent", tools_condition)
    builder.add_edge("tools", "agent")

    return builder.compile()


workflow = build_graph()
