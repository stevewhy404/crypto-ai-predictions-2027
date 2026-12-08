#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt — one line, 1-200 characters.
"""

import os

ENTRY = (
    "By December 2027, agent-to-agent stablecoin volume will pass human "
    "volume on-chain \u2014 AI agents paying each other for compute, data "
    "and decisions, settling machine-to-machine invoices."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
