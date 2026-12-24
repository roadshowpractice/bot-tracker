#!/usr/bin/env python3
"""Mimesis speaker staging for Boner 'I don't belong here' reel (45.788s).

Helper cobbled by Ziggy 2026-12-24 at Justin's direction. Replicable:
  ssh pearl
  ~/repos/mimesis_speaker/.venv/bin/python \
    ~/repos/dl_wm/outputs/mimesis_belong_here_2026-12-24/run_mimesis_belong_here.py

Method locked to prior work: WeSpeaker ResNet34 256-dim embeddings,
3.0s midpoint clips, agglomerative cosine clustering th=0.55 (Xmojo /
Strange Act / Dan threshold; no threshold shopping).
Short-reel adaptation, stated plainly: the standard scenes-by-voice
runner merges this reel's continuous SRT into ONE run -> four <=12s
segments -> 4 clips, too few to cluster (min voice = 5). So in
addition to that standard run (reported separately), speech 0-41.1s
is cut into non-overlapping 3s pieces (14 clips), one 3s midpoint
clip each. Layer by clip midpoint: film-clip narration (<24.77s),
transition (window spans the 24.77s cut), talking head (>24.77s).
Film dialogue is subtitled on-frame, not in the audio track; the
audio test is narration-over-film vs talking-head voice.
Turn = SRT cue / pipeline segment, NOT a proven speaker change.
Embeddings are biometric: embeddings.npy stays on Pearl, aggregates only.
No cloning/training; recognition/measurement only.
"""
import collections, json, math, subprocess, sys
from pathlib import Path

import numpy as np
import soundfile as sf
from sklearn.cluster import AgglomerativeClustering

HOME = Path.home()
MP4 = HOME / "repos/dl_wm/outputs/2026-12-24/facebook__1141091302283505/facebook__1141091302283505.mp4"
OUT = HOME / "repos/dl_wm/outputs/mimesis_belong_here_2026-12-24"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(HOME / "repos/mimesis_speaker"))
from mimesis_speaker import extract_midpoint_clips, compute_embeddings

SPEECH_END, CUT = 41.1, 24.77
segs, t = [], 0.0
while t < SPEECH_END:
    e = min(t + 3.0, SPEECH_END)
    mid = (t + e) / 2
    layer = "film_narration" if mid < CUT - 1.5 else (
        "talking_head" if mid > CUT + 1.5 else "transition")
    segs.append({"start": round(t, 2), "end": round(e, 2),
                 "source": "facebook__1141091302283505", "layer": layer,
                 "text": ""})
    t = e

wav = OUT / "belong_here_16k_mono.wav"
if not wav.exists():
    subprocess.run(["ffmpeg", "-y", "-i", str(MP4), "-ac", "1", "-ar", "16000",
                    "-acodec", "pcm_s16le", str(wav)],
                   check=True, capture_output=True)
clips = extract_midpoint_clips(segs, audio_path=wav, window_sec=3.0,
                               output_dir=OUT / "midpoint_clips")
embedded = compute_embeddings(clips, model_name="wespeaker-resnet34", device="cpu")
ok = [c for c in embedded if "embedding" in c]

def norm(v):
    v = np.asarray(v, dtype=float)
    return v / np.linalg.norm(v)

emb = np.stack([norm(c["embedding"]) for c in ok])
np.save(OUT / "embeddings.npy", emb)  # Pearl only, biometric
meta = [{k: v for k, v in c.items() if k not in ("embedding", "embedding_raw")}
        for c in ok]
(OUT / "clips.json").write_text(json.dumps(meta, indent=1, default=str))

labels = AgglomerativeClustering(n_clusters=None, distance_threshold=0.55,
                                 metric="cosine", linkage="average").fit_predict(emb)
sizes = collections.Counter(labels)
order = [c for c, _ in sizes.most_common()]
name = {c: f"voice_{i+1:02d}" for i, c in enumerate(order)}
voice = [name[l] for l in labels]

def cohesion(idx):
    cent = norm(emb[idx].mean(axis=0))
    return cent, float(np.mean([float(emb[j] @ cent) for j in idx]))

def pairwise(idx):
    if len(idx) < 2:
        return None
    sims = [float(emb[a] @ emb[b]) for i, a in enumerate(idx) for b in idx[i+1:]]
    return {"mean": round(float(np.mean(sims)), 3),
            "min": round(float(np.min(sims)), 3),
            "max": round(float(np.max(sims)), 3), "pairs": len(sims)}

# pitch: same autocorrelation method as measure_voice_pitch.py
def frame_f0(frame, sr):
    frame = frame - frame.mean()
    energy = float(np.dot(frame, frame))
    if energy <= 0:
        return None
    corr = np.correlate(frame, frame, mode="full")[len(frame) - 1:] / energy
    lo, hi = max(1, int(sr / 400)), min(len(corr) - 2, int(sr / 60))
    seg = corr[lo:hi + 1]
    best = float(seg.max())
    if best < 0.60:
        return None
    lag = lo + int(np.argmax(seg))
    for i in range(1, len(seg) - 1):
        if seg[i] >= 0.90 * best and seg[i] >= seg[i-1] and seg[i] >= seg[i+1]:
            lag = lo + i
            break
    a, b, c = corr[lag-1], corr[lag], corr[lag+1]
    denom = a - 2*b + c
    shift = 0.5*(a-c)/denom if denom else 0.0
    return sr / (lag + shift)

def clip_pitch(path):
    x, sr = sf.read(path, always_2d=False)
    if x.ndim > 1:
        x = x.mean(axis=1)
    x = x.astype(np.float64)
    fl, hop = int(sr*0.040), int(sr*0.010)
    starts = list(range(0, max(1, len(x)-fl+1), hop))
    rms = np.array([np.sqrt(np.mean(x[s:s+fl]**2) + 1e-12) for s in starts])
    gate = 0.15 * rms.max() if len(rms) else 0
    f0s = [f for s, r in zip(starts, rms) if r >= gate
           for f in [frame_f0(x[s:s+fl]*np.hanning(fl), sr)] if f]
    return float(np.median(f0s)) if f0s else None

pitches = [clip_pitch(c["clip_path"]) for c in ok]

def group_stats(idx):
    if not idx:
        return None
    cent, coh = cohesion(idx)
    ps = [pitches[j] for j in idx if pitches[j]]
    return {"clips": len(idx),
            "share_pct": round(100*len(idx)/len(ok), 1),
            "midpoints_sec": [round(ok[j]["midpoint"], 2) for j in idx],
            "layers": dict(collections.Counter(ok[j]["layer"] for j in idx)),
            "cohesion_mean_cosine_to_centroid": round(coh, 3),
            "pairwise_cosine": pairwise(idx),
            "pitch_median_hz": round(float(np.median(ps)), 1) if ps else None,
            "pitch_clip_medians_hz": [round(p, 1) if p else None for p in
                                      (pitches[j] for j in idx)]}, cent

clusters, cents = {}, {}
for v in [name[c] for c in order]:
    idx = [j for j, x in enumerate(voice) if x == v]
    clusters[v], cents[v] = group_stats(idx)
layers, layer_cents = {}, {}
for lay in ["film_narration", "transition", "talking_head"]:
    idx = [j for j, c in enumerate(ok) if c["layer"] == lay]
    if idx:
        layers[lay], layer_cents[lay] = group_stats(idx)

result = {
    "video": "facebook__1141091302283505", "duration_sec": 45.788,
    "speech_sec": [0, SPEECH_END], "visual_cut_sec": CUT,
    "method": "3s non-overlapping pieces, 3s midpoint clips, WeSpeaker "
              "ResNet34 256-dim, agglomerative cosine th=0.55",
    "clips": len(ok), "threshold": 0.55,
    "cluster_sizes": [sizes[c] for c in order],
    "clusters": clusters,
    "cluster_centroid_cosines": {
        f"{a} vs {b}": round(float(cents[a] @ cents[b]), 3)
        for a in cents for b in cents if a < b},
    "layers": layers,
    "layer_centroid_cosines": {
        f"{a} vs {b}": round(float(layer_cents[a] @ layer_cents[b]), 3)
        for a in layer_cents for b in layer_cents if a < b},
    "clip_table": [{"midpoint": round(c["midpoint"], 2), "layer": c["layer"],
                    "voice": voice[j],
                    "pitch_hz": round(pitches[j], 1) if pitches[j] else None}
                   for j, c in enumerate(ok)],
    "definitions": "turn=SRT cue/pipeline segment, not proven speaker change; "
                   "cohesion=mean cosine clip->own centroid; embeddings Pearl only",
}
(OUT / "mimesis_belong_here_aggregates.json").write_text(
    json.dumps(result, indent=1))
print(json.dumps(result, indent=1))
