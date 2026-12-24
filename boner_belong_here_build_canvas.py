from PIL import Image,ImageDraw,ImageFont,ImageEnhance
import os,textwrap
ROOT=os.path.expanduser('~/workspace'); OUT=os.path.join(ROOT,'your_files/boner-belong-here-2026-12-24')
files=[
 ('085E36A4-0BCA-46A7-BBFB-86360EBA413C-photo-335019E2-A448-427E-8875-7CC957200E40.jpg','1 · FILM FRAME — subtitle: “His name\'s Kalen.”','Overlay: “A five-year-old should never say…”'),
 ('C3EE5890-5B06-4C3B-8381-7F64ABA32505-photo-36DB75F5-D992-4F72-8D84-0C96BBA1AE8E.jpg','2 · FILM FRAME — subtitle: “And I\'m Tim…”','Overlay: crying / necklace narration'),
 ('DF8AF13C-5E49-47E4-9E50-CB6BFD26DC66-photo-98A61588-B156-4E39-828E-E57163EE92B0.jpg','3 · TALKING HEAD — fundraising ask','Overlay: “Help us be the light…”')]
def F(sz,bold=True):
 p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
 return ImageFont.truetype(p,sz)
W,H=2400,1900
img=Image.new('RGB',(W,H),(10,12,18)); d=ImageDraw.Draw(img)
d.text((60,35),'BONER — “I DON’T BELONG HERE” REEL',font=F(58),fill=(255,210,80))
d.text((60,105),'Re-upload / assembled fundraising cut — not a native share',font=F(38),fill=(140,220,255))
# screenshot crops: frame+overlay+account band
x=60
for fn,t1,t2 in files:
 im=Image.open(os.path.join(ROOT,'user/files',fn)).crop((0,660,1284,2380))
 im.thumbnail((720,980)); img.paste(im,(x,165))
 d.text((x,1160),t1,font=F(25),fill=(255,255,255))
 d.text((x,1195),t2,font=F(25),fill=(190,200,215))
 x+=760
# attribution
d.rectangle((60,1245,2340,1435),fill=(22,28,40),outline=(90,110,140),width=2)
lines=[
 'ATTRIBUTION — Screenshots: Justin, Phone 2, Dec 24, 2026, 10:06–10:07 PT (originals untouched; crops shown).',
 'Post: Facebook reel 1141091302283505 / post 1748223030008173, officialtimballard, Dec 23, 2026 1:04 p.m. PT.',
 'Screenshot stats 175 likes / 3 comments / 27 shares / 1 save; connector 12:36 PT Dec 24: 183 reactions (152 Like, 28 Love, 3 Sad), 3 comments.',
 'On-frame credit: “Video clip from Angel Clips | Youtube” · Be The Light logo/banner tbfrescue.org/BeTheLight · audio label: Original audio.',
 'IG twin @timballard89 DhTjJymo26I Dec 23 1:04 p.m. PT (metadata held in scrape) · earlier @tbfrescue DhQeWD9Ny6C Dec 22 (search index).']
y=1258
for L in lines: d.text((85,y),L,font=F(26,False),fill=(235,238,245)); y+=34
# verdict
d.rectangle((60,1460,2340,1815),fill=(34,22,18),outline=(255,170,80),width=3)
v=[
 ('VERDICT SPLIT',36,(255,210,80)),
 ('1 IN FILM? YES, visuals: Miguel (8) burger/diner + sister’s Saint Timothy necklace. “Kalen” = Tim’s son in dialogue, not the boy.',29,(255,255,255)),
 ('2 AS NARRATED? Five-year-old / jumped in arms / “I don’t belong here” / necklace gift = Buchanan origin story, not film dialogue.',29,(255,255,255)),
 ('   Record: Earl Venton Buchanan stopped Calexico Jul 3, 2006; Boner not at stop, arrived later; boy from Banning, family-known.',29,(255,255,255)),
 ('   No burger/diner encounter in record; necklace moment absent from court/ICE reports per investigators. Historical claim unsupported.',29,(255,255,255)),
 ('3 REPRESENTATION: real-story narration/caption over borrowed film clip + donation ask; no “film scene” label in caption.',28,(255,255,255)),
 ('4 INTENT/LYING: Justin’s assessment. Evidence shows conflation of film Miguel with Buchanan five-year-old story; intent not proven here.',29,(255,190,160)),
 ('Improvised scene found = Ernst diner millstone ad-lib (different diner scene), not Miguel burger scene. “First one” unverified.',27,(170,220,255))]
y=1480
for L,sz,c in v: d.text((85,y),L,font=F(sz),fill=c); y+=44 if sz>30 else 40
d.text((60,1845),'WATERMARKED EVIDENCE CANVAS · roadshowpractice bot-tracker · capture only, no engagement · child shown only as published post/film frame',font=F(24),fill=(150,160,175))
img.save(os.path.join(OUT,'BONER-BELONG-HERE-CANVAS-2026-12-24.png'))
# card 1600x900
card=Image.new('RGB',(1600,900),(10,12,18)); c=ImageDraw.Draw(card)
c.text((45,35),'BONER — REPOST? NO.',font=F(54),fill=(255,210,80))
c.text((45,100),'Assembled fundraising re-upload',font=F(36),fill=(140,220,255))
ls=['FB reel 1141091302283505','Dec 23, 2026 1:04 p.m. PT','45.8s · 1080×1920 · 49 Whisper cues','Scenes th0.40/th0.20: 1 / 10','183 reactions · 3 comments (12:36 PT)','','Film boy = Miguel, 8','“Kalen” = Tim’s son (dialogue)','Narration = Buchanan 5-yr-old story','Record does not carry encounter','Intent = Justin assessment']
y=175
for L in ls: c.text((45,y),L,font=F(31),fill=(240,240,240)); y+=46
im=Image.open(os.path.join(ROOT,'user/files',files[0][0])).crop((0,760,1284,2050)); im.thumbnail((620,700)); card.paste(im,(930,90))
c.text((45,855),'Turn = SRT cue, not proven speaker change · Whisper ours',font=F(22),fill=(160,170,185))
card.save(os.path.join(OUT,'BONER-BELONG-HERE-CARD-2026-12-24.png'))
print('done')
