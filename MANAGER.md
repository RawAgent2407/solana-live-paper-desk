# MANAGER
Updated 2026-12-21 21:20 UTC / 2026-12-22 02:50 IST

VERDICT: INCONCLUSIVE (19 closed, need 30+). Paper net: -$92.36 (today -$36.98); 3 wins / 16 losses = 16% win rate. Leaning negative, not statistically meaningful.
ALIVE: YES. state.json/trades.log last written 21:12Z (~8 min ago, within 30 min limit); trades.log has 0 ERROR lines. Bot is running but FROZEN by the daily loss limit ("FROZEN daily loss limit" every ~2.5 min), so no new entries until the next UTC day. 0 open, no closes since 06:02Z.
PROBLEMS NEEDING USER: NONE

Stats: closed 19 | wins 3 | pnl -$92.36 | today -$36.98 | open 0 | seen 44 | rejected 141
Top rejections: liq 0 (58) | sell sim failed (2) | low volume (2) | rest are one-off liq <15k / age / top1-holder values
Exits: stop_loss 12 / -$103.88 | rug_liq_drop 3 / -$57.89 | take_profit 3 / +$70.37 | time_stop 1 / -$0.96

Changes review: params.json = {} (all ANALYST entries "no change: INCONCLUSIVE"; latest pass 15). No change live, nothing to revert.

3 biggest leaks (hypotheses only; n<30, do not tune):
1. Stop-loss slippage: 12 stops net -$103.88, fills often -35% to -66% vs nominal -30% (polling gaps on thin books).
2. Rugs passing the gate: 3 rug_liq_drop = -$57.89, all fresh low-liq tokens; wipes out most TP profit (+$70.37).
3. Win rate 16% vs TP/SL payoff; entries arrive in correlated bursts at day start, then hit the daily-loss cap.
