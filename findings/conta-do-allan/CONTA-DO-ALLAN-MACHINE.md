# CONTA-DO-ALLAN — machine-readable record

Version: 2026-12-19. Audience: agents. Human version: CONTA-DO-ALLAN-HUMAN-EN.md.
Rule: handles/shortcodes below are identifiers. In prose voice use Boner/Hoder for the
Boner handle; never expand it. Casting statements are Justin's, labeled. Speculation
is labeled and must not be formalized into tests, predictions, or paper claims.

## 1. Claim

C1. Persona-to-account mapping is one-to-many simultaneous. One public persona can
    occupy >=2 account positions in a single post. Therefore: points in a Holland
    object are instantiations, not beings; account count != robot count.
C2. Ownership-m (containment statistic on a selected sample) does not designate the
    monkey. Casting is Justin's longitudinal designation; at most one monkey per
    cast object; never add a second monkey to fit a sample.
C3. Sample boundary determines guest set and qualifying set. Conditioning on an
    account's universal presence removes it from the recurring-guest set by
    definition (2 <= |row| < n). Report exclusions before qualifiers.

## 2. Evidence — four-post sample (posts.csv, verified 2026-12-19)

| date | shortcode | owner | collaborators | credit |
|---|---|---|---|---|
| 2025-02-22 | DGYywtFy9qH | vicky_richter_journalist | 47contadoallan, allanconta45, jamiledavies, BONER_HANDLE | BONER_HANDLE |
| 2025-06-29 | DLgAz2ZTX9Q | 47contadoallan | _revistatimeline, BONER_HANDLE | revista.timeline2 |
| 2025-07-01 | DLkP8m2sC7z | 47contadoallan | _revistatimeline, BONER_HANDLE | BONER_HANDLE |
| 2026-10-06 | DeKigAPBfuN | _revistatimeline | mariofriasoficial | 47contadoallan |

Ownership-m: rows 1-3 -> {47contadoallan} unique qualifier, rests on one recurring
guest (_revistatimeline, n=3). Rows 1-4 -> empty set; forced because BONER_HANDLE
appears under two owners (vicky_richter_journalist, 47contadoallan) and owns none.
Leave-one-out: drop row1 -> 47 qualifies; drop row4 -> 47 qualifies; drop row2 or
row3 -> empty. Counting row4 credit as participation -> still empty.
Degeneracy warning: zero guests, or candidate as sole guest, makes every owner
qualify vacuously. No null model attached; "qualifies" carries no probability.

## 3. Evidence — holdings census (2026-12-19)

Corpus: dl_wm outputs/ig_timelines/**/*.jsonl. 118,460 unique shortcodes, deduped
preferring owner-bearing rows. Holdings counts from egocentric captures; NOT a
census of Instagram. Script: CONTA-DO-ALLAN-CENSUS.py (Pearl Desktop, read-only).

Family: numbered variants approx 33-53, permuted token orders (allanconta_35,
38contadoallan, allanconta45, allanconta46, 47contadoallan, 48contadoallan,
allanconta50, allanconta51, 52contadoallan, 53contadoallan, + 33-44 variants).
Parallel line: revista.timeline, revista.timeline2, revista.timeline3,
revistatimeline.tv, _revistatimeline, revistatl. dossantos47: 0 appearances.

Family-touching posts: 3,213. BONER_HANDLE post-owner count: 0.
Top owners: no-owner-field 1,048; _revistatimeline 448; allanconta45 415;
revistatimeline.tv 246; rogerrio 190; tercalivre_cortes 170; luisduartebr 68;
caroldegasperibr 52; revista.timeline3 46; 47contadoallan 43.

Variant owner/collaborator/credit, holdings date range:
47contadoallan 43/1176/452, 2018-10-20..2026-11-19 (2018 = single outlier, next
2024-11-20; do not build on it). _revistatimeline 448/479/72, 2025-02-11..2026-11-21.
allanconta45 415/427/80, 2024-07-03..2025-04-25. allanconta_35 15/318/0.
38contadoallan 4/300/6. allanconta46 7/271/7. revistatimeline.tv 246/19/9.
48contadoallan 29/170/3. revista.timeline3 46/71/0. revista.timeline2 0/0/77.

Co-appearances (owner/collaborator): 47+_revistatimeline 441; 35+45 289; 38+45 277;
35+38 267; 48+revista.timeline3 46; 45+revista.timeline3 42; 45+48 38;
47+revista.timeline2 25; 45+47 22. Co-appearance of versions is the norm.

## 4. Evidence — external record

E1. STF Inquiry 4,970 (Brazil). Federal Police final report 2025-08-20 (eDoc 224),
    quoted in order dated 2025-09-16, published 2025-09-18. Verified by Ziggy
    2026-12-19 against escavador.com/diarios/6125356/STF/P/2025-09-18/1423866878.
    Police statement (desobediencia): Allan dos Santos repeatedly created new
    profiles to republish court-blocked content; investigation identified e.g.
    @allanconta44, @allanconta45, @47contadoallan, created and used after earlier
    profiles were blocked. Attribution: investigators' claim, quoted by the court.
E2. Same order: PF requested, court granted 2025-04-07, Meta registration data
    incl. IP/port and creation timestamps for "AllanConta46" and "AllanConta47",
    plus posts 2024-06-01..2025-03-25.
E3. Profiles observed 2026-12-19 (counterpart report, not independently verified):
    allanconta45 "Allan dos Santos | Jornalista", 327K followers, Revista Timeline
    subscription link. 47contadoallan same display name, verified, 1,744,456
    followers, queroserlivre.com link. Both live.
E4. Live capture attempt 2026-12-19: public HTTP 200 all variants; profile_history
    0 posts all variants and latterdaychad control 0. Cookie refresh FAILED,
    marked failed at Justin's direction. Failed capture, not a finding. Do not
    cite as absence/inactivity. Amendment: CONTA-DO-ALLAN-LIVE-2026-12-19.md.

## 5. Model rules (adopted)

R1. Family is unit of analysis. Detect families under token permutation and
    number migration; stem matching fails (allanconta45 vs 47contadoallan).
R2. Handles = distinct points. Persona = separate record linked to points.
R3. Retain singletons; possible parent generations. No recurring-guest threshold
    without reporting erased points.
R4. Rename (one ID, names in sequence, no self-co-appearance) != replacement
    (no overlap) != simultaneous versions (co-presence, role relay).
R5. Operator/login holder: NOT exposed by Instagram, NOT derivable from incidence.
    Admissible evidence: bio/link domain, About-this-account, linked Page/business
    info, succession captions, cross-promotion, court/police records (E1/E2).
R6. Justin's casting for this frame: everything in frame is M4; arranger outside
    sample. Empty ownership-m is then expected and does not touch casting.
R7. Justin's speculation, labeled, unverified, do not formalize: two versions in
    one post "might be how robots breed."

R8. Justin's designation, 2026-12-19 17:48 PT, verbatim: "it sure looks like a
    Holland group for me." Cast accordingly: family = Holland object, points =
    instantiations, everything in frame M4, arranger/monkey outside sample,
    one monkey maximum, never a second monkey to fit the sample. Designation is
    Justin's, labeled his; evidence cast on is sections 2-4.

## 6. Open work

O1. Margin-preserving null model for ownership-m at family scale.
O2. Family-scale rerun with census script; boundary sensitivity reported.
O3. Token-permuted family scan on DH22/Bronzina object.
O4. Independent verification of E3 profile figures.
O5. Images, then Portuguese (Brazilian) release, at Justin's direction.

## 7. Provenance

Counterpart draft: Pearl Downloads/M4-Allan-dos-Santos.md (2026-12-19 16:35 PT).
Counterpart answer: Pearl Downloads/M4-Allan-dos-Santos (1).md (17:32 PT, 10,192 B)
— adopted C1-C3, supplied E1/E3. Briefs: CONTA-DO-ALLAN-BRIEF-FOR-NEW-ROBOT.md,
CONTA-DO-ALLAN-COUNTERPART-BRIEF.md (Pearl Desktop). Census numbers: Ziggy,
2026-12-19. Distribution: Justin's own channels only, tiny steps; no Muse
public-share or Meta content review. Merrill Jensen side: forensic only.
