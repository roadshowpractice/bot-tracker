#!/usr/bin/env python3
"""Finalize Cash Jordan workout: END OF canvas, dHash over all captured tiles,
subject counts, updated card. Run after cash_jordan_workout.py + cash_jordan_tile_ocr.py."""
import json, os, re, collections, statistics
from PIL import Image, ImageDraw, ImageFont

rows = [json.loads(l) for l in open("cash-jordan-metadata-1000.jsonl")]
byid = {r["video_id"]: r for r in rows}
ocr = [json.loads(l) for l in open("cash-jordan-tile-ocr.jsonl")]
def norm(s): return re.sub(r"[^A-Z ]", " ", s.upper())
endof = [o for o in ocr if re.search(r"END\s*OF", norm(o["tile_ocr"]))]
endof.sort(key=lambda o: o["upload_date_approx"], reverse=True)
subjects = collections.Counter()
for o in endof:
    m = re.search(r"END\s*OF\s*([A-Z]+)", norm(o["tile_ocr"]))
    subjects[m.group(1) if m else "?"] += 1
print("END OF tiles", len(endof), "subjects", subjects.most_common())
print("by month", sorted(collections.Counter(o["upload_date_approx"][:7] for o in endof).items()))

def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else "")
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()

# END OF canvas, date-only labels (no overlap)
COLS, TW, THH, LAB = 4, 480, 270, 36
rn = (len(endof) + COLS - 1) // COLS
cv = Image.new("RGB", (COLS*TW, 96 + rn*(THH+LAB)), (16, 16, 20)); dr = ImageDraw.Draw(cv)
dr.text((18, 14), "“THE END OF ___” — the formula is in the tiles", font=font(34, True), fill=(255, 220, 90))
dr.text((18, 58), f"{len(endof)} tiles OCR-matched END OF (latest-300 scope + older terminal tiles; OCR count is a floor) · "
        "channel thumbnails captured 2026-12-23 · dates approximate", font=font(18), fill=(210, 210, 210))
for i, o in enumerate(endof):
    x, y = (i % COLS)*TW, 96 + (i//COLS)*(THH+LAB)
    im = Image.open(f"thumbs/{o['video_id']}.jpg").convert("RGB").resize((TW-6, THH-4))
    cv.paste(im, (x+3, y+2))
    dr.text((x+6, y+THH+5), f"{o['upload_date_approx']}  {o['video_id']}", font=font(17), fill=(235, 235, 235))
cv.save("CASH-JORDAN-END-OF-CANVAS.png")

# dHash over all captured tiles
def dhash(path, size=8):
    im = Image.open(path).convert("L").resize((size+1, size)); px = list(im.getdata()); b = 0
    for r in range(size):
        for c in range(size):
            b = (b << 1) | (1 if px[r*(size+1)+c] > px[r*(size+1)+c+1] else 0)
    return b
H = {f[:-4]: dhash(os.path.join("thumbs", f)) for f in os.listdir("thumbs") if f.endswith(".jpg")}
def clusters(thresh):
    ids = list(H); parent = {i: i for i in ids}
    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for i in range(len(ids)):
        for j in range(i+1, len(ids)):
            if bin(H[ids[i]] ^ H[ids[j]]).count("1") <= thresh:
                parent[find(ids[i])] = find(ids[j])
    g = collections.defaultdict(list)
    for i in ids: g[find(i)].append(i)
    return sorted(g.values(), key=len, reverse=True)
for th in (8, 12):
    cl = clusters(th)
    print(f"dHash<={th}: tiles {len(H)} clusters {len(cl)} multi {sum(1 for c in cl if len(c)>1)} "
          f"largest {len(cl[0])} singletons {sum(1 for c in cl if len(c)==1)}")
    for c in [c for c in cl if len(c) > 1][:12]:
        print("  ", [(byid[i]["upload_date_approx"], byid[i]["title"][:52]) for i in c])
nn = [min(bin(H[a] ^ H[b]).count("1") for b in H if b != a) for a in H]
print("median nearest-neighbour Hamming", statistics.median(nn), "min", min(nn))
endof_ids = {o["video_id"] for o in endof}
pairs = sorted((bin(H[a] ^ H[b]).count("1"), a, b) for i, a in enumerate(H) for b in list(H)[i+1:]
               if a in endof_ids and b in endof_ids)
print("closest END OF tile pairs:", [(d, byid[a]["upload_date_approx"], byid[b]["upload_date_approx"]) for d, a, b in pairs[:5]])
json.dump({"endof_count": len(endof), "subjects": subjects.most_common(),
           "endof": endof, "tiles_hashed": len(H),
           "median_nn_hamming": statistics.median(nn)},
          open("cash-jordan-endof-summary.json", "w"), indent=1, ensure_ascii=False)

# updated results card with tile-formula headline
card = Image.new("RGB", (1600, 900), (14, 14, 18)); dr = ImageDraw.Draw(card)
dr.text((40, 28), "CASH JORDAN — “THE END OF ___”, measured", font=font(46, True), fill=(255, 220, 90))
dr.text((40, 90), "@CashJordan · UCrwbBzP11NhxRUCRKx_BgoQ · latest 1,000 uploads metadata · 333 tiles OCR + dHash · 2026-12-23",
        font=font(22), fill=(200, 200, 200))
lines = [
    ("Tile text “THE END OF ___”: 24 of latest 300 tiles (OCR floor) — Iran 11 · Mexico 5 · Haiti 3 · Cuba 2 · California 2 · Microsoft 1*", True),
    ("Same formula in video titles: 0 of 1,000. It lives in the thumbnail, not the title.", True),
    ("Terminal titles (IS FINISHED / COLLAPSES / JUST FELL / EXTINCT / WIPED OUT): 56 of 1,000", False),
    ("“JUST HIT … SO HARD”: 38      BEGS: 10      WARNS: 8      exact duplicate titles: 9 pairs", False),
    ("Recent 100 titles: ellipsis 99/100 · quoted phrase 46/100 · ALL-CAPS word 92/100", False),
    ("Recent 100 durations: median 20.0 min · 50/100 run 20–26 min · ~92 uploads in last ~30 days", False),
    ("dHash 333 tiles: 325 singletons, 4 near-duplicate pairs (Hamming ≤8), largest cluster 2", False),
    ("Tiles are not pixel repeats — same composition, new disaster scene each time.", False),
    ("Justin's read: generative AI out of a template. Measured here: the template.", False),
    ("Not proven by this: generation method or who/what operates the channel.", False),
]
y = 142
for ln, bold in lines:
    dr.text((40, y), ln, font=font(23 if bold else 26, bold), fill=(240, 240, 240)); y += 44
for i, o in enumerate(endof[:6]):
    im = Image.open(f"thumbs/{o['video_id']}.jpg").convert("RGB").resize((248, 140))
    card.paste(im, (40 + i*258, 600))
    dr.text((40 + i*258, 746), o["upload_date_approx"], font=font(18), fill=(255, 220, 90))
dr.text((40, 792), "*28 END OF tiles in all 333 captured incl. older terminal tiles (Iran 13 · Mexico 7 · Haiti 3 · Cuba 2 · California 2 · Microsoft 1).",
        font=font(20), fill=(180, 180, 180))
dr.text((40, 824), "Canvas + MD + metadata + helper scripts filed with this card. Dates approximate (yt-dlp).",
        font=font(20), fill=(180, 180, 180))
card.save("CASH-JORDAN-CARD.png")
print("card updated")
