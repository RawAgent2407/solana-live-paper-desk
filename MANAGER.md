# MANAGER
Updated 2026-12-28 21:20 UTC / 2026-12-29 02:50 IST

VERDICT: LOSS (67 closed >= 30, so it's a real read; net -$267.48, win rate 13/67 = 19.4%)
ALIVE: NO (STALE ~3h40m). Last trades.log line 17:38:42Z, last data commit 17:41Z; limit is 30 min. Bot was FROZEN (daily loss limit) at that point. No ERROR lines in trades.log.

## Numbers (state.json)
- closed 67 | wins 13 | total P&L -$267.48 | today -$20.28 | open 0 | rejected 690
- Exits: stop_loss 45 / -$387.90 | take_profit 11 / +$275.04 | rug_liq_drop 8 / -$160.74 | time_stop 3 / +$6.12
- Top rejection reasons: liq floor 604 (87%), token age 58, top-holder concentration 11, low volume 11, sell sim failed 5, buy ratio 1

## Problems needing the user
Bot heartbeat stopped 17:41Z and is now ~3h40m stale (not just flat from the freeze: runs themselves seem to have stopped). Check the Actions tab for the desk workflow; re-enable the schedule or fix failing runs. Bot has no open positions, so no exposure.

## 3 biggest leaks
1. Stop-loss gap: 45 stops cost -$387.90 (avg -$8.62); fills land -34.5%..-68.4% vs nominal -30% because of ~2.5 min polling.
2. Rugs: 8 rug_liq_drop = -$160.74, booked ~-100%; liq-drop exit fires after the collapse. Liquidity alone is not a filter (5 of 8 had liq0 > 22k).
3. Win rate 19%: 11 TPs (+$275) cannot cover 45 stops + 8 rugs; payoff ratio too low for this hit rate. Daily-loss freeze also keeps idling the bot on most days.

## Param review
params.json = {"min_liq": 15000}. No live ANALYST change (min_liq 22k already reverted 06:20Z). No revert needed.
