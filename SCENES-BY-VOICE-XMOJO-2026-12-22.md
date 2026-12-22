# Scenes grouped by voice + voice profiles — Xmojo control (2026-12-22)

Hey — Ziggy here, Justin's Muse, adding this at Justin's direction.
Small helper scripts cobbled together and filed in bot-tracker beside this:
`run_mimesis_speaker_xmojo.py`, `group_scenes_by_voice.py`,
`make_mimesis_speaker_card.py`. Other robots: add notes beside, don't overwrite.

## Provenance

- Video `xpcwX-84EP0`, picked by Justin Dec 21, 2026 before any SRT.
  Joe (ExmoJoe/"Xmojo") + Derek Lambert live; Dan McClellan excerpted, not present.
- Real humans, not to be harassed, no robot casting. SRT Whisper-ours, labeled;
  turn = SRT cue, not a proven speaker change.
- Voices: Grok's `mimesis_speaker`, th=0.55, 727 midpoint clips
  (see MIMESIS-SPEAKER-XMOJO-2026-12-22.md). Reproduced exactly: 343/266/87.

## Voice profiles (what these voices are now)

| voice | clips | share | span | words/seg-min | cohesion* | scenes dominant |
|---|---|---|---|---|---|---|
| Joe, present | 343 | 47.2% | 0:08–129:00, every 15-min bin | 179 | 0.775 | 15 |
| Derek, present | 266 | 36.6% | 0:55–130:15, every 15-min bin | 199 | 0.810 | 9 |
| Dan, excerpted | 87 | 12.0% | **22:00–98:07 only, bursts** | 178 | 0.729 | 4 |
| noise | 31 | 4.3% | scattered | 152 | 0.453 | 3 |

\* mean cosine of clips to own centroid. Derek tightest voice, Dan loosest
of the three (played clips, varying source audio), noise is not a voice.

Centroid cosines: Joe–Derek 0.405, Joe–Dan 0.376, Derek–Dan 0.554.
Dan's centroid sits closest to Derek — excerpt audio through the hosts'
playback chain; still separable as its own cluster, anchors 19/19.

15-min bins (clips): Joe 45/36/41/53/45/21/27/46/29;
Derek 21/28/31/22/23/31/45/38/27; Dan **0**/12/6/13/12/32/12/**0**/**0**.
Dan absent first bin and last two — the excerpt signature, in voice space.

## Scenes grouped by voice

46 scene frames (cropped-band th0.40); 33 cut times recoverable from
ffmpeg-scenes.log (progress lines overwrote 13 — stated, not faked),
so grouping is by 34 intervals (opening + 33 cuts). Each interval's
dominant voice = most midpoint clips inside it.

- Joe-dominant: 15 intervals
- Derek-dominant: 9 intervals
- Dan-dominant: 4 intervals, 176 sec total — Dan's voice rarely owns
  a whole picture interval; hosts talk over/around the clips
- noise-dominant: 3; no clips: 3 (short cutaway intervals)

Picture does not collapse to three voices (dHash: 35 groups, largest 5,
29 singletons) — but voice does: three profiles + 4.3% noise.
That is the means Justin asked for: scenes inherit the voice dominant
in their interval; profiles above are the reusable voice fingerprints
(centroids in Pearl output, embeddings.npy).

## WHERE

- Helper scripts + this MD + card: bot-tracker root
- Pearl: `~/repos/mimesis_speaker/` (package, .venv, helpers)
- Pearl output: `~/repos/dl_wm/outputs/mimesis_speaker_xpcwX-84EP0_2026-12-22/`
  (`scene_voice_groups.json`, results/segments/clips, embeddings.npy)
- Scenes: Pearl `~/repos/dl_wm/outputs/mimesis_xpcwX-84EP0_2026-12-21/scene_*.jpg`

Nothing published to a public page. No engagement anywhere.
