# MANAGER
Updated 2026-12-28 03:20 UTC / 2026-12-28 08:50 IST

VERDICT: LOSS (62 closed, 30+ met). Paper net -$263.59 after costs; 11 wins / 51 losses = 17.7% win rate. Today (UTC 12-28) -$16.39.
ALIVE: YES. state.json/trades.log last written 03:10:20Z (<30 min); 0 ERROR lines. Currently FROZEN by the daily loss limit (-$10 cap, correct behavior), unfreezes 12-29 00:00Z. 1 open (MEOWZILLA +68% unrealized; frozen bot still manages exits).
PROBLEMS NEEDING THE USER: NONE

Rejections (killed, 644): liq 0/missing/below floor dominates (~563 of 640 at last report), age too old ~51, top-holder concentration 11, low volume 9-10, sell sim failed 5.
Exits: stop_loss 42 / -$362.57; take_profit 10 / +$255.22; rug_liq_drop 8 / -$160.74; time_stop 2 / +$4.50.

ANALYST change review: min_liq 15000 -> 22000 (live 04:34Z 12-24) has 14 post-change closes (-$115.29, avg -$8.24) vs 48 before (-$148.30, avg -$3.09). Worse per trade but n=14 < 15 bar, so NOT reverted. At >=15 closes, if still worse, revert to {"min_liq": 15000}.

3 biggest leaks
1. stop_loss fills: 42 trades, -$363. Fills land well past nominal stop (polling-gap slippage); not tunable with allowed keys.
2. rug_liq_drop: 8 trades, -$160.74 (~-103% each). 22k floor catches only ~3 of 8 rugs; liquidity alone is not a rug filter.
3. Win/loss asymmetry: 10 take_profits (+$255) cannot cover 51 losers (17.7% win rate); fresh memecoins mostly dump after entry. Daily-loss freeze caps each day's damage.
