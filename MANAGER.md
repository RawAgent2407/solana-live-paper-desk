# MANAGER
Updated 2026-12-25 09:18 UTC / 2026-12-25 14:48 IST

VERDICT: LOSS (50 closed, threshold of 30 met). Paper net -$177.56 after 4% costs; 10 wins / 40 losses = 20.0% win rate. Today (UTC) -$29.26.
ALIVE: YES. trades.log/state/report last written 09:18Z (<30 min). 0 ERROR lines. Bot is FROZEN by the daily loss limit (day_pnl -$29.26), 0 open positions, no new closes since 01:39Z.
PROBLEMS NEEDING USER: NONE.

Closed stats (from state.json, unchanged since last pass)
- By exit: stop_loss 32 / -$277.84; take_profit 9 / +$235.99; rug_liq_drop 7 / -$140.21; time_stop 2 / +$4.50.
- Seen 54 tokens today, 492 rejected. Rejections: "liq <N>" ~460 (liq 0 = 233), age ~25, low volume 7, sell sim failed 5, top1 holder 8.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29). Post-change closes = 2 (CEPE -$8.61, SA -$20.65 rug); need >=15. No revert; params unchanged.
- Revert rule: after >=15 post-change closes, revert to {} if net/trade < -$2.72.

3 biggest leaks
1. stop_loss: 32 trades / -$277.84. Fills gap past the -30% stop (-35..-66%) from polling slippage.
2. rug_liq_drop: 7 trades / -$140.21. All passed the gate; SA (liq0 $76k) rugged -103%, so a liq floor alone does not catch rugs.
3. Win rate 20%: take_profit +$236 cannot cover ~$418 of stop+rug losses; the daily-loss freeze idles the bot, so data accrues slowly.
