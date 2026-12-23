# Ghost Soldier TikTok trailer — scene workup + Wyoming setting test

Justin’s read going in: figure out where in Wyoming this could be, because it
doesn’t work in any setting. Tested below, not assumed. Short version: he’s
right about the trailer geography — no single Wyoming place holds all of it —
because it isn’t Wyoming. It’s Romania.

![Card](GHOST-SOLDIER-TIKTOK-CARD.png)
![Scene canvas](GHOST-SOLDIER-TIKTOK-SCENE-CANVAS.png)

## Provenance

- Source link Justin supplied: https://www.tiktok.com/t/ZPFQL6TRL/
- Canonical post: https://www.tiktok.com/@ghostsoldiermovie/video/7720365802209250573
- Account: @ghostsoldiermovie (“Ghost Soldier Movie”)
- **Post date: 2026-12-17 12:02:29 PST** (createTime 1797537749).
  Capture date: 2026-12-23 ~10:28 PT. Upload supplied by Justin same day.
  Poster/post/capture dates kept separate.
- Caption exactly as shown: “Though I walk through the darkest valley, I will
  fear no evil. Jim Caviezel stars in GHOST SOLDIER - NOW PLAYING exclusively
  in movie theatres. Get tickets now.” No hashtags in caption.
- Counts at capture: 111,400 plays, 4,825 likes, 66 comments, 646 shares.
  TikTok metadata duration: 43s.
- Uploaded file analyzed: 47.76s, 768×576 (4:3), 23.976 fps H.264,
  AAC stereo 44.1 kHz, 6,311,648 bytes,
  sha256 `9b9e4e864aa50b30b3fe91bd586dd1118b29a25fe4a96c93389b802b7cc0b1f6`.
  Trailer content ends ~43.75s; last ~4.0s is TikTok’s own end card, which
  reconciles the 43s post duration with the 47.76s upload.
- Source-file comparison: logged-out page metadata captured; direct media
  download returned a 517-byte block response, so byte-identity with the
  upload is **not** hash-verified. Failed download ≠ finding; workup is from
  Justin’s uploaded file. No login, no engagement.
- Method: ffmpeg scene score >0.35 → 42 cut points; flash segments <0.25s
  merged → **40 canvas segments**. Helper: `make_ghost_soldier_tiktok_canvas.py`;
  cuts in `scene-cuts.json`. Audio present (mean −24.7 dB); no local Whisper
  in this environment, so no speech transcript is claimed — overlay text
  below is read visually from frames. Psalm 23 fragments are the trailer’s
  spine; wording is the trailer’s, shown in caps as rendered where legible.

## Scene breakdown (40 segments)

### Act 1 — Home / prayer / the land (0–8.6s)
| # | Time | Shown | Overlay / function |
|---|---|---|---|
| 1 | 0.00–1.08 | Caviezel (Fitz) at family table | Prayer opens; hero placed inside a family, not alone |
| 2 | 1.08–2.67 | Woman in scrubs (Sophia) at table | The household he’s attached to |
| 3 | 2.67–3.46 | Older gray-bearded man (Javier) + boy (Jack), hands joined | Three generations; stakes named visually |
| 4 | 3.46–5.05 | Aerial: emerald river/reservoir in steep forested gorge, cliff road | “HE MAKES…” — land as gift; geography problem starts here |
| 5 | 5.05–7.17 | Caviezel in field at sunset | “JIM CAVIEZEL” star card |
| 6 | 7.17–8.63 | Forested hills, pasture | “THE STAR OF SOUND OF FREEDOM AND THE PASSION OF THE CHRIST” |

### Act 2 — Threat arrives (8.6–18.7s)
| # | Time | Shown | Overlay / function |
|---|---|---|---|
| 7 | 8.63–10.26 | Corporate boardroom, long table | The money: Brownstone |
| 8 | 10.26–10.80 | Man dragged/kicked in vineyard rows, woman + child behind | Coercion on the land itself |
| 9 | 10.80–11.43 | Older couple at gunpoint, pistol in frame | Holdouts threatened |
| 10 | 11.43–12.01 | Hooded/masked armed man backlit | Mercenaries |
| 11 | 12.01–12.76 | Suited villain speaking (Ty Bell type) | Corporate face of the threat |
| 12 | 12.76–13.97 | Fitz + boy by wide lush river, forested hills | Fitz as protector; river = the prize |
| 13 | 13.97–14.76 | Boy grabbed/shielded, close | Child in danger |
| 14 | 14.76–15.22 | Armed man in beanie with rifle (hunter/mercenary) | Guns on the riverbank |
| 15 | 15.22–16.39 | Fitz draws compound bow | His signature: warning arrow, not a rifle |
| 16 | 16.39–17.60 | Riverbank standoff, armed men + boy, bow POV | Bow vs. rifles |
| 17 | 17.60–18.23 | Man filming/raising weapon in green woods | Escalation |
| 18 | 18.23–18.69 | Two armed men gesturing by river | Backing down / arguing |

### Act 3 — Escalation: home burned, arsenal out (18.7–25.6s)
| # | Time | Shown | Overlay / function |
|---|---|---|---|
| 19 | 18.69–21.02 | Night: silhouetted man before lit ranch house | Attack coming |
| 20 | 21.02–21.56 | White-hot blast/flash in barn doorway | Ignition |
| 21 | 21.73–23.82 | House fully burning, fire truck | Hernandez home destroyed |
| 22 | 23.82–24.48 | Fitz before weapons table, classical painting behind | The hidden arsenal / lab |
| 23 | 24.48–25.57 | Hands on high-tech rifle | “Weapons no one has ever seen” |

### Act 4 — Psalm climax montage (25.6–40.1s)
| # | Time | Shown | Overlay |
|---|---|---|---|
| 24 | 25.57–26.28 | Rooftop/ridge sniper firing, domed skyline behind | “THOUGH I WALK” |
| 25 | 26.28–26.99 | Fitz in tactical gear advancing, town + green hills | “THROUGH THE VALLEY” |
| 26 | 26.99–28.36 | Night-vision helmet emerging from water | “OF DEATH” |
| 27 | 28.36–30.49 | Man thrown/falling by green vehicle at night | “I WILL…” |
| 28 | 30.49–31.95 | Fitz + boy in foggy woods, finger to lips | “YOU ARE…” (with me) |
| 29 | 31.95–32.99 | Body crashing through glass roof/skylight | — |
| 30 | 32.99–33.28 | Water fight, tactical gear | “YOU PREPARE A…” |
| 31 | 33.45–33.99 | Splashing fight through water/glass | “TABLE BEFORE ME” |
| 32 | 33.99–35.95 | Indoor shootout, muzzle flash | “OF…” (in the presence of…) |
| 33 | 35.95–37.50 | Close confrontation, older man + Fitz | — |
| 34 | 37.50–38.41 | Corridor/lab fight | — |
| 35 | 38.41–39.16 | Explosion filling frame | Climax |
| 36 | 39.16–40.12 | Back at family table, Fitz | “AMEN” — prayer closes the loop |

### End cards (40.1–47.8s)
| # | Time | Shown |
|---|---|---|
| 37 | 40.12–42.29 | “GHOST SOLDIER” title |
| 38 | 42.29–42.96 | “NOW PLAYING EXCLUSIVELY IN MOVIE THEATRES,” PG-13, Mandalay, #GhostSoldierMovie, GhostSoldier.movie |
| 39 | 42.96–43.75 | Same over explosion; Columbia Pictures |
| 40 | 43.75–47.76 | TikTok end card (@ghostsoldiermovie) — platform, not trailer |

## Plot, in three layers

**(a) What this trailer alone implies.** A prayerful, family-attached veteran
in lush ranch country; a corporation in a boardroom; armed men coercing
older landowners in a vineyard and by a river; a boy endangered; the hero
answers first with a bow, then — after a house is burned — with a hidden
table of advanced weapons, night-vision gear, sniping and room-clearing,
all scored to Psalm 23 and bookended by grace at the table. The trailer
never says *why* the land is wanted, who the corporation is, or that the
hero designs weapons for the government. Faith + family + arsenal is the
whole pitch.

**(b) Published synopsis.** Henry “Fitz” Fitzgerald (Caviezel), former
Special Forces/Green Beret, lives off-grid in Wyoming designing advanced
weapons for a U.S. military research agency (DARPA in reviews). Brownstone
Interworks — Bahrain-backed — is forcing holdouts in fictional **Valentine,
Wyoming** to sell land and water rights for AI-data-center cooling;
mercenaries under Graves (Garret Dillahunt), later Mirko (Beau Knapp),
burn the Hernandez home; Fitz protects Javier, Sophia and Jack Hernandez,
aided by Sheriff Heidi (Olivia Thirlby). Official-style logline via Rotten
Tomatoes: a solitary ex-Special Forces weapons developer becomes “a one-man
war they can’t win” when a foreign corporation seizes his neighbors’ land.
Sources: Rotten Tomatoes synopsis
(https://www.rottentomatoes.com/m/ghost_soldier), Screen Anarchy review
(https://screenanarchy.com/amp/2026/11/ghost-soldier-review-as-rote-routine-and-generic-as-the-title-suggests.html),
Bollywood Hungama review/synopsis
(https://www.bollywoodhungama.com/movie/ghost-soldier-english/critic-review/ghost-soldier-english-movie-review/ghost-soldier-is-a-mediocre-action-entertainer/),
CBR (https://www.cbr.com/ghost-soldier-is-john-wick-meets-ghost-recon/).

**(c) Divergences / withholdings.** The trailer sells a faith-and-family
western; the film, per reviews, is a data-center land/water grab with a
DARPA weapons lab under an abandoned mine, a corrupt mayor, New York and
Arlington material, and a Middle East sniper coda — none of which the
TikTok cut shows or hints at. The domed skyline behind the sniper (#24) is
the one visual leak that this “Wyoming town” contains a European-looking
city. The vineyard (#8) likewise belongs to the shooting location, not to
ranch Wyoming.

## Wyoming setting test

**Stated setting:** fictional Valentine, Wyoming (reviews + Indonesian
censor synopsis, https://lsf.go.id/en/film/ghost-soldier/1751). No real
Valentine, Wyoming anchors it.

**Trailer geography vs. Wyoming, item by item:**
- Emerald reservoir/river in a steep, densely forested gorge with a cliff
  road (#4): Wyoming has reservoir gorges — Flaming Gorge, Boysen/Wind
  River Canyon, Bighorn Canyon — but they are arid red/buff rock with
  sparse juniper, not wall-to-wall green deciduous/conifer forest to the
  waterline. This reads Carpathian.
- Lush wide river, green hills, boy in shirtsleeves (#12, #16): closest
  Wyoming analogues are the Snake River bottom near Jackson, the
  Wind River near Dubois, or Bighorn foothill creeks in June — green for a
  few weeks, cottonwood bottoms, but with sagebrush benches and big dry
  sky above, not enclosed humid-looking forest hills.
- Vineyard rows (#8): essentially no commercial wine-grape vineyard
  landscape in Wyoming ranch country; high elevation + short season.
  This is the single hardest shot to place in Wyoming.
- Green pasture/forest hills (#6): Bighorn or Snowy Range foothills,
  Black Hills edge (NE Wyoming) come closest — ponderosa parkland, still
  drier, more open, different light.
- Domed skyline behind sniper (#24): no Wyoming town of Valentine’s implied
  size has that silhouette; Cheyenne’s capitol dome is one dome on a flat
  high-plains grid, not a clustered old-city skyline under green hills.
- Ranch house/barn, boardroom, lab interiors: portable anywhere; they
  neither prove nor break Wyoming.

**Closest plausible Wyoming:** a June composite of Bighorn foothills +
Wind River bottom + Black Hills ponderosa could fake individual shots
(#6, #12, #28). It still fails as one place: no Wyoming locality combines
emerald gorge reservoir + vineyard + lush enclosed river valley + domed
city within one small town’s story geography. Justin’s “doesn’t work in
any setting” is too strong for single frames, right for the assembled
place.

**Actual filming location:** Romania, summer 2025, under working title
*Archangel* (script originally *Headwaters*), explicitly doubling for
Wyoming, with Romania’s cash rebate and Bucharest-based Alien Films as
local producer — Screen Daily
(https://www.screendaily.com/news/archangel-starring-jim-cavaziel-and-ashkenazi-drama-lost-paradise-among-recipients-of-romanias-cash-rebate/5217742.article).
Director/producer confirm entire production filmed in Romania, mostly
country locations (https://familyentourage.com/the-making-of-a-modern-day-hero-ghost-soldier-filmmakers-on-military-family-and-patriotism/).
Cast posts place the farm set and Bucharest/Heaven Studios. Secondary
location sites suggest Bucegi Mountains / Lake Bolboci / Cheile Tătarului
as visual matches for the gorge-reservoir material
(https://4filming.com/ghost-soldier-2026-filming-locations/) — **possible
matches, not production-confirmed**; treat as such. Bucharest environs
explain the domed skyline and vineyard: Wallachian wine country and a
capital city asked to play a Wyoming town.

**Verdict:** Valentine, Wyoming is a label pasted over Romania. The
trailer’s geography is internally consistent as Carpathian foothills +
Bucharest; as Wyoming it is a composite that no single real place
satisfies.

## Limits
- One 44s trailer cut; full film may contain more convincing Wyoming
  dressing (and more Romania).
- No speech transcript (no local Whisper); overlay text read from frames,
  some Psalm fragments partially legible at midpoint frames.
- Exact Romanian sites beyond Bucharest base/countryside are not
  production-confirmed in sources found; Bucegi/Bolboci is a visual-match
  hypothesis from secondary sites.
- Character names from published synopses/reviews, not from the trailer.
