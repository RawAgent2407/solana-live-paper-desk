# MANAGER
Updated 2026-12-29 21:20 UTC / 2026-12-30 02:50 IST

VERDICT: LOSS (71 closed >= 30; net -$314.83, win rate 13/71 = 18.3%)
ALIVE: NO / STALE. Last data commit and last trades.log line are 19:17-19:20Z (~2h old, limit 30 min). report.md also 19:17Z. Same stall pattern as 10:19Z-15:11Z earlier today (self-recovered then). No ERROR lines in trades.log. Bot was FROZEN by daily loss limit (day_pnl -$47.35) so no trades are being missed, but the Actions schedule appears to be dropping runs.
PROBLEMS NEEDING USER: Bot heartbeat stale ~2h (recurring). Check GitHub Actions schedule/runs for the repo (cron throttling or disabled workflow). Paper only; no money at risk.

## Numbers (state.json)
- Closed 71, wins 13, total P&L -$314.83, today (12-29) -$47.35, open 0.
- Top rejections (killed): "liq 0" 343, low volume 13, age 6m 8, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 48 / -$414.65, rug_liq_drop 9 / -$181.34, take_profit 11 / +$275.04, time_stop 3 / +$6.12.

## 3 biggest leaks
1. stop_loss: 48 of 71 exits, -$414.65; fills often far past nominal (-45% to -68%) from polling slippage/gaps.
2. rug_liq_drop: 9 exits, -$181.34 (~-$20 each, near-total loss); liquidity alone does not predict rugs.
3. Win rate 18.3%: take-profits (+$275) cover only ~46% of losses; edge negative in both chronological halves.

## Changes review
No live ANALYST change (pass 63 = no change; min_liq 15000). No revert. params.json unchanged.
