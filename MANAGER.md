# MANAGER
Updated 2027-01-01 03:20 UTC / 2027-01-01 08:50 IST

VERDICT: LOSS (n=86 closed, 30+ so not inconclusive). Win rate 16.3% (14/86). Total P&L -$386.04. Today P&L -$9.44 (1 stop-loss). Open positions: 0.
ALIVE: YES. state.json/trades.log/report.md refreshed 03:18Z (fresh). 0 ERROR lines. Bot resumed entries today (ENTER SF 01:52Z, stopped out 02:04Z).
PROBLEMS NEEDING USER: NONE

Exit reasons (n / P&L): stop_loss 57 / -$492.82; take_profit 12 / +$295.04; rug_liq_drop 9 / -$181.34; time_stop 3 / +$6.12; daily_limit 5 / -$13.04.
Top rejections (state.killed, 901): liq 0 = 416; low volume = 13; age 6m = 9; sell sim failed = 5; age 7m/8m = 8.
Split by time: older 43 trades -$113.02; newer 43 trades -$273.02 (edge negative in both halves, worsening).

3 BIGGEST LEAKS
1. Stop-losses: 57 of 86 exits, -$492.82; takes profit only 14% of the time, so wins ($295) cannot cover losses.
2. Rug liquidity drops: 9 exits, -$181.34 (~-$20 each). Liquidity at entry alone is not a rug filter.
3. Costs/slippage (~4%) on every trade plus negative edge persisting in the newer half; no param change has shown improvement.

Revert check: no live ANALYST change (params.json = {"min_liq": 15000}); nothing to revert.
