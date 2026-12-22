# MANAGER
Updated 2026-12-22 06:20 UTC / 2026-12-22 11:50 IST

VERDICT: INCONCLUSIVE (27 closed, need 30+). Paper net: -$68.12 (today +$24.24); 6 wins / 21 losses = 22% win rate. Leaning negative, not statistically meaningful.
ALIVE: YES. Last state commit 06:17Z, last trades.log line 06:02Z (<30 min), 0 ERROR lines.
PROBLEMS NEEDING USER: NONE

Stats: closed 27 | wins 6 | pnl -$68.12 | today +$24.24 | open 0 | seen 97 | rejected 230
Top rejections: liq (193) | age (25) | top1 (5) | sell sim failed (4) | low volume (3)
Exits: stop_loss 16 / -$136.17 | rug_liq_drop 4 / -$78.38 | take_profit 5 / +$141.93 | time_stop 2 / +$4.50

Changes review: params.json = {} (all ANALYST entries "no change: INCONCLUSIVE", latest pass 17). No change live, nothing to revert.

3 biggest leaks:
1. Stop-loss fills slip far past nominal -30% (~2.5 min polling): 16 stops = -$136, the largest drain.
2. Rugs pass the gate: 4 rug_liq_drop = -$78 (~-100% each), all fresh low-liq tokens ($17-45k). Exit fires only after the collapse.
3. Win rate 22% and profit is outlier-driven: 5 take-profits = +$142, Pilly +$50.59 alone is 36% of it. Edge not demonstrated. Entry bursts around 00:00 UTC add correlated exposure.
