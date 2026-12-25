
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage

class FinancialAgentState(TypedDict, total=False):

    messages: Annotated[
        list[AnyMessage],
        add_messages
    ]

    user_query: str

    retrieved_context: str

    market_data: dict

    final_answer: str