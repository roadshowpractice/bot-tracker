from PIL import Image, ImageDraw, ImageFont
import os
base=os.path.dirname(os.path.abspath(__file__))
items=[
 ("candidates/filmory-archangel-thumb.jpg","LAYER 3 fan/AI-style\nfilmory.top Jan 3 2026\nARCHANGEL composite, site watermark",True),
 ("candidates/kinonews-archangel-thumb.jpg","LAYER 3 fan/AI-style\nkinonews.pl 2026 list\nwinged warrior - invented genre",True),
 ("candidates/fanpage-rename-slide0.jpg","LAYER 3 fanpage\n@jimcaviezel_land Jul 15 2026\nrename graphic over set photo",True),
 ("candidates/mubi-archangel-2026.jpg","LAYER 1-adjacent\nMUBI slug archangel-2026\nuntitled still, no title treatment",False),
 ("candidates/tmdb-8Y4oJ5iUs3hgPcDB3SIEmsNYjZk.jpg","LAYER 2 official\nTMDB Ghost Soldier poster\nsame key art, final title",False),
 ("candidates/cinetown-archangel.jpg","WRONG FILM\nArchangel (2005) Daniel Craig\nred-star key art",True),
]
W,H=1600,1480; cols,rows=3,2; tw,th=W//cols,470
canvas=Image.new('RGB',(W,H),(18,18,22)); d=ImageDraw.Draw(canvas)
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',21)
except: font=small=ImageFont.load_default()
d.text((30,18),'ARCHANGEL promo hunt — official art vs mixed collage layer',fill=(255,255,255),font=font)
d.text((30,58),'No official ARCHANGEL title-treatment poster found. Layer 3 invented it. Captured 2026-12-23, identification only.',fill=(200,200,210),font=small)
for i,(path,label,wm) in enumerate(items):
 x=(i%cols)*tw+15; y=105+(i//cols)*(th+105)
 im=Image.open(os.path.join(base,path)).convert('RGB'); im.thumbnail((tw-30,th))
 canvas.paste(im,(x+(tw-30-im.width)//2,y))
 if wm:
  ov=Image.new('RGBA',(im.width,44),(180,0,0,190)); od=ImageDraw.Draw(ov)
  od.text((8,8),'NOT OFFICIAL / WRONG FILM',fill=(255,255,255),font=small)
  canvas.paste(ov,(x+(tw-30-im.width)//2,y+im.height-44),ov)
 d.multiline_text((x,y+th+8),label,fill=(235,235,240),font=small,spacing=3)
out=os.path.join(base,'ARCHANGEL-PROMO-CANVAS.png'); canvas.save(out); print(out,canvas.size)
