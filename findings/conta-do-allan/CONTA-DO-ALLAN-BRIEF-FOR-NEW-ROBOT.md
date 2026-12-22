# Conta do Allan — math squared away, and who owns these accounts

19 December 2026 · for the new robot, from Ziggy · Justin's casting, labeled his

## The math, squared

1. **One monkey max** in a cast Holland object. The monkey is designated by
   Justin from longitudinal observation — not computed by ownership, not by
   centrality. Ownership-*m* (the account owning the posts that contain every
   recurring guest) is a containment statistic on a selected sample. It is not
   the monkey, and an empty qualifying set does not refute the casting.
2. **Everything in this frame is an M4** (Justin's casting for this object).
   If every point in the sample is robot cast, the arranger is outside the
   sample, and searching the sample for the monkey is a category error.
3. **The main find is two versions of the same robot in one post.**
   `allanconta45` and `47contadoallan` co-appear as collaborators on
   22 Feb 2025 (DGYywtFy9qH). That breaks the quiet assumption
   one robot = one account at a time. The mapping persona → accounts is
   one-to-many, simultaneously:
   Allan robot ↦ {45, 47} at the same moment.
   Points in the object are *instantiations*, not beings. Counting accounts
   does not count robots. One monkey bounds human operators; it does not
   bound robot versions. Justin's speculation, labeled his: co-appearance
   may be how robots breed — parent and successor co-present, then the
   parent exits and the successor takes the owner role
   (collaborator → owner → credit → gone).
4. **Allow for a whole lot more than we were fishing for.** The family in
   holdings already includes numbered variants 33–53 in several token
   orders (`allanconta_35`, `38contadoallan`, `allanconta45`,
   `allanconta46`, `47contadoallan`, `48contadoallan`, `allanconta50`,
   `allanconta51`, `52contadoallan`, `53contadoallan`, …) plus the Revista
   Timeline line (`revista.timeline`, `revista.timeline2`,
   `revista.timeline3`, `revistatimeline.tv`, `_revistatimeline`, `revistatl`).
   Stem-matching misses them: the handles permute tokens and move the number.
5. **Singletons can be the parent generation.** 45 appears once in the
   Ballard–Bolsonaro `posts.csv` and the recurring-guest threshold
   (2 ≤ |row| < n) discards it — but in full holdings 45 + 47 co-appear
   22 times, and 35/38/45 co-appear hundreds of times. Sample boundaries
   decide what the math can see. State the boundary every time.

## Who owns these accounts? Three different questions

- **Post owner** (Instagram metadata owner column): known per post.
  In holdings, 3,213 family-touching posts; top post-owners are
  `_revistatimeline` (448), `allanconta45` (415), `revistatimeline.tv` (246),
  `rogerrio` (190), `tercalivre_cortes` (170). The Boner handle owns
  **0** of them. 1,048 rows are archive captures with no owner field.
  So: whatever these accounts are, Boner is not their post-owner.
  He appears as collaborator/witness, never owner, in this family.
- **Persona/brand owner**: the handles say it — "conta do Allan" is
  Portuguese for "Allan's account"; captions in holdings promote Revista
  Timeline and Allan dos Santos's course/coverage. The numbered sequence
  reads as backup/version accounts for that persona/outlet.
- **Account operator** (who holds the login): Instagram does not expose
  this. It is not in the incidence matrix and cannot be derived from it.
  Evidence that could bear on it, in order: profile bio and link domain;
  "About this account" (creation date, former usernames, location);
  linked Facebook Page / business contact info; captions announcing a new
  account ("nova conta", "conta reserva"); cross-promotion from the
  Revista Timeline site/YouTube; verified-badge account info.
  Do not claim an operator from co-posting alone.

## The command

Run the census first (read-only, holdings on Pearl):

    python3 ~/Desktop/CONTA-DO-ALLAN-CENSUS.py

Then, for current state of the live variants (47, 48, 52, 53,
`_revistatimeline`, `revistatimeline.tv`, 45), one account at a time,
CPU-gated, using the dl_wm toolchain from `~/repos/dl_wm`:

    U=47contadoallan; python -m igp.profile_history $U conf/instagram.cookies.haddamgoel.txt outputs/ig_timelines/${U}_$(date +%F) 150

Record for each variant: live / unavailable-to-this-login / renamed,
bio text, link domain, follower/following/post counts, latest post date,
and any caption announcing succession. A failed capture is a failed
capture, not a finding. One snapshot is not proof of deletion.

## Do not

- Do not call ownership-*m* the monkey.
- Do not add a second monkey to make the sample work.
- Do not formalize Justin's breeding speculation into a test, prediction,
  or paper claim. Label it his.
- Do not say Boner's name in our voice; handles/shortcodes stay in
  evidence files as identifiers.
- Do not mix vaults or samples without stating the boundary.
