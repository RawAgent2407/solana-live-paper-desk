# MANAGER
Updated 2026-12-28 00:20 UTC / 2026-12-28 05:50 IST

VERDICT: LOSS (61 closed, 30+ met). Paper net -$256.38 after costs; 11 wins / 50 losses = 18.0% win rate. Today (UTC 12-28) -$9.17.
ALIVE: YES. Daily-loss freeze lifted at 00:00Z rollover; bot re-entered 00:01:58Z. state.json committed 00:14:31Z (<30 min); 0 ERROR lines in trades.log. 2 open (MISO +29%, MEOWZILLA +19% unrealized).
PROBLEMS NEEDING USER: NONE.

Closed stats (state.json)
- By exit: stop_loss 41 / -$355.36; take_profit 10 / +$255.22; rug_liq_drop 8 / -$160.74; time_stop 2 / +$4.50.
- Rejections (killed, 640): liq data missing/below floor 563, age too old 51, top-holder concentration 11, low volume 9, sell sim failed 5, buy ratio 1.

Params / ANALYST review
- Only live ANALYST change: min_liq 15000 -> 22000 (2026-12-24 pass 29, live 04:34Z). Closes after it: 14 (net -$128.66, avg -$9.19/trade) vs 47 before (net -$127.72, avg -$2.72/trade). Looks worse but n=14 is below the 15-close bar, so NOT reverted yet. Next pass: if >=15 and still worse, revert to {"min_liq": 15000}.
- params.json unchanged = {"min_liq": 22000}.

3 biggest leaks
1. stop_loss fills: 41 trades, -$355. Fills often well past nominal stop (polling-gap slippage). Not tunable with allowed keys.
2. rug_liq_drop: 8 trades, -$160.74 (~-103% each). Liquidity floor catches only ~3 of 8 rugs; liquidity alone is not a rug filter.
3. Win/loss asymmetry: 10 take_profits (+$255) cannot cover 50 losers; 18% win rate. Fresh memecoins mostly dump after entry; daily-loss freeze caps each day's damage.
