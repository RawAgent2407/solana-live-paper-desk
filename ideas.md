
- 2026-12-19: Once >=30 closed trades exist, split chronologically (older 50% fit / newer 50% validate) and compute net P&L by exit reason (tp/sl/time/rug). Test whether tightening min_liq or min_buy_ratio removes the worst-losing exit-reason bucket, using only entries' gate-time features (liq0), costs included.

## 2026-12-19 (ANALYST)
Testable at >=30 closed trades: compare avg pnl of entries with top1<1.5% AND top10<6% (flat-holder, possible bundled wallets) vs others, on the newer chronological half only after fitting threshold on older half. If flagged group loses net of 4% cost, tighten via max_top10 / min thresholds (max 2 keys). Also log stop_loss fill gaps (exit ret vs -30%) to see whether sl change is even meaningful.

## 2026-12-20 (ANALYST)
At >=30 closed trades: measure stop_loss fill gap (mean exit ret vs -30%) and rug_liq_drop share of total loss. If rug exits >40% of losses, fit min_liq on older half (candidates 30k/40k) and validate on newer half, net of 4% cost; only min_liq + one other key.

## 2026-12-20 pass 5 (ANALYST)
At >=30 closed: test whether entries with liq0 < $30k have lower net pnl than >= $30k (threshold fit on older half, validated on newer half, net of 4% cost). Rugs so far (3 of 14) all had liq0 < $46k. Change only min_liq (+ at most one other key).

## 2026-12-20 pass 6 (ANALYST)
At >=30 closed: report stop_loss mean fill ret vs -30% (so far -35% to -47%) and test whether a tighter sl (e.g. -25%) improves newer-half net pnl after 4% cost, fitted on older half only. Also check clustering: entries within same 2-min burst vs isolated.

- (pass 7) Once n>=30: tabulate win rate and net P&L by liq0 bucket (<25k, 25-50k, >50k) and by exit reason; fit min_liq on the older half, validate on the newer half. Prior hypothesis: <$25k-liq entries rugged 2 of 2 (n too small). Also measure stop-loss slippage (exit ret vs -30%) as a share of total loss.

- (pass 8) Once n>=30: tabulate win rate and net pnl by liq0 bucket (<30k, 30-60k, >=60k) on the older half, then check on the newer half whether raising min_liq to the best bucket edge improves net pnl (costs included). Hypothesis from 3 rugs: sub-$46k fresh tokens rug more.

- (pass 9) Once n>=30: split chronologically and test whether entry liq0 < $46k (all 3 rugs: WAVE, SANTAPEPE, SANTANA) predicts rug_liq_drop/stop_loss; if the newer half's net pnl improves with min_liq raised, change only min_liq.

- (pass 10) Bot has resumed (5 open). Once n>=30, test whether time_stop exits lose net of costs; if they do on both halves, fit max_hold_h shorter on older half, validate on newer. Change only that one key.

## 2026-12-21 (pass 11)
At n>=30: tabulate closed trades by liq0 bucket (<25k, 25-35k, >35k) and exit reason; fit on older half, validate on newer half. Test: raising min_liq to the bucket boundary where older-half net pnl turns negative, then check it also improves newer-half net pnl (costs included). Only one key changed.

## 2026-12-21 (pass 12)
At n>=30: stop-loss fills average well past -30% (12 stops, -$103.88 at n=19). Test whether the gap depends on liq0: compute mean stop-loss ret per liq0 bucket on older half, check the same ordering on newer half. If thin books gap worse on both halves, raise min_liq (one key); otherwise leave sl alone, since tightening sl cannot fix polling slippage.

## 2026-12-21 (pass 13)
At n>=30: test whether rug_liq_drop exits (3 so far, -$57.89) share a liq0/age signature: compare max_age_h/min_age_min buckets on older half, validate on newer half. Only adopt a single-key change if newer-half net pnl improves after 4% costs.

## 2026-12-21 (pass 14)
At n>=30: test whether stop-loss gap (ret below -30%) correlates with max_impact/min_vol_liq rather than liq0 alone: on older half bucket stops by vol/liq ratio, check same ordering on newer half; adopt one key only if newer-half net pnl improves after 4% costs.

- (pass 15) Once n>=30: test whether stop-loss exits with ret < -40% (gap fills) correlate with liq0 below median; if so, validate raising min_liq on the newer half (fit older half). Needs >=30 trades to be testable.

- (2026-12-22) At n>=30: split chronologically, test whether stop_loss exit returns worse than -40% cluster at low liq0 (<30k); if so validate raising min_liq on the newer half.

- (2026-12-22 pass 17) At n>=30: bucket closed trades by liq0 (<25k vs >=25k); fit on older half, validate on newer half incl. 4% costs, and report results with and without the single +253% Pilly outlier before touching min_liq.

- (2026-12-22 pass 18) At n>=30: check whether rug_liq_drop/stop_loss losses (n=20, -$214.55) concentrate in older-vs-newer half by liq0 <25k vs >=25k; fit min_liq on older half, validate newer half net of 4% cost, with/without top winner. Single key only.

- (2026-12-22 pass 19) At n>=30 (next close): chronological 15/15 split; fit min_liq in {20k,25k,30k} on older half only, validate on newer half net of 4% cost, report with and without top 2 take_profit winners. Change only if validation net P&L improves in both views; single key.

- (2026-12-22 pass 20) At n>=45: re-test min_liq=20k only (pure single-key), fit on oldest 2/3, validate on newest 1/3 net of 4% cost, report with and without top 2 winners; also check whether tightening sl (-0.30 -> -0.25) reduces avg stop fill given fills overshoot to ~-37..-47%.

- (2026-12-22 pass 21) At n>=45: with 2/3 fit / 1/3 validate, test min_liq=20k vs 22k as single key; require validate gain to survive removal of top 2 winners AND to be monotonic (floor 25k must not reverse sign). Also test sl -0.30 -> -0.25 only by measuring avg stop fill vs -30% on the newest 15 stops.

- (2026-12-23 pass 22) At n>=45: pre-registered single-key test min_liq=22k vs 20k on oldest 2/3 fit / newest 1/3 validate, net of 4% cost, with and without top 2 winners; require 25k not to reverse. Also report whether the 5 rugs (liq0 $16.9-45.3k) plus sl gap fills (24/24 beyond -30%, avg ~-42%) are concentrated in liq0 <25k in the newest 15 trades.

- (2026-12-23 pass 23) At n>=45: pre-registered single-key min_liq=22k test (oldest 2/3 fit, newest 1/3 validate, 4% cost, with/without top 2 winners; 25k must not reverse sign). Also: measure whether stop_loss gap size (ret below -30%) correlates with liq0 or entry-to-exit hold time on all 27+ stops, to see if any allowed key (e.g. max_impact, min_vol_liq) could proxy for fast-moving tokens.

- (2026-12-23 pass 24) At n>=45: run the pre-registered single-key min_liq=22k test (oldest 2/3 fit, newest 1/3 validate, 4% cost, with/without top 2 winners, 25k must not reverse). Additionally compute stop_loss gap (ret+0.30) vs hold time and vs liq0 on all stops to see if any allowed key proxies for fast movers.

- (2026-12-23 pass 25) At n>=45: same pre-registered min_liq=22k test; additionally test whether stop_loss gap (ret+0.30) is larger for tokens with higher buy_ratio/vol_liq at entry, using only fields stored per trade, to see if max_impact or min_vol_liq could cut fast-mover losses.

- (2026-12-23 pass 26) At n>=45: run pre-registered min_liq=22k single-key test (oldest 2/3 fit, newest 1/3 validate, 4% cost, with/without top 2 winners, 25k must not reverse). Also check whether the daily-loss freeze is the reason no new trades occur, and whether it resets at UTC day rollover so data resumes.

## pass 27 idea
Once n>=45: chronological split (fit first 2/3, validate last 1/3); test whether a single sl tightening (e.g. -0.30 -> -0.25) cuts stop_loss gap losses (27 trades, -$227) net of 4% cost on the validation third without lowering take_profit hits (7, +$196). Reject if validation net does not improve.

## pass 28 idea
Freeze resets at UTC rollover (confirmed: trades resumed 2026-12-24 00:02). At n>=45 run the pre-registered min_liq=22k single-key test (fit oldest 2/3, validate newest 1/3, 4% cost, with/without top 2 winners; 25k must not reverse). Note newest winner XMAS liq0=26.1k and loser GIVEMAS liq0=21.8k are consistent with it but are n=2, not evidence.

## pass 29 idea
After >=15 closes under min_liq=22k: compare per-trade net of post-change closes vs pre-change baseline (-$2.72/trade on n=47) and check whether rugs still occur with liq0 >= 22k. Revert to {} if worse. Separately test (on stored fields only) whether stop_loss gap (ret+0.30) correlates with liq0 or age to justify a second key (min_age_min or max_impact).

## pass 30 idea
Using only stored fields on the existing 48 closes, test whether stop_loss gap severity (ret+30, i.e. how far below -30%) correlates with liq0 (<22k vs >=22k) and hold duration (tx-ts). If gap is worse for short holds/low liq, propose max_impact or min_age_min as a second key, validated on the newer third only AFTER >=15 post-change closes. Pre-register: split by ts, 4% cost included, <=2 keys.

- (pass 31) Once >=15 post-change closes exist, test on that fresh set only: net/trade vs -$2.72 baseline; if worse, revert min_liq to {}. Separately, test whether rug exits (6, -$119.56) correlate with top10 holder share or buy_ratio at entry (fields on closed trades if logged) — candidate for max_top10 on a held-out split.

- (pass 32) Fresh-data gate only: when post-change closes >=15, compute net/trade vs -$2.72 baseline and the stop_loss gap (ret+30) split by liq0 <22k / >=22k; no analysis on the existing 48 until then.
- (pass 33) Unchanged gate: do nothing until >=15 post-change closes. Then, pre-registered on that fresh set: net/trade (4% cost) vs -$2.72 baseline; revert min_liq to {} if worse. Also flag to human: daily-loss freeze means no new data accrues until the next UTC day rolls state.day; verify the bot unfreezes.

- (pass 34) Same gate: wait for >=15 post-change closes. Observation to test then: CEPE stop_loss exited -43% (13pts gap below -30% sl) with liq0 just above gate; check if stop-loss gap (ret+30) is larger for liq0 in [22k,30k) vs >=30k on the fresh set.

- (pass 35) Same gate (>=15 post-change closes). On that fresh set, test pre-registered: does a looser sl (e.g. -25%) reduce stop_loss gap loss (32 stops = -$277.84 on old data, avg -$8.68) vs missed recoveries? Only evaluate on fresh closes, 1 key at a time.

- (pass 36) Same gate (>=15 post-change closes). Testable on fresh set: rug_liq_drop = 7 trades/-$140.21 (79% of loss); compare rug rate for tokens with age <X h (use max_age_h/min_age_min one key only) once age at entry is logged. Pre-register before looking.

- (pass 37) Same gate (>=15 post-change closes). Pre-register: on fresh closes, compare mean pnl of trades with liq0 in [22k,30k) vs >=30k (cost-included); only act if validate-half net improves and n>=30 total fresh+old split chronologically.

- (pass 38) Bot is frozen by daily loss limit with no new closes; check whether day rollover resumes trading. Once >=15 post-change closes exist, pre-register: compare rug_liq_drop rate (rugs/closes) before vs after min_liq=22000, cost-included; revert only if post-change net per trade is worse AND n>=15.

- (pass 39) Bot frozen all day: day_pnl -$29.26 never resets. Testable: verify in desk_auto.py (read-only, no edits) whether `day` rolls over at UTC midnight and unfreezes; if the freeze persists across a date change, flag as a bot bug for the owner. Tuning stays gated on >=15 post-change closes.

- (pass 40) MANAGER notes the freeze lifted at the 12-26 day rollover. Testable: next pass, count closes with tx after 2026-12-26T00:00Z; if >=15 post-change closes exist, run the pre-registered rug_liq_drop-rate and per-trade-net comparison (pre vs post min_liq=22000, chronological split, costs included). Otherwise stay INCONCLUSIVE.

- (pass 41) Stop-loss is the biggest leak (34 trades, -$293, avg -$8.6). Testable once n>=30 holds and post-change n>=15: compute, on the newer half only, the avg exit ret of stop_loss trades vs the sl bound. If avg is far below sl (gap slippage), test one key change (sl tighter or max_age_h lower) fit on older half, validate on newer, costs included.

- (pass 42) Testable: rug_liq_drop is 7 trades/-$140 (avg -$20, ret down to -103%, i.e. worse than a full stop). Next pass, once n>=60: on the newer half, compare rug losers' entry features (liq0, age, vol/liq, buy ratio) vs all other trades; propose ONE gate key (min_vol_liq or max_age_h) only if it removes >=half of rug losses on the newer half while fit-half also improves, costs included.
- (pass 43) Rug at liq0 $31k again shows min_liq is not a rug filter. Testable at n>=60: for the 8+ rug_liq_drop trades, compare token age and vol/liq at entry vs non-rug trades on the newer half; propose one key (max_age_h or min_vol_liq) only if fit and validation halves both improve net, costs included.
- (pass 44) Freeze persists same UTC day after -$23.59 day_pnl; no new data until 12-27 rollover. Testable next pass: count closes with tx >= 2026-12-27T00:00Z; at n>=60, compare entry age and vol/liq of the 8+ rug_liq_drop trades vs others on the newer half and propose ONE key (max_age_h or min_vol_liq) only if fit and validation both improve net, costs included.

- (pass 45) Still frozen until 12-27 UTC rollover. Testable: after rollover, once n>=60, on the newer half compare entry vol/liq and age of rug_liq_drop trades vs others; propose ONE key (min_vol_liq or max_age_h) only if fit and validation both improve net, costs included.
- (pass 46) Testable: log age_min, vol_liq, buy_ratio, top1 into each closed trade (needs bot change by owner) or join from 'seen'; until then only liq0 is testable. At n>=60 re-test min_liq 26000 on rolling halves; adopt only if both halves beat unfiltered.
- (pass 47) Testable: stop_loss now 40 trades/-$346 (avg -$8.65). Next pass compute avg exit ret of stop_loss trades on the newer half vs sl bound; if gap > 5pts, test one key (sl tighter) fit-older/validate-newer. Also re-test min_liq 26000 only if both halves beat unfiltered.
- (pass 48) Testable: SL overshoot is ~12-14pts beyond -30%. Have the owner log per-poll max drawdown/price path (or last-before-exit price) in closed trades; then simulate sl in {-0.20,-0.25} on fit-older/validate-newer. Also verify day_pnl resets at UTC rollover (bot frozen on 12-27).
- (pass 49) Testable: bot is stalled with n=60. Owner: check desk_auto.py day_pnl reset logic (day field updated but day_pnl kept?). Once unfrozen and n>=75, re-run fit(older)/validate(newer) for min_liq 26000 and log price-path/last-before-exit for SL simulation.
- (pass 50) Testable: after 12-28 00Z unfreeze, wait for n>=75, then compare min_liq 22000 vs 26000 on the newest 15 closes only (fit on the older 60); adopt only if net improves after 4% cost and at most 1 key changes.
- (pass 51) Testable: after unfreeze, once n>=75 with >=15 post-22k closes, check whether rug exits (why=rug) cluster at liq0 22-26k; if >50% of them do, test min_liq 26000 on the newest 15 closes with 4% cost, one key only.
- (pass 52) Testable: once the 22k post-change count reaches >=15 (n>=62), compare post-change avg pnl/trade vs pre-change (-$2.72); if worse by >$3 and rug+stop exits dominate, test min_liq 26000 on newest closes, one key, 4% cost.
- (pass 53) Testable: with n>=75, compare avg pnl of closes with liq0 22-26k vs >=26k (4% cost incl.); if the 22-26k bucket is negative on both older and newer halves, test min_liq 26000 (one key) fit older / validate newer.
- (pass 54) Testable: rug_liq_drop exits lose ~-$20 each (8 trades, -$160.7) vs stop_loss -$8.6. At n>=75, test rug_liq_drop tighter (one key, bounded) fit older/validate newer; also check if rugs cluster in the newest 20 closes by liq0 and pair age. Adopt only if val net improves after 4% cost.
- (pass 55) Testable: log per-trade peak return and min return (or 1-min price path) in state closed records; then at n>=30 new records, replay tp/sl candidates (one key, bounded) fit older/validate newer with 4% cost, since stop fills (45, median ~-38%) gap past the stop and cannot be simulated now.
- (pass 56) Testable: once the bot unfreezes and n>=75, compare avg pnl of stop_loss exits whose ret < -45% (gap fills) by liq0 and age_min bucket; if gap fills concentrate in one bucket, test raising min_age_min or min_liq (one key) fit older/validate newer with 4% cost.
- (pass 57) Testable: after the 12-29 00:00Z rollover, if the bot resumes, wait for >=8 new closes and check whether post-unfreeze avg pnl/trade differs from the -$3.99 historical avg by >$3; do not tune before n>=75. If the bot stays stale >24h, flag it to MANAGER rather than tuning.
- (pass 58) Testable: stop_loss is the dominant leak (47 trades, -$404). At n>=75, compare avg pnl/trade (not net) of min_liq 25000 vs 15000 on the newest 20 closes vs older; adopt only if avg/trade improves on BOTH halves after 4% cost, one key. Also tabulate stop_loss ret<-45% by liq0 bucket.
- (pass 59) Testable: at n>=75, for stop_loss exits compare avg pnl by age_min bucket (<30, 30-120, >120) fit vs validate; if one bucket is consistently worse on both halves, test min_age_min or max_age_h (one key) with 4% cost. Also log peak/min ret per trade to enable tp/sl replay.
- (pass 60) Testable: with no new data, do not re-run; when n>=80, check whether stop_loss share of closes (now 48/71=68%) falls under min_liq 25000 on the newest 20 closes only, vs 15000, avg/trade after 4% cost; one key.
- (pass 61) Testable: bot is stale/frozen; first check Actions health. Once n>=80, run the pass-60 test (min_liq 25000 vs 15000, newest 20 closes, avg/trade after 4% cost, one key) and only then consider a change.
- (pass 62) Testable: unchanged plan; wait for n>=80 (daily-loss freeze resets at day rollover), then run pass-60 test (min_liq 25000 vs 15000, newest 20 closes, 4% cost, one key). No re-analysis before then.
- (pass 63) Testable: unchanged; at n>=80 run pass-60 test (min_liq 25000 vs 15000, newest 20 closes, 4% cost, one key). Skip analysis until new closes exist.
- (pass 64) Testable: at n>=80 run pass-60 test (min_liq 25000 vs 15000, newest 20 closes, per-trade pnl after 4% cost, one key); note 25000 so far only matches per-trade pnl (val -5.04 vs -5.14), so require >=$1/trade gain.
- (pass 65) Testable: at n>=80 run newest-20 test of min_liq 25000 vs 15000 (avg pnl/trade after 4% cost, require >=$1/trade gain on both halves, one key). Also check stop_loss avg ret (-34% typical) vs sl bound: is a tighter sl (e.g. -25%) net-positive when replayed on logged exits? Needs price paths; log min/peak ret per trade first.
- (pass 66) Testable: at n>=80, take the stop_loss closes and bucket by liq0 (<25k, 25-50k, >50k); adopt min_liq change only if the worst bucket has avg pnl/trade <= -$1 below the others on BOTH halves after 4% cost. Still no price paths: add peak/min ret logging before testing tp/sl.
- (pass 67) Testable: unchanged; no new closes. At n>=80 run pass-66 liq0-bucket test on stop_loss closes (<25k, 25-50k, >50k; both halves, 4% cost, one key). Skip analysis until new closes exist.
- (pass 68) Testable: unchanged; no new closes. At n>=80 run pass-66 liq0-bucket test on stop_loss closes (<25k, 25-50k, >50k; both halves, 4% cost, one key).
- (pass 69) Testable: SL exits average -42.9% (gap vs -30% sl). Test whether the SL gap correlates with entry features (impact, top10, buy_ratio, age) on stop_loss closes: fit on older 13, validate on newer 16, require a single-key gate (max_impact or max_top10) improving val pnl/trade >= $1 after 4% cost. Fall back to no change.
- (pass 70) Testable: bot frozen by daily loss limit (no new closes). Still needs entry features (impact, top10, buy_ratio, age) logged per closed trade; once logged and n>=30 with features, run single-key gate test (max_impact/max_top10), fit older half / validate newer half, >=$1/trade gain after 4% cost.
- (pass 71) Testable: unchanged, still blocked on entry features per closed trade (impact, top10, buy_ratio, age, peak/min ret). Once logged and n>=30 with features, run single-key gate test (max_impact/max_top10): fit older half / validate newer half, >=$1/trade gain after 4% cost.
- (pass 72) Testable: unchanged, still no new closes/features. Add per-trade logging of entry features + peak/min ret in closed records (needs main-branch bot change by owner), then run single-key max_impact/max_top10 gate test: fit older half / validate newer half, >=$1/trade gain after 4% cost.
- (pass 73) Testable: unchanged, still frozen/no new closes. Once entry features + peak/min ret are logged per closed trade (needs owner bot change) and n>=30 with features, run single-key max_impact/max_top10 gate: fit older half / validate newer half, >=$1/trade gain after 4% cost.
- (pass 74) Testable: unchanged. When closes resume, first confirm entry features + peak/min ret are logged per closed trade; then single-key max_impact/max_top10 gate test, fit older half / validate newer half, >=$1/trade gain after 4% cost. Also check why daily-loss freeze persists past UTC day rollover (day=2026-12-31 but frozen at -$17.60).
- (pass 75) Testable: unchanged, still frozen/no new closes. When closes resume, confirm entry features + peak/min ret are logged, then single-key max_impact/max_top10 gate test: fit older half / validate newer half, >=$1/trade gain after 4% cost.
- (pass 76) Testable: unchanged. Day rolled over, so check whether new closes appear; when n_new>=10 confirm entry features + peak/min ret are logged, then single-key max_impact/max_top10 gate test (fit older half / validate newer half, >=$1/trade gain after 4% cost).
- (pass 77) Testable: unchanged. n=87 but still no per-trade entry features or peak/min ret logged. Once logged, run single-key max_impact/max_top10 gate test (fit older half / validate newer half, >=$1/trade gain after 4% cost). Also check whether the -$17.60-ish daily loss limit trips after only ~2 losses, starving sample size.
- (pass 78) Testable: unchanged. Bot frozen at only -$10.12 day_pnl, starving samples; owner should check the daily-loss limit logic. Once entry features + peak/min ret are logged, run single-key max_impact/max_top10 gate test (fit older half / validate newer half, >=$1/trade gain after 4% cost).
- (pass 79) Testable: unchanged. Bot still frozen at day_pnl -$10.12 (no closes since ~04:35Z). Owner: check daily-loss freeze logic; once closes resume and entry features + peak/min ret are logged, run single-key max_impact/max_top10 gate test (fit older half / validate newer half, >=$1/trade gain after 4% cost).
- (pass 80) Testable: unchanged. Still frozen at day_pnl -$10.12 on 2027-01-01 (day rolled over but no new closes). Owner: verify freeze logic/threshold. Once closes resume with entry features + peak/min ret logged and n_new>=30, run single-key max_impact/max_top10 gate test (fit older half / validate newer half, >=$1/trade gain after 4% cost).
- (pass 81) Testable: unchanged. Still frozen at day_pnl -$10.12, no new closes. Owner: verify freeze logic (day rolled over but day_pnl not reset?). Once closes resume with entry features logged and n_new>=30, run single-key max_impact/max_top10 gate test (fit older half / validate newer half, >=$1/trade gain after 4% cost).
- (pass 82) Testable: validation half TP hit-rate fell 8/45->4/45 while SL stays ~60%. Log peak/min ret per trade, then test tp lowered (e.g. +20% vs current) on replay: fit older half / validate newer half, need >=$1/trade gain after 4% cost. Also confirm daily_limit closes (8, -$12) are not forced exits at poor prices.
- (pass 83) Testable: unchanged. Bot still frozen, no new closes since 00:06Z. Once n_new>=30 with entry features + peak/min ret logged, run single-key max_impact/max_top10 gate test (fit older half / validate newer half, >=$1/trade gain after 4% cost). Owner: a single rug (-$20) trips the daily loss limit, starving samples.
- (pass 84) Testable: unchanged. Bot frozen, no new closes since 00:06Z (n=90). Once n_new>=30 with entry features + peak/min ret logged, run single-key max_impact/max_top10 gate test (fit older half / validate newer half, >=$1/trade gain after 4% cost). Owner: a single rug (-$20) trips the daily loss limit, starving samples.
