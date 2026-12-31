# MANAGER
Updated 2026-12-31 06:19 UTC / 2026-12-31 11:49 IST

ALIVE: QUESTIONABLE. Last data commit/trades.log line 05:24Z/05:22Z = ~55 min ago (>30 min stale). Bot was FROZEN by daily loss limit (day_pnl -$17.60); 0 ERROR lines. Actions schedule may have stopped.
PROBLEMS NEEDING USER: Bot data stale >30 min (no commits to data since 05:24Z). Check GitHub Actions schedule/workflow on RawAgent2407/solana-live-paper-desk. (Paper only, no money at risk.)
PROBLEMS NEEDING USER: NONE (paper only). Note: strategy has negative edge.

## Numbers (state.json: 7 live-list closes + 78 archive)
- Closed 85, wins 14, P&L -$376.60, today -$17.60, open 0, rejected ~836.
- Top rejections (killed): "liq 0" 390, low volume 13, age 6m 9, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 56 / -$483.38; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12; daily_limit 5 / -$13.04.

## 3 biggest leaks
1. stop_loss: 56 exits, -$483; fills often well past nominal stop (-35% to -68%) from polling gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each); liquidity floor alone does not predict rugs.
3. Win rate 16.5%: take-profits (+$295) cover only ~45% of losses; negative in both chronological halves.

## Changes review
No live ANALYST change (params.json = min_liq 15000; last ANALYST 20:35Z = no change). Nothing to evaluate/revert. No revert.
