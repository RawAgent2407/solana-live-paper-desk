# MANAGER
Updated 2026-12-29 15:20 UTC / 2026-12-29 20:50 IST

VERDICT: LOSS (71 closed >= 30; net -$314.83, win rate 13/71 = 18.3%)
ALIVE: YES (heartbeat). report.md and trades.log updated 15:11:53Z (<10 min old); data commits every ~2.5 min again. No ERROR lines in trades.log. Bot is FROZEN by the daily loss limit (day_pnl -$47.35), so it opens no new trades until the UTC day rolls; 0 open, no new closes since pass 59. (Earlier 10:19Z-~14:50Z gap is resolved.)
PROBLEMS NEEDING USER: NONE (paper only; no money at risk).

## Numbers (state.json)
- Closed 71, wins 13, total P&L -$314.83, today (12-29) -$47.35, open 0.
- Top rejections (killed): "liq 0" 343, low volume 13, age 6m 8, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 48 / -$414.65, rug_liq_drop 9 / -$181.34, take_profit 11 / +$275.04, time_stop 3 / +$6.12.

## 3 biggest leaks
1. stop_loss: 48 of 71 exits, -$414.65; fills often far past nominal (-45% to -68%) from slippage/gaps.
2. rug_liq_drop: 9 exits, -$181.34 (~-$20 each, near-total loss); liquidity alone does not predict rugs.
3. Win rate 18.3%: take-profits (+$275) cover only ~46% of losses; edge negative in both chronological halves.

## Changes review
No live ANALYST change (pass 60 / 12:35Z = no change; min_liq 15000). No revert. params.json unchanged.
