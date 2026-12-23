#!/usr/bin/env python3
"""Cash Jordan short workout: metadata + thumbnails only, no video download.
Input: yt-dlp flat-playlist JSON (approximate_date) saved beside this script as
cash-jordan-flat-1000.json. Reproduce capture:
  yt-dlp --flat-playlist --skip-download --playlist-end 1000 \
    --extractor-args "youtubetab:approximate_date" -J \
    "https://www.youtube.com/@cashjordan/videos" > cash-jordan-flat-1000.json
Then: python3 cash_jordan_workout.py
Outputs JSONL/TSV, formula counts, thumbnail dHash clusters, canvas, card, MD.
"""
import json, re, collections, statistics, datetime, urllib.request, os, textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TH = os.path.join(HERE, "thumbs"); os.makedirs(TH, exist_ok=True)
d = json.load(open(os.path.join(HERE, "cash-jordan-flat-1000.json")))
E = d["entries"]

def dt(x):
    return datetime.datetime.fromtimestamp(x["timestamp"], datetime.timezone.utc).date().isoformat() if x.get("timestamp") else ""

def thumb_url(x):
    ts = x.get("thumbnails") or []
    return ts[0]["url"] if ts else f"https://i.ytimg.com/vi/{x['id']}/hqdefault.jpg"

rows = [{"video_id": x["id"], "title": x.get("title") or "", "upload_date_approx": dt(x),
         "duration_s": x.get("duration"), "view_count": x.get("view_count"),
         "url": x.get("url") or f"https://www.youtube.com/watch?v={x['id']}",
         "thumbnail_url": thumb_url(x)} for x in E]
with open(os.path.join(HERE, "cash-jordan-metadata-1000.jsonl"), "w") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(os.path.join(HERE, "cash-jordan-metadata-1000.tsv"), "w") as f:
    f.write("video_id\tupload_date_approx\tduration_s\tview_count\ttitle\turl\tthumbnail_url\n")
    for r in rows:
        f.write("\t".join(str(r[k] if r[k] is not None else "") for k in
                ["video_id","upload_date_approx","duration_s","view_count","title","url","thumbnail_url"]) + "\n")

# --- formula tiers ---
STRICT = re.compile(r"\bEND OF\b|\bTHE END\b", re.I)
TERMINAL = re.compile(r"\b(IS|ARE) FINISHED\b|\bCOLLAPSE|\bJUST FELL\b|\bIS OVER\b|\bEXTINCT\b|"
                      r"\bARE HISTORY\b|\bWIPES? OUT\b|\bWIPED OUT\b|\bIS DONE\b|\bNO LONGER EXIST", re.I)
strict = [r for r in rows if STRICT.search(r["title"])]
terminal = [r for r in rows if TERMINAL.search(r["title"])]
sohard = [r for r in rows if re.search(r"JUST HIT .+ SO HARD", r["title"], re.I)]
begs = [r for r in rows if re.search(r"\bBEGS\b", r["title"], re.I)]
warns = [r for r in rows if re.search(r"\bWARNS\b", r["title"], re.I)]

def template_stats(n):
    t = [r["title"] for r in rows[:n]]
    ds = [r["duration_s"] for r in rows[:n] if r["duration_s"]]
    return {"n": n,
            "ellipsis": sum(("…" in s or "..." in s) for s in t),
            "quoted": sum(("“" in s or '"' in s) for s in t),
            "caps_word_4plus": sum(bool(re.search(r"\b[A-Z]{4,}\b", s)) for s in t),
            "dur_median_s": statistics.median(ds),
            "dur_20_26min": sum(1200 <= x <= 1560 for x in ds)}
stats = [template_stats(n) for n in (100, 300, 1000)]
months = collections.Counter(r["upload_date_approx"][:7] for r in rows[:300] if r["upload_date_approx"])
term_months = collections.Counter(r["upload_date_approx"][:7] for r in terminal)

# --- thumbnails: terminal-formula items + most recent 60 ---
want, seen = [], set()
for r in terminal + rows[:60]:
    if r["video_id"] not in seen:
        seen.add(r["video_id"]); want.append(r)
for r in want:
    p = os.path.join(TH, r["video_id"] + ".jpg")
    if os.path.exists(p) and os.path.getsize(p) > 1000: continue
    try:
        req = urllib.request.Request(r["thumbnail_url"], headers={"User-Agent": "Mozilla/5.0"})
        open(p, "wb").write(urllib.request.urlopen(req, timeout=20).read())
    except Exception as ex:
        print("thumb fail", r["video_id"], ex)

def dhash(path, size=8):
    im = Image.open(path).convert("L").resize((size + 1, size))
    px = list(im.getdata()); bits = 0
    for row in range(size):
        for col in range(size):
            bits = (bits << 1) | (1 if px[row*(size+1)+col] > px[row*(size+1)+col+1] else 0)
    return bits

hashes = {}
for r in want:
    p = os.path.join(TH, r["video_id"] + ".jpg")
    if os.path.exists(p):
        try: hashes[r["video_id"]] = dhash(p)
        except Exception: pass
byid = {r["video_id"]: r for r in rows}

def clusters(thresh):
    ids = list(hashes); parent = {i: i for i in ids}
    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for i in range(len(ids)):
        for j in range(i+1, len(ids)):
            if bin(hashes[ids[i]] ^ hashes[ids[j]]).count("1") <= thresh:
                parent[find(ids[i])] = find(ids[j])
    g = collections.defaultdict(list)
    for i in ids: g[find(i)].append(i)
    return sorted(g.values(), key=len, reverse=True)

cl8, cl12 = clusters(8), clusters(12)
multi8 = [c for c in cl8 if len(c) > 1]
term_ids = {r["video_id"] for r in terminal}

# --- canvas: terminal-formula tiles, newest first, date under each ---
def font(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

tiles = [r for r in terminal if r["video_id"] in hashes]
COLS, TW, THH, LAB = 6, 320, 180, 34
rowsn = (len(tiles) + COLS - 1) // COLS
canvas = Image.new("RGB", (COLS*TW, 92 + rowsn*(THH+LAB)), (16, 16, 20))
dr = ImageDraw.Draw(canvas)
dr.text((18, 14), "CASH JORDAN — terminal-formula tiles (IS FINISHED / COLLAPSES / JUST FELL / EXTINCT …)", font=font(26, True), fill=(255, 220, 90))
dr.text((18, 52), f"{len(tiles)} thumbnails captured 2026-12-23 from youtube.com/@CashJordan · dates approximate (yt-dlp) · tiles are channel thumbnails, not reconstructions",
        font=font(17), fill=(210, 210, 210))
for i, r in enumerate(tiles):
    x, y = (i % COLS)*TW, 92 + (i//COLS)*(THH+LAB)
    im = Image.open(os.path.join(TH, r["video_id"] + ".jpg")).convert("RGB").resize((TW-6, THH-4))
    canvas.paste(im, (x+3, y+2))
    dr.text((x+6, y+THH+4), f"{r['upload_date_approx']}  {r['title'][:34]}", font=font(14), fill=(235, 235, 235))
canvas.save(os.path.join(HERE, "CASH-JORDAN-FORMULA-CANVAS.png"))

# --- results card 1600x900 ---
card = Image.new("RGB", (1600, 900), (14, 14, 18)); dr = ImageDraw.Draw(card)
dr.text((40, 30), "CASH JORDAN — one template, measured", font=font(46, True), fill=(255, 220, 90))
dr.text((40, 92), "@CashJordan · UCrwbBzP11NhxRUCRKx_BgoQ · latest 1,000 uploads, metadata + tiles only · 2026-12-23",
        font=font(22), fill=(200, 200, 200))
lines = [
    f"Strict “END OF / THE END”:  {len(strict)} of 1,000",
    f"Terminal formula (IS FINISHED / COLLAPSES / JUST FELL / EXTINCT / WIPED OUT…):  {len(terminal)}",
    f"“JUST HIT … SO HARD”:  {len(sohard)}      BEGS: {len(begs)}      WARNS: {len(warns)}",
    f"Recent 100 titles: ellipsis {stats[0]['ellipsis']}/100 · quoted phrase {stats[0]['quoted']}/100 · ALL-CAPS word {stats[0]['caps_word_4plus']}/100",
    f"Recent 100 durations: median {stats[0]['dur_median_s']/60:.1f} min · {stats[0]['dur_20_26min']}/100 run 20–26 min",
    f"Uploads, last ~30 days (approx dates): {sum(1 for r in rows if r['upload_date_approx'] >= '2026-11-23')}",
    f"dHash on {len(hashes)} tiles: {len(multi8)} near-duplicate clusters (Hamming ≤8), "
    f"largest {len(cl8[0]) if cl8 else 0}, singletons {sum(1 for c in cl8 if len(c)==1)}",
    "Justin's read: generative AI out of a template. Measured here: the template.",
    "Not proven by this: generation method or who/what operates the channel.",
]
y = 150
for ln in lines:
    dr.text((40, y), ln, font=font(27, ln.startswith("Strict") or ln.startswith("Terminal")), fill=(240, 240, 240)); y += 46
# tile strip: 6 newest terminal tiles
strip = tiles[:6]
for i, r in enumerate(strip):
    im = Image.open(os.path.join(TH, r["video_id"] + ".jpg")).convert("RGB").resize((248, 140))
    card.paste(im, (40 + i*258, 610))
    dr.text((40 + i*258, 756), r["upload_date_approx"], font=font(18), fill=(255, 220, 90))
dr.text((40, 800), "Tiles: channel thumbnails captured 2026-12-23. Full canvas + MD + helper script filed with this card.",
        font=font(20), fill=(180, 180, 180))
card.save(os.path.join(HERE, "CASH-JORDAN-CARD.png"))

summary = {"strict": len(strict), "terminal": len(terminal), "sohard": len(sohard),
           "begs": len(begs), "warns": len(warns), "stats": stats,
           "hashes": len(hashes), "clusters_le8": [len(c) for c in cl8],
           "clusters_le12_sizes": [len(c) for c in cl12],
           "multi8": [[{"id": i, "date": byid[i]["upload_date_approx"], "title": byid[i]["title"],
                        "terminal": i in term_ids} for i in c] for c in multi8],
           "terminal_list": terminal, "term_months": dict(sorted(term_months.items())),
           "months_recent300": dict(sorted(months.items()))}
json.dump(summary, open(os.path.join(HERE, "cash-jordan-summary.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: summary[k] for k in ["strict","terminal","sohard","begs","warns","hashes"]}, indent=1))
print("clusters<=8 sizes", [len(c) for c in cl8][:20], "singletons", sum(1 for c in cl8 if len(c)==1))
print("clusters<=12 sizes", [len(c) for c in cl12][:20])
for c in multi8[:10]:
    print("CLUSTER", len(c))
    for i in c: print("  ", byid[i]["upload_date_approx"], i, byid[i]["title"][:80])
