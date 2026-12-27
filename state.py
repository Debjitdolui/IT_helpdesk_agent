"""LangGraph state definition for the IT Helpdesk Agent."""

from typing import Annotated, TypedDict

from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """Shared conversation state passed between graph nodes."""

    messages: Annotated[list[AnyMessage], add_messages]
