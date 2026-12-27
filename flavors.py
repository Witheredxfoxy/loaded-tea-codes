#!/usr/bin/env python3
"""Replace the flavor list with a freshly read one.  Usage: python3 flavors.py found.json
found.json: [{"name","notes","cf":true|false,"price":4,"packs":1}]  Refuses a list that looks incomplete."""
import json,sys,datetime as dt
from zoneinfo import ZoneInfo
old=json.load(open("flavors.json"));new={}
for f in json.load(open(sys.argv[1])):
    n=str(f.get("name") or "").strip()[:60]
    try: p,k=float(f.get("price")),int(f.get("packs",1))
    except (TypeError,ValueError): print("skipped",f);continue
    if n and 0<p<500 and 0<k<=100: new[n]=dict(name=n,notes=str(f.get("notes") or "").strip()[:80],cf=f.get("cf") is True,price=int(p) if p==int(p) else p,packs=k)
was={f["name"] for f in old["flavors"]}
if len(new)<0.7*len(was): sys.exit(f"refusing: only {len(new)} flavors, had {len(was)}")
print("added",sorted(set(new)-was),"gone",sorted(was-set(new)),"total",len(new))
if list(new.values())!=old["flavors"]:
    json.dump({"updated":dt.datetime.now(ZoneInfo("America/Chicago")).date().isoformat(),"shop":old["shop"],"flavors":list(new.values())},open("flavors.json","w"),indent=1)
