# Boner enchilada — DhTm6oXIJ78 (posted 2026-12-23, scraped 2026-12-24)

No Boner post dated 2026-12-24 (America/Los_Angeles) was found as of the
2026-12-24 ~10:52 PT Instagram scrape and ~10:56 PT Facebook scrape.
This is the newest post, honestly dated 2026-12-23 — not today's post.

- Post: https://www.instagram.com/p/DhTm6oXIJ78/ (@timballard89, identifier)
- Posted: 2026-12-23 13:40:35 PT / 21:40:35 UTC (epoch 1798062035)
- Facebook twin: https://www.facebook.com/reel/1691662792399301/ 2026-12-23 13:40:50 PT, same caption opening
- Type: vertical video reel, 720x1280, 33.7s
- Caption first line: This post is dedicated to the church people ( deep state of the church) and everyone else who hung on to their lies and did their best to destroy child rescue efforts throughout the world…
- Likes/comments at capture (logged-out yt-dlp metadata): 865 / 15
- Co-authors: none captured (collaborators [] in scrape; yt-dlp metadata lists single uploader)
- Duration: 33.713s
- Audio turns: 11 (turn = SRT cue / pipeline segment, not a proven speaker change; Whisper SRT ours, labeled, no provider captions)
- Words (Whisper ours): 23
- Visual scenes: 1 cropped-band th0.40 (0 cuts — detector misses in this letterboxed clip, see below); sensitivity check cropped-band th0.20: 7 scenes, cuts at 0.87s, 2.50s, 12.67s, 12.83s, 26.67s, 29.53s; 1 full-frame th0.40. Scenes include overlay changes; upper bound on camera setups.
- mp4 sha256: 13ab143de263b66654bcc1a2f220d5cf0807b623e286505ac8284742ea8069b7
- mp4 bytes: 1552989

## Glitch catalogue — observed
- Black intervals (blackdetect d>=0.2s): none detected
- Freeze intervals (freezedetect >=1s): none detected
- Silence intervals (>0.7s at -45dB): none detected
- Scene cuts as above. Stills in stills/ (12 slice midpoints) for eyeball check.
- Letterboxed film clip inside 720x1280 vertical: picture occupies roughly
  the middle third, black above/below (stills). Overlay text visible in
  still_01 (4.2s): "Me and bro getting ready for 2027" with a small IG glyph.
- Whisper (base, ours) renders the repeated line as "Strengthen honor"
  (11 cues, 23 words); that is a transcription rendering, not verified
  dialogue. Sparse speech over music/effects; no silence >0.7s at -45dB.

## Thesis — separated, not claimed
- No assembly/generation claim is made from this single 33.7s reel alone.
  Counts above are comparable to prior enchiladas (duration/turns/words/scenes);
  any template read is Justin's to make, labeled his.

## Capture failures, plainly
- Instagram profile not visible to the daystromjohn login (blocked? per
  ig_posts_on_day diagnostic); logged-out grid fallback returned 8 posts,
  newest Dec 23. call_router download with daystromjohn cookie failed
  (yt-dlp HTTP 400, igp no slides, HTML fallback 0 images). Media was then
  downloaded logged-out via yt-dlp, which succeeded. A failed capture is
  not a finding; the no-Dec-24-post read rests on two routes (IG logged-out
  grid + Facebook officialtimballard 21-post scrape, newest same Dec 23 reel).

## Where (Pearl)
- Run: ~/repos/dl_wm/outputs/2026-12-24/instagram__DhTm6oXIJ78/ (mp4, info.json, wav, watermarked mp4, SRT/TXT ours)
- Enchilada: ~/repos/dl_wm/outputs/enchilada_DhTm6oXIJ78_2026-12-24/ (this MD, AUDIO-TURNS.md, VIDEO-SCENES.md, counts.json, stills/, card, enchilada.py, logs)
- Scrape: ~/repos/dl_wm/outputs/2026-12-24/ig_posts_timballard89_2026-12-24.jsonl (0 posts, empty) + ig_posts_timballard89_2026-12-23.jsonl (3 posts); outputs/ig_timelines/timballard89.jsonl
- Facebook: ~/repos/dl_wm/outputs/fb_timelines/officialtimballard_2026-12-24/officialtimballard_posts.jsonl (21 posts)

## Latest posts (PT, America/Los_Angeles)
- 2026-12-23 13:40:35 DhTm6oXIJ78 — caption above
- 2026-12-23 13:04:05 DhTjJymo26I — “I don’t belong here.”
- 2026-12-23 13:02:03 DhTiv0IITQ7 — I agree with this assessment.
- 2026-12-21 12:09:53 DhOTR1SofvT — I’m grateful this year for my family…

## Re-run (Pearl, replicable)
- Scrape today: cd ~/repos/dl_wm && ~/micromamba/envs/dl_wm/bin/python bin/ig_posts_on_day.py timballard89 2026-12-24 --tz America/Los_Angeles --cookies conf/instagram.cookies.daystromjohn.txt --force
- Facebook: bin/fb_collabnet.py with queue file containing officialtimballard, --refresh --rounds 12
- Media (logged-out, after cookie route failed): yt-dlp --no-playlist --write-info-json -f "bestvideo[height<=480]+bestaudio/best" --merge-output-format mp4 -o outputs/2026-12-24/instagram__DhTm6oXIJ78/instagram__DhTm6oXIJ78.%(ext)s https://www.instagram.com/p/DhTm6oXIJ78/
- Enchilada: ~/micromamba/envs/dl_wm/bin/python outputs/enchilada_DhTm6oXIJ78_2026-12-24/enchilada.py (copy filed here as boner_enchilada_DhTm6oXIJ78.py)
- Card: BONER-DEC23-ENCHILADA-CARD-2026-12-24.png (this repo)
- Re-checked 2026-12-24 11:02 PT before publishing: same 8-post logged-out grid, still 0 posts dated Dec 24 PT.
