#!/usr/bin/env python3
"""Voice pitch card 1600x900. Numbers read from voice_pitch.json (aggregates).

Reproduce: python3 make_voice_pitch_card.py   (beside voice_pitch.json)
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "voice_pitch.json")))
xm = data["xmojo_xpcwX-84EP0"]["voices"]
sa = data["strange_act_dec22_AgNd5Qb1noE"]["voices"]

W, H = 1600, 900
img = Image.new("RGB", (W, H), (12, 16, 28)); d = ImageDraw.Draw(img)
def font(s, b=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, s)

d.rectangle([0, 0, W, 118], fill=(28, 80, 140))
d.text((50, 18), "VOICE PROFILES — SPEAKING PITCH (F0)", font=font(50, True), fill="white")
d.text((50, 76), "Joe / Derek / Dan control + Strange Act Dec 22  •  2026-12-22  •  median clip F0, bar = p25–p75", font=font(26), fill=(200, 225, 255))

rows = [
    ("DAN excerpted", xm["Dan_excerpted"], "lowest · baritone", (255, 190, 60)),
    ("DEC22 voice_02", sa["voice_02"], "baritone", (180, 140, 255)),
    ("JOE present", xm["Joe_present"], "tenor-leaning", (80, 200, 120)),
    ("DEC22 voice_01", sa["voice_01"], "tenor-leaning", (255, 120, 160)),
    ("DEREK present", xm["Derek_present"], "highest · tenor+", (80, 170, 255)),
]
# log pitch scale 80..230 Hz mapped to x 760..1500
def X(hz): return 760 + int(740 * (math.log2(hz / 80.0) / math.log2(230.0 / 80.0)))
y = 140
for name, v, label, color in rows:
    d.rounded_rectangle([50, y, 1550, y + 96], 16, fill=(24, 32, 52), outline=color, width=4)
    d.text((78, y + 12), name, font=font(36, True), fill=color)
    d.text((78, y + 56), f"{v['f0_median_hz']:.1f} Hz  {v['f0_median_note']}   {v['n_clips']} clips   {label}", font=font(27), fill="white")
    # scale track + IQR bar + median tick
    d.rectangle([760, y + 62, 1500, y + 78], fill=(50, 60, 85))
    d.rectangle([X(v["f0_p25_hz"]), y + 58, X(v["f0_p75_hz"]), y + 82], fill=color)
    mx = X(v["f0_median_hz"]); d.rectangle([mx - 3, y + 48, mx + 3, y + 92], fill="white")
    d.text((760, y + 14), f"p25 {v['f0_p25_hz']:.0f} – p75 {v['f0_p75_hz']:.0f} Hz", font=font(24), fill=(190, 205, 230))
    y += 110

for hz in (82, 110, 131, 165, 220):
    d.line([X(hz), y + 2, X(hz), y + 14], fill=(150, 170, 200), width=2)
    d.text((X(hz) - 22, y + 16), str(hz), font=font(22), fill=(150, 170, 200))
d.text((50, y + 16), "82 bass floor E2 · 110 baritone A2 · 131 tenor C3", font=font(24, True), fill=(255, 220, 140))
y += 62
d.rounded_rectangle([50, y, 1550, y + 92], 16, fill=(20, 45, 38), outline=(80, 200, 150), width=3)
d.text((78, y + 12), "Nobody here is a bass by speaking pitch. Dan lowest, Derek highest — 5.9 semitones apart.", font=font(29, True), fill=(160, 255, 210))
d.text((78, y + 50), "Speaking F0 ≠ singing fach. Bass/baritone/tenor needs sung range + tessitura + passaggio.", font=font(27), fill="white")
d.text((50, 868), "Autocorrelation F0 on 3s midpoint clips, aggregates only. Real humans, no harassment, no casting, no cloning. Turn = SRT cue.", font=font(21), fill=(170, 185, 210))
out = os.path.join(HERE, "VOICE-PROFILES-PITCH-CARD.png")
img.save(out); print(out, img.size)
