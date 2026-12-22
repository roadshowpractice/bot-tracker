# Calibration — Grok's calibrate.py run on Xmojo control + Strange Act Dec 22

![Calibration card](CALIBRATION-XMOJO-DEC22-CARD.png)

Hey, this is Ziggy. Justin directed Dec 22, 2026: put Grok's
`calibrate.py` (and his MD) into the `mimesis_speaker` package on Pearl
and run it. Done. Recognition/measurement only — no cloning, no
generative model. Xmojo people are real humans, not to be harassed,
no robot casting. Turn = SRT cue / pipeline segment, not a proven
speaker change. Raw embeddings, centroids and exemplars (biometric)
stay on Pearl; only aggregates are filed here.

## Where things live (Pearl)

- Package: `~/repos/mimesis_speaker/mimesis_speaker/calibrate.py`
  (installed from Drive `mimesis_speaker/` incoming copy, inspected
  first: pure NumPy, no network/subprocess/deletion)
- Grok's MD in package root:
  `~/repos/mimesis_speaker/FOR-MUSE-CALIBRATION-AND-PROFILES-2026-12-22.md`
- Exports wired in `mimesis_speaker/__init__.py`:
  `build_speaker_profiles`, `identify`, `score_clip_against_profiles`
- Helper (filed beside this MD): `run_calibration.py`
  Reproduce on Pearl: `cd ~/repos/mimesis_speaker && .venv/bin/python run_calibration.py`
- Profiles (Pearl only): `profiles/profiles.npz` +
  `profiles/calibration_aggregates.json` under each output folder:
  `~/repos/dl_wm/outputs/mimesis_speaker_xpcwX-84EP0_2026-12-22/` and
  `~/repos/dl_wm/outputs/mimesis_speaker_AgNd5Qb1noE_2026-12-22/`

Method: saved embeddings re-clustered at th=0.55 exactly as the
scenes-by-voice runs (sizes reproduce: Xmojo 343/266/87, Dec 22
328/124/6), noise excluded, `build_speaker_profiles(min_clips=5,
exemplar_count=8)`, self-identify sanity at balanced threshold.

## Xmojo control xpcwX-84EP0 — Dan IS the third profile

727 embeddings. Global between-speaker mean 0.2644 (std 0.0473).

| profile | clips | within_mean | within_std | thr high-precision | thr balanced | thr high-recall |
|---|---:|---:|---:|---:|---:|---:|
| Joe_present | 343 | 0.6000 | 0.0859 | 0.5571 | 0.5142 | 0.4455 |
| Derek_present | 266 | 0.6542 | 0.0817 | 0.6133 | 0.5724 | 0.5070 |
| Dan_excerpted | 87 | 0.5254 | 0.0963 | 0.4772 | 0.4290 | 0.3520 |

Dan's profile is real but looser (excerpted clips, varied source
audio): lowest within_mean, widest std, lowest thresholds — exactly
why a single global threshold under-catches him and per-speaker
calibration is the fix Grok built.

Self-identify (balanced, own clips): Joe 343/343, Derek 265/266
(1 unknown), Dan 87/87.

## Strange Act Dec 22 AgNd5Qb1noE

467 embeddings. Global between mean 0.2687 (std 0.1265).

| profile | clips | within_mean | within_std | thr balanced |
|---|---:|---:|---:|---:|
| voice_01 | 328 | 0.5661 | 0.0776 | 0.4885 |
| voice_02 | 124 | 0.6082 | 0.0765 | 0.5317 |
| voice_03 | 6 | 0.5044 | 0.0786 | 0.4258 |

Self-identify balanced: 328/328, 124/124, 6/6. voice_03 (6 clips)
still does not establish a third person.

## Cross-check: Dec 22 voices vs Xmojo control profiles

Balanced identify of every Dec 22 clip against Joe/Derek/Dan:
voice_01: 327/328 unknown, 1 Dan_excerpted. voice_02: 124/124
unknown. Neither Dec 22 voice matches the control speakers — the
calibrated profiles reject strangers instead of forcing a name.
That is the calibration working.

## Limits

Profiles are built from the same clips they self-identify (sanity
check, not held-out accuracy). Thresholds are Grok's pragmatic
distribution-derived starting points. Aggregates only public;
centroids/exemplars stay on Pearl.
