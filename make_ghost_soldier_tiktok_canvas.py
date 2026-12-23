#!/usr/bin/env python3
"""Reproduce scene cuts + canvas. Usage: make_scene_canvas.py VIDEO OUTDIR
Method: ffmpeg scene score >0.35; segments <0.25s (flash frames) merged out of canvas."""
import subprocess, os, sys, json, hashlib
from PIL import Image, ImageDraw, ImageFont
V, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT+'/frames', exist_ok=True)
# cuts from: ffmpeg -i V -filter:v "select='gt(scene,0.35)',metadata=print" -f null -
cuts=[0,1.08,2.67,3.46,5.05,7.17,8.63,10.26,10.80,11.43,12.01,12.76,13.97,14.76,15.22,16.39,17.60,18.23,18.69,21.02,21.56,21.73,23.82,24.48,25.57,26.28,26.99,28.36,30.49,31.95,32.99,33.28,33.45,33.99,35.95,37.50,38.41,39.16,40.12,42.29,42.96,43.75,47.76]
segs=[(a,b) for a,b in zip(cuts[:-1],cuts[1:]) if b-a>=0.25]
for i,(a,b) in enumerate(segs):
    t=(a+b)/2
    subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',V,'-frames:v','1','-q:v','3',f'{OUT}/frames/{i:02d}_{t:.2f}.jpg'],check=True)
cols,tw,th,lab=6,384,288,34; rows=(len(segs)+cols-1)//cols
canvas=Image.new('RGB',(cols*tw,rows*(th+lab)+70),(12,14,18)); d=ImageDraw.Draw(canvas)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
d.text((16,14),'GHOST SOLDIER TikTok — scene canvas  |  ffmpeg scene>0.35, flash frames <0.25s merged',fill='white',font=font)
for i,(a,b) in enumerate(segs):
    t=(a+b)/2; im=Image.open(f'{OUT}/frames/{i:02d}_{t:.2f}.jpg').resize((tw,th))
    x,y=(i%cols)*tw,70+(i//cols)*(th+lab); canvas.paste(im,(x,y))
    d.rectangle([x,y+th,x+tw,y+th+lab],fill=(25,28,35))
    d.text((x+8,y+th+5),f'{i+1:02d}  {a:.2f}–{b:.2f}s',fill=(255,220,120),font=small)
canvas.save(OUT+'/GHOST-SOLDIER-TIKTOK-SCENE-CANVAS.png')
json.dump({'cuts_th0.35':cuts,'segments_merged':segs,'sha256':hashlib.sha256(open(V,'rb').read()).hexdigest()},open(OUT+'/scene-cuts.json','w'),indent=2)
print(len(segs),'segments')
