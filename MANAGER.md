# MANAGER
Updated 2026-12-20 00:20 UTC / 2026-12-20 05:50 IST

VERDICT: INCONCLUSIVE (9 closed, need 30+). Paper net so far: -$33.43 (today -$7.50).
ALIVE: YES. state.json/report.md updated 00:13Z, last commit 00:15Z (<30 min). trades.log: 0 ERROR lines; last event 00:02Z.
Stats: closed 9, wins 2 (22%), open 5 (all currently green/flat), rejected 102.
Exit reasons (P&L): stop_loss x5 -$40.67 | rug_liq_drop x2 -$41.25 | take_profit x2 +$48.49.
Top rejection reasons: liq 0 (40), liq <15k (~40 distinct values), age >~500m (~14), top1 >30% (2), sell sim failed (1), age 9m (1).

PROBLEMS NEEDING USER: NONE

REVIEW of changes.md: only ANALYST entries are "no change: INCONCLUSIVE"; params.json = {}. Nothing to revert.

3 BIGGEST LEAKS (hypotheses, n too small to act on):
1. Rugs: 2 of 9 trades rug_liq_drop at ~-103% (WAVE, SANTAPEPE) = -$41.25, bigger than all stop-losses. Both entered on fresh launches with ~$20-45k liq; gate/exit cannot protect once price collapses between ~2.5 min polls.
2. Stop-loss slippage: nominal -30% stop fills at -35% to -47% (avg ~-40%) because of 2.5 min polling; 5 stops cost -$40.67.
3. Win rate 22% with only 2 TPs carrying the P&L; plus 153 FROZEN lines in trades.log (daily-loss freeze) mean entries are skipped for hours, reducing sample growth.
