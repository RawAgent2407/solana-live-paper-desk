# MANAGER
Updated 2026-12-22 21:20 UTC / 2026-12-23 02:50 IST

VERDICT: LOSS (35 closed, threshold met). Paper net -$103.62 after costs; 7 wins / 28 losses = 20% win rate.
ALIVE: YES. trades.log last line 21:17Z (every ~2.5 min), 0 ERROR lines. 0 open positions.
STATE: FROZEN by daily-loss limit (day P&L -$11.26 <= -$10 = 5% of $200). Bot logs "FROZEN" and opens nothing until the UTC day rolls (00:00Z). This is the designed safety, not a fault.
PROBLEMS NEEDING USER: NONE
PARAMS: params.json = {} (no ANALYST change live; nothing to revert).

Exit breakdown: stop_loss 22 / -$182.51; take_profit 6 / +$173.37; rug_liq_drop 5 / -$98.98; time_stop 2 / +$4.50.
Top rejections (state.killed, 305 total): liq 263, age 29, top1 5, sell 4, low 4. Unchanged since 18:20Z (frozen, no new scans).

3 biggest leaks:
1. Stop-loss fills: 22 trades, -$182.51 (avg -$8.30 = -41% vs -30% target). Polling slippage past the stop; not tunable with allowed keys.
2. Rug/liquidity-drop exits: 5 trades, -$98.98 (avg -$19.80, ~full loss). Every rug passed the gate; no liq0 floor shown to help (ANALYST pass 20).
3. Win rate 20% and profit hangs on a few outliers: 6 take-profits (+$173) carry everything; top winner +$50.59 alone offsets most stop losses. No demonstrated edge.
