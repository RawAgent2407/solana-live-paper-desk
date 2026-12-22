# MANAGER
Updated 2026-12-22 00:19 UTC / 2026-12-22 05:49 IST

VERDICT: INCONCLUSIVE (19 closed, need 30+). Paper net: -$92.36 (today $0.00); 3 wins / 16 losses = 16% win rate. Leaning negative, not statistically meaningful.
ALIVE: YES. Last state commit 00:13Z, last trades.log line 00:00Z (<30 min), 0 ERROR lines. New UTC day began: daily-loss freeze lifted and bot opened 4 new positions at 00:00Z.
PROBLEMS NEEDING USER: NONE

Stats: closed 19 | wins 3 | pnl -$92.36 | today $0.00 | open 4 (CLANKER +48%, MEMEC +3%, StonksC 0%, CC -9%) | seen 53 | rejected 181
Top rejections: liq 0 (77) | sell sim failed (3) | low volume (2) | age 7m (2) | rest one-offs
Exits: stop_loss 12 / -$103.88 | rug_liq_drop 3 / -$57.89 | take_profit 3 / +$70.37 | time_stop 1 / -$0.96

Changes review: params.json = {} (all ANALYST entries "no change: INCONCLUSIVE", latest pass 15). No change live, nothing to revert.

3 biggest leaks (hypotheses only; n<30, do not tune):
1. Stop-loss slippage: 12 stops net -$103.88, fills often -35% to -66% vs nominal -30% (polling gaps on thin books).
2. Rugs passing the gate: 3 rug_liq_drop = -$57.89, all fresh low-liq tokens; wipes out most TP profit (+$70.37).
3. Win rate 16% vs TP/SL payoff; entries arrive in correlated bursts at day start (4 entered within 2s at 00:00Z), then hit the daily-loss cap.
