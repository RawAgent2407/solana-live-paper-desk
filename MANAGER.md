# MANAGER
Updated 2026-12-23 21:19 UTC / 2026-12-24 02:49 IST

VERDICT: LOSS (41 closed, threshold met). Paper net -$125.55 after costs; 8 wins / 33 losses = 19.5% win rate. Today (UTC) -$21.93.
ALIVE: YES (state.json/report.md/trades.log last written 21:18Z, <30 min; 0 ERROR lines). 0 open positions. Bot is FROZEN by the daily loss limit (by design; clears at UTC rollover 00:00Z); no new closes since 02:20Z (~19h).
PROBLEMS NEEDING USER: NONE
PARAMS: params.json = {} (no ANALYST change live; nothing to revert). No param-changing entry in changes.md, so no forward-P&L comparison applies.

Exit breakdown: stop_loss 27 / -$227.17; take_profit 7 / +$196.10; rug_liq_drop 5 / -$98.98; time_stop 2 / +$4.50.
Top rejections (state.killed, 350 total): liq 0 (no liquidity data) 166, other liquidity gate ~140, age ~31, top1 holder 9, low volume 6, sell sim failed 5 (approx. grouped by reason prefix).
3 biggest leaks:
1. Stop-loss fills: 27 trades, -$227.17 (avg -$8.41, ~-40% vs -30% target). Polling slippage past the stop; not tunable with allowed keys.
2. Rug/liquidity-drop exits: 5 trades, -$98.98 (~full loss each). All passed the gate; no liq floor held up in validation.
3. 19.5% win rate; profit rests on a few outliers (7 take-profits +$196; ex-top winner net -$176). No demonstrated edge; daily-loss freeze idles the bot for most of a session.
