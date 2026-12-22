# MANAGER
Updated 2026-12-22 03:20 UTC / 2026-12-22 08:50 IST

VERDICT: INCONCLUSIVE (23 closed, need 30+). Paper net: -$79.69 (today +$12.67); 4 wins / 19 losses = 17% win rate. Leaning negative, not statistically meaningful.
ALIVE: YES. Last state commit 03:16Z, last trades.log line 03:11Z (<30 min), 0 ERROR lines.
PROBLEMS NEEDING USER: NONE

Stats: closed 23 | wins 4 | pnl -$79.69 | today +$12.67 | open 2 (CLANKER +74%, J*B +10%) | seen 74 | rejected 209
Top rejections: liq (175) | age (24) | sell sim failed (4) | top1 (4) | low volume (2)
Exits: stop_loss 14 / -$121.31 | rug_liq_drop 4 / -$78.38 | take_profit 4 / +$120.96 | time_stop 1 / -$0.96

Changes review: params.json = {} (all ANALYST entries "no change: INCONCLUSIVE", latest pass 16). No change live, nothing to revert.

3 biggest leaks:
1. Stop-loss fills slip far past the nominal -30% (typically -35% to -66% with ~2.5 min polling): 14 stops = -$121, the largest drain.
2. Rugs pass the gate: 4 rug_liq_drop = -$78 (~-100% each), all fresh low-liq tokens ($17-45k). Exit fires only after the collapse.
3. Win rate 17% and profit is outlier-driven: 4 take-profits = +$121, one (Pilly +$50.59) is 42% of it. Edge is not demonstrated. Also bursts of 4-6 entries at 00:00 UTC create correlated exposure.
