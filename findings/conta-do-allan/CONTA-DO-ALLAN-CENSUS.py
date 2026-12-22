#!/usr/bin/env python3
"""Census of the Conta do Allan / Revista Timeline account family in dl_wm holdings.

Read-only. Dedupes by shortcode, preferring owner-bearing rows.
Counts are holdings counts (egocentric captures), not a census of Instagram.
"""
import collections
import datetime
import glob
import json
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "/home/perl/repos/dl_wm/outputs/ig_timelines"
FAMILY = re.compile(
    r"^(allanconta|conta\d+doallan|\d+contadoallan|revista\.?timeline|revistatl|_revistatimeline)",
    re.I,
)
ALLANISH = re.compile(r"allan|contadoallan|revista\.?timeline|revistatl", re.I)


def load_best():
    best = {}
    for path in glob.glob(ROOT + "/**/*.jsonl", recursive=True):
        for line in open(path, errors="ignore"):
            try:
                r = json.loads(line)
            except Exception:
                continue
            sc = r.get("shortcode")
            if not sc:
                continue
            score = (1 if r.get("owner") else 0, len(r.get("collaborators") or []))
            if sc not in best or score > best[sc][0]:
                best[sc] = (score, r)
    return [r for _, r in best.values()]


def as_list(v):
    if isinstance(v, str):
        return [x for x in v.split(";") if x]
    return v or []


def main():
    rows = load_best()
    stats = collections.defaultdict(collections.Counter)
    dates = collections.defaultdict(list)
    co = collections.Counter()
    post_owners = collections.Counter()
    family_posts = 0
    boner_owned = 0
    for r in rows:
        owner = r.get("owner")
        collabs = as_list(r.get("collaborators"))
        credits = as_list(r.get("credits"))
        for h, role in [(owner, "owner")] + [(c, "collab") for c in collabs] + [
            (c, "credit") for c in credits
        ]:
            if h and ALLANISH.search(h):
                stats[h][role] += 1
                t = r.get("taken_at")
                if isinstance(t, (int, float)):
                    dates[h].append(t)
        present = [h for h in [owner] + collabs if h and FAMILY.search(h)]
        if present:
            family_posts += 1
            post_owners[owner] += 1
            if owner and "timballard" in owner.lower():
                boner_owned += 1
            uniq = sorted(set(present))
            for i, a in enumerate(uniq):
                for b in uniq[i + 1 :]:
                    co[(a, b)] += 1
    print(f"unique shortcodes in holdings: {len(rows)}")
    print(f"family-touching posts (owner/collaborator): {family_posts}")
    print(f"of those, post-owner is the Boner handle: {boner_owned}")
    print("\ntop post-owners of family posts:")
    for h, n in post_owners.most_common(15):
        print(f"  {n:5d}  {h}")
    print("\nfamily variants by total appearances (owner/collab/credit):")
    for h in sorted(stats, key=lambda h: -sum(stats[h].values())):
        d = sorted(dates[h])
        rng = ""
        if d:
            a = datetime.datetime.fromtimestamp(d[0], datetime.timezone.utc).date()
            b = datetime.datetime.fromtimestamp(d[-1], datetime.timezone.utc).date()
            rng = f"{a} .. {b}"
        print(f"  {h:28s} {dict(stats[h])}  {rng}")
    print("\nco-appearances of family variants in one post (owner/collaborator):")
    for (a, b), n in co.most_common(25):
        print(f"  {n:5d}  {a} + {b}")


if __name__ == "__main__":
    main()
