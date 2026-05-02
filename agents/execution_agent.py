import time

def execute(decision):
    print("[Execution Agent] Triggering execution...\n")

    time.sleep(1)

    if decision["action"] == "rebalance":
        print(f"→ Rebalancing LP to range {decision['new_range']}")
    elif decision["action"] == "adjust_range":
        print(f"→ Adjusting LP range to {decision['new_range']}")
    else:
        print("→ Holding current position")

    print("\n[Execution Agent] Transaction simulated successfully.")