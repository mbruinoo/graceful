# Deciding read of README §43.10 (29 Dec 2026)

Read: [`long_arms_8_B_29dec.md`](../../../notes/proofs/long_arms_8_B_29dec.md), first and whole; then README §43.4 and §43.10
and §§0–4 of [`lobster_deg3_27dec.md`](../../../notes/proofs/lobster_deg3_27dec.md). Only after the hand check: the first
verdict of [`long_arms_7_A.md`](long_arms_7_A.md) (for its format). The authors' programs were not opened.
(The brief asked for this report under another file name; renamed, because that name contained a model name.)

**Theorem 1 (balanced junctions, any height): stands.**
**Theorem 2 (sizes free of the height): stands.**
Both rest on Statement D, which was not re-examined here. Three wording repairs, below; none changes a status.

## Where I expected trouble
Not written down before attacking, as the brief asked: these were noted while reading. An old edge whose boundary is the gap
itself; a free point moved twice; margins of F, which later becomes part of a P; a hole of an end stretch in Theorem 2 with no
second row; two ends on one colour; "nodes" against "length".

## The six points of the brief

1. **The rule.** Boundaries: P's, F's, and three new ones, for three new edges. An old edge across the gap whose boundary is
   the gap or above it is off by −w (upper point +w, boundary +w), so its free point goes up w; below the gap, down w. When A is
   the last block, the boundary above R is the one between the two lines, crossed only by u–(root of F), whose F end is free.
   One free end per piece, so one shift per insertion. A free point *can* move again at later levels; it has m(P) = m(N) + w to
   spend, w of it at this level, so at least μ is left at the root. As part of an F it does not move.
2. **(a), (b), (c).** Repeat as written. An end stretch with t < s/2 (cut end pinned at the bottom, root on top), one uncut
   piece (one end unused) and a parent stretch (pinned at the bottom) all give opposite rims. F need not satisfy (a): only the
   boundary above R matters later, and no edge inside F crosses it.
3. **Tables.** All eight formulas for x and z re-derived. Theorem 1: overlap needs B ≤ 3S − w; β(N) ≤ 8b + 14W, and the
   step closes. Theorem 2: the four cases meet end to end; needed / given: R1 4W/6W, R3 7W/10W, R2 6W/10W and 3.7W/5W past B's
   hole; in S's hole 4.7W/6W and 3.7W/6W. 7.1: c(S_F) + m(F) < 2.77W < A, and the two intervals for t_F do meet.
4. **Rough to real.** Signs, 8K + 3 and 8K + 4, and the 2E bound (the upper block is counted once in D_x − D_y or as an end,
   never more than twice) are right; both colours of either end. Depth and place asked are integers inside the piece.
   K and E right.
5. **Statement D.** Each request counts both ends from one rim, has the smaller number 0 or 1, the larger at least 7, and so
   different places on one colour. It allows words to be read from either end and ends 0 0. Pieces have ≥ 26 letters, so
   20 inner ones; condition 5 then rules out both cases of Lemma 1.
6. **README text.** Same as the proof file except repair 1.

## Wording repairs
1. **README §43.10, first sentence.** It does not say that the top junction also has a parent stretch with a free far end, and
   that this stretch is not an "end stretch" for ℓ. As it reads, a top junction with three large branches could be thought
   covered (it is not), or ℓ could be taken over the top stretch too (then condition 1 contradicts itself). Add: "one stretch,
   the parent stretch of the top junction, has its other end free; it is not counted as an end stretch".
2. **Proof file §2.** |N| is used both for nodes and for length, and junctions have 1 node but length 0. So |N| = B + S + w
   holds for lengths only. The two differ by less than 2^H. This is harmless: w ≥ 1520·2^H, and the tightest inequality has
   more than 1W to spare (Theorem 1: about 0.09 S). One line in 2.1 is enough: "|N| is the length from here on".
3. **Proof file §3, Stacking.** "Exactly when" should be "if": sums may also be exchanged between boundaries. Only "if" is used.

## Own test
[`midpoints.py`](work_long_arms_8_C/midpoints.py) (`python3 midpoints.py 150 2`; seeds 1 to 4 were run). It assigns no boundary to any edge.
It builds the line and tests that the midpoints of the edges are, as a multiset, the boundaries; then (b)–(d); then integer
node counts with colour differences pushed to 2e (same sign, mixed or random), every joining sum = M − 1, and every request against Statement D
without its count mod 2. Conditions 1 to 4 are asserted in **nodes**; for Theorem 2 condition 3 is at its limits.

| what | asked | not reached | failures |
|---|---|---|---|
| Theorem 1, heights 1–5, random root positions | 6,120 | 6 (allowed: β > 0) | 0 |
| Theorem 2, heights 1–6, both ends of 7.2's interval, near the holes and row changes, random | 23,460 | 0 | 0 |
| control: Theorem 2's sizes with equal branches, at the holes and row changes | 600 | 600 | |
| control: free points not moved | | | caught |
| control: a pinned–pinned end on place 1 | | | caught |

Not done: no whole tree was labelled, Statement D was not rerun, and condition 5 on words is used only through its colour bound.
