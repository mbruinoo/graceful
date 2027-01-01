**No gap found** in [`holes_B.md`](../../../notes/proofs/holes_B.md): §3 (b), "More holes", the two-hole "exact" remark, the double star, the star, and §§1, 2.

# Fresh reader for the holes page (1 January 2027 UTC; AI reader)

Brief: [fresh reader](../../../notes/briefs/2027-01-01_holes_fresh_reader.md). Program: [`check.py`](work_holes_fresh/check.py) (`python3 check.py`, seconds, one thread). Status words are the helm's to set.

| item | by hand | by program |
|---|---|---|
| §3 (b), k = 1, p ≤ t + 1 is an α-piece | No gap found. c = 0 and c = p: one block is a single number or empty, same inequalities hold. p = t + 1: c = p would give lengths p … 2p − 1 inside a block of width p, impossible since p ≥ 2. e = −1: the mirror keeps lengths. | every labelling with p ≤ 8, both directions: 6,294 (t ≤ p + 3, p = 0 included), none fails; first non-α-piece is at p = t + 2 for t = 1 … 6 (**Observation**, p ≤ 8) |
| k ≥ 2 gives p ≥ (k − 1)t | count argument, no gap found | no hole below it, p ≤ 7, t ≤ 9, k ≤ 7 |
| double star, star | both as stated; neither is an α-piece | t ≤ 100 |
| "More holes" p ≥ t(t − 1); exactness k₁ = 1, k₂ = t₁ + 1 | No gap found. At most one stretch is at most t. | lengths only: t₁, t₂ ≤ 40; j = 2, 3, 4 with t ≤ 8 |
| §§1, 2, and t = 0 | No gap found. At t = 0 a hole is a graceful labelling with w on c; H2 with t₂ = 0 is Lemma H, with t₂ = t it returns the same hole. | not run |

Also: [`check_holes_B`](check_holes_B) was re-run and gives the counts in §6 of the page; the labellings behind the two figures skip the numbers and lengths the captions say. Koh, Tan and Rogers Theorem 7 was compared with [our notes](../../../notes/papers_read_5.md) §3 only, not with the paper.

**Wording repairs made in the page** (no argument changed):

1. §3, e = −1 remark: "before mirroring back" to "after mirroring back" (before the mirror, w is the largest number below the gap).
2. §4, first paragraph: added "with w₁ on c₁ and w₂ on c₂", which the gloss of two holes had left out.
3. §5, first bullet: added "(for e = −1, mirror x → p + t − x first)", since Theorem 7 puts the node below the gap.
