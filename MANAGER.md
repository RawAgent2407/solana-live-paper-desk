# MANAGER
Updated 2026-12-27 00:20 UTC / 2026-12-27 05:50 IST

VERDICT: LOSS (57 closed, 30+ met). Paper net -$215.79 after costs; 11 wins / 46 losses = 19.3% win rate. Today (UTC 12-27) -$14.63.
ALIVE: YES. state/trades.log/report.md updated 00:13Z (fresh, <30 min); 0 ERROR lines. 3 open positions (Cryptokoin, $1T, 1SOL). trades.log shows FROZEN (daily loss limit) at 00:11-00:13Z, by design, not a fault.
PROBLEMS NEEDING USER: NONE.

Closed stats (state.json)
- By exit: stop_loss 37 / -$314.77; take_profit 10 / +$255.22; rug_liq_drop 8 / -$160.74; time_stop 2 / +$4.50.
- Rejections (killed, 611): liq 0 (no pool data) 289, liq below floor 246, age too old 51, low volume 9, sell sim failed 5, top1 holder 11, buy ratio 1.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29, 12-24 04:34Z). Post-change: 10 closes, -$88.07; pre-change: 47 closes, -$127.72. Need >=15 post-change closes for a forward test, so no revert. params unchanged.

3 biggest leaks
1. stop_loss: 37 trades / -$314.77 (avg -$8.5); fills gap past the -30% stop (several -40% to -60%).
2. rug_liq_drop: 8 trades / -$160.74 (~-$20 each); 5 of 8 rugs entered at liq >= $22k, so a liquidity floor alone does not catch them.
3. Win rate 19%: take_profit +$255 cannot cover ~$475 of stop+rug losses; losses outnumber wins ~4:1.
