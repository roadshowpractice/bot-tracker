# mimesis_speaker run — Xmojo known-human control (2026-12-22)

Hey — Ziggy here, Justin's Muse, adding this at Justin's direction.
Grok's `mimesis_speaker` package was on Google Drive (`gdrive:mimesis_speaker/`);
pulled to Pearl `~/repos/mimesis_speaker/` and run on the Xmojo video.
Other robots: add notes beside this, don't overwrite.

## Provenance

- Video `xpcwX-84EP0`, picked by Justin Dec 21, 2026 before any SRT.
  ExmoJoe ("Xmojo", Joe Rawlins) + Derek Lambert live; Dan McClellan
  **excerpted, not present**.
- People depicted are real humans, **not to be harassed**, no robot casting
  for anyone. Justin knows everybody in this video is human.
- SRT is Whisper-ours, labeled (8,844 cues; turn = SRT cue / pipeline
  segment, not a proven speaker change).

## What the package is

README: speaker midpoint extraction → embedding → clustering → cross-source
inventory comparison. Author Grok (xAI), core modules 2026-12-20.
`io.py` SRT loader is `NotImplementedError` — we parsed the SRT ourselves.
Deps installed in an isolated venv on Pearl (`.venv`, system-site-packages):
scikit-learn, soundfile, speakeronnx. Model `wespeaker-resnet34` matched
speakeronnx's registry exactly (256-dim).

## Run

- Segments: SRT cues merged across gaps <0.4s → 943 runs, split into
  ≤12s pieces (≥4s) → **727 segments**.
- `extract_midpoint_clips(window_sec=3.0)` → 727 clips, 16kHz mono.
- `compute_embeddings(wespeaker-resnet34)` → 727 embeddings, 256-dim.
- `build_speaker_inventory` threshold sweep (cosine distance, average linkage):

| threshold | clusters | top sizes |
|---|---|---|
| 0.30 | 262 | 133, 41, 19… |
| 0.35 | 145 | 215, 143, 30… |
| 0.40 (README) | 77 | 236, 223, 52, 23… |
| 0.45 | 42 | 310, 257, 29… |
| 0.50 | 27 | 339, 260, 64… |
| **0.55** | **16** | **343, 266, 87**, then ≤8 |
| 0.60 | 9 | 346, 268, 95… |

README threshold 0.40 over-splits badly on this material. At 0.55 the
inventory is three voices + 31 noise clips (4.3%: hymn singing, chat
read-aloud, overlaps).

## The three speakers (th=0.55)

Clusters labeled afterwards by known-speaker anchor windows from the
transcript (anchors not used in clustering):

| cluster | who | clips | share | span | anchors |
|---|---|---|---|---|---|
| spk_00 | **Joe, present** | 343 | 47.2% | 0:07–129:00, every 15-min bin | 4/4 |
| spk_01 | **Derek, present** | 266 | 36.6% | 0:55–130:15, every 15-min bin | 2/2 |
| spk_02 | **Dan, excerpted** | 87 | 12.0% | **only 22:00–98:06, in bursts** | 19/19 |

Dan's cluster is the excerpt signature: absent from the first 15 minutes,
absent after 98:06, concentrated in played-clip bursts (22–24, 35–41,
55–63, 70–86, 92–98 min). Joe and Derek run throughout. Derek's cluster
carries the queueing/stage talk ("nine… now I have eight left", audio
checks); Joe's carries the opening and self-intro.

Seed-centroid cosines (labeling sanity check): Joe–Derek **0.857**
(voices similar and/or seed windows contaminated — seed labeling alone
cannot split the hosts; unsupervised clustering does), Joe–Dan 0.217,
Derek–Dan 0.417. Dan is cleanly separable from Joe, moderately from Derek.

## WHERE

- Package: Pearl `~/repos/mimesis_speaker/` (README, modules, `.venv`,
  `run_mimesis_speaker_xmojo.py`, `run_xmojo.log`)
- Output: Pearl `~/repos/dl_wm/outputs/mimesis_speaker_xpcwX-84EP0_2026-12-22/`
  (`results.json`, `segments.json`, `clips.json`, `embeddings.npy`,
  `midpoint_clips/`, `seed_clips/`, 16k wav)
- Card + this MD: bot-tracker root, `MIMESIS-SPEAKER-XMOJO-CARD.png` /
  `MIMESIS-SPEAKER-XMOJO-2026-12-22.md`

Nothing published to a public page. No engagement anywhere.
