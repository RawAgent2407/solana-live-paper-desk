# MANAGER
Updated 2026-12-22 09:20 UTC / 2026-12-22 14:50 IST

VERDICT: INCONCLUSIVE (27 closed, need 30+). Paper net: -$68.12 (today +$24.24); 6 wins / 21 losses = 22% win rate. Leaning negative, not statistically meaningful.
ALIVE: DEGRADED. Last state commit/report 07:15Z (~2h05m old, >30 min limit); last trades.log line 06:02Z. 0 ERROR lines. GitHub Actions 'paper-desk' schedule is firing only every ~6-8h (recent runs 01:38Z, 09:11Z in_progress), not every 2.5 min; a run started 09:11Z so state should refresh shortly.
PROBLEMS NEEDING USER: Bot cadence far below the intended ~2.5 min (GitHub cron throttling); stale state/open positions can't be monitored for stops/rugs between runs. Consider an external trigger (workflow_dispatch/cron loop). Otherwise NONE.

Stats: closed 27 | wins 6 | pnl -$68.12 | today +$24.24 | open 0 | seen 103 | rejected 236
Top rejections: liq, age, top1, sell sim failed, low volume (same order as before)
Exits: stop_loss 16 / -$136.17 | rug_liq_drop 4 / -$78.38 | take_profit 5 / +$141.93 | time_stop 2 / +$4.50

Changes review: params.json = {} (all ANALYST entries "no change: INCONCLUSIVE", latest pass 18). No change live, nothing to revert.

3 biggest leaks:
1. Stop-loss fills slip far past nominal -30% (sparse polling): 16 stops = -$136, the largest drain. Worse now given the slow run cadence.
2. Rugs pass the gate: 4 rug_liq_drop = -$78 (~-100% each), all fresh low-liq tokens ($17-45k). Exit fires only after the collapse.
3. Win rate 22% and profit is outlier-driven: 5 take-profits = +$142, Pilly +$50.59 alone is 36% of it. Edge not demonstrated.
