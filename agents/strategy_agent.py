def decide(analysis):
    print("[Strategy Agent] Optimizing LP position...")

    if "High volatility" in analysis or "inefficiency" in analysis:
        decision = {
            "action": "rebalance",
            "new_range": [-5, 8]
        }
    elif "upper LP bound" in analysis:
        decision = {
            "action": "adjust_range",
            "new_range": [-8, 12]
        }
    else:
        decision = {
            "action": "hold"
        }

    print(f"[Strategy Agent] Decision: {decision}\n")
    return decision