import streamlit as st

from model.market_data import get_stock_price
from model.agent import ask_agent

st.set_page_config(
    page_title="Financial AI Agent",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Financial AI Agent")

st.write(
    "Real-time market data and AI financial analysis"
)

symbol = st.text_input(
    "Enter stock symbol",
    value="AAPL"
)

if st.button("Get Stock Information"):

    try:
        data = get_stock_price(symbol)

        if "error" in data:
            st.error(data["error"])
        else:
            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Current Price",
                data["current_price"],
                f"{data['change']:.2f}"
            )

            col2.metric(
                "Change %",
                f"{data['percentage_change']:.2f}%"
            )

            col3.metric(
                "Previous Close",
                data["previous_close"]
            )

            st.json(data)

    except Exception as e:
        st.error(str(e))


st.divider()

st.subheader("Ask Financial AI")

question = st.text_input(
    "Ask your financial question"
)

if st.button("Ask AI"):

    if question:

        with st.spinner("Analyzing..."):

            answer = ask_agent(question)

            st.write(answer)