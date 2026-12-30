# MANAGER
Updated 2026-12-30 09:20 UTC / 2026-12-30 14:50 IST

VERDICT: LOSS (78 closed >= 30; net -$344.93, win rate 14/78 = 17.9%)
ALIVE: UNCERTAIN/STALE. Last trades.log line 08:32Z, last data commit 08:34Z = ~46 min old (>30 min threshold). While frozen the bot logs every ~2.5 min, so the GitHub Actions schedule appears to have stalled/throttled. 0 ERROR lines.
PROBLEMS NEEDING USER: Bot data stale >30 min (Actions schedule may be delayed/disabled; check the Actions tab, re-enable workflow if needed). Paper only, no money at risk. Also: strategy has negative edge.

## Numbers (state.json)
- Closed 78, wins 14, total P&L -$344.93, today (12-30) -$30.11, open 0. Frozen by daily loss limit until 12-31 UTC reset (by design).
- Top rejections (killed): "liq 0" 364, low volume 13, age 6m 9, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 54 / -$464.75; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12.
- Chronological halves: older 39 = -$105.99, newer 39 = -$238.94 (worsening).

## 3 biggest leaks
1. stop_loss: 54 exits, -$465; fills often well past nominal -30% (up to -53%) from polling slippage/gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each, near-total loss); liquidity floor alone does not predict rugs.
3. Win rate 18%: take-profits (+$295) cover only ~46% of losses; negative edge in both halves, newer worse.

## Changes review
No live ANALYST change (params.json = min_liq 15000). Latest ANALYST 12-30 08:35Z "no change". No revert.
