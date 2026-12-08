#!/usr/bin/env python3
"""Daily Solana Research Formula.

Writes the daily Solana market-research workflow formula to /output/entry.txt.
The formula is a practical, ordered pipeline: named data sources, a daily
loop with decision signals, alert routing with dedup, and loud failure handling.
"""

import os

FORMULA = (
    "06:00 UTC daily. 1) Helius RPC pulls slot/tx counts and whale transfers; "
    "Birdeye API v3 fetches top-50 SOL token OHLCV and volume; Jupiter quote "
    "API samples SOL/USDC slippage. 2) Score flows vs 7-day z-scores; flag net "
    "exchange inflow >2\u03c3, price -8% in 1h, slippage >80bps. 3) Alert "
    "PagerDuty P1 for inflow or price flags, Slack #sol-desk otherwise; dedup "
    "45 min keyed by mint+signal, suppress repeats below threshold. 4) On 429 "
    "exponential backoff x5 with 60s cache; missing Birdeye falls back to "
    "Helius DAS; if all sources fail, halt signals and page loudly."
)


def validate(text):
    """Enforce the competition gate: 1-600 UTF-8 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 600:
        raise ValueError(f"entry is {len(text)} characters, over the 600 limit")
    text.encode("utf-8")
    return text


def main():
    validate(FORMULA)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
