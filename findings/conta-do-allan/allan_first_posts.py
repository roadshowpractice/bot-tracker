#!/usr/bin/env python3
"""First/last post date per Conta do Allan variant from dl_wm holdings.
Read-only. Usage: allan_first_posts.py [root ...]
Earliest holdings appearance by role (owner/collaborator/credit), not account creation.
"""
import collections, datetime, glob, json, os, re, sys
roots = sys.argv[1:] or [os.path.expanduser("~/repos/dl_wm/outputs/ig_timelines")]
FAMILY = re.compile(r"^(allanconta|conta\d+doallan|\d+contadoallan|revista\.?timeline|revistatl|_revistatimeline)", re.I)
seen = {}  # shortcode -> row (prefer owner-bearing)
for root in roots:
    for f in glob.glob(os.path.join(root, "**", "*.jsonl"), recursive=True):
        for line in open(f, errors="ignore"):
            try: r = json.loads(line)
            except Exception: continue
            sc = r.get("shortcode") or r.get("code")
            if not sc: continue
            if sc not in seen or (r.get("owner") and not seen[sc].get("owner")):
                seen[sc] = r
def ts(r):
    for k in ("taken_at", "timestamp", "date", "created_at"):
        v = r.get(k)
        if isinstance(v, (int, float)) and v > 1e9: return int(v)
        if isinstance(v, str):
            try: return int(datetime.datetime.fromisoformat(v.replace("Z", "+00:00")).timestamp())
            except Exception: pass
    return None
first, last, count = {}, {}, collections.Counter()
for sc, r in seen.items():
    t = ts(r)
    if not t: continue
    roles = {}
    if r.get("owner"): roles[r["owner"]] = "owner"
    for c in r.get("collaborators") or []:
        roles.setdefault(c if isinstance(c, str) else c.get("username", ""), "collaborator")
    for c in r.get("credits") or []:
        roles.setdefault(c if isinstance(c, str) else c.get("username", ""), "credit")
    for h, role in roles.items():
        if not h or not FAMILY.match(h): continue
        count[h] += 1
        if h not in first or t < first[h][0]: first[h] = (t, sc, role)
        if h not in last or t > last[h][0]: last[h] = (t, sc, role)
print(f"holdings rows deduped: {len(seen)}")
print(f"{'handle':28} {'posts':>6}  {'first in holdings':28} {'last in holdings'}")
for h in sorted(first, key=lambda h: first[h][0]):
    f, l = first[h], last[h]
    fd = datetime.datetime.fromtimestamp(f[0], datetime.timezone.utc).strftime("%Y-%m-%d")
    ld = datetime.datetime.fromtimestamp(l[0], datetime.timezone.utc).strftime("%Y-%m-%d")
    print(f"{h:28} {count[h]:6}  {fd} {f[1]} ({f[2]})  {ld} {l[1]} ({l[2]})")
