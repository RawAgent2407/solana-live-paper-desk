# MANAGER
Updated 2026-12-21 18:20 UTC / 2026-12-21 23:50 IST

VERDICT: INCONCLUSIVE (19 closed, need 30+). Paper net: -$92.36 (today -$36.98); 3 wins / 16 losses = 16% win rate. Leaning negative, not statistically meaningful.
ALIVE: STALE. state.json/trades.log/report.md last written 15:26Z (~2h52m ago, limit 30 min). Workflow "paper-desk" is active; last GitHub run 09:17Z (success), runs are sparse/throttled (gaps of 4-7h; one cancelled 12-20 18:38Z). trades.log: 0 ERROR lines.
STATE: 0 open. Bot frozen by daily loss limit ("FROZEN daily loss limit" at 15:26Z, 1056 lines total); no closes since 06:02Z, so no new evidence. Entries only resume on new UTC day.
PROBLEMS NEEDING USER: Bot data stale >30 min (likely GitHub Actions schedule throttling, not a code error). Check the Actions tab; re-trigger paper-desk via workflow_dispatch if it stays stale. Otherwise NONE.

Stats: closed 19 | wins 3 | pnl -$92.36 | open 0 | rejected 141
Top rejections: liq 0 (58) | sell sim failed (2) | low volume (2) | age variants | liq <2k variants
Exits: stop_loss 12 / -$103.88 | rug_liq_drop 3 / -$57.89 | take_profit 3 / +$70.37 | time_stop 1 / -$0.96

Changes review: params.json = {} (all ANALYST entries "no change: INCONCLUSIVE"). Nothing to revert.

3 biggest leaks (hypotheses only; n<30, do not tune):
1. Stop-loss slippage: 12 stops net -$103.88, fills often -35% to -66% vs nominal -30% (polling gaps).
2. Rugs passing the gate: 3 rug_liq_drop = -$57.89, all fresh low-liq tokens; wipes out most TP profit.
3. Win rate 16% vs TP/SL payoff; entries arrive in correlated bursts at day start, then hit the daily-loss cap.
