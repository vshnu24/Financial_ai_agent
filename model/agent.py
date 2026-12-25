from langgraph.prebuilt import create_react_agent

from model.llm import llm
from model.tools import (
    stock_price_tool,
    calculate_return,
    compare_stocks
)

tools = [
    stock_price_tool,
    calculate_return,
    compare_stocks
]

agent = create_react_agent(
    model=llm,
    tools=tools
)


def ask_agent(question):

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    return result["messages"][-1].content