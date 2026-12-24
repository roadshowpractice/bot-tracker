#!/usr/bin/env python3
"""Midpoint + grouped canvases, Boner 'I don't belong here' reel.
Helper by Ziggy 2026-12-24. Reproduce:
  python3 build_midpoint_grouped_canvas.py   (in this folder, mp4+srt beside)
49 SRT cues (turn = cue/pipeline segment, not proven speaker change),
one midpoint still per cue. Layer: film narration <24.77s, talking head
24.77-41.57s, end card >=41.57s (3 extra stills, no cues).
dHash 64-bit on full frame; near-duplicate groups Hamming<=8 (union-find).
Watermark footer per containment. Originals untouched.
"""
import json, re, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).parent
MP4 = BASE / "facebook__1141091302283505.mp4"
SRT = BASE / "facebook__1141091302283505.srt"
FRAMES = BASE / "midpoint_frames"; FRAMES.mkdir(exist_ok=True)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(p, s): return ImageFont.truetype(p, s)

cues = []
for b in re.split(r"\n\n+", SRT.read_text().strip()):
    m = re.search(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", b)
    g = list(map(int, m.groups()))
    s = g[0]*3600+g[1]*60+g[2]+g[3]/1000
    e = g[4]*3600+g[5]*60+g[6]+g[7]/1000
    cues.append({"n": len(cues)+1, "start": s, "end": e, "mid": (s+e)/2,
                 "text": " ".join(b.splitlines()[2:])})
for c in cues:
    c["layer"] = "film" if c["mid"] < 24.77 else "talking"
end_stills = [{"n": f"E{i+1}", "mid": t, "text": "end card (no speech)",
               "layer": "end"} for i, t in enumerate([42.5, 44.0, 45.3])]
items = cues + end_stills

for it in items:
    p = FRAMES / f"mid_{it['n']}_{it['mid']:.2f}s.jpg"
    if not p.exists():
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{it['mid']:.3f}",
                        "-i", str(MP4), "-frames:v", "1", "-q:v", "3", str(p)],
                       check=True)
    it["path"] = p

def dhash(p):
    im = Image.open(p).convert("L").resize((9, 8))
    px = list(im.getdata()); bits = 0
    for r in range(8):
        for c in range(8):
            bits = (bits << 1) | (1 if px[r*9+c] > px[r*9+c+1] else 0)
    return bits
for it in items:
    it["dhash"] = dhash(it["path"])
parent = list(range(len(items)))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
pairs = []
for i in range(len(items)):
    for j in range(i+1, len(items)):
        d = bin(items[i]["dhash"] ^ items[j]["dhash"]).count("1")
        if d <= 8:
            pairs.append([str(items[i]["n"]), str(items[j]["n"]), d])
            parent[find(i)] = find(j)
groups = {}
for i, it in enumerate(items):
    groups.setdefault(find(i), []).append(str(it["n"]))
dgroups = sorted([g for g in groups.values() if len(g) > 1],
                 key=len, reverse=True)
for it in items:
    g = groups[find(items.index(it))]
    it["dgroup"] = g if len(g) > 1 else None

COLORS = {"film": (232, 145, 58), "talking": (64, 170, 220), "end": (150, 150, 160)}
BG, FG, MUT = (18, 18, 22), (240, 240, 240), (170, 170, 180)
TW, TH, LAB = 340, 604, 86   # thumb w/h, label height
COLS = 7

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines[:3]

def tile(draw, canvas, it, x, y):
    im = Image.open(it["path"]).convert("RGB").resize((TW, TH))
    canvas.paste(im, (x, y))
    draw.rectangle([x, y, x+TW-1, y+TH-1], outline=COLORS[it["layer"]], width=5)
    tag = f"#{it['n']}  {it['mid']:.2f}s  {it['layer'].upper()}"
    if it.get("dgroup"):
        tag += f"  dHash×{len(it['dgroup'])}"
    draw.rectangle([x, y, x+TW, y+30], fill=(0, 0, 0))
    draw.text((x+8, y+5), tag, font=font(FB, 19), fill=COLORS[it["layer"]])
    ly = y + TH + 6
    for line in wrap(draw, it["text"], font(FR, 20), TW-12):
        draw.text((x+6, ly), line, font=font(FR, 20), fill=FG); ly += 25

def header(draw, W, title, sub):
    draw.text((24, 18), title, font=font(FB, 44), fill=FG)
    y = 78
    for line in sub:
        draw.text((24, y), line, font=font(FR, 25), fill=MUT); y += 34
    return y + 14

ATTR = ["Facebook reel 1141091302283505 · Dec 23 2026 1:04 p.m. PT · caption “I don't belong here.” · screenshot stats 175/3/27/1",
        "Reference screenshots: Justin, Phone 2, Dec 24 10:06–10:07 PT · on-frame credit Angel Clips | Youtube · Be The Light / tbfrescue.org",
        "Turn = SRT cue / pipeline segment, not proven speaker change · Whisper SRT ours · watermark: bot-tracker staging, do not repost bare"]

# --- midpoint canvas: all 52 in time order, 7 cols
rows = (len(items) + COLS - 1) // COLS
W = COLS*(TW+14) + 14
H = 210 + rows*(TH+LAB+14) + 60
canvas = Image.new("RGB", (W, H), BG); draw = ImageDraw.Draw(canvas)
y0 = header(draw, W, "MIDPOINT STILLS — every SRT cue (49) + end card (3)", ATTR)
for i, it in enumerate(items):
    x = 14 + (i % COLS)*(TW+14); y = y0 + (i//COLS)*(TH+LAB+14)
    tile(draw, canvas, it, x, y)
draw.text((24, H-44), "Orange = film-clip narration 0–24.77s · Blue = talking head 24.77–41.57s · Grey = end card 41.57–45.79s · dHash×N = near-duplicate group (Hamming≤8)",
          font=font(FR, 24), fill=MUT)
canvas.save(BASE / "BONER-BELONG-HERE-MIDPOINT-CANVAS-2026-12-24.png")

# --- grouped canvas: sections by layer, counts, dHash summary
sections = [("FILM-CLIP NARRATION — cues 1–27 · 0–25.04s speech · voice_01 (mimesis)",
             [c for c in cues if c["layer"] == "film"]),
            ("TALKING HEAD — cues 28–49 · 25.04–41.10s speech · voice_01 (same cluster)",
             [c for c in cues if c["layer"] == "talking"]),
            ("END CARD — 41.57–45.79s · no speech · 3 stills",
             end_stills)]
sec_h = []
for _, its in sections:
    sec_h.append(64 + ((len(its)+COLS-1)//COLS)*(TH+LAB+14))
H2 = 210 + sum(sec_h) + 150
canvas2 = Image.new("RGB", (W, H2), BG); draw2 = ImageDraw.Draw(canvas2)
y = header(draw2, W, "GROUPED — by visual layer / speaker / dHash", ATTR)
for (title, its), sh in zip(sections, sec_h):
    draw2.text((24, y+8), title, font=font(FB, 32),
               fill=COLORS[its[0]["layer"]]); y += 64
    for i, it in enumerate(its):
        x = 14 + (i % COLS)*(TW+14); yy = y + (i//COLS)*(TH+LAB+14)
        tile(draw2, canvas2, it, x, yy)
    y += sh - 64 + 10
dg = "; ".join("{" + ",".join(g) + "}" for g in dgroups) or "none"
for line in wrap(draw2, f"dHash near-duplicate groups (Hamming≤8, full frame): "
                        f"{len(dgroups)} groups — {dg}", font(FR, 25), W-48):
    draw2.text((24, y), line, font=font(FR, 25), fill=MUT); y += 34
draw2.text((24, H2-44), "Speaker: mimesis th0.55 one cluster voice_01, 14/14 clips — narration and talking head same voice cluster. Watermark: bot-tracker staging.",
           font=font(FR, 24), fill=MUT)
canvas2.save(BASE / "BONER-BELONG-HERE-GROUPED-CANVAS-2026-12-24.png")

summary = {"cues": len(cues),
           "film_cues": sum(c["layer"] == "film" for c in cues),
           "talking_cues": sum(c["layer"] == "talking" for c in cues),
           "end_stills": len(end_stills),
           "dhash_groups_le8": dgroups, "dhash_pairs_le8": pairs,
           "singletons": sum(1 for g in groups.values() if len(g) == 1)}
(BASE / "grouping_summary.json").write_text(json.dumps(summary, indent=1))
print(json.dumps(summary, indent=1))
print("canvas", canvas.size, "grouped", canvas2.size)
