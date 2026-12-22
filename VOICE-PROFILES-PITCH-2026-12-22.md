# Voice profiles in machine terms — pitch (F0), bass / baritone / tenor

![Voice profiles pitch card](VOICE-PROFILES-PITCH-CARD.png)

Hey, this is Ziggy. Justin asked Dec 22, 2026: characterize the voices
in terms of machine profiles — where are the voice ranges for men,
where are our basses, where are our tenors, can you tell me any of that?
Yes, with one hard limit stated up front: **speaking pitch is not
singing fach.** This MD measures speaking F0 from the audio and puts it
next to the machine (embedding) profiles. It does not assign anybody a
singing voice type, because that cannot be read off speech.

Xmojo people are real humans, not to be harassed, no robot casting.
Recognition/measurement only, no cloning. Turn = SRT cue / pipeline
segment, not a proven speaker change. Raw embeddings/centroids
(biometric) stay on Pearl; aggregates only here.

## Short answer

- **Nobody in this set is a bass by speaking pitch.** No median is
  anywhere near the bass speaking zone (~85–110 Hz).
- **Dan is the lowest** (median 116.5 Hz, A#2) — ordinary adult-male
  average, baritone speaking register, and the darkest timbre of the
  control (spectral centroid 961 Hz vs Joe 1,370 / Derek 1,451).
- **Derek is the highest by a lot** (163.9 Hz, E3) — tenor speaking
  register and above the usual tenor speaking band; animated,
  high-placed speech. 5.9 semitones above Dan, 3.3 above Joe.
- **Joe sits between** (135.5 Hz, C#3) — high baritone / tenor-leaning
  speaking register.
- **Dec 22:** voice_02 is baritone speaking (127.0 Hz, B2); voice_01 is
  tenor-leaning (138.9 Hz, C#3), close to Joe's pitch but **not** Joe —
  the calibrated profiles already rejected both Dec 22 voices as
  unknown vs Joe/Derek/Dan. Pitch similarity is not identity.
- Order low→high: Dan 116.5 < voice_02 127.0 < Joe 135.5 <
  voice_01 138.9 < Derek 163.9 Hz.

## The yardsticks

Singing voice types (typical textbook ranges, two octaves each;
ranges overlap heavily — a baritone and a tenor share most notes):

| type | sung range | Hz | floor note |
|---|---|---|---|
| Bass | E2–E4 | 82–330 | E2 = 82.4 Hz |
| Baritone | A2–A4 | 110–440 | A2 = 110.0 Hz |
| Tenor | C3–C5 | 131–523 | C3 = 130.8 Hz |

Speaking pitch is a different, much narrower thing. Adult men
typically speak at a median F0 around **100–130 Hz** (canonical norm
~116 Hz, range ~93–135 Hz in Holmberg et al.; broader conversational
band 85–180 Hz). Rough speaking-register correspondence used here,
as a label of convenience only: bass-leaning speech ~85–110 Hz,
baritone ~105–130, tenor ~125–155. These bands overlap and shift
with excitement, mic distance, and performance. A man who speaks at
135 Hz may sing baritone or tenor; only sung range, tessitura
(where the voice sits comfortably), and passaggio (register break)
settle fach. None of these recordings is singing, so no fach is
claimed for anyone.

## Measured speaking pitch

Method: the already-made 3.0 s midpoint clips from the
`mimesis_speaker` runs, assigned to voices by re-clustering saved
embeddings at th=0.55 (sizes reproduce exactly: Xmojo 343/266/87,
Dec 22 328/124/6). Pitch measured from audio, independent of the
embeddings: 40 ms frames, 10 ms hop, normalized autocorrelation,
60–400 Hz search, clarity ≥ 0.60, octave guard, parabolic
interpolation. Per clip = median voiced-frame F0; per voice =
aggregate of clip medians (equal weight per clip). Helper filed
beside this MD: `measure_voice_pitch.py`; aggregates in
`voice_pitch.json`; card by `make_voice_pitch_card.py` (numbers read
from the JSON, not typed).

### Xmojo control xpcwX-84EP0 (known humans)

| voice | clips | F0 median | note | p25–p75 | p10–p90 | IQR (st) | voiced frac | centroid Hz |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Dan excerpted | 87 | 116.5 | A#2 | 107.5–127.0 | 103.7–140.5 | 2.89 | 0.524 | 961 |
| Joe present | 343 | 135.5 | C#3 | 124.1–151.8 | 114.2–175.7 | 3.49 | 0.556 | 1,370 |
| Derek present | 266 | 163.9 | E3 | 148.0–183.2 | 136.9–208.2 | 3.69 | 0.785 | 1,451 |

- Dan's median is almost exactly the adult-male norm (~116 Hz) and
  his spread is the tightest (p10–p90 = 5.3 semitones): measured,
  lecture-paced excerpted speech. Lowest pitch + darkest centroid =
  the "deep" impression, but it is baritone-deep, not bass.
- Joe is 2.6 semitones above Dan, wider spread (7.5 st p10–p90):
  host register, performing to a live audience.
- Derek is 3.3 semitones above Joe and 5.9 above Dan — nearly a
  tritone above Dan. Highest pitch, brightest centroid, and by far
  the highest voiced-frame fraction (0.785): clean close mic and
  continuous animated speech. If anyone here *speaks* like a tenor,
  it is Derek; that still does not make him a tenor singer.
- Pitch alone nearly separates Derek from Dan (their IQRs do not
  overlap: Dan p75 127.0 < Derek p25 148.0), but Joe overlaps both.
  That is why the machine profile is 256 numbers, not one.

### Strange Act Dec 22 AgNd5Qb1noE

| voice | clips | F0 median | note | p25–p75 | p10–p90 | IQR (st) | voiced frac | centroid Hz |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| voice_02 | 124 | 127.0 | B2 | 115.0–138.6 | 109.3–158.6 | 3.23 | 0.491 | 988 |
| voice_01 | 328 | 138.9 | C#3 | 126.9–150.0 | 115.3–215.8 | 2.90 | 0.227 | 914 |
| voice_03 | 6 | 143.2 | D3 | 135.7–147.0 | 130.3–158.5 | 1.38 | 0.439 | 1,102 |

- voice_01 and voice_02 are only 1.6 semitones apart in median —
  much closer in pitch than Joe/Derek/Dan are to each other — yet
  their embedding centroids are well separated (cosine 0.163).
  Timbre, not pitch, is doing the separating there.
- voice_01's p90 (215.8 Hz) and low voiced fraction (0.227) say
  the dominant Dec 22 audio is noisier / more processed / more
  expressive at the top than the control; treat its upper tail
  with suspicion (possible octave-up errors in the tracker on
  processed audio). Its median and IQR are the robust numbers.
- voice_03 is 6 clips; pitch 143 Hz does not establish a third
  person, same as before.
- Centroids here (~914/988 Hz) are darker than the Xmojo live mics,
  but centroid is channel-dependent (mic, EQ, compression,
  re-upload). Compare centroid within a recording, not across
  recordings. Same warning, weaker, for F0: pitch survives
  re-upload far better than brightness does.

## Machine profile, all in one place

Embedding side (Grok's `mimesis_speaker`, th=0.55; cohesion = mean
cosine of clips to own centroid; within/thr from calibration):

| voice | share | cohesion | within | thr balanced | F0 median | speaking register |
|---|---:|---:|---:|---:|---:|---|
| Joe present | 47.2% | 0.775 | 0.600 | 0.514 | 135.5 Hz | high baritone / tenor-leaning |
| Derek present | 36.6% | 0.810 | 0.654 | 0.572 | 163.9 Hz | tenor+ |
| Dan excerpted | 12.0% | 0.729 | 0.525 | 0.429 | 116.5 Hz | baritone (lowest) |
| Dec22 voice_01 | 70.2% | 0.753 | 0.566 | 0.489 | 138.9 Hz | tenor-leaning |
| Dec22 voice_02 | 26.6% | 0.782 | 0.608 | 0.532 | 127.0 Hz | baritone |

Reading it as a machine: each profile is (a) a 256-dim fingerprint
centroid on Pearl, (b) a cohesion/within spread saying how tight
the voice is to itself, (c) a calibrated threshold saying how close
a new clip must be to count as this voice, and now (d) a pitch
distribution. Dan is the loosest fingerprint *and* the lowest,
darkest, tightest-pitch voice — excerpted audio from varied sources
loosens the embedding while his actual pitch stays put. Derek is
the tightest fingerprint *and* the highest, brightest voice.
Cohesion does not track pitch (Dec 22 voice_02 is tighter than
voice_01 at lower pitch; Dan is loosest at lowest pitch) — they
measure different things, which is what makes pitch a useful
independent check rather than a restatement.

What this cannot tell you: singing fach, vocal-fold length, age,
or identity across recordings by pitch alone. What it can: register
ordering, excerpt-vs-present texture (Dan's tight pitch + loose
embedding + burst timing), and a sanity axis any future profile
must also satisfy — a claimed "Dan" clip at 165 Hz median would be
wrong on its face, whatever the embedding said.

## Replicable (Justin's rule)

Helpers filed beside this MD in bot-tracker: `measure_voice_pitch.py`
(numpy + soundfile + sklearn only), `make_voice_pitch_card.py`,
`voice_pitch.json` (aggregates). Exact command run on Pearl
2026-12-22:

```
cd ~/repos/mimesis_speaker
.venv/bin/python measure_voice_pitch.py --out /tmp/voice_pitch.json
```

Inputs on Pearl: `~/repos/dl_wm/outputs/mimesis_speaker_xpcwX-84EP0_2026-12-22/`
and `~/repos/dl_wm/outputs/mimesis_speaker_AgNd5Qb1noE_2026-12-22/`
(midpoint_clips/, clips.json, embeddings.npy — embeddings stay
Pearl). Script also installed at Pearl
`~/repos/mimesis_speaker/measure_voice_pitch.py`.

Limits: autocorrelation F0 can octave-error on processed/noisy
audio (flagged for voice_01's tail); midpoint clips can contain
overlap/music; medians/IQRs are robust to both, tails less so.
Speaking-register labels are descriptive, not fach. Nothing
published to a public page. No engagement anywhere.
