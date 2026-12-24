#!/usr/bin/env python3
"""Whole enchilada DhTm6oXIJ78 (Boner newest, 2026-12-23 PT; scraped 2026-12-24, no Dec24 post found).
Turn = SRT cue / pipeline segment, not a proven speaker change. Whisper SRT ours, labeled.
Run on Pearl: ~/micromamba/envs/dl_wm/bin/python outputs/enchilada_DhTm6oXIJ78_2026-12-24/enchilada.py
"""
import os, re, subprocess, hashlib, json, time
ROOT=os.path.expanduser("~/repos/dl_wm"); SC="DhTm6oXIJ78"
RUN=os.path.join(ROOT,f"outputs/2026-12-24/instagram__{SC}")
OUT=os.path.join(ROOT,f"outputs/enchilada_{SC}_2026-12-24")
os.makedirs(OUT,exist_ok=True); os.makedirs(os.path.join(OUT,"stills"),exist_ok=True)
PY=os.path.expanduser("~/micromamba/envs/dl_wm/bin/python")
def log(m):
    line=f"{time.strftime('%Y-%m-%d %H:%M:%S')} {m}"; print(line,flush=True)
    open(os.path.join(OUT,"enchilada.log"),"a").write(line+"\n")
def run(cmd,**kw):
    log("RUN "+" ".join(cmd)); return subprocess.run(cmd,capture_output=True,text=True,**kw)
mp4=os.path.join(RUN,f"instagram__{SC}.mp4")
info=json.load(open(os.path.join(RUN,f"instagram__{SC}.info.json")))
dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp4]).decode().strip())
sha=hashlib.sha256(open(mp4,'rb').read()).hexdigest()
log(f"dur={dur:.3f} sha={sha} bytes={os.path.getsize(mp4)}")
# audio separately
wav=os.path.join(RUN,f"instagram__{SC}.wav")
if not os.path.exists(wav): run(["ffmpeg","-y","-i",mp4,"-vn","-ac","1","-ar","16000",wav])
# watermarked copy
wm=os.path.join(RUN,f"instagram__{SC}_watermarked.mp4")
if not os.path.exists(wm):
    p=run([PY,"bin/call_watermark.py","--input",mp4,"--output",wm,"--uploader","@timballard89","--upload-date","2026-12-23 13:40 PT","--title",SC],cwd=ROOT)
    log("watermark rc=%s tail=%s"%(p.returncode,(p.stdout+p.stderr)[-500:]))
# whisper ours
srt=os.path.join(RUN,f"instagram__{SC}.srt")
if not (os.path.exists(srt) and os.path.getsize(srt)>0):
    p=run([PY,"bin/transcribe_media_faster_whisper.py",mp4,"--srt","--txt","--chunk-seconds","300"],cwd=ROOT)
    log("whisper rc=%s tail=%s"%(p.returncode,(p.stdout+p.stderr)[-800:]))
text=open(srt,encoding="utf-8",errors="ignore").read() if os.path.exists(srt) else ""
cues=re.findall(r"(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})\n(.*?)(?=\n\n|\Z)",text,re.S)
turns=len(cues); words=sum(len(c[2].split()) for c in cues)
# scenes: cropped band th0.40 (house method) + full-frame th0.40
def scenes(vf):
    p=subprocess.run(["ffmpeg","-i",mp4,"-filter:v",vf,"-f","null","-"],capture_output=True,text=True)
    return [float(x) for x in re.findall(r"pts_time:([0-9.]+)",p.stderr)]
band=scenes("crop=in_w:in_h*0.34:0:in_h*0.32,select='gt(scene,0.40)',showinfo")
band20=scenes("crop=in_w:in_h*0.34:0:in_h*0.32,select='gt(scene,0.20)',showinfo")
full=scenes("select='gt(scene,0.40)',showinfo")
# glitch probes observed only
def probe(vf,pat):
    p=subprocess.run(["ffmpeg","-i",mp4,"-vf",vf,"-an","-f","null","-"],capture_output=True,text=True)
    return re.findall(pat,p.stderr)
black=probe("blackdetect=d=0.2:pix_th=0.10",r"black_start:([0-9.]+) black_end:([0-9.]+) black_duration:([0-9.]+)")
freeze=probe("freezedetect=n=-60dB:d=1",r"freeze_start: ([0-9.]+).*?freeze_end: ([0-9.]+)",)
p=subprocess.run(["ffmpeg","-i",mp4,"-af","silencedetect=noise=-45dB:d=0.7","-vn","-f","null","-"],capture_output=True,text=True)
sil=re.findall(r"silence_start: ([0-9.]+).*?silence_end: ([0-9.]+)",p.stderr,re.S)
log(f"turns={turns} words={words} band_cuts={len(band)} full_cuts={len(full)} black={black} freeze={freeze} silence={sil}")
# stills 12 evenly spaced (midpoints of 12 slices)
for i in range(12):
    t=dur*(i+0.5)/12
    subprocess.run(["ffmpeg","-y","-ss",str(t),"-i",mp4,"-frames:v","1","-q:v","3",os.path.join(OUT,"stills",f"still_{i:02d}_{t:.1f}s.jpg")],capture_output=True)
counts={"shortcode":SC,"duration_s":round(dur,3),"turns_srt_cues":turns,"words_whisper":words,
 "scenes_band_th040":len(band)+1,"cuts_band_s":band,"scenes_band_th020":len(band20)+1,"cuts_band20_s":band20,"scenes_full_th040":len(full)+1,"cuts_full_s":full,
 "black_intervals":black,"freeze_intervals":freeze,"silence_intervals_gt0.7s_-45dB":sil,
 "mp4_sha256":sha,"mp4_bytes":os.path.getsize(mp4),"like_count_at_capture":info.get("like_count"),
 "comment_count_at_capture":info.get("comment_count"),"timestamp_utc_epoch":info.get("timestamp")}
json.dump(counts,open(os.path.join(OUT,"counts.json"),"w"),indent=2)
cap=(info.get("description") or "")
summary=f"""# Boner enchilada — {SC} (posted 2026-12-23, scraped 2026-12-24)

No Boner post dated 2026-12-24 (America/Los_Angeles) was found as of the
2026-12-24 ~10:52 PT Instagram scrape and ~10:56 PT Facebook scrape.
This is the newest post, honestly dated 2026-12-23 — not today's post.

- Post: https://www.instagram.com/p/{SC}/ (@timballard89, identifier)
- Posted: 2026-12-23 13:40:35 PT / 21:40:35 UTC (epoch {info.get('timestamp')})
- Facebook twin: https://www.facebook.com/reel/1691662792399301/ 2026-12-23 13:40:50 PT, same caption opening
- Type: vertical video reel, 720x1280, {dur:.1f}s
- Caption first line: {cap.splitlines()[0] if cap else ''}
- Likes/comments at capture (logged-out yt-dlp metadata): {info.get('like_count')} / {info.get('comment_count')}
- Co-authors: none captured (collaborators [] in scrape; yt-dlp metadata lists single uploader)
- Duration: {dur:.3f}s
- Audio turns: {turns} (turn = SRT cue / pipeline segment, not a proven speaker change; Whisper SRT ours, labeled, no provider captions)
- Words (Whisper ours): {words}
- Visual scenes: {len(band)+1} cropped-band th0.40 (0 cuts — detector misses in this letterboxed clip, see below); sensitivity check cropped-band th0.20: {len(band20)+1} scenes, cuts at {', '.join(f'{t:.2f}s' for t in band20)}; {len(full)+1} full-frame th0.40. Scenes include overlay changes; upper bound on camera setups.
- mp4 sha256: {sha}
- mp4 bytes: {os.path.getsize(mp4)}

## Glitch catalogue — observed
- Black intervals (blackdetect d>=0.2s): {black or 'none detected'}
- Freeze intervals (freezedetect >=1s): {freeze or 'none detected'}
- Silence intervals (>0.7s at -45dB): {sil or 'none detected'}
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
- Run: ~/repos/dl_wm/outputs/2026-12-24/instagram__{SC}/ (mp4, info.json, wav, watermarked mp4, SRT/TXT ours)
- Enchilada: ~/repos/dl_wm/outputs/enchilada_{SC}_2026-12-24/ (this MD, AUDIO-TURNS.md, VIDEO-SCENES.md, counts.json, stills/, card, enchilada.py, logs)
- Scrape: ~/repos/dl_wm/outputs/2026-12-24/ig_posts_timballard89_2026-12-24.jsonl (0 posts, empty) + ig_posts_timballard89_2026-12-23.jsonl (3 posts); outputs/ig_timelines/timballard89.jsonl
- Facebook: ~/repos/dl_wm/outputs/fb_timelines/officialtimballard_2026-12-24/officialtimballard_posts.jsonl (21 posts)

## Latest posts (PT, America/Los_Angeles)
- 2026-12-23 13:40:35 {SC} — caption above
- 2026-12-23 13:04:05 DhTjJymo26I — “I don’t belong here.”
- 2026-12-23 13:02:03 DhTiv0IITQ7 — I agree with this assessment.
- 2026-12-21 12:09:53 DhOTR1SofvT — I’m grateful this year for my family…
"""
open(os.path.join(OUT,"SUMMARY.md"),"w").write(summary)
with open(os.path.join(OUT,"AUDIO-TURNS.md"),"w") as f:
    f.write(f"# Audio turns — {SC}\n\nTurn = SRT cue / pipeline segment, not a proven speaker change. Whisper SRT ours, labeled; no provider captions.\n\n- Duration: {dur:.1f}s\n- Turns (cues): {turns}\n- Words: {words}\n\n")
    for c in cues: f.write(f"- {c[0]} --> {c[1]} {c[2].strip()}\n")
with open(os.path.join(OUT,"VIDEO-SCENES.md"),"w") as f:
    f.write(f"# Video scenes — {SC}\n\nCropped-band (y 32-66%) th0.40: {len(band)+1} scenes, cuts {band}\nFull-frame th0.40: {len(full)+1} scenes, cuts {full}\nScenes include overlay changes; upper bound on camera setups.\nBlack: {black}\nFreeze: {freeze}\nSilence: {sil}\n")
# card 1600x900
from PIL import Image,ImageDraw,ImageFont
def font(sz,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
img=Image.new("RGB",(1600,900),(12,14,20)); d=ImageDraw.Draw(img)
d.text((50,40),"BONER — NO POST TODAY (DEC 24 PT)",font=font(46),fill=(255,210,80))
d.text((50,105),"Newest enchilada'd, honestly dated Dec 23",font=font(34),fill=(140,220,255))
lines=["",f"Post: {SC}  @timballard89","2026-12-23 13:40:35 PT / 21:40 UTC","FB twin reel 1691662792399301 (+15s)","",
 f"Duration: {dur:.1f}s   720x1280",f"Turns (SRT cues): {turns}   Words: {words}",
 f"Scenes band th0.40/th0.20: {len(band)+1} / {len(band20)+1}",
 f"Likes/comments at capture: {info.get('like_count')} / {info.get('comment_count')}","",
 "Turn = pipeline segment, not proven","speaker change. Whisper SRT ours.",
 "Scraped 2026-12-24 ~10:52 PT IG +","~10:56 PT FB. No engagement."]
y=170
for L in lines:
    d.text((50,y),L,font=font(33),fill=(240,240,240)); y+=48
for i,idx in enumerate([1,4,7,10]):
    t=dur*(idx+0.5)/12; fp=os.path.join(OUT,"stills",f"still_{idx:02d}_{t:.1f}s.jpg")
    if os.path.exists(fp):
        im=Image.open(fp); w,h=im.size; im=im.crop((0,int(h*0.30),w,int(h*0.70)))
        im.thumbnail((380,220))
        img.paste(im,(1140,60+i*210))
card=os.path.join(OUT,"BONER-DEC23-ENCHILADA-CARD-2026-12-24.png"); img.save(card)
log("DONE "+card); print(summary)
