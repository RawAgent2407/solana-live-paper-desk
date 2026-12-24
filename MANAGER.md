# MANAGER
Updated 2026-12-24 06:20 UTC / 2026-12-24 11:50 IST

VERDICT: LOSS (48 closed, threshold met). Paper net -$148.30 after costs; 10 wins / 38 losses = 20.8% win rate. Today (UTC) -$22.76.
ALIVE: YES. state.json/trades.log/report.md fresh (06:18Z, <30 min); 0 ERROR lines. Bot is FROZEN by daily loss limit (by design, resumes at UTC rollover); 0 open, 210+ "liq 0" rejections today.
PROBLEMS NEEDING USER: NONE (paper only; strategy is losing but no operational fault).

Exit reasons: stop_loss 31 / -$269.23; take_profit 9 / +$235.99; rug_liq_drop 6 / -$119.56; time_stop 2 / +$4.50.
Top rejections (killed): liq 0 (~210 in current counter), low volume 7, sell-sim failed 5, age <8m ~6, thin liq (e.g. 10967) few.

Changes review: ANALYST pass 29 set min_liq 15000 -> 22000 at 04:34Z. Only ~1 closed trade since (JESUS rug -$20.58, likely entered pre-change). Need >=15 post-change closes -> NO REVERT yet; params.json kept {"min_liq": 22000}. Revisit when n_post>=15 (baseline -$2.72/trade).

3 biggest leaks:
1. Stop-losses: 31 trades, -$269, gap fills -35..-66% (polling slippage) at ~21% win rate; winners barely offset.
2. Rugs: 6 trades -$119.56 (avg ~-$20); every rug passed the gate; the newest (JESUS, liq0 $26k) passed even the 22k floor -> floor is not a rug filter.
3. Gate precision unmeasurable: ~all rejections are "liq 0" (data gaps), no forward prices for rejects; plus 4% cost drag on small edge.
