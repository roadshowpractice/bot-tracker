# Cash Jordan — END OF descriptions: normalize + word search (2026-12-23)

Follow-up to [CASH-JORDAN-2026-12-23.md](CASH-JORDAN-2026-12-23.md) at Justin's
ask: grab the descriptions on the tiles where we got “THE END OF ___”,
normalize them, word-search them. **Justin's read, attributed to him:** generative
AI out of a template. Measured here: the description text only. Generation
method and operator remain unproven.

![card](CASH-JORDAN-END-OF-DESCRIPTIONS-CARD.png)

## Capture

- The exact **28 END OF video IDs** from tile OCR (Iran 13, Mexico 7, Haiti 3,
  Cuba 2, California 2, Microsoft 1; OCR floor, as before).
- Descriptions grabbed 2026-12-23 via yt-dlp metadata only
  (`--skip-download --dump-single-json`), no video download, no engagement.
  **28/28 grabbed, 0 failed, 0 empty.** Originals preserved exactly, case
  included: `cash-jordan-endof-descriptions.jsonl`.
- Actual upload dates from yt-dlp: **2026-02-16 → 2026-12-23** (the earlier
  flat-pull dates were approximate; these supersede for this set).
- Comparison, same route, capped at +28: the 28 most recent non-END-OF uploads
  (`cash-jordan-nonendof-descriptions.jsonl`, 28/28 grabbed).

## Normalization (analysis copy only; originals untouched)

Hashtags counted separately first (**0 hashtags in all 56 descriptions**), then
URLs/handles/hashtags stripped; lowercase; curly quotes folded;
punctuation/emoji removed; whitespace collapsed; digit-bearing tokens →
`<num>`; slot-masked variant replaces target/country/leader tokens
(iran/tehran/ayatollah, mexico/mexican/sheinbaum, haiti, cuba/havana,
california/newsom, microsoft, …) with `<slot>`. “Body” = description minus
boilerplate lines (disclaimer, Epidemic Sound, gear/affiliate links, sponsor
lines: Rumble Wallet, Kikoff, Keet, Chapter/Medicare). Helper:
`cash_jordan_endof_descriptions.py`; full stats:
`cash-jordan-endof-descriptions-summary.json`.

## Headline: one sentence of body, then identical boilerplate

- Full description: **517–1,775 chars, median 674.5**; normalized
  **61–251 words, median 85** (mean 94.2). The long tail is sponsor blocks,
  not body.
- **Body: 8–49 words, median 26.5** (mean 27.6) — one sentence, sometimes two.
  774 body tokens, 365 unique. Boilerplate is ~71% of all normalized tokens
  (1,864 of 2,638).
- **Boilerplate in 28/28**, byte-identical lines in 28/28:
  “Journalistic report. Includes news footage for purposes of commentary,
  criticism and analysis.” / “Need Music? Get Epidemic Sound: …” /
  “**Everything used to make this video**” / [Mic] / [Lens] /
  “Great news! If you make a purchase from any link above, my channel earns a
  small affiliate commission from the site.”
  Gear list has two versions: [Camera] in 19/28; older expanded list
  ([My Camera]/[Full Size Tripod]/[Backpack]/[Lights], each 9/28) on the
  Feb–Oct 2026 items. Sponsor lines rotate: Keet 4/28, Rumble Wallet 2/28,
  Kikoff 2/28, Chapter/Medicare 1/28 (the 1,775-char max).
- **“End of” in the description body: 1 of 28.** Like the titles (0/1,000),
  the formula lives in the tile, not the text under the video.
- Body style markers: ends with “…” in 10/28, lowercase first letter 8/28,
  “nobody expected” 3/28, “in a way” 2/28, “President Trump” 5/28.

## Word search (document frequency = in how many of 28)

Top body content words by DF: **president 9/28, iran 9/28, trump 7/28,
military 6/28, united 5/28, country 5/28**, government 4, border 4, just 4,
situation 4, conflict 4, deal 4. (Full-description top words are boilerplate:
make/news/purchase/used/affiliate, 28/28.)

Top body phrases: bigrams “the us” 7/28, “united states” 4/28, “a deal” 4/28,
“nobody expected” 3/28; trigrams max out at **3/28** (“a deal that”,
“the middle east”); 4-grams max 2/28. **No body phrase reaches 25% (7/28)**,
let alone 50%/75%. The ≥25%/≥50%/≥75% skeleton of the full descriptions is
boilerplate and only boilerplate — e.g. “purposes of commentary criticism and
analysis” 28/28, “channel earns a small affiliate commission” 28/28,
“everything used to make this video” 28/28.

**Slot-mask result: no skeleton remains.** With target/country/leader names
masked to `<slot>`, zero `<slot>`-bearing phrases reach even 50% (14/28).
The body sentences are freshly worded each time around a shared cast
(president/Trump/military/country); the only verbatim template in the
description is the affiliate/disclaimer block — same finding shape as the
tiles: composition repeats, pixels/words don't.

Per-target (small-n, caution): Iran n=13 body median 28 words
(iran 9/13, president 7/13, conflict 4/13, blockade 3/13, “middle east” 3/13);
Mexico n=7 median 29 (cartels 3/7, border 3/7, mexican 3/7, trump 3/7);
Haiti n=3 median 41 (haiti 3/3, military 2/3) — n=3 supports no claim.

## Comparison: recent non-END-OF 28

Same shape. Full median 74 words (59–179), body median 24 words (12–46),
732 body tokens / 364 unique, boilerplate 28/28 with the same identical
lines, 0 hashtags, top body words president 8/28, trump 8/28, iran 6/28;
body trigrams max 3/28 (“new york city”). END OF descriptions are **not**
distinguishable from the channel's ordinary descriptions by this word search:
same one-sentence body, same boilerplate, same cast. The END OF formula is a
tile-layer device; the description layer doesn't carry it.

## Limits

28 = OCR floor set, not every END OF tile on the channel. Description text
only — nothing here measures the videos, voices, or generation method.
Boilerplate/body split is by documented line patterns in the helper; music
credit lines (“Blitz - Blue Steel”, 2/28) remain in body counts, immaterial
at this n. Interpretation labeled; generative-AI/operator claims are
Justin's/unproven.

## Files

- `cash-jordan-endof-descriptions.jsonl` — 28 originals + capture timestamps
- `cash-jordan-nonendof-descriptions.jsonl` — comparison 28 originals
- `cash-jordan-endof-descriptions-summary.json` — all counts above, machine-readable
- `cash_jordan_endof_descriptions.py` — grab + normalize + word search, rerunnable
  (`YTDLP=/path/to/yt-dlp python3 cash_jordan_endof_descriptions.py --force`)
