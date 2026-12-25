from langchain.agents import create_agent

from model.llm import llm
from model.tools import (
    stock_price_tool,
    calculate_return,
    compare_stocks,
    search_financial_documents
)

from model.state import FinancialAgentState

tools = [
    stock_price_tool,
    calculate_return,
    compare_stocks,
    search_financial_documents
]

agent = create_agent(
    model=llm,
    tools=tools,
    state_schema=FinancialAgentState
)


def ask_agent(question):

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    return result["messages"][-1].content