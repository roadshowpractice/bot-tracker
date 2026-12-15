# Précis: The players, grouped by voice

Dec 15, 2026. Protolith long t_0J3UYn1b0, "Revelation or
AUTHORITY? Esoteric Mormon vs Orthodox Christian" (Dec 4).
Justin: group according to player. How many speakers are there?

## Who the description says is in the room
- **Latter-Day Chad (William Woodall)** — the Esoteric Mormon.
  Self-identifies in the audio: "I was excommunicated recently
  from the mainstream church" (turns at ~111 s, ~195 s, ~223 s).
- **Joey Jux** — the Orthodox Christian. His lines per description:
  prophecy ended with the apostles; Joseph Smith "just another
  Muhammad" (Muhammad lines at ~32 s, ~742 s).
- **The host / panel** — Digital Social Hour's "Outnumbered."
  Someone says "welcome William up" (~81 s): a third voice,
  introducing Chad. The scheduled guest "didn't show up," so the
  panel improvised.

That is **three players** by the record: Chad, Joey, and host.

## What the robots hear
- Forced-2 split: 300 turns, medians 200 / 190.5 Hz. Two labels
  for three players — one player is being absorbed.
- Per-clip pitch, k=3: clusters of 127 / 96 / 77 turns at
  ~146 / 192 / 151 Hz. Three clusters for three players.
- k=4–5 agree slightly better with Google's 149 voice-change
  marks (73% / 72% vs 65% at k=3), which may mean a fourth
  occasional voice (panel member, producer, laughter) — or pitch
  splitting one player's range. Not proved either way.

## Grouping rule going forward
Group by player, anchor first:
1. Anchor turns by self-identification and description lines
   (Chad = excommunication lines; Joey = Muhammad/prophecy lines;
   host = welcome/introduction lines).
2. Assign each anchor's pitch cluster to that player.
3. Every turn inherits its cluster's player; marker on the
   midpoint still: color + player initial + pitch.
4. Turns whose cluster conflicts with an anchor stay flagged,
   never silently relabeled. Corrections visible.

## Caveat
Cluster-to-player assignment is a labeling hypothesis until the
anchors are checked turn by turn. Pitch ranges overlap; this
groups voices, it does not forensically identify persons.
