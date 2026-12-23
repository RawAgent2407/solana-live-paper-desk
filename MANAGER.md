# MANAGER
Updated 2026-12-23 09:20 UTC / 2026-12-23 14:50 IST

VERDICT: LOSS (41 closed, threshold met). Paper net -$125.55 after costs; 8 wins / 33 losses = 19.5% win rate. Today (UTC) -$21.93.
ALIVE: YES. state.json/trades.log last committed 09:09Z (<30 min), 0 ERROR lines. 0 open positions. Bot is in "FROZEN daily loss limit" (by design; clears at UTC rollover), no new closes since 02:20Z.
PROBLEMS NEEDING USER: NONE
PARAMS: params.json = {} (no ANALYST change live; nothing to revert). changes.md has no param-changing entry, so no forward-P&L comparison applies.

Exit breakdown: stop_loss 27 / -$227.17; take_profit 7 / +$196.10; rug_liq_drop 5 / -$98.98; time_stop 2 / +$4.50.
Top rejections (state.killed, 350 total): liq 0 = 166, low volume 6, sell sim failed 5, age 7m 2, liq 10967 2 (rest long tail of other liq/age values).
Top rejections (state.killed, 350 total, by reason): liquidity gate 299, age 31, top1 holder 9, low volume 6, sell sim failed 5.
3 biggest leaks:
1. Stop-loss fills: 27 trades, -$227.17 (avg -$8.41, ~-40% vs -30% target). Polling slippage past the stop; not tunable with allowed keys.
2. Rug/liquidity-drop exits: 5 trades, -$98.98 (~full loss each). All passed the gate; no liq0 floor held up in validation.
3. 19.5% win rate; profit rests on a few outliers (7 take-profits +$196, top winner +$50.59). No demonstrated edge; daily-loss freeze is being hit.
