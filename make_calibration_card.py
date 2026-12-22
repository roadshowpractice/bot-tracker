#!/usr/bin/env python3
"""Calibration card 1600x900. Numbers from CALIBRATION-XMOJO-DEC22-2026-12-22.md aggregates."""
from PIL import Image, ImageDraw, ImageFont
import os
W,H=1600,900
img=Image.new("RGB",(W,H),(12,16,28)); d=ImageDraw.Draw(img)
def font(s,b=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,s)
d.rectangle([0,0,W,130],fill=(28,80,140))
d.text((50,25),"CALIBRATION — DAN IS THE THIRD PROFILE",font=font(52,True),fill="white")
d.text((50,85),"Grok calibrate.py  •  Xmojo control + Strange Act Dec 22  •  2026-12-22",font=font(28),fill=(200,225,255))
rows=[
 ("JOE  present","343 clips","within .600","thr bal .514","343/343",(80,200,120)),
 ("DEREK  present","266 clips","within .654","thr bal .572","265/266",(80,170,255)),
 ("DAN  excerpted","87 clips","within .525","thr bal .429","87/87",(255,190,60)),
]
y=165
for name,clips,within,thr,selfid,color in rows:
    d.rounded_rectangle([50,y,1550,y+118],18,fill=(24,32,52),outline=color,width=4)
    d.text((80,y+18),name,font=font(44,True),fill=color)
    d.text((80,y+72),f"{clips}   {within}   {thr}   self-ID {selfid}",font=font(34),fill="white")
    # threshold bar
    val=float(thr.split()[-1]); d.rectangle([1050,y+35,1500,y+70],fill=(50,60,85))
    d.rectangle([1050,y+35,1050+int(450*val),y+70],fill=color)
    y+=140
d.text((50,y+5),"Dan looser: lowest within, widest spread, lowest threshold —",font=font(36,True),fill=(255,220,140))
d.text((50,y+52),"one global threshold under-catches him. Per-speaker calibration fixes it.",font=font(36),fill="white")
y+=125
d.rounded_rectangle([50,y,1550,y+110],18,fill=(20,45,38),outline=(80,200,150),width=3)
d.text((80,y+15),"DEC 22 vs CONTROLS:  voice_01 327/328 unknown  •  voice_02 124/124 unknown",font=font(30,True),fill=(160,255,210))
d.text((80,y+60),"Profiles reject strangers instead of forcing a name.",font=font(30),fill="white")
d.text((50,855),"Recognition only, no cloning. Real humans, no harassment, no casting. Aggregates only; embeddings stay Pearl. Turn = SRT cue.",font=font(22),fill=(170,185,210))
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"CALIBRATION-XMOJO-DEC22-CARD.png")
img.save(out); print(out,img.size)
