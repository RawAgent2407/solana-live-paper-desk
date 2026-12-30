# MANAGER
Updated 2026-12-30 00:20 UTC / 2026-12-30 05:50 IST

VERDICT: LOSS (72 closed >= 30; net -$323.79, win rate 13/72 = 18.1%)
ALIVE: YES. state/report.md updated 00:10Z, trades.log last line 00:05Z (<30 min). 0 ERROR lines in trades.log. Recovered from the ~19:20Z-23:50Z stall.
PROBLEMS NEEDING USER: NONE (paper only; recurring Actions schedule gaps seen earlier on 12-29, self-recovered).

## Numbers (state.json)
- Closed 72, wins 13, total P&L -$323.79, today (12-30) -$8.96, open 5 (BRIAN -4%, QZEC +10%, Max +23%, 2027 +17%, MEME2027 -3%), rejected 748.
- Top rejections (killed): "liq 0" 356, low volume 13, age 6m 8, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 49 / $-423.61 / rug_liq_drop 9 / $-181.34 / time_stop 3 / $+6.12 / take_profit 11 / $+275.04.

## 3 biggest leaks
1. stop_loss: 48+ exits, ~-$420; fills often far past nominal -30% (-45% to -68%) from polling slippage/gaps.
2. rug_liq_drop: 9 exits, ~-$181 (~-$20 each, total loss); liquidity floor alone does not predict rugs.
3. Win rate 18%: take-profits (+$275) cover only ~46% of losses; edge negative in both chronological halves.

## Changes review
No live ANALYST change (params.json = min_liq 15000 = default, restored 12-28). No revert; nothing with >=15 closed trades after to judge.
