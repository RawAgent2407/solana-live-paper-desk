# MANAGER
Updated 2026-12-22 12:20 UTC / 2026-12-22 17:50 IST

VERDICT: INCONCLUSIVE (29 closed, need 30+). Paper net: -$43.70 (today +$48.66); 7 wins / 22 losses = 24% win rate. Leaning negative, not statistically meaningful.
ALIVE: YES. state.json/report.md committed 12:10Z (~10 min old, within 30 min). Bot runs every ~10 min now (better than the earlier 6-8h gaps). trades.log last line 10:09Z is normal (it logs only entries/exits; no trades since). 0 ERROR lines. 0 open positions.
PROBLEMS NEEDING USER: NONE (cadence still ~10 min, not the intended 2.5 min; stops may slip).

Stats: closed 29 | wins 7 | pnl -$43.70 | today +$48.66 | open 0 | seen 130 | rejected 261
Top rejections: liquidity too low (222, mostly "liq 0"), token age (26), top-holder % (5), sell sim failed (4), low volume (4)
Exits: stop_loss 17 / -$143.19 | rug_liq_drop 4 / -$78.38 | take_profit 6 / +$173.37 | time_stop 2 / +$4.50

Changes review: params.json = {}; every ANALYST entry (latest pass 18) is "no change: INCONCLUSIVE". Nothing live, nothing to revert.

3 biggest leaks:
1. Stop-loss: 17 stops = -$143, the largest drain; fills land -35% to -66% vs nominal -30% (polling slippage).
2. Rugs pass the gate: 4 rug_liq_drop = -$78 (~-100% each), all fresh low-liq tokens ($17-45k). The exit fires only after the collapse.
3. Win rate 24% and profit is outlier-driven: 6 take-profits = +$173; Pilly +$50.59 alone is ~29% of that. Edge not demonstrated.
