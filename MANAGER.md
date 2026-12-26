# MANAGER
Updated 2026-12-26 00:20 UTC / 2026-12-26 05:50 IST

VERDICT: LOSS (50 closed, threshold of 30 met). Paper net -$177.56 after 4% costs; 10 wins / 40 losses = 20.0% win rate. Today (UTC 12-26) $0.00 so far (new day, freeze lifted).
ALIVE: YES. Last state commit 00:08Z (<30 min); trades.log last line 23:58Z (FROZEN, daily loss limit, prior day). 0 ERROR lines. 0 open positions, no new closes since 01:39Z 12-25.
PROBLEMS NEEDING USER: NONE.

Closed stats (from state.json)
- By exit: stop_loss 32 / -$277.84; take_profit 9 / +$235.99; rug_liq_drop 7 / -$140.21; time_stop 2 / +$4.50.
- Seen 50 tokens, 525 rejected. Rejections: "liq <N>" 455 (liq 0 ~245), age 46, top1 holder 10, low volume 8, sell sim failed 5, buy ratio 1.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29, 12-24 04:34Z). Post-change closes = ~3; need >=15. No revert; params unchanged.
- Revert rule: after >=15 post-change closes, revert to {} if net/trade is worse than before the change.

3 biggest leaks
1. stop_loss: 32 trades / -$277.84. Fills gap past the -30% stop (-35..-66%) from polling slippage.
2. rug_liq_drop: 7 trades / -$140.21. All passed the gate; SA (liq0 $76k) rugged -103%, so a liq floor alone does not catch rugs.
3. Win rate 20%: take_profit +$236 cannot cover ~$418 of stop+rug losses; the daily-loss freeze idles the bot for most of each day, so data accrues slowly.
