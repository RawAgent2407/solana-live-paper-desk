# MANAGER
Updated 2026-12-26 09:20 UTC / 2026-12-26 14:50 IST

VERDICT: LOSS (54 closed, 30+ met). Paper net -$180.63 after costs; 11 wins / 43 losses = 20.4% win rate. Today (UTC 12-26) -$3.06.
ALIVE: YES. state commit 09:11Z (fresh), report.md 09:11Z; last trades.log line 05:12Z (EXIT FMM, no new entries since); 0 ERROR lines. 0 open positions.
PROBLEMS NEEDING USER: NONE.

Closed stats (state.json)
- By exit: stop_loss 35 / -$300.14; take_profit 10 / +$255.22; rug_liq_drop 7 / -$140.21; time_stop 2 / +$4.50.
- Rejections (killed, 575): liq<N ~485, age 51, top1 holder 10, low volume 9, sell sim failed 5, buy ratio 1.

Params / ANALYST review
- params.json = {"min_liq": 22000} (ANALYST pass 29, 12-24 04:34Z). ~7 post-change closes, -$52.91; need >=15 for a pre/post test. No revert.
- No new closes since 05:12Z; the gate is passing nothing for ~4h.

3 biggest leaks
1. stop_loss: 35 trades / -$300.14 (avg -$8.6); fills gap past the -30% stop from polling slippage.
2. rug_liq_drop: 7 trades / -$140.21; all passed the gate, a liquidity floor alone does not catch rugs.
3. Win rate ~20%: take_profit +$255 cannot cover ~$440 of stop+rug losses; newer half of trades is worse than older (-$112 vs -$68).
