# Project A — Portfolio Manager Investment Framework

# -----------------------------
# 1. INVESTMENT UNIVERSE
# -----------------------------

stocks = {
    "RELIANCE": {
        "growth": 0.12,
        "quality": 0.85,
        "momentum": 0.10
    },
    "TCS": {
        "growth": 0.10,
        "quality": 0.90,
        "momentum": 0.08
    },
    "INFY": {
        "growth": 0.11,
        "quality": 0.88,
        "momentum": 0.07
    },
    "HDFCBANK": {
        "growth": 0.09,
        "quality": 0.92,
        "momentum": 0.06
    }
}

# -----------------------------
# 2. SIMPLE SCORING MODEL
# -----------------------------
# This mimics how a PM thinks:
# combine growth + quality + momentum

scores = {}

for stock, metrics in stocks.items():
    score = (
        0.4 * metrics["growth"] +
        0.4 * metrics["quality"] +
        0.2 * metrics["momentum"]
    )
    scores[stock] = score

# -----------------------------
# 3. RANKING STOCKS
# -----------------------------
ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

print("\n=== INVESTMENT RANKING ===\n")

for stock, score in ranked:
    print(stock, ":", round(score, 3))

# -----------------------------
# 4. PORTFOLIO CONSTRUCTION
# -----------------------------
# Top 3 stocks get allocation

top_stocks = [r[0] for r in ranked[:3]]

weights = {}

for stock in top_stocks:
    weights[stock] = 1 / len(top_stocks)

print("\n=== PORTFOLIO WEIGHTS ===\n")

for stock, weight in weights.items():
    print(stock, ":", round(weight, 2))

# -----------------------------
# 5. INVESTMENT INTERPRETATION
# -----------------------------

print("\n=== INVESTMENT LOGIC ===\n")

print("This portfolio is constructed using a balanced factor approach:")
print("- 40% Growth (earnings expansion)")
print("- 40% Quality (return on capital, stability)")
print("- 20% Momentum (price trend confirmation)")

print("\nTop holdings reflect high-quality compounders with stable growth profiles.")