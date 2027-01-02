# MANAGER
Updated 2027-01-02 00:20 UTC / 2027-01-02 05:50 IST

VERDICT: LOSS (n=90 closed, 30+ so not inconclusive). Win rate 16.7% (15/90). Total P&L -$404.95. Today P&L -$18.24. Open positions: 0.
ALIVE: YES. Last data commit 00:14:44Z (~4 min old, limit 30); trades.log has 0 ERROR lines. Bot re-entered 3 positions at 00:02Z (new day reset), all closed by 00:06Z (1 rug, 2 daily_limit) and it is FROZEN again by the daily loss limit.
PROBLEMS NEEDING USER: NONE (daily loss limit is not tunable).

Exit reasons (n / P&L): stop_loss 57 / -$492.82; take_profit 12 / +$295.04; rug_liq_drop 10 / -$201.34; time_stop 3 / +$6.12; daily_limit 8 / -$11.95.
Top rejections (state.killed, 944): liq-too-low 840; age 69; top-holder % 14; low volume 13; sell sim failed 5; buy failed 2.
Split by time: older 45 trades -$102.97; newer 45 trades -$301.98 (negative in both halves, worsening).

3 BIGGEST LEAKS
1. Stop-losses: 57 of 90 exits, -$492.82; only 12 take-profits (+$295), wins cannot cover losses.
2. Rug liquidity drops: 10 exits, -$201.34 (~-$20 each, full loss). Entry liquidity alone is not a rug filter; newest one (LP) passed top1=0.4%/top10=3.2%.
3. ~4% cost on every trade plus negative edge, worsening in newer half; no param change has shown improvement.

Revert check: no live ANALYST change (params.json = {"min_liq": 15000}); nothing to revert.
