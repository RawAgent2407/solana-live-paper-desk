# MANAGER
Updated 2026-12-23 00:20 UTC / 2026-12-23 05:50 IST

VERDICT: LOSS (35 closed, threshold met). Paper net -$103.62 after costs; 7 wins / 28 losses = 20% win rate. Unchanged since last pass (no new closes).
ALIVE: YES. state.json committed 00:12Z, trades.log last line 00:00Z (new entries after UTC day roll), 0 ERROR lines. 3 open positions (FRAUDE, QPM, SYRUP, opened 00:00Z). Daily-loss freeze cleared at UTC rollover; day P&L $0.00.
PROBLEMS NEEDING USER: NONE
PARAMS: params.json = {} (no ANALYST change live; nothing to revert).

Exit breakdown: stop_loss 22 / -$182.51; take_profit 6 / +$173.37; rug_liq_drop 5 / -$98.98; time_stop 2 / +$4.50.
Top rejections (state.killed, 333 total): liq 286, age 30, top1 7, sell 5, low 5.

3 biggest leaks:
1. Stop-loss fills: 22 trades, -$182.51 (avg -$8.30, ~-41% vs -30% target). Polling slippage past the stop; not tunable with allowed keys.
2. Rug/liquidity-drop exits: 5 trades, -$98.98 (~full loss each). All passed the gate; no liq0 floor held up in validation (ANALYST pass 20/21).
3. 20% win rate; profit rests on a few outliers (6 take-profits +$173; top winner +$50.59). No demonstrated edge.
