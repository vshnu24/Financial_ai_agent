from langchain.tools import tool
from model.market_data import get_stock_price
from model.rag import retrieve_information

@tool
def search_financial_documents(query: str):
    """Search uploaded financial reports using RAG."""

    return retrieve_information(query)

@tool
def stock_price_tool(symbol: str):
    """Get the latest available stock quote."""

    return get_stock_price(symbol)


@tool
def calculate_return(
    initial_price: float,
    current_price: float
):
    """Calculate stock return percentage."""

    if initial_price <= 0:
        return "Initial price must be positive."

    result = (
        (current_price - initial_price)
        / initial_price
    ) * 100

    return f"Return: {result:.2f}%"


@tool
def compare_stocks(symbol1: str, symbol2: str):
    """Compare latest available prices of two stocks."""

    first = get_stock_price(symbol1)
    second = get_stock_price(symbol2)

    return {
        symbol1: first,
        symbol2: second
    }