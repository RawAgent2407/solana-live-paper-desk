# MANAGER
Updated 2026-12-30 06:20 UTC / 2026-12-30 11:50 IST

VERDICT: LOSS (78 closed >= 30; net -$344.93, win rate 14/78 = 17.9%)
ALIVE: YES. state/report.md/trades.log updated 06:16Z (<30 min). 0 ERROR lines. Bot is FROZEN by the daily loss limit (today -$30.11); it only logs FROZEN until the 12-31 UTC reset. By design, not a fault.
PROBLEMS NEEDING USER: NONE (paper only). Strategy has negative edge; consider whether to keep running it.

## Numbers (state.json)
- Closed 78, wins 14, total P&L -$344.93, today (12-30) -$30.11, open 0.
- Top rejections (killed): "liq 0" 364, low volume 13, age 6m 9, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 54 / -$464.75; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12.
- Chronological halves: older 39 = -$105.99, newer 39 = -$238.94 (worsening).

## 3 biggest leaks
1. stop_loss: 54 exits, -$465; fills often well past nominal -30% (up to -53%) from polling slippage/gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each, near-total loss); liquidity floor alone does not predict rugs.
3. Win rate 18%: take-profits (+$295) cover only ~46% of losses; edge negative in both halves, newer half worse.

## Changes review
No live ANALYST change (params.json = min_liq 15000 = default). Latest ANALYST 12-30 04:35Z was "no change". No revert.
