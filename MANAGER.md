# MANAGER
Updated 2026-12-25 00:20 UTC / 2026-12-25 05:50 IST

VERDICT: LOSS (49 closed, threshold of 30 met). Paper net -$156.91 after 4% costs; 10 wins / 39 losses = 20.4% win rate. Today (UTC) -$8.61.
ALIVE: YES. state/trades.log/report.md updated 00:16Z (<30 min). 0 ERROR lines. Bot resumed after UTC rollover (2 entries 00:01Z: CEPE, SA; CEPE stopped out, SA still open, 1 open).
PROBLEMS NEEDING USER: NONE.

Closed stats (from state.json)
- By exit: stop_loss 32 / -$277.84; take_profit 9 / +$235.99; rug_liq_drop 6 / -$119.56; time_stop 2 / +$4.50.
- Seen 93 tokens, 476 rejected.
- Top rejection reasons: "liq 0" 224; "low volume" 7; "sell sim failed" 5; "age 6m/7m" 3 each; "liq 10967" 2.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29, live since 04:34Z 12-24). Post-change closes ~1-2 (need >=15). No revert.
- Revert rule: after >=15 post-change closes, revert to {} if net/trade < -$2.72.

3 biggest leaks
1. stop_loss: 32 trades / -$277.84. Fills gap past the -30% stop (-35..-66%) from polling slippage.
2. rug_liq_drop: 6 trades / -$119.56. All passed the gate; half had liq0 >= $22k, so a liq floor alone does not catch them.
3. Win rate 20.4%: take_profit +$236 cannot cover ~$398 of stop+rug losses; the daily-loss freeze idles the bot much of each day, so data accrues slowly.
