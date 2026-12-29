# MANAGER
Updated 2026-12-29 12:20 UTC / 2026-12-29 17:50 IST

VERDICT: LOSS (71 closed >= 30; net -$314.83, win rate 13/71 = 18.3%)
ALIVE: NO / STALE. Last data commit, last trades.log line (FROZEN) and report.md are 10:17-10:19Z, about 2h old at 12:20Z, past the 30 min limit. Earlier passes saw heartbeats every ~2.5 min. No ERROR lines in trades.log. Bot was FROZEN by the daily loss limit (day_pnl -$47.35) before it went quiet.
PROBLEMS NEEDING USER: Bot heartbeat stopped ~10:19Z (GitHub Actions schedule may be paused/disabled or the workflow failing). Check the Actions tab on main. Paper only; no money at risk.

## Numbers (state.json)
- Closed 71, wins 13, total P&L -$314.83, today (12-29) -$47.35, open 0.
- Rejections (724): "liq 0" 343 (plus other liq buckets, ~631 liq total), age 61, low volume 13, sell sim failed 5.
- Exits: stop_loss 48 / -$414.65, rug_liq_drop 9 / -$181.34, take_profit 11 / +$275.04, time_stop 3 / +$6.12 (unchanged from 09:20Z).

## 3 biggest leaks
1. stop_loss: 48 of 71 exits, -$414.65; fills often far past nominal (-45% to -68%) from slippage/gaps.
2. rug_liq_drop: 9 exits, -$181.34 (~-$20 each, near-total loss); liquidity alone does not predict rugs.
3. Win rate 18.3%: take-profits (+$275) cover only ~46% of losses; edge negative in both chronological halves.

## Changes review
No live ANALYST change (pass 60 = no change; min_liq 15000). No revert. params.json unchanged.
