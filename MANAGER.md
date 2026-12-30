# MANAGER
Updated 2026-12-30 03:20 UTC / 2026-12-30 08:50 IST

VERDICT: LOSS (76 closed >= 30; net -$326.09, win rate 14/76 = 18.4%)
ALIVE: YES. state/report.md/trades.log all updated 03:15Z (<30 min). 0 ERROR lines. Bot is currently FROZEN by the daily loss limit (today -$11.27); it only logs FROZEN until the 12-31 UTC reset. This is by design, not a fault.
PROBLEMS NEEDING USER: NONE (paper only).

## Numbers (state.json)
- Closed 76, wins 14, total P&L -$326.09, today (12-30) -$11.27, open 2 (Max +37%, MEME2027 -12%), rejected 770.
- Top rejections (killed): "liq 0" 364, low volume 13, age 6m 9, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 52 / -$445.91; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12.

## 3 biggest leaks
1. stop_loss: 52 exits, -$446; fills often well past nominal -30% (-35% to -55%) from polling slippage/gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each, total loss); liquidity floor alone does not predict rugs.
3. Win rate 18%: take-profits (+$295) cover only ~47% of losses; edge negative in both chronological halves.

## Changes review
No live ANALYST change (params.json = min_liq 15000 = default). Latest ANALYST 12-30 00:35Z was "no change". No revert.
