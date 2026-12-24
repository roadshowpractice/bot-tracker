# Boner “I don't belong here” reel — whole enchilada + screenshot canvas (2026-12-24)

**Repost verdict first: (b) assembled fundraising re-upload under Boner's account — not (a) a native Facebook share/repost, not (c) wholly original.** Evidence: own caption, “Original audio” label, talking-head segment + Be The Light end card edited around borrowed film footage credited on-frame “Video clip from Angel Clips | Youtube”; no shared-from attribution. Instagram twin same minute; foundation account posted a version a day earlier (below).

## Post identified
- Facebook reel 1141091302283505, post_id 1748223030008173, https://www.facebook.com/reel/1141091302283505/
- Account officialtimballard (identifier), posted **2026-12-23 13:04:11 PT** (21:04:11 UTC), public.
- Caption opens “I don't belong here.” / “Four words from a five-year-old boy that I've never forgotten.” Then Christmas appeal: every child belongs somewhere safe; donate at tbfrescue.org/BeTheLight or foundation bio link; share with someone who saw *Sound of Freedom*; hashtags incl. #BeTheLight #SoundOfFreedom. (Caption paraphrased beyond opening lines.)
- Screenshot stats (Justin, Phone 2, Dec 24 10:06–10:07 PT): 175 likes / 3 comments / 27 shares / 1 save.
- Connector read Dec 24 12:36 PT: 183 reactions (152 Like, 28 Love, 3 Sad), 3 comments. Shares/saves not returned by connector.
- IG twin @timballard89 DhTjJymo26I, 2026-12-23 13:04:05 PT, same caption opening, collaborators [] in scrape. Search index: 670 likes.
- Earlier foundation version @tbfrescue DhQeWD9Ny6C posted 2026-12-22 (search index, 470 likes / 23 comments); summary describes longer/different cut (operations thank-you + film clips). Not downloaded this pass; exact byte/cut identity with Dec 23 version **not** claimed.
- X cross-post: none found in searches this pass (absence in search ≠ proof none).

## Held or new? Scrape-miss explanation
Not a Dec 24 post and not missed as a post. Today's scrape correctly topped at Dec 23 13:40 DhTm6oXIJ78; this reel is Dec 23 13:04, i.e. older than newest. IG metadata was already held in `ig_posts_timballard89_2026-12-23.jsonl` (DhTjJymo26I, caption opening) but media was not downloaded/enchilada'd — metadata-only in that pass. Justin's Dec 24 screenshot resurfaced it. Media now held.

## Enchilada numbers
- Duration 45.788s, 1080×1920 vertical, 30fps, 3,160,489 bytes, mp4 sha256 `293e21f265e1e658aefc30fc5bd78d571a58173fa8b936a10bcbc271270557d8`
- Pearl: `~/repos/dl_wm/outputs/2026-12-24/facebook__1141091302283505/` (mp4, info.json, watermarked mp4 3,761,941 B, SRT/TXT ours, whisper.json, manifest)
- Whisper base, ours, labeled; no provider captions used: 49 SRT cues. **Turn = SRT cue / pipeline segment, not a proven speaker change.** Narration is one voice throughout per listening-equivalent transcript; film dialogue is subtitled on-frame, not in audio track (audio is narration + appeal).
- Scenes: cropped-band th0.40 = 1 (detector misses letterboxed cuts); th0.20 = 10 scenes, cuts 6.17/9.20/9.90/12.97/15.97/19.77/24.30/24.77/41.57s; full-frame th0.40 = 1. Scenes include overlay changes; upper bound on setups.
- Structure by stills: 0–~25s film diner clip with narration overlays; ~25–41.6s talking head; ~41.6–45.8s end card “EVERY CHILD BELONGS SOMEWHERE SAFE… Donate today. Choose Rescue Operations. tbfrescue.org/BeTheLight”.
- Glitch catalogue observed: black intervals none (blackdetect ≥0.2s), freeze none (≥1s), silence none (>0.7s at −45dB). Letterboxed film band inside vertical frame, blurred fill above/below; burned yellow film subtitles + white narration captions coexist. Whisper renders “started crying” once as “hard crying” and URL garbled — transcription errors, labeled ours.
- Thesis separated: assembled-from-pieces is shown by credits/structure (borrowed clip + talking head + end card). No generated-footage claim; film footage matches known film scene (below). Assembled ≠ generated.

## Source layer
- Film clip: *Sound of Freedom* (2023) Miguel diner/burger scene. Transcript match: boy turns eight in July; “I've got a son just your age. His name's Kalen. And I'm Tim…” then necklace “It has your name on it / My sister gave it to me.” https://transcripts.foreverdreaming.org/viewtopic.php?t=166674
- **“Kalen” is Tim's son in dialogue, not the boy.** Boy is Miguel Aguilar, 8 in scene; necklace is sister Rocío's Saint Timothy necklace, given to Tim to return to her. Cast lists Jerónimo Barón as Kalen (son). https://www.metacritic.com/movie/sound-of-freedom/credits/
- Angel Clips exact YouTube upload **not pinned** this pass. Candidate official clip “Sound of Freedom (2023) - The Story of Miguel | Official 4K Clip” https://www.youtube.com/watch?v=GW0il25Ldgs — title/channel match the credit family, but frame-identity with reel clip not verified; do not claim exact source upload.
- Be The Light: Christmas fundraising page, categories rescue operations / after-care centres / orphanage support / medical & surgical care / greatest needs. https://tbfrescue.org/be-the-light/ Site footer (search index): foundation DBA of Red Rock Foundation Inc, EIN 99-1999715. Donate page: monthly/once/check to Lehi UT PO Box; third-party processors. https://tbfrescue.org/donate-today/ Registration claims as shown only; no independent registry audit this pass.

## Claim check — Justin corrected claim
Justin: movie presence uncertain; central claim narrated encounter cannot be Boner's historical story with this boy; nearest tracking account Buchanan, Boner never in same room; Caviezel improvised in “this scene… the first one.”

### 1. In film? YES for visuals, NO for narration
Visuals/dialogue subtitles are the Miguel scene (above). Narration elements — five-year-old, jumped into arms, “I don't belong here,” mutual crying, necklace gift as commissioning moment — are **not** film dialogue in transcript/stills. Reel braids film Miguel (8, burger, sister's necklace) with a different five-year-old origin story.

### 2. Historical encounter as narrated? Unsupported; record contradicts key mechanics
Nearest account: Earl Venton Buchanan (court caption spelling; some secondary sources “Benton”), stopped Calexico Port of Entry **July 3, 2006** with a 5-year-old boy from Banning; no documentation for child, van searched, videotape found. Contemporary newspaper summaries via ProQuest index. Federal case 06-cr-01612 (S.D. Cal.). https://www.govinfo.gov/app/details/USCOURTS-casd-3_06-cr-01612/USCOURTS-casd-3_06-cr-01612-0
Independent/investigative reporting (American Crime Journal via Looper; Red Pilled America court-doc review): Boner was **not present at the stop/arrest**, arrived later (~1 hour per sworn-statement summary), was sent regarding tape; boy was California/Banning, family-known to Buchanan (grandmother confirmed travel), not kidnapped from Mexico as infant; sister was home, not trafficked/separated; necklace/dog-tag moment and interview as later told absent from court/ICE reports; Boner's own report said he did not interview boy in that manner. https://www.looper.com/1344835/everything-sound-of-freedom-gets-wrong-true-story/ · https://americancrimejournal.com/o-u-r-quietly-exposes-tim-ballards-big-lie/
Element comparison:
| Element | Reel narration/caption | Film scene | Buchanan record/reporting |
|---|---|---|---|
| Age | five | Miguel 8 | boy 5 |
| Setting/food | implied rescue encounter; burger visuals | diner burger | border stop/van; no burger/diner |
| Dialogue | “I don't belong here” | age/Kalen/Timoteo/necklace lines | no such line in reports |
| Necklace | boy gives to Boner, changed everything | Rocío's St Timothy necklace via Miguel, to return | absent from court/ICE reports |
| Rescue sequence | jumped into arms, crying | after Buchanan/Backman arrest in fiction | officers stopped/searched; Boner later |
| Sister | implied separated (origin versions) | Rocío trafficked, search drives film | sister home, not trafficked |
“Never in same room with Buchanan” specifically: sources establish not at stop/arrest and later arrival re tape; a categorical never-same-room-ever claim is stronger than sources opened this pass. Justin's impossibility claim is **supported in substance for the encounter as narrated** (mechanics contradicted/absent in record), stated here as unsupported/contradicted, not metaphysical proof. Child minor: no identification beyond published post/film character; real boy not named here.

### 3. Representation in post
Caption + first-person narration present a remembered real encounter (“never forgotten”), illustrated with film clip credited only in small on-frame Angel Clips line, caption invokes *Sound of Freedom* for sharing, then donation ask. Post does **not** label clip as dramatization/illustration in caption, nor say “scene from the film” in caption. Viewer is invited to map narration onto Miguel visuals.

### 4. Lying/intent
Justin's assessment: falsehoods / lying. Evidence here shows conflation of two incompatible versions (film Miguel 8 vs Buchanan five-year-old) in a fundraising appeal, with historical mechanics contradicted by reporting. Intent/knowledge not proven by this packet alone; label lying as Justin's assessment beside verified conflation.

### 5. Caviezel improvised / “first one”
Found improvisation is a **different diner scene**: Ernst Oshinsky millstone line. Boner told Patheos (2023-07-04) Caviezel “ad-libbed it into the script.” https://www.patheos.com/blogs/reelfaith/2023/07/meet-the-real-life-hero-behind-the-hit-film-sound-of-freedom-tim-ballard.html Caviezel account: alternate one-take after scripted version, director kept it. https://theendtimenews.com/2023/06/28/more-afraid-of-the-devil-than-they-are-of-god-jim-caviezel-offers-warning-to-modern-day-christians/ No source found this pass that Miguel burger scene was improvised, nor that either was first filmed/first scene. Do not braid Ernst diner with Miguel diner.

## Deliverables
- Canvas: BONER-BELONG-HERE-CANVAS-2026-12-24.png (screenshots Justin Phone 2 Dec 24 10:06–10:07 PT, crops, originals untouched, attribution + verdict split, watermark footer)
- Card: BONER-BELONG-HERE-CARD-2026-12-24.png
- Local packet: workspace/your_files/boner-belong-here-2026-12-24/ (mp4 copy, wav, SRT/TXT ours, counts.json, stills/, build_canvas.py helper)
- Pearl media/watermark/SRT as above. Capture only, no engagement.
