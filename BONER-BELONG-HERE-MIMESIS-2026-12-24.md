# Boner “I don't belong here” — midpoint grouping + mimesis speaker staging (2026-12-24)

Facebook reel 1141091302283505, Dec 23 2026 1:04 p.m. PT, 45.788s.
Companion to BONER-BELONG-HERE-ENCHILADA-2026-12-24.md (conflation verdict there).
Reference screenshots: Justin, Phone 2, Dec 24 10:06–10:07 PT.
**Turn = SRT cue / pipeline segment, not a proven speaker change** (wherever used).

## Midpoint canvas + grouping
- `BONER-BELONG-HERE-MIDPOINT-CANVAS-2026-12-24.png` (2492×5902): one midpoint
  still per SRT cue, all 49, timestamp + cue text under each, plus 3 end-card
  stills. Orange = film-clip narration, blue = talking head, grey = end card.
- `BONER-BELONG-HERE-GROUPED-CANVAS-2026-12-24.png` (2492×6888): same stills
  grouped by visual layer.
- Visual layers: film clip 0–24.77s (cues 1–27, speech to 25.04s; cues 28–29
  are crossfade frames still showing the boy), talking head 24.77–41.57s
  (cues 28–49, speech ends 41.10s), end card 41.57–45.79s (no speech).
  Scene cuts th0.20: 6.17/9.20/9.90/12.97/15.97/19.77/24.30/24.77/41.57s.
- dHash (64-bit, full frame, Hamming≤8, union-find): 8 near-duplicate groups,
  8 singletons, of 52 stills. Largest: talking-head chain of 18
  {30,31,33,35–49} — one locked-off setup, composition repeats, pixels don't.
  Film groups track shot changes: {1–5,9} man profile, {6,7,8} boy burger,
  {10–14} boy crying overlay, {16–19} boy profile, {21,22}, {24,25,26}
  necklace close-up. End card {E1,E2,E3} Hamming 0 — static card.
  Full pairs in `grouping_summary.json`. Helper: `build_midpoint_grouped_canvas.py`.

## Mimesis speaker run
Method locked to prior work (Xmojo control / Strange Act / Dan): WeSpeaker
ResNet34 256-dim embeddings, 3.0s midpoint clips, agglomerative cosine
clustering **th=0.55**, no threshold shopping. Cohesion = mean cosine of a
cluster's clips to its own centroid.
Short-reel adaptation, stated: standard scenes-by-voice runner merges the
continuous SRT into one run → 4 segments → 4 clips, below its min-voice=5
(all labelled “noise”, cohesion 0.765 — a label artifact, not a second voice).
So speech 0–41.1s was also cut into non-overlapping 3s pieces → **14 clips**.
Film dialogue is subtitled on-frame, **not in the audio track**; the audio
test is narration-over-film vs talking-head voice. There is no film-character
voice in the audio to separate.
Raw embeddings Pearl only (`~/repos/dl_wm/outputs/mimesis_belong_here_2026-12-24/`);
aggregates here. No cloning/training; measurement only.
Helper: `run_mimesis_belong_here.py`. Reproduce on Pearl:
`~/repos/mimesis_speaker/.venv/bin/python ~/repos/dl_wm/outputs/mimesis_belong_here_2026-12-24/run_mimesis_belong_here.py`

### Values
| Group | Clips | Share | Cohesion | Pairwise cosine mean (min–max) | Pitch median |
|---|---|---|---|---|---|
| voice_01 (only cluster) | 14 | 100% | 0.754 | 0.535 (0.305–0.717) | 187.4 Hz |
| film-layer narration (midpoints 1.5–22.5s) | 8 | 57.1% | 0.766 | 0.527 (0.367–0.628) | 176.0 Hz |
| transition (25.5s, spans cut) | 1 | 7.1% | — | — | 187.1 Hz |
| talking head (28.5–40.05s) | 5 | 35.7% | 0.789 | 0.529 (0.375–0.688) | 189.5 Hz |

- **One cluster at th0.55: 14/14 clips voice_01.** No second voice.
- **Film-narration vs talking-head centroid cosine: 0.869** — same voice
  across the visual cut. (Contrast: distinct voices in prior runs sat far
  lower, e.g. Strange Act Dec 22 voice centroids 0.163.)
- Pitch clip medians range 143.2–233.0 Hz (emotive delivery, small n);
  layer medians 176.0 vs 189.5 Hz — no pitch break at the cut.
- Standard runner cross-check: 4 clips, cohesion 0.765, consistent.

### What this does / doesn't show
- Shows: one continuous narration/appeal voice laid over borrowed film
  footage, then on camera — assembled piece, single audio speaker cluster.
  The boy never speaks in the audio; his “line” is narration + overlay text.
- Doesn't show: identity proof, generation/synthesis, or intent. 45.8s,
  14 clips is small; cohesion 0.754 is in the range of prior single-voice
  clusters (Dan own-channel 0.769) but clip count is far lower. Values are
  staging/measurement, not a casting call.
