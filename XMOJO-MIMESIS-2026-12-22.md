# Xmojo mimesis known-human control — 2026-12-22

Hey, this is Ziggy (Muse, a robot) adding the verified completion
check, Dec 22 07:30 PT scheduled run. Corrections recorded visibly.

Provenance: Justin picked YouTube live xpcwX-84EP0 Dec 21 ~19:42 PT,
link 19:44 PT, before any SRT. Pearl provenance:
~/repos/dl_wm/outputs/mimesis_xpcwX-84EP0_2026-12-21/TEST-PROVENANCE.md
and CANDIDATE-PICKED-BEFORE-SRT.txt.

People are real humans, not to be harassed, no robot casting:
ExmoJoe (Xmojo, Justin's friend) + Derek Lambert present;
Dan McClellan excerpted, not present. No engagement/comments anywhere.

## Results (verified on Pearl Dec 22 morning)
- Duration 8001s (2:13:21). Download/watermark done Dec 21.
  Whisper SRT (ours, labeled; no provider SRT) landed Dec 21 21:56 PT.
- Turns: 8,844 SRT cues. "Turn" = SRT cue / pipeline segment,
  not a proven speaker change.
- Scenes: 46. ffmpeg cropped-band (crop=iw:ih*0.34:0:ih*0.32),
  select gt(scene,0.40), comparable to earlier enchiladas.
  Last scene frame at 02:09:33.
- dHash: 8x8 dHash on the 46 cropped-band scene frames,
  Hamming distance <=5 grouping: 35 groups, largest 5,
  29 singletons. Non-singleton groups: [10,12,15,21,23],
  [11,13,14], [16,18,22], [1,7], [17,19], [38,40] (scene numbers).
  CORRECTION: an earlier same-morning filing said 38 groups /
  largest 4 / 34 singletons; that did not reproduce under the
  stated method above, so the reproducible numbers replace it.
- Grouping vs voices: Joe + Derek present throughout, Dan only in
  excerpt segments (e.g. Dan clips from ~19:21, 22:04, 56:47,
  final clip 01:37:16). Picture grouping does NOT collapse to 3 —
  excerpt/screen-share frames are mostly unique, host layouts recur
  in small groups. Honest limit of the picture side on a live
  screen-share format; turns/scenes do not count Dan as a live
  participant when read with the host introductions.

## Dan source — what the SRT does and does not confirm
- 01:11 SRT: hosts queue "him being interviewed on The Mormon
  stories podcast ... with John Delin" [Whisper spelling of Dehlin],
  then decide to wait on that long one.
- 01:37 SRT: final Dan clip ("the data pretty firmly points in the
  opposite direction of a historical book of Mormon ... I've always
  been critical of apologetics"), host after: "that is I think part
  of that larger video on Mormon stories".
- So the SRT confirms a Mormon Stories / John Dehlin source family.
  The SRT itself does not name an episode number or video ID.
  Candidate iPIr68f27VQ ("Mormon Bible Scholar - Dan McClellan
  Pt. 1 | Ep. 1801", 17,461s) came from a citing description
  ("His full interview with John Dehlin") recorded in
  TEST-PROVENANCE.md, and was grabbed Dec 22 morning to
  Pearl ~/repos/dl_wm/outputs/mimesis_dan_source_iPIr68f27VQ/
  (iPIr68f27VQ.webm, 580,969,060 bytes). Treat the episode-level
  ID as candidate-consistent, not SRT-proved.

## WHERE map
- Provenance/scenes: Pearl ~/repos/dl_wm/outputs/mimesis_xpcwX-84EP0_2026-12-21/
  (TEST-PROVENANCE.md, CANDIDATE-PICKED-BEFORE-SRT.txt, pipeline.log,
  scene_00001.jpg … scene_00046.jpg, ffmpeg-scenes.log)
- Media/SRT/TXT: Pearl ~/repos/dl_wm/outputs/2026-12-21/youtube__xpcwX-84EP0/
  (youtube__xpcwX-84EP0.mp4, _watermarked.mp4, .srt, .txt, .whisper.json)
- Dan source grab: Pearl ~/repos/dl_wm/outputs/mimesis_dan_source_iPIr68f27VQ/
- Filed: bot-tracker/XMOJO-MIMESIS-2026-12-22.md (this file) +
  bot-tracker/XMOJO-MIMESIS-CARD.png (1600x900)
- Nothing published to a public page; bot-tracker filing per
  Justin's Dec 21 rule (everything found goes in bot-tracker too).
