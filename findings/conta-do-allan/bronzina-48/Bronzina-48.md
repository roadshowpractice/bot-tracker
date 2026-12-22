# The recurring triple in Bronzina’s archive

19 December 2026 · Backfire research note · Fixed-publication symmetry

**Of 282 handles in the collaborator field, 130 occur on at least two posts. Only one group of three recurring handles has exactly the same publication history in this archive.** It consists of `48contadoallan`, `luis.lacombe` and `maxcardosobr`. They appear together three times in 3 hours, 20 minutes and 54 seconds. Each is absent from the other 3,199 collaborator lists.

**All three videos have the same publishing account, [@revistatimeline.tv](https://www.instagram.com/revistatimeline.tv/). All six permutations of the recurring triple survive the addition of those three ownership records.**

## The three witnesses

All times use the recorded publication timestamp, UTC, on January 13, 2025. Each row lists the same three handles above plus `sandrabronzina`.

| Source line | Time | Instagram publication | Live owner | Archived credits |
|---|---|---|---|---|
| 2214 | 16:09:06 | [DExZXtfxJws](https://www.instagram.com/p/DExZXtfxJws/) | `revistatimeline.tv` | sandrabronzina |
| 2215 | 17:26:05 | [DExik_CxhEr](https://www.instagram.com/p/DExik_CxhEr/) | `revistatimeline.tv` | sandrabronzina |
| 2216 | 19:30:00 | [DExw-Pdy8YS](https://www.instagram.com/p/DExw-Pdy8YS/) | `revistatimeline.tv` | none recorded |

The [48 profile](https://www.instagram.com/48contadoallan/) displayed “Allan dos Santos | Jornalista” and “48ª conta” on December 19, 2026, and linked to Revista Timeline. The number is the profile’s own ordinal claim. The archive gives publication dates, without dating the adoption of a handle or the addition of a collaborator. These records alone cannot establish that 48 preceded 47.

## Theorem and proof

Let B be the 3,202 distinct shortcodes in [sb.jsonl](sb.jsonl). For each handle h in the collaborator field let R(h) be the subset of B listing h. Fix every publication individually. Allow permutations of handles that preserve incidence. Include only recorded collaborators, without inserting an inferred owner or host.

**The full group is S₂²² × S₃², of order 150,994,944. On the recurring handles alone the induced group is S₂ × S₃, of order 12.** Exponents here denote repeated direct products.

A permutation preserves every fixed publication exactly when R(g(h)) = R(h) for every h. Thus it acts within each class of equal rows. Conversely every permutation within a class preserves every incidence, and these choices are independent. The group is therefore the direct product of the symmetric groups on the classes. The exact partition gives the following counts.

| Domain | Singleton classes | Pairs | Triples | Order |
|---|---:|---:|---:|---:|
| All 282 handles | 232 | 22 | 2 | 2²² × 6² |
| 130 recurring handles | 125 | 1 | 1 | 2 × 6 |

The surviving pair is `lalibertadavanza.tuc.oficial` and `lisandrocat` on lines 2381 and 2384. The other triple occurs only on line 1896. This exhausts all nonsingleton classes among recurring handles. The Allan triple also survives when credits are added as a separate relation because none of those three handles has any caption credit anywhere in the file. This last check concerns the triple alone.

## The symmetry survives ownership

On December 19, 2026, a logged-out Instagram check of each linked publication showed the byline **revistatimeline.tv and 4 others** and identified the video as published by TIMELINE TV on January 13, 2025. The archive supplies the four collaborator names. Here “owner” means the publishing account Instagram displays. The byline leaves the identity of the operator and the source of the video files open.

**Proof.** Keep every post fixed. Add the three observed owner assignments to the collaborator and credit records. Each assignment points to the same account outside the triple. Every permutation of Allan 48, Lacombe and Cardoso fixes that owner and preserves each collaborator and credit row. Hence all 3! = 6 permutations remain automorphisms. The group acting on the triple is still S₃. ∎

Why three rather than four? On these three posts alone, ownership leaves all four collaborators interchangeable. Bronzina’s separate credits on the first two posts distinguish her from the other three. Her wider collaborator history also distinguishes her independently. Either distinction leaves the same triple.

## Where the lattice enters

The row sets live in the Boolean lattice of subsets of B, ordered by inclusion. All three handles map to **one lattice element**. If we retain only distinct subsets we lose the three interchangeable labels. The S₃ acts on the labels above that element and fixes the subset itself.

One explicit lattice-ordered group associated with these records is the additive group of integer vectors indexed by handles, ordered coordinatewise. Meet and join are coordinatewise minimum and maximum. Addition preserves both operations. Permuting equal-row coordinates preserves these operations and fixes every publication’s indicator vector. This realizes the measured finite symmetries as automorphisms of a lattice-ordered group. The archive alone does not specify a unique such construction.

**Why 48 needs care.** A finite lattice-ordered group has a greatest element, the join of all elements. Every left translation preserves that greatest element, so by cancellation every translating element is the identity. Hence a nontrivial finite symmetry group cannot itself be lattice-ordered compatibly with multiplication.

An order-48 subgroup can be constructed by combining the recurring triple with any three disjoint pair classes (6 × 2³). At least two of those pairs must be one-post classes. The data give no preferred choice of those three pairs. This direct product has a central subgroup of order eight, whereas the signed permutation group on three coordinates has center of order two (only the two uniform signs commute with all signs and permutations). Equal orders do not identify these groups.

## Scope and reproduction

The result concerns the supplied snapshot, October 23, 2014 through October 16, 2026. It differs from Bronzina16, which selected joint publications with Ballard. The JSONL has no owner field. The live check adds three bylines. Ownership on the other 3,199 posts remains untested. The triple establishes identical recorded collaborator incidence. It cannot determine who published first, who operated an account, or whether the media came from a shared source.

Run `python3 verify_bronzina.py sb.jsonl` with Python 3.8 or later. The live bylines are a separate observation. The verifier checks the input digest, unique publication count, both group orders and the credit-sensitive triple. It prints all nonsingleton classes with their shortcodes.

SHA-256 of sb.jsonl  
`cac7aca22ceb772d36a392d230d6e1e8e598dc08af90d8e3d1e1d8b2a4e3369e`


## Publication verification — 19 December 2026

The original archive bytes match the SHA-256 above. The supplied verifier completed successfully in a separate execution for this release; see [verification.txt](verification.txt). The three owner assignments are observations reported in the research note, not independently recaptured during this publication pass. A fresh public access attempt did not retrieve the Instagram pages; this does not establish deletion or account status. All dates in the witness table are archived `taken_at` values, not profile creation dates. The diagrams are generated summaries, not Instagram screenshots.
