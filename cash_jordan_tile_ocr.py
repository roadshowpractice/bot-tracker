#!/usr/bin/env python3
"""OCR the Cash Jordan thumbnail text (the formula lives in the tiles, not titles).
Needs: pip install rapidocr-onnxruntime pillow. Run from this directory.
Writes cash-jordan-tile-ocr.jsonl and prints END OF / OVERTHROWN / COLLAPSE counts
for the latest-300 scope plus older terminal-formula tiles already captured."""
import json, os, re, collections
from rapidocr_onnxruntime import RapidOCR

rows = [json.loads(l) for l in open("cash-jordan-metadata-1000.jsonl")]
byid = {r["video_id"]: r for r in rows}
recent300 = {r["video_id"] for r in rows[:300]}
eng = RapidOCR()
out = []
for fn in sorted(os.listdir("thumbs")):
    vid = fn[:-4]
    res, _ = eng(os.path.join("thumbs", fn))
    text = " ".join(t for _, t, _ in (res or []))
    r = byid.get(vid, {})
    out.append({"video_id": vid, "upload_date_approx": r.get("upload_date_approx", ""),
                "title": r.get("title", ""), "in_recent300": vid in recent300,
                "tile_ocr": text})
with open("cash-jordan-tile-ocr.jsonl", "w") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")

def norm(s):
    return re.sub(r"[^A-Z ]", " ", s.upper())

for label, subset in [("recent300", [o for o in out if o["in_recent300"]]),
                      ("all captured", out)]:
    endof = [o for o in subset if re.search(r"END\s*OF", norm(o["tile_ocr"]))]
    over = [o for o in subset if "OVERTHROWN" in norm(o["tile_ocr"]).replace(" ", "")]
    coll = [o for o in subset if "COLLAPSE" in norm(o["tile_ocr"]).replace(" ", "")]
    print(label, "tiles", len(subset), "END OF", len(endof), "OVERTHROWN", len(over), "COLLAPSE", len(coll))
    for o in sorted(endof, key=lambda x: x["upload_date_approx"], reverse=True):
        print("  ENDOF", o["upload_date_approx"], o["video_id"], repr(o["tile_ocr"][:70]), "|", o["title"][:70])
