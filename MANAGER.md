# MANAGER
Updated 2027-01-01 18:20 UTC / 2027-01-01 23:50 IST

VERDICT: LOSS (n=87 closed, 30+ so not inconclusive). Win rate 16.1% (14/87). Total P&L -$386.71. Today P&L -$10.12. Open positions: 0.
ALIVE: NO / STALE. Last data-branch commit, state.json and trades.log entry 17:01-17:04Z, about 75 min old (limit 30 min). Bot was frozen by daily loss limit; 0 ERROR lines in trades.log.
PROBLEMS NEEDING USER: Bot heartbeat stopped after 17:04Z (GitHub Actions schedule may be paused/disabled or failing). Check the Actions tab of RawAgent2407/solana-live-paper-desk. Note: it was frozen with no trading anyway, so no P&L impact.

Exit reasons (n / P&L): stop_loss 57 / -$492.82; take_profit 12 / +$295.04; rug_liq_drop 9 / -$181.34; time_stop 3 / +$6.12; daily_limit 6 / -$13.71.
Top rejections (state.killed, 905): liq-too-low ~802; age ~69; top-holder % 14; low volume 13; sell sim failed 5.
Split by time: older 43 trades -$113.02; newer 44 trades -$273.69 (negative in both halves, worsening).

3 BIGGEST LEAKS
1. Stop-losses: 57 of 87 exits, -$492.82; only ~14% take profit, wins ($295) cannot cover losses.
2. Rug liquidity drops: 9 exits, -$181.34 (~-$20 each). Liquidity at entry alone is not a rug filter.
3. ~4% costs/slippage on every trade plus negative edge in newer half; no param change has shown improvement.

Revert check: no live ANALYST change (params.json = {"min_liq": 15000}); nothing to revert.
