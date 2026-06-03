# Quantamental Portfolio Research Engine (Project A)

## Overview

This project is a quantamental investment research system designed to simulate how a portfolio manager evaluates, ranks, and allocates capital across equities using a structured decision framework.

The model combines:
- Fundamental screening
- Multi-factor scoring
- Portfolio construction
- Benchmark comparison
- Risk-adjusted performance evaluation

The objective is not short-term price prediction, but systematic investment selection based on business quality, growth, valuation, and market confirmation.

---

## Investment Framework

The system combines three primary investment drivers:

### Growth
Focuses on:
- Sales growth
- Profit growth
- Earnings expansion potential

### Quality
Evaluates:
- Return on Capital Employed (ROCE)
- Operating efficiency
- Balance sheet strength
- Promoter ownership quality

### Momentum
Uses trend confirmation through:
- Price relative to 200 DMA

This structure reflects a portfolio management style approach balancing:
- business fundamentals
- capital efficiency
- valuation discipline
- market confirmation

---

## Selection Methodology

Stocks are included only if they satisfy predefined quality filters:

- Market Capitalization < 25,000 Cr
- Sales Growth (3Y) > 15%
- Profit Growth (3Y) > 25%
- ROCE > 18%
- Debt-to-Equity < 0.5
- Operating Margin > 10%
- Promoter Holding > 45%
- Price > 200 DMA
- PEG Ratio < 2

---

## Scoring Model

Each stock receives a composite score based on:

- Growth factors
- Profitability metrics
- Margin profile
- Ownership quality
- Valuation efficiency

Higher scores indicate stronger overall investment quality.

---

## Portfolio Construction

The system:
1. Ranks all screened companies
2. Selects top-scoring stocks
3. Assigns conviction-weighted portfolio allocations
4. Compares portfolio behavior against benchmark returns

Performance metrics include:
- CAGR
- Sharpe Ratio
- Relative benchmark performance

---

## Output

The dashboard provides:
- Ranked investment universe
- Portfolio weights
- Benchmark comparison
- Risk-adjusted performance metrics
- Transparent scoring logic

---

## Objective

This project was built to demonstrate:
- Quantamental research thinking
- Portfolio construction logic
- Investment decision system design
- Structured equity research workflows

Relevant for:
- Equity Research
- Quantamental Research
- Portfolio Management track roles

---

## Tech Stack

- Python
- Streamlit
- Pandas
- NumPy