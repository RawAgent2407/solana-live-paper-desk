# MANAGER
Updated 2026-12-26 21:19 UTC / 2026-12-27 02:49 IST

VERDICT: LOSS (55 closed, 30+ met). Paper net -$201.16 after costs; 11 wins / 44 losses = 20.0% win rate. Today (UTC 12-26) -$23.59.
ALIVE: YES. state/report/trades.log updated 21:13Z (fresh); 0 ERROR lines. 0 open positions. Bot is FROZEN by the daily loss limit (since ~12:42Z), so no new entries until the UTC day rolls over. This is by design, not a fault.
PROBLEMS NEEDING USER: NONE.

Closed stats (state.json)
- By exit: stop_loss 35 / -$300.14; take_profit 10 / +$255.22; rug_liq_drop 8 / -$160.74; time_stop 2 / +$4.50.
- Rejections (killed, 585): liq 0 (no pool data) 278, low volume 9, sell sim failed 5, age (6-8m+) ~51 total, small-liq (<22k) many, top1 holder ~10.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29, 12-24 04:34Z). 7 post-change closes (net -$52.86), need >=15 for a forward test. No revert, params unchanged.

3 biggest leaks
1. stop_loss: 35 trades / -$300.14 (avg -$8.6); fills gap past the -30% stop (exits ~-35%).
2. rug_liq_drop: 8 trades / -$160.74; 5 of 8 rugs entered at liq >= $22k, so a liquidity floor alone does not catch rugs.
3. Win rate 20%: take_profit +$255 cannot cover ~$461 of stop+rug losses; newer half is worse than older (-$133 vs -$68).
