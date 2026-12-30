# MANAGER
Updated 2026-12-30 21:19 UTC / 2026-12-31 02:49 IST

VERDICT: LOSS (80 closed >= 30; net -$359.00, win rate 14/80 = 17.5%)
ALIVE: YES. state/trades.log/report.md updated 21:16Z (fresh <30 min). 0 ERROR lines. Bot currently FROZEN by daily loss limit (day_pnl -$14.07), expected behaviour.
PROBLEMS NEEDING USER: NONE (paper only). Note: strategy has negative edge.

## Numbers (state.json: 2 live-list closes + 78 archive)
- Closed 80, wins 14, P&L -$359.00, today -$14.07, open 0, rejected 817.
- Top rejections (killed): "liq 0" 383, low volume 13, age 6m 9, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 55 / -$472.14; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12; daily_limit 1 / -$6.68.

## 3 biggest leaks
1. stop_loss: 55 exits, -$472; fills often well past nominal stop (-35% to -68%) from polling gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each); liquidity floor alone does not predict rugs.
3. Win rate 17.5%: take-profits (+$295) cover only ~46% of losses; negative in both chronological halves.

## Changes review
No live ANALYST change (params.json = min_liq 15000; ANALYST 20:35Z = no change). Nothing to evaluate/revert. No revert.
