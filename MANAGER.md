# MANAGER
Updated 2026-12-24 03:20 UTC / 2026-12-24 08:50 IST

VERDICT: LOSS (46 closed, threshold met). Paper net -$115.47 after costs; 10 wins / 36 losses = 21.7% win rate. Today (UTC) +$10.07.
ALIVE: YES. Last state commit 03:13Z, report.md 03:13Z (<30 min); 0 ERROR lines in trades.log (last event 02:43Z PLEDGY stop). 0 open positions, 421 rejected.
PROBLEMS NEEDING USER: NONE (paper only; strategy is losing but no operational fault).

Exit reasons: stop_loss 30 / -$256.98; take_profit 9 / +$235.99; rug_liq_drop 5 / -$98.98; time_stop 2 / +$4.50.
Top rejections (killed): liq filter ~364 (mostly "liq 0"), age 37, top1 holder 9, low volume 6, sell-sim failed 5.

3 biggest leaks:
1. Stop-losses: 30 trades, -$257, avg -$8.6; gross wins barely offset them at a 22% win rate.
2. Rug liquidity drops: 5 trades, -$99 (~$20 each); all passed the gate, no liq floor bucket was safe.
3. Stop slippage: recent stops fill at -47% to -62% (PLEDGY -62.5%) vs. intended stop, plus 4% cost per trade.

CHANGES REVIEW: changes.md shows ANALYST passes 26-28 = "no change"; params.json = {} so nothing to revert. No param change has >=15 closed trades after it. Next ANALYST pre-registered split is due at n>=45 (now met, n=46).
