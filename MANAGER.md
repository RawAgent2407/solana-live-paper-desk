# MANAGER
Updated 2026-12-30 12:18 UTC / 2026-12-30 17:48 IST

VERDICT: LOSS (78 closed >= 30; net -$344.93, win rate 14/78 = 17.9%)
ALIVE: YES. Last trades.log line and data commit 12:13Z (~5 min old). 0 ERROR lines. (The 09:20Z stale warning has cleared.) Bot is FROZEN by daily loss limit (day P&L -$30.11) until the 12-31 UTC reset, by design; no new trades since 08:34Z.
PROBLEMS NEEDING USER: NONE (paper only, no money at risk). Note: strategy has negative edge.

## Numbers (state.json)
- Closed 78, wins 14, total P&L -$344.93, today -$30.11, open 0, rejected 770.
- Top rejections (killed): "liq 0" 364, low volume 13, age 6m 9, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 54 / -$464.75; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12.

## 3 biggest leaks
1. stop_loss: 54 exits, -$465; fills often well past nominal stop (-35% to -55%) from polling slippage/gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each, near-total loss); liquidity floor alone does not predict rugs.
3. Win rate 18%: take-profits (+$295) cover only ~46% of losses; edge negative in both chronological halves.

## Changes review
No live ANALYST change (params.json = min_liq 15000, unchanged). Latest ANALYST 12-30 08:35Z "no change". No revert.
