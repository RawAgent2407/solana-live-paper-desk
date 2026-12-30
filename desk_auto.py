#!/usr/bin/env python3
"""Autonomous PAPER-ONLY memecoin desk. No keys, no wallet, no real orders. Run every few minutes; `exits` = only check open positions."""
import json, os, sys, time, urllib.request, datetime as dt, fcntl
H = os.path.expanduser("~/trading-desk"); A = os.environ.get("DESK_DIR", H + "/auto")
ST = A + "/state.json"; LOG = A + "/trades.log"; REP = A + "/report.md"
KEY = os.environ.get("HELIUS_KEY") or open(H + "/.helius_key").read().strip()
RPC = "https://mainnet.helius-rpc.com/?api-key=" + KEY
SOL = "So11111111111111111111111111111111111111112"
CFG = dict(bankroll=200.0, size=20.0, max_open=5, daily_loss_pct=5.0, tp=1.0, sl=-0.30, max_hold_h=6,
           rug_liq_drop=0.5, min_liq=15000, max_age_h=6, min_age_min=10, min_vol_liq=1.0, min_buy_ratio=0.45,
           max_top1=10.0, max_top10=40.0, max_impact=3.0, cost=0.04)  # cost = slippage+fees round trip

# Agent-tunable params (data/params.json). Bounded; safety/size params are NOT tunable.
BOUNDS = dict(tp=(0.3, 3.0), sl=(-0.5, -0.1), max_hold_h=(1, 12), rug_liq_drop=(0.3, 0.8), min_liq=(10000, 100000),
              max_age_h=(1, 24), min_age_min=(5, 120), min_vol_liq=(0.3, 5.0), min_buy_ratio=(0.4, 0.7),
              max_top1=(3.0, 15.0), max_top10=(15.0, 50.0), max_impact=(0.5, 3.0))
def apply_overrides():
    try: o = json.load(open(A + "/params.json"))
    except Exception: return
    for k, v in o.items():
        if k in BOUNDS and isinstance(v, (int, float)):
            CFG[k] = min(max(v, BOUNDS[k][0]), BOUNDS[k][1])

def now(): return dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
def get(u, data=None):
    req = urllib.request.Request(u, data, {"User-Agent": "desk", "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=25))
def rpc(m, p):
    r = get(RPC, json.dumps({"jsonrpc": "2.0", "id": 1, "method": m, "params": p}).encode())
    return r["result"]
def log(s):
    open(LOG, "a").write(f"{now():%F %T}Z {s}\n".replace(KEY, "***"))
def load():
    S = json.load(open(ST)) if os.path.exists(ST) else dict(open=[], closed=[], seen={}, killed={}, day=str(now().date()), day_pnl=0.0, v=2)
    if S.get("v") != 2:  # v1 double-charged costs and had no balance check: archive it, start a fresh $200 account
        S.update(v=2, archive=S["closed"], closed=[], day_pnl=0.0)
    return S
def net_ret(pos, px):  # cost charged once, here; a position cannot lose more than its stake
    return max(px / pos["entry"] - 1 - CFG["cost"], -1.0)
def balance(S): return CFG["bankroll"] + sum(x["pnl"] for x in S["closed"])
def daily_hit(S, positions):  # today's realized plus open (unrealized) P&L
    open_pnl = sum(x["size"] * net_ret(x, x["last"]) for x in positions)
    return S["day_pnl"] + open_pnl <= -CFG["bankroll"] * CFG["daily_loss_pct"] / 100
def close(S, pos, px, why):
    ret = net_ret(pos, px); pnl = pos["size"] * ret
    S["day_pnl"] += pnl; pos.update(exit=px, why=why, pnl=round(pnl, 2), ret=round(ret * 100, 1), tx=now().isoformat())
    S["closed"].append(pos); log(f"EXIT {pos['sym']} {why} {ret*100:+.1f}% pnl ${pnl:+.2f}")
def pairs(mints):
    out = {}
    for i in range(0, len(mints), 30):
        for p in get("https://api.dexscreener.com/tokens/v1/solana/" + ",".join(mints[i:i+30])):
            m = p["baseToken"]["address"]
            if m not in out or (p.get("liquidity") or {}).get("usd", 0) > (out[m].get("liquidity") or {}).get("usd", 0): out[m] = p
    return out

def risk(m, p):
    """Returns (ok, reason). Missing data = KILL."""
    liq = (p.get("liquidity") or {}).get("usd", 0); v1 = (p.get("volume") or {}).get("h1", 0)
    t = (p.get("txns") or {}).get("h1", {}); b, s = t.get("buys", 0), t.get("sells", 0)
    age_min = (time.time() * 1000 - p.get("pairCreatedAt", 0)) / 60000
    if liq < CFG["min_liq"]: return 0, f"liq {int(liq)}"
    if not CFG["min_age_min"] <= age_min <= CFG["max_age_h"] * 60: return 0, f"age {int(age_min)}m"
    if v1 < liq * CFG["min_vol_liq"]: return 0, "low volume"
    if b + s < 50 or b / max(b + s, 1) < CFG["min_buy_ratio"]: return 0, "buy ratio"
    info = rpc("getAccountInfo", [m, {"encoding": "jsonParsed"}])["value"]["data"]["parsed"]["info"]
    if info["mintAuthority"] or info["freezeAuthority"]: return 0, "authority not renounced"
    sup = int(info["supply"])
    la = rpc("getTokenLargestAccounts", [m])["value"][:20]
    accs = rpc("getMultipleAccounts", [[x["address"] for x in la], {"encoding": "jsonParsed"}])["value"]
    owners = []
    for a in accs:
        try: owners.append(a["data"]["parsed"]["info"]["owner"])
        except Exception: owners.append(None)
    if None in owners: return 0, "holder owner unresolved"
    oas = rpc("getMultipleAccounts", [owners, {"encoding": "base64"}])["value"]
    wal = []
    for x, o, oa in zip(la, owners, oas):  # exclude pools/vaults (non-system-owned or absent owner accounts)
        if oa is not None and oa["owner"] == "11111111111111111111111111111111" and o != p["pairAddress"]:
            wal.append(int(x["amount"]) / sup * 100)
    if len(wal) < 5: return 0, "too few wallet holders"
    if wal[0] > CFG["max_top1"]: return 0, f"top1 {wal[0]:.1f}%"
    if sum(wal[:10]) > CFG["max_top10"]: return 0, f"top10 {sum(wal[:10]):.1f}%"
    # sell simulation: ~$20 worth of tokens
    px = float(p["priceUsd"]); dec = info["decimals"]
    raw = int(CFG["size"] / px * 10 ** dec)
    q = get(f"https://lite-api.jup.ag/swap/v1/quote?inputMint={m}&outputMint={SOL}&amount={raw}&slippageBps=500")
    if not q.get("outAmount") or float(q.get("priceImpactPct") or 99) * 100 > CFG["max_impact"]: return 0, "sell sim failed"
    return 1, f"ok top1={wal[0]:.1f}% top10={sum(wal[:10]):.1f}% impact={float(q['priceImpactPct'])*100:.2f}%"

def main(scan=True):
    lock = open(A + "/.lock", "w")
    try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: return
    apply_overrides()
    S = load()
    if S["day"] != str(now().date()): S["day"], S["day_pnl"] = str(now().date()), 0.0
    # ---- manage open positions
    if S["open"]:
        cur = pairs([x["mint"] for x in S["open"]])
        keep = []
        for pos in S["open"]:
            p = cur.get(pos["mint"]); why = None
            if not p: why = "no_data"; px = pos["last"]
            else:
                px = float(p["priceUsd"]); pos["last"] = px; liq = (p.get("liquidity") or {}).get("usd", 0)
                ret = px / pos["entry"] - 1; held = (time.time() - pos["t"]) / 3600
                if liq < pos["liq0"] * CFG["rug_liq_drop"]: why = "rug_liq_drop"
                elif ret >= CFG["tp"]: why = "take_profit"
                elif ret <= CFG["sl"]: why = "stop_loss"
                elif held >= CFG["max_hold_h"]: why = "time_stop"
            if why: close(S, pos, px, why)
            else: keep.append(pos)
        if keep and daily_hit(S, keep):
            for pos in keep: close(S, pos, pos["last"], "daily_limit")
            keep = []
        S["open"] = keep
    # ---- discover + enter
    def cash(): return balance(S) - sum(x["size"] for x in S["open"])
    if not scan: pass
    elif daily_hit(S, S["open"]): log("FROZEN daily loss limit")
    elif cash() < CFG["size"]: log("NO CASH, no new entries")
    elif len(S["open"]) < CFG["max_open"]:
        prof = [x["tokenAddress"] for x in get("https://api.dexscreener.com/token-profiles/latest/v1") if x.get("chainId") == "solana"]
        prof += [x["tokenAddress"] for x in get("https://api.dexscreener.com/token-boosts/latest/v1") if x.get("chainId") == "solana"]
        cand = [m for m in dict.fromkeys(prof) if m not in S["killed"] and m not in {x["mint"] for x in S["open"]} and m not in {x["mint"] for x in S["closed"] + S.get("archive", [])}]
        for m, p in pairs(cand[:60]).items():
            if len(S["open"]) >= CFG["max_open"] or cash() < CFG["size"]: break
            if time.time() - S["seen"].get(m, 0) < 600: continue
            S["seen"][m] = time.time()
            try: ok, why = risk(m, p)
            except Exception as e: ok, why = 0, "error " + str(e)[:60]
            if not ok:
                if not why.startswith("error") and why not in ("age 0m",): S["killed"][m] = why
                continue
            px = float(p["priceUsd"])
            S["open"].append(dict(mint=m, sym=p["baseToken"]["symbol"], entry=px, last=px, size=CFG["size"],
                                  t=time.time(), ts=now().isoformat(), liq0=(p["liquidity"] or {})["usd"], pair=p["pairAddress"]))
            log(f"ENTER {p['baseToken']['symbol']} {m} @ {px} {why}")
    S["seen"] = {k: v for k, v in S["seen"].items() if time.time() - v < 86400}
    json.dump(S, open(ST, "w"), indent=1)
    c = S["closed"]; w = [x for x in c if x["pnl"] > 0]; tot = sum(x["pnl"] for x in c)
    open(REP, "w").write(f"# Paper desk report ({now():%F %T}Z)\n\nclosed {len(c)} | wins {len(w)} | total pnl ${tot:+.2f} | today ${S['day_pnl']:+.2f} | balance ${balance(S):.2f} | open {len(S['open'])} | rejected {len(S['killed'])}\n\n## Open\n" +
        "".join(f"- {x['sym']} entry {x['entry']:.3g} last {x['last']:.3g} ({(x['last']/x['entry']-1)*100:+.0f}%)\n" for x in S["open"]) +
        "\n## Last 15 closed\n" + "".join(f"- {x['sym']} {x['why']} {x['ret']:+}% ${x['pnl']:+}\n" for x in c[-15:]))
if __name__ == "__main__":
    try: main(scan="exits" not in sys.argv)
    except Exception as e: log("ERROR " + repr(e)[:200])
