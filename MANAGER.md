# MANAGER
Updated 2026-12-24 00:20 UTC / 2026-12-24 05:50 IST

VERDICT: LOSS (41 closed, threshold met). Paper net -$125.55 after costs; 8 wins / 33 losses = 19.5% win rate. Today (UTC) $0.00 so far (new day just started).
ALIVE: YES. Last state commit 00:12Z (<30 min), report.md 00:12Z, trades.log last write 00:02Z; 0 ERROR lines. Daily-loss freeze cleared at UTC rollover; bot reopened 4 positions at 00:02Z (GIVEMAS -28%, SC -18%, XMAS +83%, PLEDGY -2% unrealized).
PROBLEMS NEEDING USER: NONE
PARAMS: params.json = {} (no ANALYST param change live; nothing to revert). Latest ANALYST entries (pass 26/27) are "no change", so no forward-P&L comparison applies.

Exit breakdown: stop_loss 27 / -$227.17; take_profit 7 / +$196.10; rug_liq_drop 5 / -$98.98; time_stop 2 / +$4.50.
Top rejections (state.killed, 388 total): liq gate 334, age 34, top1 holder 9, low volume 6, sell sim failed 5.
3 biggest leaks:
1. Stop-loss fills: 27 trades, -$227.17 (avg -$8.41, ~-40% vs -30% target). Polling slippage past the stop; not tunable with allowed keys.
2. Rug/liquidity-drop exits: 5 trades, -$98.98 (~full loss each). All passed the gate; no liq floor held up in validation.
3. 19.5% win rate; profit rests on a few outliers (7 take-profits +$196; ex-top winner net -$176). No demonstrated edge; daily-loss freeze idles the bot for much of a session.
