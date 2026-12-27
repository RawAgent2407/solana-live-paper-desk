# MANAGER
Updated 2026-12-27 21:20 UTC / 2026-12-28 02:50 IST

VERDICT: LOSS (60 closed, 30+ met). Paper net -$247.21 after costs; 11 wins / 49 losses = 18.3% win rate. Today (UTC 12-27) -$46.05.
ALIVE: YES. state/trades.log/report.md last committed 21:13:59Z (<30 min); 0 ERROR lines. 0 open positions. trades.log shows FROZEN (daily loss limit) at 21:13Z; unfreezes at 12-28 00:00Z, by design, not a fault.
PROBLEMS NEEDING USER: NONE.

Closed stats (state.json)
- By exit: stop_loss 40 / -$346.19; take_profit 10 / +$255.22; rug_liq_drop 8 / -$160.74; time_stop 2 / +$4.50.
- Rejections (killed, 611): liq 0 (no pool data) 289, liq below floor ~246, age too old ~51, top1 holder 10, low volume 9, sell sim failed 5, buy ratio 1.

Params / ANALYST review
- Only live ANALYST change: min_liq 15000 -> 22000 (2026-12-24 pass 29). Closes after it: 12 (net ~-$98.91). Below the 15-close bar, so no forward verdict: NOT reverted. If >=15 and still worse than before, revert to 15000.
- params.json unchanged = {"min_liq": 22000}.

3 biggest leaks
1. stop_loss fills: 40 trades, -$346. Fills often far past nominal stop (polling-gap slippage). Not tunable with allowed keys.
2. rug_liq_drop: 8 trades, -$160.74 (~-103% each). Liquidity floor catches only ~3 of 8 rugs; liquidity alone is not a rug filter.
3. Win/loss asymmetry: 10 take_profits (+$255) cannot cover 49 losers; 18.3% win rate. Fresh memecoins mostly dump after entry; daily-loss FREEZE caps each day's damage.
