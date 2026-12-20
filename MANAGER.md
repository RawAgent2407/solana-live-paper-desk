# MANAGER
Updated 2026-12-20 18:20 UTC / 2026-12-20 23:50 IST

VERDICT: INCONCLUSIVE (14 closed, need 30+). Paper net so far: -$55.37 (today -$29.45; 3 wins / 11 losses = 21%). Leaning negative, not statistically meaningful.
ALIVE: YES (bot running; state.json/trades.log/report.md last updated 18:12Z, <30 min). trades.log: 0 ERROR lines.
STATE: daily-loss FROZEN (571 FROZEN lines, no new entries; 0 open). Expected behavior, not a bug. Resets with next UTC day (00:00Z).
PROBLEMS NEEDING USER: NONE
Changes review: params.json = {}; no ANALYST change has been made, so nothing to revert.

Top rejections (102 killed of 116 seen): liq 0 = 40, other low-liq values ~ most of rest, age 16, sell-sim-failed 1, top1 holder concentration 2.
Exit reasons: stop_loss 8 / -$67.85; rug_liq_drop 3 / -$57.89; take_profit 3 / +$70.37.

3 BIGGEST LEAKS
1. Rug exits: 3 trades, -$57.89 (~-100% each; exit fires only after the collapse). Nearly as large as all TP gains.
2. Stop-loss: 8 trades, -$67.85; fills -35% to -62% vs nominal -30% (polling slippage ~2.5 min).
3. Low win rate (21%) plus correlated entry bursts (6 entries in ~2 min at 00:00Z) let one bad hour trip the daily-loss freeze.

Hypothesis only (n too small, do NOT tune): low liq0 (~$21-22k) entries rugged more; tabulate by liq bucket at n>=30.
