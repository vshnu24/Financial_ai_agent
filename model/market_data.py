import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FINNHUB_API_KEY")

BASE_URL = "https://finnhub.io/api/v1"


def get_stock_price(symbol):
    if not isinstance(symbol, str) or not symbol.strip():
        return {"error": "Stock symbol is required"}

    if not API_KEY:
        return {"error": "FINNHUB_API_KEY is missing in .env"}

    url = f"{BASE_URL}/quote"


    params = {
        "symbol": symbol.upper(),
        "token": API_KEY
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if not data or data.get("c", 0) == 0:
        return {"error": "No valid quote available"}

    return {
        "symbol": symbol.upper(),
        "current_price": data["c"],
        "change": data["d"],
        "percentage_change": data["dp"],
        "high": data["h"],
        "low": data["l"],
        "open": data["o"],
        "previous_close": data["pc"]
    }