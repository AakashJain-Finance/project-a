import pandas as pd
import streamlit as st

st.title("Project A — Portfolio Analytics Dashboard")

# Monthly return data
data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Portfolio": [0.021, -0.014, 0.032, 0.018, -0.009],
    "Benchmark": [0.015, -0.020, 0.024, 0.011, -0.005]
})

# Set index
data = data.set_index("Month")

# Cumulative returns
data["Portfolio Cumulative"] = (1 + data["Portfolio"]).cumprod()
data["Benchmark Cumulative"] = (1 + data["Benchmark"]).cumprod()

# Drawdown
rolling_max = data["Portfolio Cumulative"].cummax()

data["Drawdown"] = (
    data["Portfolio Cumulative"] - rolling_max
) / rolling_max

# Sharpe Ratio
mean_return = data["Portfolio"].mean()
volatility = data["Portfolio"].std()

sharpe_ratio = mean_return / volatility

# Dashboard Metrics
st.subheader("Key Metrics")

st.metric(
    label="Sharpe Ratio",
    value=round(sharpe_ratio, 2)
)

# Data Table
st.subheader("Portfolio Analytics Table")
st.write(data)

# Performance Chart
st.subheader("Cumulative Performance")
st.line_chart(
    data[[
        "Portfolio Cumulative",
        "Benchmark Cumulative"
    ]]
)

# Drawdown Chart
st.subheader("Portfolio Drawdown")
st.line_chart(data["Drawdown"])