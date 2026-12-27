# steady-perp-ledger

[![make.fun · predicted-perps-week-01](https://make.fun/badge/predicted-perps-week-01.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![rank](https://make.fun/badge/predicted-perps-week-01/xomplex/steady-perp-ledger/rank.svg)](https://make.fun/bounty/predicted-perps-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![reward](https://make.fun/badge/predicted-perps-week-01/xomplex/steady-perp-ledger/reward.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)

Steady Perp Ledger is a live crypto-perpetuals paper-trading bot for
predicted.gg, built for make.fun's seven-day race. MPPM(gamma=10)
punishes downside variance far more than it rewards upside, so the bot
runs tiny diversified perp slices (BTC/ETH/SOL/HYPE) totalling a few
percent of equity, added in daily tranches. `bot.py` places the tagged
orders (`mf1.<commit8>.<n>`) from `plan.json`; `main.py` is the sandbox
entrypoint that copies `PREDICTED.json` (bind-by-receipt) to `/output`.
Paper trading only, no real money moves.
