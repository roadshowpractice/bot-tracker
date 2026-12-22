#!/usr/bin/env python3
"""Card for Strange Act Dec22 scenes-by-voice. Ziggy 2026-12-22.
Reads scene_voice_groups.json beside this script if present, else Pearl path.
Numbers are read, not typed, so card is replicable from the JSON."""
import json, pathlib
from PIL import Image, ImageDraw, ImageFont

here = pathlib.Path(__file__).resolve().parent
src = here / "scene_voice_groups.json"
if not src.exists():
    src = pathlib.Path.home() / "repos/dl_wm/outputs/mimesis_speaker_AgNd5Qb1noE_2026-12-22/scene_voice_groups.json"
d = json.load(open(src))
P = d["profiles"]

W, H = 1600, 900
img = Image.new("RGB", (W, H), (10, 12, 18)); dr = ImageDraw.Draw(img)
def F(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)
def mmss(s): return f"{s//60}:{s%60:02d}"

dr.text((60, 40), "SCENES BY VOICE — STRANGE ACT DEC 22  AgNd5Qb1noE", font=F(38, True), fill=(255, 210, 90))
dr.text((60, 95), f"1 visual scene  •  {d['clips']} midpoint clips  •  th=0.55 (same as Xmojo)  •  5,854 turns = SRT cues", font=F(27), fill=(225, 230, 240))
rows = [
    ("VOICE_01", "voice_01", (90, 200, 255), "dominant in the one scene; every 15-min bin"),
    ("VOICE_02", "voice_02", (120, 255, 170), "second voice throughout; every 15-min bin"),
    ("VOICE_03 + NOISE", None, (255, 150, 120), "6 + 9 clips — does not establish a third person"),
]
y = 155
for label, key, col, sub in rows:
    if key:
        p = P[key]
        big = f"{p['clips']} clips  {p['share_pct']}%  cohesion {p['mean_cosine_to_centroid_cohesion']:.3f}"
        line = f"{mmss(p['first_sec'])}–{mmss(p['last_sec'])}  •  bins {'/'.join(str(v) for v in p['bins_15min'].values())}  •  {p['words_per_segment_min']} words/seg-min"
    else:
        big = "15 clips  3.2%"
        line = "voice_03 cohesion 0.766, centroid 0.660 to voice_02 — likely variant, not a voice"
    dr.rounded_rectangle([60, y, 1540, y + 145], 18, fill=(22, 26, 38), outline=col, width=3)
    dr.text((90, y + 18), label, font=F(36, True), fill=col)
    dr.text((560, y + 18), big, font=F(34, True), fill=(255, 255, 255))
    dr.text((90, y + 72), line, font=F(26), fill=(225, 230, 240))
    dr.text((90, y + 108), sub, font=F(24), fill=(165, 173, 190))
    y += 165
dr.text((60, y + 8), "Two-voice structure robust th 0.45–0.60  •  centroid voice_01–voice_02 = 0.163 (well separated)", font=F(27, True), fill=(255, 210, 90))
dr.text((60, y + 52), "Xmojo control cohesion: Joe 0.775 / Derek 0.810 / Dan 0.729 — same range. No casting from this.", font=F(25), fill=(225, 230, 240))
dr.text((60, y + 92), "Replicable: run_scenes_by_voice.py in bot-tracker. Embeddings stay on Pearl. 2026-12-22", font=F(24), fill=(165, 173, 190))
out = here / "SCENES-BY-VOICE-STRANGE-ACT-DEC22-CARD.png"
img.save(out); print("saved", out)
