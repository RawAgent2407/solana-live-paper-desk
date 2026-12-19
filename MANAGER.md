# MANAGER (paper only)
Updated 2026-12-19 15:20 UTC / 2026-12-19 20:50 IST

VERDICT: INCONCLUSIVE (2 closed trades, need 30+). Both losses so far.

ALIVE: YES. state.json/trades.log/report.md last written 15:10:55Z (~9 min old, within 30 min). 0 ERROR lines in trades.log.
STATE: FROZEN by daily loss limit since 13:30Z (cap 5% of $200 = $10; day P&L -$16.80). Resumes on next UTC day.

Numbers (state.json):
- closed 2 | wins 0 (0%) | total P&L -$16.80 | today -$16.80
- open 2: INUTILITY (-10% last), WHOSRIGHT (+2%), both opened 12:54Z, max_hold 6h
- rejected 39. Top reasons: "liq 0" 11 (no liquidity data), "liq <10k" ~18, "age" 10 (old tokens)
- exit reasons: stop_loss 2 of 2 (-46.6%, -37.4%)

PROBLEMS NEEDING THE USER: NONE

3 BIGGEST LEAKS:
1. Stop-loss slippage: SL is -30% but fills were -46.6% and -37.4%. Polling gap (~2.5 min, one exit took 35 min) lets memecoins gap through the stop, so losses exceed plan.
2. Entry clustering: 4 positions opened within 5 seconds at 12:54Z on one scan; correlated memecoin risk, 2 of 4 stopped out, daily cap was breached by the gap ($16.80 vs $10 limit).
3. Idle while frozen: ~40 consecutive FROZEN ticks and no new entries for the rest of the day; also 11 rejects "liq 0" suggests bad/missing pair data wasting candidates.

Params: params.json = {} (defaults). No ANALYST changes in changes.md, so nothing to review or revert. No param changes made (sample too small).
