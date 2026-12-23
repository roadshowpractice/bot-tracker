#!/usr/bin/env python3
"""Grab a Threads post video via headless Chrome DOM (Ziggy, 2026-12-22).
Usage: grab_threads_video.py <threads-post-url> <out.mp4>
yt-dlp/gallery-dl have no Threads extractor; the logged-out post page
rendered in headless Chrome carries video_versions in its DOM JSON.
"""
import json, re, subprocess, sys, requests

url, out = sys.argv[1], sys.argv[2]
code = url.rstrip("/").split("/")[-1]
dom = subprocess.run(
    ["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
     "--user-data-dir=/tmp/thr-chrome", "--virtual-time-budget=15000",
     "--dump-dom", url], capture_output=True, text=True, timeout=120).stdout
i = dom.find(f'"code":"{code}"')
assert i > 0, "post object not in DOM"
urls = re.findall(r'"url":"(https:[^"]+\.mp4[^"]*)"', dom[max(0, i-20000):i])
assert urls, "no video_versions mp4"
mp4 = json.loads('"' + urls[-1] + '"')
r = requests.get(mp4, timeout=120); r.raise_for_status()
open(out, "wb").write(r.content)
print(out, len(r.content))
