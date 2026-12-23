# Threads enchilada — @jimcaviezel_land Dfp0kRJoEZM

Hey, this is Ziggy adding this, 2026-12-22, at Justin's word: grab the Threads video with the machinery we have, full enchilada, Caviezel Vault.

![card](THREADS-CAVIEZEL-ENCHILADA-CARD.png)

## Identification
- Post: https://www.threads.com/@jimcaviezel_land/post/Dfp0kRJoEZM
- Poster: "Jim Caviezel fanpage" @jimcaviezel_land — fanpage, not Caviezel himself. 10,778 followers, USA, 28 likes at capture.
- Posted: 2026-11-12 11:36:09 PT (taken_at 1794512169). Poster date kept separate from dates inside the video.
- Caption (from page data): sparkles, then ghostsoldiermovie / mandalaypictures / @tarantactical / tetianagaidar / @beauknapp, hashtags #jimcaviezel #johnreese #ghostsoldier #veteransday.

## How it was grabbed (replicable)
No Threads account connected; yt-dlp (2026.10.21) and gallery-dl have no Threads extractor; dl_wm call_download supports Instagram/Facebook/YouTube/Vimeo only. What worked: headless Chrome on Pearl rendered the logged-out post page, and the post object in the DOM carries `video_versions` (720x1280 MP4 on cdninstagram). Helper: `grab_threads_video.py` beside this file.

## Enchilada
- File: Dfp0kRJoEZM.mp4, 8,872,353 bytes, sha256 0656cbc2293da57b0692a0a2e1f8238d9f1212982e2a92be030b851e59aade05, 36.99s, 720x1280 h264 + aac.
- Watermarked copy beside it (dl_wm call_watermark.py).
- Audio turns: 30 (= SRT cues, pipeline segments, not proven speaker changes; Whisper base, ours, labeled). Transcript gist: theater host introduces Caviezel; he thanks Sony / audience for making Ghost Soldier "the number one movie in America", thanks veterans, "God bless you all, God bless the USA."
- Visual scenes: 2 (cropped-band y32-66% th0.40, same as full-frame here), one cut at 34.57s.
  - 0-34.57s: shaky theater-surprise clip, overlay "Jim Caviezel surprises fans at the theater", top-left handle overlay "therealjimcaviezel" rendered doubled/garbled.
  - 34.57-36.99s: still collage end card "Zero A.D. vs. Avengers." — Zero A.D. poster (December 11) left, Avengers: Doomsday poster right (film opened Dec 18, 2026), The Passion of the Christ soundtrack cover below.
- Stills: 15 in stills/.

## Read
Assembled from pieces, not one real visit: a Ghost Soldier theater clip (audio says Ghost Soldier, Sony) spliced to a collage end card invoking Zero A.D. and The Passion. Posted Nov 12, 2026, when neither Zero A.D. (opened Dec 11) nor Avengers: Doomsday (opened Dec 18, per Marvel) was yet out — the Avengers fake dates to Nov 12, 36 days before that film opened. Fanpage-sourced; authenticity of the underlying theater clip itself is not established by this capture.

## WHERE
- Pearl Caviezel Vault: ~/repos/dl_wm/outputs/caviezel_vault/threads-jimcaviezel_land-Dfp0kRJoEZM/ (mp4, watermarked, SRT/TXT/whisper.json, manifest, stills/, this MD, card, helper)
- Bot-tracker: this MD + card + grab_threads_video.py at repo root.
- Outward page (Dec 22, 2026, Justin's word, done as Pearl): https://roadshowpractice.github.io/threads-caviezel-collage.html — "Zero A.D. vs. Avengers, a fanpage collage, taken apart", indexed first entry same pass, site commit 0f078c3, verified 200 (page, card, both watermarked stills). Human-readable: identification table, splice timeline bar to scale, watermarked still pair (25s garbled handle / 35.5s collage), date check Nov 12 vs Dec 11 (Zero A.D.) vs Dec 18 (Avengers: Doomsday) vs 2004, verdict assembled-from-pieces, underlying clip authenticity not established.
