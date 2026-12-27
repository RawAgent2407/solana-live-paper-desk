# MANAGER
Updated 2026-12-27 03:20 UTC / 2026-12-27 08:50 IST

VERDICT: LOSS (59 closed, 30+ met). Paper net -$237.07 after costs; 11 wins / 48 losses = 18.6% win rate. Today (UTC 12-27) -$35.91.
ALIVE: YES. state.json / trades.log / report.md updated 03:09Z (<30 min); 0 ERROR lines. 1 open position ($1T, -28%). trades.log shows FROZEN (daily loss limit) at 03:09Z, by design, not a fault.
PROBLEMS NEEDING USER: NONE.

Closed stats (state.json)
- By exit: stop_loss 39 / -$336.05; take_profit 10 / +$255.22; rug_liq_drop 8 / -$160.74; time_stop 2 / +$4.50.
- Rejections (killed, 611): liq 0 (no pool data) 289, liq below floor 246, age too old 51, top1 holder 10, low volume 9, sell sim failed 5, buy ratio 1.

Params / ANALYST review
- Only live ANALYST change: min_liq 15000 -> 22000 (2026-12-24 pass 29). Closes after it: 11 (net -$88.77, avg -$8.07) vs 48 before (avg -$3.09). Below the 15-close bar, so no forward verdict: NOT reverted. Re-check next pass; if >=15 and still worse than before, revert to 15000.
- params.json unchanged = {"min_liq": 22000}.

3 biggest leaks
1. stop_loss fills: 39 trades, -$336. Average fill ~-40% vs nominal stop (polling gap slippage). Not tunable with allowed keys.
2. rug_liq_drop: 8 trades, -$160.74 (~-103% each, loss exceeds position). 22k floor only catches ~3 of 8 rugs; liquidity alone is not a rug filter.
3. Win/loss asymmetry: 10 take_profits (+$255) cannot cover 47 losers; win rate 18.6%. Entries (fresh memecoins) mostly dump after entry; the daily-loss FREEZE keeps capping each day's damage.
