# MANAGER
Updated 2026-12-20 21:20 UTC / 2026-12-21 02:50 IST

VERDICT: INCONCLUSIVE (14 closed, need 30+). Paper net: -$55.37 (today -$29.45; 3 wins / 11 losses = 21% win rate). Leaning negative, not statistically meaningful.
ALIVE: YES (last state/trades.log commit 21:12Z, <30 min). trades.log: 0 ERROR lines.
STATE: 0 open. Daily-loss freeze active (FROZEN lines through 21:12Z) - expected, no new entries until the day rolls over.
PROBLEMS NEEDING USER: NONE

Stats: closed 14 | wins 3 | pnl -$55.37 | open 0 | rejected 102
Top rejections: liq (83, mostly "liq 0") | age (16) | top1 (2) | sell (1)
Exits: stop_loss 8 / -$67.85 | rug_liq_drop 3 / -$57.89 | take_profit 3 / +$70.37

Changes review: params.json = {} (no ANALYST change live), nothing to revert.

3 biggest leaks:
1. Rugs that pass the gate: 3 rug_liq_drop exits = -$57.89 (more than all TP profit). Exit books after collapse (~-100%).
2. Stop-loss slippage: 8 stops net -$67.85, fills -35% to -62% vs nominal -30% (2.5 min polling).
3. Correlated entries/daily-loss freeze: bursts of entries (6 in one ~2 min window) then freeze; low win rate (21%) vs TP/SL payoff.
(Hypotheses only; n<30, do not tune.)
