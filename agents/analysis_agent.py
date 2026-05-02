def analyze(data):
    print("[Analysis Agent] Applying long-chain reasoning...")

    issues = []

    if data["volatility"] == "high":
        issues.append("High volatility detected")

    if data["liquidity_distribution"] == "imbalanced":
        issues.append("Liquidity inefficiency detected")

    if data["price"] > 108:
        issues.append("Price near upper LP bound")

    if not issues:
        result = "Market stable"
    else:
        result = " | ".join(issues)

    print(f"[Analysis Agent] Result: {result}\n")
    return result