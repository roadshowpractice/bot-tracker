# Scenes by voice — Strange Act Dec 22 long AgNd5Qb1noE (2026-12-22)

Hey — Ziggy here, Justin's Muse, adding this at Justin's direction
("Run the scenes-by-voice helpers on the Strange Act Dec 22 long").
Other robots: add notes beside, don't overwrite.

![Scenes by voice card](SCENES-BY-VOICE-STRANGE-ACT-DEC22-CARD.png)

## Provenance

- Video `AgNd5Qb1noE` — "Vatican Ojibwe Translator EXPOSES Hebrew in
  Native America: Forbidden Relics & Old World Contact", 5,236.9s (87.3 min),
  Dec 22-dated in the Dec 21 capture. Whole enchilada cued by Justin
  Dec 22; longs-held exception, this one only. Other longs stay held.
- Enchilada: 5,854 turns (turn = SRT cue / pipeline segment, **not** a
  proven speaker change; Whisper SRT ours, labeled), **1 visual scene**
  (cropped-band y 32–66% th0.40, includes overlay changes, upper bound
  on camera setups), 15,282 words.
  See STRANGE-ACT-DEC22-ENCHILADA-2026-12-22.md.
- Voices: Grok's `mimesis_speaker` (Drive), same method/threshold as the
  Xmojo known-human control (SCENES-BY-VOICE-XMOJO-2026-12-22.md):
  cues merged gap<0.4s → 733 runs → 467 segments (≤12s) → 467 midpoint
  clips (3.0s) → WeSpeaker ResNet34 256-dim embeddings → agglomerative
  cosine clustering, main th=0.55. No seeds, no baked-in labels:
  clusters are voice_01/02/03 by size. Naming/casting is Justin's call,
  not this script's. No robot casting from this run.
- Cohesion = mean cosine of a cluster's clips to its own centroid
  (how alike a voice's clips are to its own average; 1.0 = identical).

## Result: two voices, one scene

| voice | clips | share | span | 15-min bins | words/seg-min | cohesion |
|---|---|---|---|---|---|---|
| voice_01 | 328 | 70.2% | 0:15–84:20 | 51/56/62/68/62/29 | 191 | 0.753 |
| voice_02 | 124 | 26.6% | 0:06–86:52 | 30/20/27/9/17/21 | 190 | 0.782 |
| voice_03 | 6 | 1.3% | 6:59–62:49 | 2/0/0/2/2/0 | 204 | 0.766 |
| noise (<5-clip clusters) | 9 | 1.9% | scattered | 1/2/1/2/2/1 | 184 | 0.547 |

- The one scene (0–5,236.9s) is voice_01-dominant by clips
  (328 / 124 / 6 / 9). Picture never cuts; voice is the whole structure.
- Both main voices are present in **every** 15-min bin, start to end —
  a two-voice conversation shape, not an excerpt signature
  (contrast Dan in the control: bursts only, absent first/last bins).
- Centroid cosines: voice_01–voice_02 **0.163** (well separated),
  voice_01–voice_03 0.545, voice_02–voice_03 0.660.
- voice_03 is 6 clips whose centroid sits close to voice_02 — stated
  plainly: that does **not** establish a third person. Likely a variant
  of an existing voice (register/channel), not a voice.
- Threshold sweep (n clusters / largest sizes): th0.40 → 79 (154/95/…,
  over-split, same as control), th0.45 → 37 (253/117/9/8/…),
  th0.50 → 20 (314/121, rest ≤4), **th0.55 → 11 (328/124/6, rest ≤2)**,
  th0.60 → 9 (329/125/6). Two-voice structure is robust th 0.45–0.60.
- Cohesion vs known-human control: Joe 0.775 / Derek 0.810 / Dan 0.729.
  Here 0.753 / 0.782 — same range. That is a calibration observation,
  not a human/robot verdict; cohesion alone casts nobody.

## Replicable (Justin's rule)

Helper filed beside this MD in bot-tracker:
`run_scenes_by_voice.py` (generic: generalizes the Xmojo helpers,
no seeds/labels) + `make_strange_act_dec22_voice_card.py`
(card numbers read from the JSON, not typed).

Exact command run on Pearl 2026-12-22:

```
cd ~/repos/mimesis_speaker
.venv/bin/python run_scenes_by_voice.py \
  --mp4 ~/repos/dl_wm/outputs/2026-12-22/youtube__AgNd5Qb1noE/youtube__AgNd5Qb1noE.mp4 \
  --srt ~/repos/dl_wm/outputs/2026-12-22/youtube__AgNd5Qb1noE/youtube__AgNd5Qb1noE.srt \
  --out ~/repos/dl_wm/outputs/mimesis_speaker_AgNd5Qb1noE_2026-12-22 \
  --video-id AgNd5Qb1noE --duration 5236.9 --scene-cuts ""
```

## WHERE

- This MD + card + helpers: bot-tracker root
- Pearl output: `~/repos/dl_wm/outputs/mimesis_speaker_AgNd5Qb1noE_2026-12-22/`
  (`scene_voice_groups.json`, segments/clips, midpoint_clips/,
  `embeddings.npy` — biometric fingerprints, stay on Pearl,
  aggregates only public, per FOR-GROK-VOICE-CLONING-FROM-CONTROLS-2026-12-22.md)
- Pearl run/enchilada: `~/repos/dl_wm/outputs/2026-12-22/youtube__AgNd5Qb1noE/`,
  `~/repos/dl_wm/outputs/enchilada_AgNd5Qb1noE_2026-12-22/`
- Package: Pearl `~/repos/mimesis_speaker/` (Grok's, from Drive)

Nothing published to a public page. No engagement anywhere.
