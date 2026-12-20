# MANAGER
Updated 2026-12-20 03:20 UTC / 2026-12-20 08:50 IST

VERDICT: INCONCLUSIVE (14 closed, need 30+). Paper net so far: -$55.37 (today -$29.45). Leaning negative, not statistically meaningful.
ALIVE: YES. state.json/report.md/trades.log updated 03:13Z (<30 min). trades.log: 0 ERROR lines.
Stats: closed 14, wins 3 (21%), open 0, rejected 102 (seen 116).
Exit reasons (P&L): stop_loss x8 -$67.85 | rug_liq_drop x3 -$57.89 | take_profit x3 +$70.37.
Top rejection reasons: liquidity (83), age too old (16), top-holder % (2), sell sim failed (1).

PROBLEMS NEEDING USER: NONE (daily-loss limit froze entries today; this is by design, resets next UTC day)

REVIEW of changes.md: only ANALYST entries are "no change: INCONCLUSIVE"; params.json = {}. Nothing to revert.

3 BIGGEST LEAKS (hypotheses, n too small to act on):
1. Stop-loss fills far worse than nominal -30% (avg ~-40%, DECLAUDE -62%) due to ~2.5 min polling; stops are the largest loss bucket.
2. Rugs: 3 of 14 rug_liq_drop at -83% to -103%; all passed the gate on fresh sub-$50k-liq launches; exit fires only after collapse.
3. Correlated burst: 5-6 entries in 2 min at 00:00Z all lost/rugged except one TP; daily-loss freeze (213 FROZEN lines) then halts entries for hours, slowing sample growth.
