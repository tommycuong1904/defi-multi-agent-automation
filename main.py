from agents.data_agent import fetch_data
from agents.analysis_agent import analyze
from agents.strategy_agent import decide
from agents.execution_agent import execute


def main():
    print("=== Multi-Agent DeFi Automation System ===\n")

    data = fetch_data()
    analysis = analyze(data)
    decision = decide(analysis)
    execute(decision)

    print("\n=== Cycle Complete ===")


if __name__ == "__main__":
    main()