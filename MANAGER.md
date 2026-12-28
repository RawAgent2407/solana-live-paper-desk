# MANAGER
Updated 2026-12-28 06:20 UTC / 2026-12-28 11:50 IST

VERDICT: LOSS (64 closed, 30+ met). Paper net -$250.80 after costs; 12 wins / 52 losses = 18.8% win rate. Today (UTC 12-28) -$3.59.
ALIVE: YES. report.md/state last written 06:11Z (<30 min); 0 ERROR lines in trades.log. 3 open, not frozen.
PROBLEMS NEEDING THE USER: NONE (paper only; no action needed)

Rejections (killed, 673): liq 0/missing/below floor ~591, age too old 54, top-holder concentration 11, low volume 11, sell sim failed 5, buy ratio 1.
Exits: stop_loss 43 / -$369.60; take_profit 11 / +$275.04; rug_liq_drop 8 / -$160.74; time_stop 2 / +$4.50.
Chrono halves: older 32 -$79.52, newer 32 -$171.28 (getting worse, not better).

ACTION THIS PASS: REVERTED min_liq 22000 -> 15000. Post-change (entry >= 04:34Z 12-24) 16 closes, -$102.50 (avg -$6.41) vs 48 before, -$148.30 (avg -$3.09). Worse forward P&L with >=15 closes triggers revert. Small n; logged in changes.md.

3 biggest leaks
1. stop_loss: 43 trades, -$370. Fills land well past nominal stop (polling gap); not tunable with allowed keys.
2. rug_liq_drop: 8 trades, -$160.74 (~-103% each). Liquidity floor alone does not filter rugs.
3. Win/loss asymmetry: 11 take_profits (+$275) cannot cover 52 losers (18.8% win rate); fresh memecoins mostly dump after entry. Daily-loss freeze caps daily damage.
