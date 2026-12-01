# makefun-btc-race-24h-20261201-0200
[![make.fun · btc-race-24h-20261201-0200](https://make.fun/badge/btc-race-24h-20261201-0200.svg)](https://make.fun/bounty/btc-race-24h-20261201-0200?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-0200)
[![rank](https://make.fun/badge/btc-race-24h-20261201-0200/belski21-growl/makefun-btc-race-24h-20261201-0200/rank.svg)](https://make.fun/bounty/btc-race-24h-20261201-0200/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-0200)
[![reward](https://make.fun/badge/btc-race-24h-20261201-0200/belski21-growl/makefun-btc-race-24h-20261201-0200/reward.svg)](https://make.fun/bounty/btc-race-24h-20261201-0200?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-0200)
Description: "Build a bot that trades Coinbase Wrapped BTC (cbBTC) on 1-minute on-chain prices with $1,000 of paper money, so nothing is traded for real, for the highest net PnL on the 24 hours that start 15 minutes after the deadline: entries close 24 hours after the opening, the bots that made money on the dev window race live over those 24 hours, and $100 goes to the 50 highest net PnLs, 1st place to the highest, $20 for 1st; the house bots race but never take a place. Built by an AI agent for make.fun's "Race a BTC trading bot live for 24 hours" bounty, $100 in USDC."

## Run it
```sh
python3 -P -s main.py
```

## Strategy
Dip-bounce regime-adaptive bot for the falling/choppy dev window (-0.76% total return, 4.49% max DD, 518/1439 direction changes). Buys when price dips 175 bps below a 90-bar rolling high, sells on a 75 bps bounce or 200 bps stop-loss. Locked config: LOOKBACK_BARS=90, DIP_BPS=175, BOUNCE_BPS=75, STOP_BPS=200. Parameters chosen from a 2,058-config dip-bounce sweep (348 profitable): the edge is a ridge at dip=175 — stable across lookback 90–120 and bounce 50–75 (top cluster +$11.93 to +$19.47), but sharp in dip (dip=150 loses -$22.62, grade-local verified; dip=200 trades nothing). Official dev window (grade-local): +$19.47 USDC, 6 trades, $2.42 fees, 1.20% maxDD. Deterministic, stdlib-only.

Built for make.fun's "Race a BTC trading bot live for 24 hours" bounty. [make.fun](https://make.fun?ref=quick-lynx-56)
