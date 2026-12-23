#!/usr/bin/env python3
"""Hey, this is Ziggy. Generic whole-enchilada counts for one video.

Generalizes outputs/enchilada_AgNd5Qb1noE_2026-12-22/enchilada.py
(Strange Act Dec 22, 2026-12-22) with arguments instead of hard-coded
IDs, same method exactly:
- turns = Whisper SRT cues (ours, labeled; pipeline segments, NOT
  proven speaker changes)
- visual scenes = ffmpeg cropped-band y 32-66% (crop h=0.34 at y=0.32),
  select gt(scene,0.40); includes overlay changes, upper bound on
  camera setups
- stills = 12 evenly spaced midpoint stills
Writes AUDIO-TURNS.md, VIDEO-SCENES.md, SUMMARY.md, summary.json,
stills/ into --out. Card is a separate helper reading summary.json.

Usage (Pearl):
  ~/micromamba/envs/dl_wm/bin/python enchilada_video.py \
    --mp4 <video.mp4> --srt <video.srt> --out <enchilada_dir> \
    --video-id hmqhsg2oZGk --title "Nobody accepts the Bible completely"
"""
import argparse, hashlib, json, os, re, subprocess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mp4", required=True)
    ap.add_argument("--srt", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--video-id", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--url", default="")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    mp4, srt, vid = args.mp4, args.srt, args.video_id
    sha = hashlib.sha256(open(mp4, "rb").read()).hexdigest()
    dur = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", mp4]).decode().strip())
    text = open(srt, encoding="utf-8", errors="ignore").read()
    cues = re.findall(
        r"(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})\n(.*?)(?=\n\n|\Z)",
        text, re.S)
    turns = len(cues)
    words = sum(len(c[2].split()) for c in cues)
    print(f"turns={turns} words={words} dur={dur:.1f}", flush=True)
    with open(os.path.join(args.out, "AUDIO-TURNS.md"), "w") as f:
        f.write(f"# Audio turns — {vid}\n\nTurn = SRT cue / pipeline segment, "
                f"not a proven speaker change. Whisper SRT ours, labeled; "
                f"no provider captions.\n\n- Duration: {dur:.1f}s "
                f"({dur/60:.1f} min)\n- Turns (cues): {turns}\n"
                f"- Words: {words}\n- Turns/min: {turns/(dur/60):.2f}\n\n"
                f"First cues:\n\n")
        for c in cues[:10]:
            f.write(f"- {c[0]} {c[2].strip()[:160]}\n")
        f.write("\nLast cues:\n\n")
        for c in cues[-5:]:
            f.write(f"- {c[0]} {c[2].strip()[:160]}\n")
    print("scene detect cropped-band th0.40", flush=True)
    cmd = ["ffmpeg", "-i", mp4, "-filter:v",
           "crop=in_w:in_h*0.34:0:in_h*0.32,select='gt(scene,0.40)',showinfo",
           "-f", "null", "-"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    times = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", p.stderr)]
    scenes = len(times) + 1
    print(f"scenes={scenes} cuts={len(times)}", flush=True)
    with open(os.path.join(args.out, "VIDEO-SCENES.md"), "w") as f:
        f.write(f"# Video scenes — {vid}\n\nCropped-band (y 32-66%) scene "
                f"threshold 0.40; scenes include overlay changes, upper "
                f"bound on camera setups.\n\n- Scenes: {scenes}\n"
                f"- Cuts: {len(times)}\n- Scenes/min: {scenes/(dur/60):.2f}\n\n"
                f"Cut times (s): " +
                ", ".join(f"{t:.1f}" for t in times) + "\n")
    stills = os.path.join(args.out, "stills")
    os.makedirs(stills, exist_ok=True)
    still_files = []
    for i in range(12):
        t = dur * (i + 0.5) / 12
        name = f"still_{i:02d}_{int(t)}s.jpg"
        subprocess.run(["ffmpeg", "-y", "-ss", str(t), "-i", mp4,
                        "-frames:v", "1", "-q:v", "3",
                        os.path.join(stills, name)], capture_output=True)
        still_files.append(name)
    summary = {
        "video_id": vid, "title": args.title, "url": args.url,
        "duration_sec": round(dur, 1), "duration_min": round(dur / 60, 1),
        "turns_srt_cues": turns, "words": words,
        "turns_per_min": round(turns / (dur / 60), 2),
        "scenes_band_th040": scenes, "cuts": len(times),
        "cut_times_sec": [round(t, 1) for t in times],
        "mp4_bytes": os.path.getsize(mp4), "mp4_sha256": sha,
        "srt_bytes": os.path.getsize(srt), "stills": still_files,
        "definitions": "turn=SRT cue/pipeline segment, not proven speaker "
                       "change; Whisper SRT ours labeled, no provider "
                       "captions; scenes=cropped-band y32-66% th0.40, "
                       "includes overlay changes, upper bound",
    }
    with open(os.path.join(args.out, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1)
    with open(os.path.join(args.out, "SUMMARY.md"), "w") as f:
        f.write(f"# Whole enchilada — {args.title} ({vid})\n\n"
                f"- URL: {args.url}\n- Duration: {dur:.1f}s ({dur/60:.1f} min)\n"
                f"- Audio turns: {turns} (turn = SRT cue / pipeline segment, "
                f"not a proven speaker change; Whisper SRT ours, labeled)\n"
                f"- Visual scenes: {scenes} (cropped-band th0.40, includes "
                f"overlay changes, upper bound on camera setups)\n"
                f"- Words: {words}\n- mp4 sha256: {sha}\n"
                f"- mp4 bytes: {os.path.getsize(mp4)}\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
