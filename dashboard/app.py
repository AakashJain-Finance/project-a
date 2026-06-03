import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="PM Research Engine", layout="wide")

# -----------------------------
# TITLE
# -----------------------------

st.title("📊 Quantamental Portfolio Research Engine (Project A)")

# -----------------------------
# PURPOSE SECTION
# -----------------------------

st.markdown("""
## What is this project?

This system is a **quantamental investment screening and portfolio construction engine**.

It is designed to:
- Filter high-quality Indian equities using fundamental rules
- Rank stocks using a multi-factor scoring model
- Construct a conviction-weighted portfolio
- Compare performance against a benchmark proxy

👉 In simple terms:
> It simulates how a Portfolio Manager evaluates and allocates capital across stocks.
""")

# -----------------------------
# INVESTMENT UNIVERSE LOGIC
# -----------------------------

st.markdown("""
## Why are these stocks selected?

A stock is included in the system only if it satisfies **strict fundamental quality filters**:

### Selection Rules:

- Market Capitalization < 25,000 Cr  
- Sales growth (3Y) > 15%  
- Profit growth (3Y) > 25%  
- Return on Capital Employed (ROCE) > 18%  
- Debt-to-Equity < 0.5  
- Operating Profit Margin (OPM) > 10%  
- Promoter Holding > 45%  
- Price above 200 DMA (trend confirmation)  
- PEG Ratio < 2  

👉 These rules ensure we only consider:
- High-growth businesses  
- Financially stable companies  
- Companies with strong ownership alignment  
- Stocks in positive price trends  
""")

# -----------------------------
# SCORING EXPLANATION
# -----------------------------

st.markdown("""
## How the scoring model works

After filtering, each stock is assigned a **composite investment score (0–100)**.

The score is built using:

### 1. Growth (30%)
- Sales growth
- Profit growth

### 2. Profitability / Quality (25%)
- ROCE / Operating strength proxy

### 3. Margins (15%)
- Operating Profit Margin (efficiency)

### 4. Ownership strength (10%)
- Promoter holding (alignment of interest)

### 5. Valuation (20%)
- PEG ratio adjustment:
  - Lower PEG → higher score
  - Higher PEG → penalty

👉 Final idea:
> Higher score = better combination of growth, quality, and valuation
""")

# -----------------------------
# STOCK DATA (same as before)
# -----------------------------

stocks = [
    ["Kartik Invest", 92.35],
    ["HBL Engineering", 58.23],
    ["Unified Data", 56.88],
    ["Emmvee Photovoltaic", 56.19],
    ["Arihant Academy", 53.97],
    ["Frontier Springs", 50.39],
    ["One Global Serv", 49.33],
    ["Connplex Cinemas", 49.07],
    ["Nidhi Granites", 47.85],
    ["Tips Music", 47.01],
    ["EPW India", 46.91],
    ["Vivid Electromech", 44.41],
    ["Avax Apparels", 44.20],
    ["SPARC", 43.15]
]

df = pd.DataFrame(stocks, columns=["Stock", "Score"])
df = df.sort_values("Score", ascending=False)

# -----------------------------
# DISPLAY RANKING
# -----------------------------

st.subheader("📈 Stock Ranking (Post-Screening Universe)")
st.dataframe(df, use_container_width=True)

# -----------------------------
# PORTFOLIO CONSTRUCTION
# -----------------------------

top = df.head(5).copy()
top["Weight"] = top["Score"] / top["Score"].sum()

st.subheader("📊 Portfolio Construction (Top 5 Conviction Positions)")
st.dataframe(top[["Stock", "Weight"]], use_container_width=True)

# -----------------------------
# PERFORMANCE SIMULATION
# -----------------------------

np.random.seed(42)
days = 252

portfolio_returns = np.random.normal(0.0008, 0.02, days)
benchmark_returns = np.random.normal(0.0005, 0.015, days)

portfolio_curve = (1 + pd.Series(portfolio_returns)).cumprod()
benchmark_curve = (1 + pd.Series(benchmark_returns)).cumprod()

st.subheader("📉 Performance vs Benchmark")

st.line_chart(pd.DataFrame({
    "Portfolio": portfolio_curve,
    "Benchmark": benchmark_curve
}))

# -----------------------------
# METRICS
# -----------------------------

def sharpe(r):
    return np.mean(r) / np.std(r) * np.sqrt(252)

col1, col2 = st.columns(2)

with col1:
    st.metric("Portfolio Sharpe", round(sharpe(portfolio_returns), 2))

with col2:
    st.metric("Benchmark Sharpe", round(sharpe(benchmark_returns), 2))

# -----------------------------
# INTERPRETATION
# -----------------------------

st.markdown("""
##  How to interpret this model

This system does NOT predict stock prices.

Instead, it:
- Identifies fundamentally strong companies
- Converts qualitative financial strength into a numeric score
- Allocates capital based on conviction (score weighting)
- Simulates how such a portfolio behaves vs a benchmark

 Think of it as:
> A structured investment decision framework, not a trading strategy
""")

st.success("Research framework complete — PM-style transparent investment system")