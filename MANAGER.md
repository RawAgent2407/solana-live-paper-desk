# MANAGER
Updated 2026-12-31 09:19 UTC / 2026-12-31 14:49 IST

VERDICT: LOSS (n=85 closed, 14 wins, net -$376.60; >=30 so conclusive). Negative in both chronological halves.
ALIVE: YES. Last data commit 09:11Z (~8 min ago), trades.log last line 09:11Z, 0 ERROR lines. Bot is FROZEN by daily loss limit (day_pnl -$17.60) so it opens no new trades until the UTC day rolls over.
PROBLEMS NEEDING USER: NONE (paper only). Earlier 05:24-09:01Z staleness has cleared.

## Numbers (state.json: 7 live-list closes + 78 archive)
- Closed 85, wins 14 (16.5%), P&L -$376.60, today -$17.60, open 0, rejected ~836.
- Top rejections (killed): "liq 0" 390, low volume 13, age 6m 9, sell sim failed 5, age 7m 4, age 8m 4.
- Exits (carried from 06:19Z; no new closes since): stop_loss 56 / -$483.38; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12; daily_limit 5 / -$13.04.

## 3 biggest leaks
1. stop_loss: 56 exits, -$483; fills often well past nominal stop (-35% to -68%) from polling gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each); liquidity floor alone does not predict rugs.
3. Win rate 16.5%: take-profits (+$295) cover only ~45% of losses; 4% costs on top.

## Changes review
No live ANALYST change (params.json = min_liq 15000; latest ANALYST 08:35Z = no change). No closes since, so nothing to evaluate. No revert.
