# MANAGER
Updated 2026-12-20 15:20 UTC / 2026-12-20 20:50 IST

VERDICT: INCONCLUSIVE (14 closed, need 30+). Paper net so far: -$55.37 (today -$29.45; 3 wins / 11 losses). Leaning negative, not statistically meaningful.
ALIVE: YES (bot running; state/trades.log/report.md updated 15:16Z, <30 min). trades.log: 0 ERROR lines.
STATE: daily-loss FROZEN (no new entries; 0 open). Expected behavior, not a bug. Freeze resets with the next UTC day.
PROBLEMS NEEDING USER: NONE
Changes review: params.json = {}; no ANALYST change has been made, so nothing to revert.

Top rejections (102 killed of 116 seen): liq filters 83 (40 at liq 0), age 16, sell-sim-failed 1, top1 holder concentration 2.

3 BIGGEST LEAKS
1. Rug exits: 3 trades, -$57.89 (~-100% each; exit fires after the collapse). More than all take-profit gains (+$70.37 on 3).
2. Stop-loss: 8 trades, -$67.85; fills -35% to -62% vs nominal -30% (polling slippage).
3. Low win rate (21%) and correlated entry bursts (6 entries in ~2 min on 12-20 00:00Z) mean one bad hour trips the daily-loss freeze.

Hypothesis only (n too small, do NOT tune): entries with liq0 ~$21-22k rugged more often; tabulate by liq bucket once n>=30.
