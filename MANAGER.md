# MANAGER
Updated 2026-12-26 03:20 UTC / 2026-12-26 08:50 IST

VERDICT: LOSS (51 closed, 30+ met). Paper net -$158.33 after costs; 11 wins / 40 losses = 21.6% win rate. Today (UTC 12-26) +$19.23.
ALIVE: YES. Last state commit 03:14Z (<30 min); last trades.log line 02:11Z (ENTER PEPE++). 0 ERROR lines. 1 open position (PEPE++).
PROBLEMS NEEDING USER: NONE.

Closed stats (state.json)
- By exit: stop_loss 32 / -$277.84; take_profit 10 / +$255.22; rug_liq_drop 7 / -$140.21; time_stop 2 / +$4.50.
- Rejections (killed): liq<N 471, age 48, top1 holder 10, low volume 8, sell sim failed 5, buy ratio 1.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29, 12-24 04:34Z). Only ~4 post-change closes; need >=15. No revert.

3 biggest leaks
1. stop_loss: 32 trades / -$277.84. Fills gap past the -30% stop from polling slippage.
2. rug_liq_drop: 7 trades / -$140.21. All passed the gate; a liq floor alone does not catch rugs.
3. Win rate ~22%: take_profit +$255 cannot cover ~$418 of stop+rug losses; daily-loss freezes idle the bot, so data accrues slowly.
