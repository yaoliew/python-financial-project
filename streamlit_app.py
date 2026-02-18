import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from src.data_loader import load_prices
from src.returns import log_returns, annualized_vol
from src.risk import var, cvar
from src.portfolio import min_variance
from src.simulation import monte_carlo
from src.utils import sharpe_ratio, validate_prices


st.set_page_config(page_title="Portfolio & Risk Toolkit", layout="wide")

st.title("📊 Portfolio & Risk Toolkit")
st.caption("Interactive financial analytics using Python & Streamlit")

# ----------------------------
# Sidebar controls
# ----------------------------
st.sidebar.header("Configuration")

available_tickers = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "META", "NVDA", "TSLA"
]

tickers = st.sidebar.multiselect(
    "Select tickers",
    available_tickers,
    default=["AAPL", "MSFT"]
)

start_date = st.sidebar.date_input("Start date", value=None)
end_date = st.sidebar.date_input("End date", value=None)

confidence = st.sidebar.slider(
    "VaR / CVaR confidence level",
    min_value=0.90,
    max_value=0.99,
    value=0.95,
    step=0.01
)

sims = st.sidebar.slider(
    "Monte Carlo simulations",
    min_value=100,
    max_value=5000,
    value=1000,
    step=100
)

run_button = st.sidebar.button("Run Analysis")

# ----------------------------
# Main logic
# ----------------------------
if run_button:
    if len(tickers) < 1:
        st.error("Please select at least one ticker")
        st.stop()

    with st.spinner("Loading market data..."):
        prices = load_prices(
            tickers,
            start=str(start_date),
            end=str(end_date)
        )

    validate_prices(prices)

    st.subheader("Price Data")
    st.dataframe(prices.tail())

    # ----------------------------
    # Returns & volatility
    # ----------------------------
    returns = log_returns(prices)
    vol = annualized_vol(returns)

    st.subheader("Annualized Volatility")
    st.bar_chart(vol)

    # ----------------------------
    # Risk metrics
    # ----------------------------
    portfolio_returns = returns.mean(axis=1)

    var_val = var(portfolio_returns, level=1 - confidence)
    cvar_val = cvar(portfolio_returns, level=1 - confidence)

    col1, col2, col3 = st.columns(3)
    col1.metric("VaR", f"{var_val:.2%}")
    col2.metric("CVaR", f"{cvar_val:.2%}")
    col3.metric("Sharpe Ratio", f"{sharpe_ratio(portfolio_returns):.2f}")

    # ----------------------------
    # Portfolio optimization
    # ----------------------------
    cov_matrix = returns.cov() * 252
    weights = min_variance(cov_matrix.values)

    st.subheader("Minimum Variance Portfolio Weights")

    weight_table = {
        "Ticker": tickers,
        "Weight": [f"{w:.2%}" for w in weights]
    }
    st.table(weight_table)

    # ----------------------------
    # Monte Carlo simulation
    # ----------------------------
    mu = portfolio_returns.mean()
    sigma = portfolio_returns.std()

    paths = monte_carlo(mu, sigma, days=252, sims=sims)

    st.subheader("Monte Carlo Simulation")

    fig, ax = plt.subplots()
    ax.plot(paths, alpha=0.1)
    ax.set_title("Simulated Portfolio Paths")
    ax.set_xlabel("Days")
    ax.set_ylabel("Portfolio Value")

    st.pyplot(fig)

else:
    st.info("Configure parameters in the sidebar and click **Run Analysis**")
