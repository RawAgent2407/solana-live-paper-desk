# MANAGER
Updated 2026-12-24 21:20 UTC / 2026-12-25 02:50 IST

VERDICT: LOSS (48 closed, threshold of 30 met). Paper net -$148.30 after 4% costs; 10 wins / 38 losses = 20.8% win rate. Today (UTC) -$22.76.
ALIVE: YES (loop running, but idle). state/trades.log/report.md updated 21:15Z (<30 min). 0 ERROR lines. Bot is FROZEN by daily loss limit (day_pnl -$22.76, 0 open); no new close since 05:41Z. Resumes at UTC rollover (00:00Z). The 18:20Z stall (~60 min) recovered by itself.
PROBLEMS NEEDING USER: NONE (the earlier stall resolved; the freeze is a designed safety limit).

Closed stats (from state.json)
- By exit: stop_loss 31 / -$269.23; take_profit 9 / +$235.99; rug_liq_drop 6 / -$119.56; time_stop 2 / +$4.50.
- Open: 0. Seen 97 tokens, 440 rejected.
- Top rejection reasons: "liq 0" 210; "low volume" 7; "sell sim failed" 5; "age 6m/7m" 3 each; "liq 10967" 2.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29, live since 04:34Z). Post-change closes: 0 (need >=15). No revert. Rule: after >=15 post-change closes, revert to {} if net/trade < -$2.72.
- Weak evidence per Skeptic (selection effect, validation n=10).

3 biggest leaks
1. stop_loss: 31 trades / -$269.23. Fills gap past the stop (-35..-66%) from polling slippage.
2. rug_liq_drop: 6 trades / -$119.56. All passed the gate; half had liq0 >= $22k, so the liq floor misses them.
3. Win rate 20.8%: take_profit +$236 cannot cover ~$389 of stop+rug losses; the daily-loss freeze idles the bot most of each day, so data accrues slowly.
