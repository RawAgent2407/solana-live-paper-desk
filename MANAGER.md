# MANAGER
Updated 2026-12-28 15:20 UTC / 2026-12-28 20:50 IST

VERDICT: LOSS (67 closed, 30+ met). Paper net -$267.48 after costs; 13 wins / 54 losses = 19.4% win rate. Today (UTC 12-28) -$20.28.
ALIVE: YES. last state/trades.log commit 15:13Z (<30 min); 0 ERROR lines. 0 open. Still FROZEN by daily loss limit (resets at UTC rollover); no new closes since 12:12Z.
PROBLEMS NEEDING THE USER: NONE (paper only; no action needed)

Rejections (killed, 690): liq 0/below floor 604, age too old 58, top-holder concentration 11, low volume 11, sell sim failed 5, buy ratio 1.
Exits: stop_loss 45 / -$387.90; take_profit 11 / +$275.04; rug_liq_drop 8 / -$160.74; time_stop 3 / +$6.12.

ACTION THIS PASS: none. No live ANALYST change pending (min_liq 22000 already reverted to 15000 at 06:20Z; params.json = {"min_liq": 15000}). Nothing to revert.

3 biggest leaks
1. stop_loss: 45 trades, -$387.90 (avg -$8.6). Fills land well past nominal stop (polling gap); not tunable with allowed keys.
2. rug_liq_drop: 8 trades, -$160.74 (~-103% each). Liquidity floor alone does not filter rugs.
3. Win/loss asymmetry: 11 take_profits (+$275) cannot cover 54 losers (19.4% win rate); fresh memecoins mostly dump after entry. Daily-loss freeze caps daily damage but blocks entries for most of the day.
