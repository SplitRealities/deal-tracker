#!/usr/bin/env python3
"""Carry price history forward and check links.

Usage (run from the repo root after writing the new deals.json, before committing):
    python3 tools/update_history.py            # compares deals.json with the last committed version
    python3 tools/update_history.py OLD NEW    # explicit files

For every deal in the new list it finds the same item in the old list (same store and same
name, ignoring case/punctuation, or the same product url) and copies its "history", then
records today's price under the new list's "updated" date. It also removes any "url" that is
not an https link on that store's own website, and prints a short report.
"""
import json, re, subprocess, sys
from datetime import datetime

DOMAINS = {"amazon": "amazon.com", "bestbuy": "bestbuy.com", "walmart": "walmart.com",
           "target": "target.com", "newegg": "newegg.com", "samsclub": "samsclub.com",
           "corsair": "corsair.com", "hp": "hp.com", "bhphoto": "bhphotovideo.com",
           "lenovo": "lenovo.com", "woot": "woot.com"}
MAX_POINTS = 60

def norm(s): return re.sub(r"[^a-z0-9]+", "", (s or "").lower())
def key(x): return x.get("store", "") + "|" + norm(x.get("name"))

def iso(updated):
    for fmt in ("%b %d, %Y", "%B %d, %Y", "%Y-%m-%d"):
        try: return datetime.strptime(updated.strip(), fmt).strftime("%Y-%m-%d")
        except Exception: pass
    return datetime.utcnow().strftime("%Y-%m-%d")

def url_ok(store, url):
    m = re.match(r"^https://([^/?#]+)", url or "")
    if not m: return False
    host = m.group(1).lower()
    dom = DOMAINS.get(store)
    return bool(dom) and (host == dom or host.endswith("." + dom))

def merge(old, new):
    by_key = {key(x): x for x in old.get("deals", [])}
    by_url = {x["url"]: x for x in old.get("deals", []) if x.get("url")}
    day = iso(new.get("updated", ""))
    carried = dropped_urls = 0
    for x in new.get("deals", []):
        if x.get("url") and not url_ok(x.get("store"), x["url"]):
            x.pop("url"); dropped_urls += 1
        prev = by_key.get(key(x)) or (by_url.get(x.get("url")) if x.get("url") else None)
        hist = list(x.get("history") or (prev or {}).get("history") or [])
        if prev:
            carried += 1
            if not x.get("url") and prev.get("url") and url_ok(x.get("store"), prev["url"]):
                x["url"] = prev["url"]
        hist = [h for h in hist if isinstance(h, dict) and h.get("d") and h.get("d") != day]
        try: price = float(x.get("price"))
        except Exception: price = 0
        if price > 0: hist.append({"d": day, "p": price})
        hist.sort(key=lambda h: h["d"])
        x["history"] = hist[-MAX_POINTS:]
    return carried, dropped_urls

def main():
    if len(sys.argv) == 3:
        old = json.load(open(sys.argv[1])); path = sys.argv[2]
    else:
        path = "deals.json"
        try: old = json.loads(subprocess.check_output(["git", "show", "HEAD:deals.json"]))
        except Exception: old = {"deals": []}
    new = json.load(open(path))
    carried, dropped = merge(old, new)
    json.dump(new, open(path, "w"), indent=1, ensure_ascii=False)
    n = len(new.get("deals", []))
    links = sum(1 for x in new["deals"] if x.get("url"))
    print(f"{n} deals · {carried} carried over with history · {n - carried} new · "
          f"{links} with direct links · {dropped} bad links removed")

if __name__ == "__main__":
    main()
