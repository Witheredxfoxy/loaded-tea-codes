#!/usr/bin/env python3
"""Merge newly found codes into codes.json.  Usage: python3 merge.py found.json
found.json: [{"code","shop","off","source","seen":"YYYY-MM-DD","evidence":"worked|listed|mixed","note","expires","url"}]"""
import json,re,sys,datetime as dt
from zoneinfo import ZoneInfo
T=dt.datetime.now(ZoneInfo("America/Chicago")).date();D=re.compile(r"\d{4}-\d\d-\d\d")
key=lambda c:re.sub("[^a-z0-9]+","-",(c["shop"]+"-"+c["code"]).lower())
def date(s):
    try: return dt.date.fromisoformat(s) if D.fullmatch(s) else None
    except (ValueError,TypeError): return None
def clean(c):
    g=lambda k,n:str(c.get(k) or "").strip()[:n]
    o=dict(code=g("code",40).upper(),shop=g("shop",60),off=re.sub(r"%\s*off$","%",g("off",24),flags=re.I),source=g("source",80),seen=g("seen",10),evidence=g("evidence",10),note=g("note",200),expires=g("expires",10),url=g("url",200))
    s=date(o["seen"])
    if not re.fullmatch(r"[A-Z0-9_-]{2,40}",o["code"]) or not o["shop"] or not o["off"] or not s or s>T: return None
    if o["evidence"] not in("worked","listed","mixed"): o["evidence"]="listed"
    if o["expires"] and not date(o["expires"]): o["expires"]=""
    if not o["url"].startswith("https://"): o["url"]=""
    return o
old={key(c):c for c in json.load(open("codes.json"))["codes"]};new=upd=bad=0
for r in json.load(open(sys.argv[1])):
    c=clean(r)
    if not c: bad+=1;print("skipped",r);continue
    k=key(c)
    if k not in old: old[k]=c;new+=1
    elif c["seen"]>=old[k]["seen"]:
        for f in("note","expires","url"): c[f]=c[f] or old[k][f]
        upd+=c!=old[k];old[k]=c
n=len(old);cut=(T-dt.timedelta(days=90)).isoformat()
keep=[c for c in old.values() if c["seen"]>=cut]
if not keep: sys.exit("refusing to write an empty list")
keep.sort(key=lambda c:(c["shop"],c["code"]))
json.dump({"updated":T.isoformat(),"codes":keep},open("codes.json","w"),indent=1);print(f"new {new}, updated {upd}, skipped {bad}, removed {n-len(keep)}, total {len(keep)}")
