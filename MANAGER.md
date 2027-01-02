# MANAGER
Updated 2027-01-02 09:20 UTC / 2027-01-02 14:50 IST

VERDICT: LOSS (n=90 closed, 30+ so not inconclusive). Win rate 16.7% (15/90). Total P&L -$404.95. Today P&L -$18.24. Open positions: 0.
ALIVE: YES. state/trades.log/report.md last updated 09:12:28Z (~8 min old, limit 30); trades.log has 0 ERROR lines. Bot is FROZEN by the daily loss limit (day_pnl -$18.24, last close 00:06Z, 0 new closes since); FROZEN lines continue every ~2.5 min. Resumes at the next day reset.
PROBLEMS NEEDING USER: NONE (daily loss limit is not tunable).

Exit reasons (n / P&L): stop_loss 57 / -$492.82; take_profit 12 / +$295.04; rug_liq_drop 10 / -$201.34; time_stop 3 / +$6.12; daily_limit 8 / -$11.95.
Top rejections (state.killed, 944): liq-too-low 840; age 69; top-holder % 14; low volume 13; sell sim failed 5; buy failed 2.
Split by time: older 45 trades -$102.97; newer 45 trades -$301.98 (negative in both halves, worsening).

3 BIGGEST LEAKS
1. Stop-losses: 57 of 90 exits, -$492.82; only 12 take-profits (+$295), wins cannot cover losses.
2. Rug liquidity drops: 10 exits, -$201.34 (~-$20 each, full loss). Entry liquidity/holder checks are not a rug filter (LP passed top1=0.4%/top10=3.2%).
3. ~4% round-trip cost on every trade plus negative edge, worsening in newer half; no param change has shown improvement.

Revert check: only live ANALYST change is min_liq 15000; 0 closed trades can be attributed after a new change since last review (no new closes), so no worse-forward evidence (>=15 closes needed). Nothing to revert.
