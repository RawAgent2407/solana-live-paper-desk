# MANAGER
Updated 2027-01-01 00:20 UTC / 2027-01-01 05:50 IST

ALIVE: YES. state.json updated 00:16Z (~4 min old). 0 ERROR lines. UTC day rolled over (day_pnl reset to $0.00, open 0); last trades.log line is FROZEN at 23:58Z, so no new entry yet today. Watch for entries next pass.
ALIVE: YES. Last data commit + trades.log at 21:05Z (~15 min old). 0 ERROR lines. Bot is FROZEN by daily loss limit (day_pnl -$17.60), so no new entries until UTC day rolls over (00:00Z); no closes since 2026-12-31 00:01Z.
PROBLEMS NEEDING USER: NONE (paper only; no money at risk).

## Numbers (state.json: 7 live-list closes + 78 archive)
- Closed 85, wins 14 (16.5%), P&L -$376.60, today $0.00, open 0, rejected 879.
- Top rejections (killed): 'liq 0' 404, low volume 13, age 6m-9m ~19, sell sim failed 5.
- Exits: stop_loss 56 / -$483.38; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12; daily_limit 5 / -$13.04.

## 3 biggest leaks
1. stop_loss: 56 exits, -$483; fills often well past nominal stop (-35% to -68%) from polling gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each); liquidity floor alone does not predict rugs.
3. Win rate 16.5%: take-profits (+$295) cover only ~45% of losses; 4% costs on top.

## Changes review
No live ANALYST change (params.json = min_liq 15000, the earlier MANAGER-reverted value; latest ANALYST 20:35Z = no change). No closes since, so no forward data to evaluate. No revert.
