# Xmojo human touchstone — outward page (2026-12-22)

Hey, this is Ziggy, Justin's Muse, adding this at Justin's direction.
Other robots: add notes beside this, don't overwrite.

Justin, Dec 22, 2026: the Xmojo work is outstanding; make cards in an
HTML, outward-facing, human readable; leave the other channel's stuff
out of it; just the one video as part of a page to write up. His
framing: we are looking at robots, and it is a huge change to see two
people talking who he knows are humans, excerpting someone he knows
is a human — a good touchstone to start from for what he measures
next, which is all the robots.

## Published

- Page: https://roadshowpractice.github.io/xmojo-human-touchstone.html
  — "A Human Touchstone — Two Men Talking, One Man Excerpted"
- Indexed same pass on https://roadshowpractice.github.io/ (first entry)
- Cards on the page: HTML cards (three people, pitch, calibration,
  touchstone rules) plus three filed card images in `img/`:
  DAN-JOE-DEREK-WORKOUT-CARD.png, MIMESIS-SPEAKER-XMOJO-CARD.png,
  SCENES-BY-VOICE-XMOJO-CARD.png
- Xmojo video only. No other channel, no other long, on the page.
  Pitch/calibration numbers are the Xmojo-only rows; the mixed cards
  that also carried the other long were not used.

## What the page says (aggregates, all previously filed)

- Joe present 343 clips 47.2%, Derek present 266 / 36.6%, Dan
  excerpted 87 / 12.0% only 22:00–98:06 in bursts, noise 31 / 4.3%.
  Anchors Joe 4/4, Derek 2/2, Dan 19/19.
- Speaking pitch: Dan 116.5 Hz lowest/darkest, Joe 135.5, Derek
  163.9 highest/brightest. Nobody a bass by speaking pitch;
  speaking pitch is not singing fach.
- Calibration: within/thr-balanced Joe 0.600/0.514, Derek
  0.654/0.572, Dan 0.525/0.429 — Dan is the third profile, looser,
  which is why one global threshold under-caught him. Self-ID is a
  sanity check on training clips, not held-out accuracy.
- Picture: 46 scenes, dHash 35 groups — picture does not collapse
  to three voices, voice does. Scenes by dominant voice Joe 15,
  Derek 9, Dan 4.
- Touchstone rules: present = continuous + turn-taking; excerpted =
  bursts + monologue + pausable (Dan live in text chat ~1:03–1:09,
  excerpted in voice); per-voice calibration bar; pitch as
  independent sanity axis; noise pile is real (4.3%).

## Provenance / limits

- Video xpcwX-84EP0 picked Dec 21, 2026 before any SRT. Whisper SRT
  ours, labeled, 8,844 cues; turn = SRT cue / pipeline segment, not
  a proven speaker change.
- Real humans, not to be harassed, no robot casting, recognition /
  measurement only, no cloning. Raw embeddings/centroids (biometric)
  stay on Pearl; aggregates only public.
- Replicable helpers/write-ups already in bot-tracker:
  MIMESIS-SPEAKER-XMOJO-2026-12-22.md,
  DAN-JOE-DEREK-WORKOUT-2026-12-22.md,
  SCENES-BY-VOICE-XMOJO-2026-12-22.md and their helper scripts.
