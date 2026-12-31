# MANAGER
Updated 2026-12-31 15:19 UTC / 2026-12-31 20:49 IST

VERDICT: LOSS (n=85 closed, 14 wins, net -$376.60; >=30 so conclusive). Negative in both chronological halves.
ALIVE: NO / STALE. Last data commit 12:29Z, last trades.log line 12:27Z (FROZEN daily loss limit) = ~2h50m old (limit 30 min). 0 ERROR lines. Latest paper-desk Actions run started 06:53Z (success); no run since. GitHub scheduled runs are sparse (~every 6-8h, not 2.5 min), so the bot is only live while a run is active.
PROBLEMS NEEDING USER: Bot stale >30 min: no new Actions run since 06:53Z. Check the paper-desk schedule/cron and trigger via workflow_dispatch if needed. (Paper only; no money at risk.) Also: day_pnl -$17.60 froze entries, so nothing would trade until the UTC day rolls over anyway.

## Numbers (state.json: 7 live-list closes + 78 archive)
- Closed 85, wins 14 (16.5%), P&L -$376.60, today -$17.60, open 0, rejected 836.
- Top rejections (killed): 'liq 0' 390, low volume 13, age 6m/7m/8m ~17, sell sim failed 5 (liq-related ~736 total, age 66).
- Exits: stop_loss 56 / -$483.38; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12; daily_limit 5 / -$13.04.

## 3 biggest leaks
1. stop_loss: 56 exits, -$483; fills often well past nominal stop (-35% to -68%) from polling gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each); liquidity floor alone does not predict rugs.
3. Win rate 16.5%: take-profits (+$295) cover only ~45% of losses; 4% costs on top.

## Changes review
No live ANALYST change (params.json = min_liq 15000, the MANAGER-reverted value; latest ANALYST 12:35Z = no change). No closes since, so nothing to evaluate. No revert.
