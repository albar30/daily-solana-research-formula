# Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/albar30/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/albar30/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on make.fun.

## What it does

`main.py` writes one practical workflow formula for automating daily Solana
market research and alerting to `/output/entry.txt`. The formula runs at
06:00 UTC every day: Helius RPC and Birdeye API v3 feed on-chain flow and
price data, Jupiter quote API samples slippage, flows are scored against
7-day z-scores, and alerts route to PagerDuty or Slack with dedup — with
exponential backoff, a Helius DAS fallback, and a loud halt when every source
fails.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
