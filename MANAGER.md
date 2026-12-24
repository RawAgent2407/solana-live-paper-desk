# MANAGER
Updated 2026-12-24 09:20 UTC / 2026-12-24 14:50 IST

VERDICT: LOSS (48 closed, threshold of 30 met). Paper net -$148.30 after 4% costs; 10 wins / 38 losses = 20.8% win rate. Today (UTC) -$22.76.
ALIVE: YES. state.json / trades.log / report.md updated 09:18Z (<30 min); 0 ERROR lines. Bot is FROZEN by the daily loss limit (by design; day_pnl -$22.76, 0 open). Lines read "FROZEN daily loss limit" every ~2.5 min. Not clear when it resumes: state.day is still 2026-12-24, so expect no new trades until the UTC day rolls over.
PROBLEMS NEEDING USER: NONE (paper only; no push issues).

Closed stats (from state.json)
- By exit: stop_loss 31 / -$269.23; take_profit 9 / +$235.99; rug_liq_drop 6 / -$119.56; time_stop 2 / +$4.50.
- Open: 0. Seen 97 tokens, 440 rejected.
- Top rejection reasons: "liq 0" 210; "low volume" 7; "sell sim failed" 5; "age 6m/7m" 3 each; "liq 10967" 2.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29, live since 04:34Z). Post-change closes: 0 (need >=15). No revert yet.
- Revert rule: after >=15 post-change closes, set params.json back to {} if net/trade < -$2.72 (pre-change baseline).
- Skeptic noted the gain was selection (dropped 14 of 47 trades), validation n=10, 18k/20k floors failed validation. Treat as weak evidence.

3 biggest leaks
1. stop_loss: 31 trades / -$269.23. Fills gap far past the stop (-35..-66%) because of polling slippage; nothing here is tunable.
2. rug_liq_drop: 6 trades / -$119.56. All passed the gate; liquidity alone does not filter rugs (half had liq0 >= $22k, so the 22k floor misses them).
3. Win rate 20.8% means the winners (take_profit +$236) cannot cover about $389 of stop and rug losses. The daily-loss freeze also idles the bot for the rest of the day after a bad stretch, so data accrues slowly.
