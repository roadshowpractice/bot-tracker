from PIL import Image, ImageDraw, ImageFont
W,H=1600,900
img=Image.new("RGB",(W,H),(12,14,20)); d=ImageDraw.Draw(img)
def F(sz,bold=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz)
d.text((60,45),"MIMESIS_SPEAKER RUN — XMOJO KNOWN-HUMAN CONTROL",font=F(40,True),fill=(255,210,90))
d.text((60,105),"Grok's package (Drive) on xpcwX-84EP0  •  727 midpoint clips  •  WeSpeaker ResNet34 256-dim",font=F(27),fill=(220,225,235))
rows=[
 ("JOE  present","343 clips  47.2%","throughout 0:07–129:00  •  anchors 4/4","opening + self-intro in cluster",(90,200,255)),
 ("DEREK  present","266 clips  36.6%","throughout 0:55–130:15  •  anchors 2/2","queues clips, stage/audio checks",(120,255,170)),
 ("DAN  excerpted","87 clips  12.0%","ONLY 22:00–98:06, in bursts  •  anchors 19/19","never in first 15 min, gone after 98 min",(255,150,120)),
]
y=180
for name,big,line,sub,col in rows:
    d.rounded_rectangle([60,y,1540,y+150],18,fill=(24,28,40),outline=col,width=3)
    d.text((90,y+22),name,font=F(38,True),fill=col)
    d.text((620,y+22),big,font=F(38,True),fill=(255,255,255))
    d.text((90,y+82),line,font=F(28),fill=(220,225,235))
    d.text((90,y+115),sub,font=F(24),fill=(160,168,185))
    y+=175
d.text((60,y+10),"Threshold: README 0.40 over-splits (77 clusters)  •  0.55 → 3 voices + 31 noise clips (4.3%)",font=F(28,True),fill=(255,210,90))
d.text((60,y+58),"Seed cosines: Joe–Derek 0.857 (similar/contaminated)  •  Joe–Dan 0.217  •  Derek–Dan 0.417",font=F(26),fill=(220,225,235))
d.text((60,y+102),"Real humans, not to be harassed, no robot casting. Dan excerpted, not present. 2026-12-22",font=F(24),fill=(160,168,185))
img.save("/home/hatch/workspace/your_files/xmojo-mimesis/MIMESIS-SPEAKER-XMOJO-CARD.png")
print("saved")
