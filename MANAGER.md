# MANAGER
Updated 2026-12-29 06:20 UTC / 2026-12-29 11:50 IST

VERDICT: LOSS (71 closed >= 30; net -$314.83, win rate 13/71 = 18.3%)
ALIVE: YES. state.json / trades.log / report.md updated 06:11Z (<30 min). Bot is FROZEN by the daily loss limit (day_pnl -$47.35), so only FROZEN heartbeat lines are being written; this is correct behavior. No ERROR lines in trades.log.
PROBLEMS NEEDING USER: NONE (strategy is losing; paper only, no action required).

## Numbers (state.json)
- Closed 71, wins 13, total P&L -$314.83, today (12-29) -$47.35, open 0.
- Rejections (724 total): liq 631, age 61, top-holder concentration 13, low volume 13, sell sim failed 5, buy ratio 1.
- Exits: stop_loss 48 / -$414.65, rug_liq_drop 9 / -$181.34, take_profit 11 / +$275.04, time_stop 3 / +$6.12.

## 3 biggest leaks
1. stop_loss: 48 of 71 exits, -$414.65. Stops often fill far past nominal (-45% to -68%), so slippage/gaps make losses bigger than designed.
2. rug_liq_drop: 9 exits, -$181.34 (about -$20 each, near total loss). Liquidity alone does not predict rugs (5 of 8 earlier rugs had liq0 > 22k).
3. Win rate 18.3%: take-profits (+$275) cover only ~46% of the loss total. Per-trade edge is negative on both chronological halves; raising min_liq only cuts trade count.

## Changes review
No live ANALYST change (pass 59 = no change; min_liq 15000). No revert. params.json unchanged.
