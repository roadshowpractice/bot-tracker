#!/usr/bin/env python3
"""Cash Jordan END OF tiles: grab descriptions, normalize, word-search.

Input : cash-jordan-endof-summary.json (28 END OF tiles from tile OCR)
        cash-jordan-metadata-1000.jsonl (for 28 recent non-END-OF comparison)
Fetch : yt-dlp --skip-download --dump-single-json per video (metadata only,
        no video download, no engagement). Originals preserved exactly.
Output: cash-jordan-endof-descriptions.jsonl (originals)
        cash-jordan-nonendof-descriptions.jsonl (comparison originals)
        cash-jordan-endof-descriptions-summary.json (all word-search stats)
Reproduce: python3 cash_jordan_endof_descriptions.py [--force]
  (needs yt-dlp on PATH or YTDLP env var pointing at the binary)
Normalization (analysis copy only, originals untouched):
  hashtags counted separately, then URLs/handles/hashtags stripped;
  lowercase; curly quotes folded; punctuation/emoji removed;
  whitespace collapsed; digit-bearing tokens -> <num>;
  slot-masked variant: target/country/leader tokens -> <slot>.
"""
import concurrent.futures, json, os, re, statistics, subprocess, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
YTDLP = os.environ.get("YTDLP", "yt-dlp")
STOP = set("the a an and or of to in is are was were be been it its this that as at on for with by from not no but if then than so such into over after before about he she they we you i his her their our your my him them us me do does did have has had will would can could should may might must".split())
SLOT_WORDS = {
    "IRAN": "iran iranian iranians tehran ayatollah khamenei persian regime".split(),
    "MEXICO": "mexico mexican mexicans sheinbaum".split(),
    "HAITI": "haiti haitian haitians".split(),
    "CUBA": "cuba cuban cubans havana".split(),
    "CALIFORNIA": "california californian californians newsom".split(),
    "MICROSOFT": "microsoft".split(),
}
ALL_SLOT = {w for v in SLOT_WORDS.values() for w in v}
BOILER_PAT = re.compile(
    r"https?://|amzn\.to|epidemic sound|affiliate|journalistic report|"
    r"everything used to make this video|^\[(camera|mic|lens)\]|subscribe|"
    r"follow (me|us)|instagram|twitter|tiktok|facebook|patreon|merch|"
    r"need music|get epidemic|small affiliate commission|for purposes of commentary|"
    r"paid advertisement|compensating me|rumble wallet|kikoff|keet\.io|medicare|"
    r"askchapter|sponsoring|stablecoin|promotional funds",
    re.I)

def target_of(tile_ocr):
    t = re.sub(r"[^A-Z]", "", tile_ocr.upper())
    m = re.search(r"ENDOF([A-Z]+)", t)
    s = m.group(1) if m else "?"
    s = {"LRAN": "IRAN"}.get(s, s)
    for known in ("IRAN", "MEXICO", "HAITI", "CUBA", "CALIFORNIA", "MICROSOFT"):
        if s.startswith(known):  # OCR tails: IRANT, MEXICOBREAKINGNEWS
            return known
    return s

def fetch(vid):
    try:
        out = subprocess.run([YTDLP, "--skip-download", "--no-warnings",
                              "--dump-single-json",
                              f"https://www.youtube.com/watch?v={vid}"],
                             capture_output=True, text=True, timeout=120)
        if out.returncode != 0:
            return vid, None, (out.stderr or "yt-dlp failed").strip()[-300:]
        d = json.loads(out.stdout)
        return vid, {"description": d.get("description"),
                     "upload_date": d.get("upload_date"),
                     "title_live": d.get("title"),
                     "view_count": d.get("view_count")}, None
    except Exception as e:  # failed capture, recorded not invented
        return vid, None, str(e)[:300]

def grab(rows, cache_path, force):
    if cache_path.exists() and not force:
        cached = [json.loads(l) for l in cache_path.read_text().splitlines() if l.strip()]
        by_id = {r["video_id"]: r for r in rows}
        for rec in cached:  # refresh row-derived fields (e.g. target parsing)
            rec.update({k: by_id[rec["video_id"]][k] for k in
                        ("title", "upload_date_approx", "tile_ocr", "endof_target")
                        if rec["video_id"] in by_id})
        cache_path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in cached) + "\n")
        return cached
    stamp = datetime.now(timezone.utc).isoformat()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        got = dict((vid, (data, err)) for vid, data, err in ex.map(fetch, [r["video_id"] for r in rows]))
    out = []
    for r in rows:
        data, err = got[r["video_id"]]
        rec = dict(r, capture_timestamp_utc=stamp, fetch_ok=data is not None,
                   fetch_error=err)
        if data:
            rec.update(data)
        out.append(rec)
    cache_path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n")
    return out

def normalize(desc, target=None, slot=False):
    hashtags = [h.lower() for h in re.findall(r"#(\w+)", desc)]
    s = desc.lower().replace("’", "'").replace("‘", "'").replace("…", " ")
    s = re.sub(r"https?://\S+|www\.\S+", " ", s)
    s = re.sub(r"[@#]\w+", " ", s)
    s = re.sub(r"[^a-z0-9'\s]", " ", s)
    toks = []
    for t in s.split():
        t = t.strip("'")
        if not t:
            continue
        if any(c.isdigit() for c in t):
            t = "<num>"
        elif slot and t in ALL_SLOT:
            t = "<slot>"
        toks.append(t)
    return toks, hashtags

def body_text(desc):
    """Description minus boilerplate lines (links/affiliate/disclaimer/social)."""
    keep = [ln for ln in desc.splitlines() if ln.strip() and not BOILER_PAT.search(ln)]
    return "\n".join(keep)

def ngrams(toks, n):
    return [" ".join(toks[i:i+n]) for i in range(len(toks)-n+1)]

def phrase_table(docs, n, top=25):
    cnt, df = Counter(), Counter()
    for toks in docs:
        gs = ngrams(toks, n)
        cnt.update(gs); df.update(set(gs))
    rows = sorted(df.items(), key=lambda kv: (-kv[1], -cnt[kv[0]], kv[0]))[:top]
    return [{"phrase": p, "docs": d, "count": cnt[p]} for p, d in rows]

def stats(records, label):
    ok = [r for r in records if r.get("fetch_ok") and r.get("description") is not None]
    docs, slot_docs, body_docs, tags = [], [], [], Counter()
    for r in ok:
        toks, ht = normalize(r["description"], r.get("endof_target"))
        docs.append(toks); tags.update(ht)
        slot_docs.append(normalize(r["description"], r.get("endof_target"), slot=True)[0])
        body_docs.append(normalize(body_text(r["description"]), r.get("endof_target"))[0])
    def lens(ds):
        w = sorted(len(d) for d in ds)
        return {"min": w[0], "median": statistics.median(w), "max": w[-1],
                "mean": round(statistics.mean(w), 1)} if w else {}
    chars = sorted(len(r["description"]) for r in ok)
    uni, unidf = Counter(), Counter()
    for d in docs:
        uni.update(d); unidf.update(set(d))
    bodyuni, bodydf = Counter(), Counter()
    for d in body_docs:
        bodyuni.update(d); bodydf.update(set(d))
    # repeated original lines
    line_df, line_ex = Counter(), {}
    for r in ok:
        seen = set()
        for ln in r["description"].splitlines():
            k = ln.strip()
            if len(k) >= 12:
                seen.add(k.lower()); line_ex[k.lower()] = k
        line_df.update(seen)
    rep_lines = [{"line": line_ex[k], "docs": v} for k, v in line_df.most_common(30) if v >= 2]
    # skeleton: maximal 3-6 grams by DF threshold
    skel = {}
    for frac in (0.25, 0.5, 0.75):
        need = max(2, int(len(ok) * frac + 0.999)) if frac else 2
        cand = {}
        for n in range(3, 7):
            df = Counter()
            for d in docs:
                df.update(set(ngrams(d, n)))
            for p, v in df.items():
                if v >= need:
                    cand[p] = v
        maximal = {p: v for p, v in cand.items()
                   if not any(p != q and p in q and cand[q] >= v for q in cand)}
        skel[f">={int(frac*100)}% (docs>={need})"] = [
            {"phrase": p, "docs": v} for p, v in
            sorted(maximal.items(), key=lambda kv: (-kv[1], -len(kv[0])))[:40]]
    slot_skel = {}
    for frac in (0.5, 0.75):
        need = max(2, int(len(ok) * frac + 0.999))
        cand = {}
        for n in range(3, 7):
            df = Counter()
            for d in slot_docs:
                df.update(set(ngrams(d, n)))
            for p, v in df.items():
                if v >= need and "<slot>" in p:
                    cand[p] = v
        maximal = {p: v for p, v in cand.items()
                   if not any(p != q and p in q and cand[q] >= v for q in cand)}
        slot_skel[f">={int(frac*100)}%"] = [
            {"phrase": p, "docs": v} for p, v in
            sorted(maximal.items(), key=lambda kv: (-kv[1], -len(kv[0])))[:25]]
    boiler_docs = sum(1 for r in ok if BOILER_PAT.search(r["description"]))
    return {
        "label": label, "n_records": len(records), "n_grabbed": len(ok),
        "failed": [r["video_id"] for r in records if not r.get("fetch_ok")],
        "empty_descriptions": [r["video_id"] for r in ok if not r["description"].strip()],
        "desc_chars": {"min": chars[0], "median": statistics.median(chars),
                       "max": chars[-1]} if chars else {},
        "desc_words_normalized": lens(docs), "body_words_normalized": lens(body_docs),
        "total_tokens": sum(len(d) for d in docs), "unique_tokens": len(uni),
        "body_total_tokens": sum(len(d) for d in body_docs),
        "body_unique_tokens": len(bodyuni),
        "top_unigrams_count": [{"word": w, "count": c, "docs": unidf[w]}
                               for w, c in uni.most_common(30)],
        "top_unigrams_df": [{"word": w, "docs": d, "count": uni[w]} for w, d in
                            sorted(unidf.items(), key=lambda kv: (-kv[1], -uni[kv[0]]))[:30]],
        "top_body_content_words_df": [
            {"word": w, "docs": d, "count": bodyuni[w]} for w, d in
            sorted(bodydf.items(), key=lambda kv: (-kv[1], -bodyuni[kv[0]]))
            if w not in STOP][:30],
        "ngrams": {str(n): phrase_table(docs, n) for n in (2, 3, 4)},
        "body_ngrams": {str(n): phrase_table(body_docs, n) for n in (3, 4)},
        "slot_ngrams": {str(n): phrase_table(slot_docs, n) for n in (3, 4)},
        "repeated_lines": rep_lines,
        "hashtags": [{"tag": t, "count": c} for t, c in tags.most_common()],
        "docs_with_boilerplate": boiler_docs,
        "skeleton": skel, "slot_skeleton": slot_skel,
    }

def main():
    force = "--force" in sys.argv
    endof = json.loads((HERE / "cash-jordan-endof-summary.json").read_text())["endof"]
    rows = [{"video_id": r["video_id"], "title": r["title"],
             "upload_date_approx": r["upload_date_approx"],
             "tile_ocr": r["tile_ocr"], "endof_target": target_of(r["tile_ocr"])}
            for r in endof]
    assert len(rows) == 28, len(rows)
    recs = grab(rows, HERE / "cash-jordan-endof-descriptions.jsonl", force)
    meta = [json.loads(l) for l in (HERE / "cash-jordan-metadata-1000.jsonl").read_text().splitlines()]
    end_ids = {r["video_id"] for r in rows}
    comp_rows = [{"video_id": m["video_id"], "title": m["title"],
                  "upload_date_approx": m["upload_date_approx"],
                  "tile_ocr": None, "endof_target": None}
                 for m in meta if m["video_id"] not in end_ids][:28]
    comp = grab(comp_rows, HERE / "cash-jordan-nonendof-descriptions.jsonl", force)
    summary = {"generated_utc": datetime.now(timezone.utc).isoformat(),
               "endof": stats(recs, "END OF 28"),
               "comparison_recent_nonendof": stats(comp, "recent non-END-OF 28"),
               "targets": Counter(r["endof_target"] for r in rows)}
    # per-target body word DF (Iran/Mexico/Haiti only, small-n)
    per = {}
    for tgt in ("IRAN", "MEXICO", "HAITI"):
        sub = [r for r in recs if r["endof_target"] == tgt and r.get("fetch_ok")]
        df, cnt = Counter(), Counter()
        for r in sub:
            toks = normalize(body_text(r["description"]), tgt)[0]
            cnt.update(toks); df.update(set(toks))
        per[tgt] = {"n": len(sub),
                    "body_words_median": statistics.median(
                        [len(normalize(body_text(r["description"]), tgt)[0]) for r in sub]) if sub else None,
                    "top_content_df": [{"word": w, "docs": d} for w, d in
                                       sorted(df.items(), key=lambda kv: (-kv[1], -cnt[kv[0]]))
                                       if w not in STOP][:15]}
    summary["per_target"] = per
    (HERE / "cash-jordan-endof-descriptions-summary.json").write_text(
        json.dumps(summary, indent=1, ensure_ascii=False, default=dict) + "\n")
    print(json.dumps({k: summary[k] for k in ("targets",)}, default=dict))
    for k in ("endof", "comparison_recent_nonendof"):
        s = summary[k]
        print(k, "grabbed", s["n_grabbed"], "/", s["n_records"], "failed", s["failed"],
              "words", s["desc_words_normalized"], "body", s["body_words_normalized"],
              "boilerplate docs", s["docs_with_boilerplate"])

if __name__ == "__main__":
    main()
