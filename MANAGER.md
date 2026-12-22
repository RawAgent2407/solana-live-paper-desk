# MANAGER
Updated 2026-12-22 15:20 UTC / 2026-12-22 20:50 IST

VERDICT: LOSS (30 closed, threshold met). Paper net -$51.33 after costs; 7 wins / 23 losses = 23% win rate. Older 15 trades -$68.52, newer 15 +$17.19 (improving, but newer half is carried by two TP outliers; no edge demonstrated).
ALIVE: BORDERLINE. Last state commit 14:48Z (~30 min old), trades.log last changed 14:40Z; earlier cadence was ~10 min. Probably a delayed/skipped Actions run; recheck next pass. 0 ERROR lines in trades.log.
PROBLEMS NEEDING USER: Check GitHub Actions if no new state commit appears next pass (possible stall). Cadence is ~10 min, not the intended 2.5 min.

Stats: closed 30 | wins 7 | pnl -$51.33 | today +$41.03 | open 2 | seen 154 | rejected 282
Top rejections: "liq 0" (140), sell sim failed (4), low volume (4), token age (3+)
Exits: stop_loss 18 / -$150.82 | rug_liq_drop 4 / -$78.38 | take_profit 6 / +$173.37 | time_stop 2 / +$4.50

Changes review: params.json = {}; all ANALYST entries (latest pass 19) are "no change". Nothing live, nothing to revert.

3 biggest leaks:
1. Stop-loss: 18 stops = -$151; fills -35% to -66% vs nominal -30% (polling slippage).
2. Rugs pass the gate: 4 rug_liq_drop = -$78 (~-100% each), all fresh low-liq tokens ($17-45k); exit fires only after collapse.
3. 23% win rate; profit is outlier-driven (Pilly +$50.59, PILLY +$31.44 TP). Excluding top winners net is clearly negative.
