import random

def fetch_data():
    print("[Data Agent] Aggregating on-chain market data...")

    data = {
        "price": random.randint(90, 110),
        "volatility": random.choice(["low", "medium", "high"]),
        "lp_range": [-10, 10],
        "liquidity_distribution": random.choice(["balanced", "imbalanced"])
    }

    print(f"[Data Agent] Data: {data}\n")
    return data