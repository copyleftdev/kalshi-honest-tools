#!/usr/bin/env python3
"""Build-time fetch of REAL settlement rules for a curated series set (public, unauth).
Writes public/data/settlement.json. No credentials, no browser CORS (runs server-side)."""
import json, urllib.request, re, os
HOST="https://api.elections.kalshi.com"
SERIES=["KXBTC15M","KXETHD","KXHIGHNY","KXCPIYOY","KXNFLGAME","KXGOLDD"]
def get(path):
    req=urllib.request.Request(HOST+path, headers={"Accept":"application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)
def summarize(rp):
    if not rp: return None
    # first sentence mentioning settle/source/determined
    sents=re.split(r'(?<=[.])\s+', rp.replace("\n"," "))
    for s in sents:
        if re.search(r'settl|determin|source|official|index|according to', s, re.I):
            return s.strip()[:260]
    return sents[0].strip()[:260] if sents else None
out=[]
for s in SERIES:
    row={"series":s}
    try:
        ser=get(f"/trade-api/v2/series/{s}")
        sd=ser.get("series",ser)
        row["title"]=sd.get("title") or sd.get("ticker") or s
        row["category"]=sd.get("category")
        row["terms_url"]=sd.get("contract_url") or sd.get("contract_terms_url")
        row["settlement_sources"]=sd.get("settlement_sources")
    except Exception as e:
        row["title"]=s; row["series_err"]=str(e)[:80]
    try:
        mk=get(f"/trade-api/v2/markets?series_ticker={s}&limit=1")
        m=(mk.get("markets") or [{}])[0]
        row["settlement_plain"]=summarize(m.get("rules_primary"))
    except Exception as e:
        row["market_err"]=str(e)[:80]
    out.append(row)
    print(s, "->", (row.get("title") or "?")[:40], "| src:", (row.get("settlement_plain") or row.get("market_err") or "?")[:70])
os.makedirs("docs/data", exist_ok=True)
json.dump({"generated":"2026-12-07","source":"kalshi public API rules_primary","series":out},
          open("docs/data/settlement.json","w"), indent=2)
print("\nwrote public/data/settlement.json  (", len(out), "series )")
