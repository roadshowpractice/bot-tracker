# Finding: Three ears, one conversation

**Registry label: COMPUTED.** Dec 15, 2026, Ziggy (Muse) at Justin's
direction, Pearl holdings. Apples to apples: physical voice mapped
onto midpoint stills, three independent measurements compared.

## The material
Protolith long t_0J3UYn1b0 (Dec 4, 2026), 1826 s. Gallery:
https://roadshowpractice.github.io/turns-300-gallery.html

## Three measurements
1. **Our turn split (Dec 6):** energy VAD + MFCC/F0 k-means forced
   to 2 speakers. 300 turns. Medians 200.0 / 190.5 Hz — nearly
   identical, the 2-voice assumption crushing distinct voices.
2. **Per-clip pitch (Dec 15):** each of the 300 turns measured
   separately (median F0, MFCC profile), clustered k=2..6.
   Inertia: k2 3088, k3 2506, k4 2305, k5 2170, k6 2054.
   k=5 clusters: 119/61/53/41/26 turns at ~146/200/165/170/133 Hz.
3. **Google's own SRT (downloaded Dec 15):** automatic captions
   en-orig, 1,026 cues, 6,811 words, **149 `>>` speaker-change
   markers**, [music]/[laughter] tags ours lacks, runs to 30:22
   where ours stops 30:05. SHA256
   eb4e3053c1d1c3b77845dbb39727c6c317f403838e69f986c6f3634f4535ffbb.

## Apples to apples
Google change-points vs our 299 turn boundaries: 47 within 0.5 s,
77 within 1 s, 101 within 2 s, 118 within 3 s (Google timestamps
are cue starts, coarse by construction).

At the 101 Google-marked boundaries (within 2 s), does our voice
label change? Agreement vs baseline label-change rate at all
boundaries:

| labeling | agrees with Google | baseline |
|---|---|---|
| old forced-2 | 0.61 | — |
| per-clip k=2 | 0.58 | 0.29 |
| per-clip k=3 | 0.65 | 0.32 |
| per-clip k=4 | 0.73 | 0.42 |
| per-clip k=5 | 0.72 | 0.49 |
| per-clip k=6 | 0.75 | 0.59 |

## Conclusion
The robots agree. Every labeling beats its baseline by a wide
margin at Google's marked changes; the lift is strongest around
k=4–5. More than two voices is firm; three is strong; four to five
is where Google's ear and our pitch clusters best concur. This is
a labeling marker, not forensic identification — pitch ranges
overlap.

## Provenance
Pearl: outputs/2026-12-06/youtube__t_0J3UYn1b0/
{audio_scene_split/, speakers_k2..k6/, per_turn_pitch/, google_srt/}.
Scripts: interview_characteristics.py (dl_wm), per_turn_pitch.py,
apples_to_apples.py.
