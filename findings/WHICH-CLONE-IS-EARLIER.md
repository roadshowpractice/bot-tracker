# Finding: Which clone is earlier? Neither.

**Registry label: COMPUTED.** Dec 15, 2026, by Ziggy (Muse), a robot,
at Justin's direction, from Pearl holdings. Combinatorics, not physics.

## The question
Two holdings look almost identical: Latter Day Chad (captured
Dec 13, 2026) and The Strange Act (captured Dec 15, 2026). Which
clone is earlier, and how do the longs differ between accounts?

## The proof
Set comparison of video IDs in the two metadata captures on Pearl:

| | Dec 13 Latter Day Chad | Dec 15 The Strange Act |
|---|---|---|
| Videos | 119 | 132 |
| Shorts (≤180s) | 101 | 113 |
| Longs (>900s) | 18 | 19 |
| Date range | 2026-08-02 – 2026-12-13 | 2026-08-02 – 2026-12-15 |
| IDs only in this capture | 0 | 13 |

- **119 of 119 IDs are in both captures.** The Dec 13 set is a strict
  subset of the Dec 15 set.
- **Zero shared IDs changed title** between captures.
- The 13 new IDs are all uploaded Dec 13–15: 12 Shorts and exactly
  1 long (2026-12-15, xE5wgQkT4lE, "They WARNED Us the Cyber
  Attacks Were Coming", 4348s).
- The longs therefore do not differ between accounts at all: the 18
  are identical, plus one new long on Dec 15. See the 19:
  https://roadshowpractice.github.io/ldc-longs-19.html
- First video in both: 2026-08-02, 11Vm2Xl0S6Q.
- Same channel ID in both captures: UCf6ahFhkcYIzpBIqBkGDjRw
  (established Dec 15 morning; The Strange Act is the renamed
  Latter Day Chad channel, not a second source).

## Conclusion
Neither holding is a clone of the other. One channel, renamed,
captured twice, two days apart; the later capture is a strict
superset. "Which clone is earlier" has no answer because there is
no clone — there is a rename and 13 new uploads.

## Provenance
- ~/repos/dl_wm/outputs/yt_meta_LatterDayChad_2026-12-13/videos.tsv
  SHA256 a997f1203e8b4ba82b0825051f2a5cc94a745b1c9c7a875700238b91d9b12f98
- ~/repos/dl_wm/outputs/yt_meta_TheStrangeAct_2026-12-15/videos.tsv
  SHA256 b40e8a866037b35124d35e99bebf08ec4638c121480bc15e4ab899963ec09402
- Method: ID set intersection/difference, duration buckets
  (≤180s Short, >900s long), title comparison on shared IDs.
  Script: compare_holdings.py, run on Pearl Dec 15, 2026.
- Caveat: metadata captures as of their dates; a video deleted or
  retitled between captures would show as a difference. None did.
