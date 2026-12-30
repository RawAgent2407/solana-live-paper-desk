# MANAGER
Updated 2026-12-30 18:20 UTC / 2026-12-30 23:50 IST

VERDICT: LOSS (79 closed incl. archive >= 30; net -$352.32, win rate 14/79 = 17.7%)
ALIVE: YES. state/report updated 18:15Z, last trade line 18:08Z (EXIT HANDS). 0 ERROR lines in trades.log. Bot resumed trading after the freeze (1 entry 17:47Z, stopped out 18:08Z).
PROBLEMS NEEDING USER: NONE (paper only). Note: strategy has negative edge.

## Numbers (state.json; 78 older closes sit in state.archive)
- Closed 79 total (1 live list + 78 archive), wins 14, P&L -$352.32, today -$7.39, open 0, rejected 809.
- Top rejections (killed): "liq 0" 379, low volume 13, age 6m 9, sell sim failed 5, age 7m 4, age 8m 4.
- Exits: stop_loss 55 / -$472.14; rug_liq_drop 9 / -$181.34; take_profit 12 / +$295.04; time_stop 3 / +$6.12.

## 3 biggest leaks
1. stop_loss: 55 exits, -$472; fills often well past nominal stop (-35% to -55%) from polling slippage/gaps.
2. rug_liq_drop: 9 exits, -$181 (~-$20 each); liquidity floor alone does not predict rugs.
3. Win rate 18%: take-profits (+$295) cover only ~46% of losses; negative in both chronological halves.

## Changes review
No live ANALYST change (params.json = min_liq 15000, reverted 12-28). Only 1 close since last ANALYST pass, <15 needed. No revert.
