# Referee A: the lemma page (`src/lobster/LONG_ARMS_7.md`, with `LONG_ARMS_6.md` §§2–3), 29 Dec 2026

**Verdict: the lemma (§1), both certificates and Theorem A stand. `LONG_ARMS_6.md` §§2–3 stand. Theorem B needs one
condition written in (a wording repair, no new idea).** No counterexample. Separately, the page-five gap is a missing
citation, not a mathematical one: page two already covers those places with no colour condition.

## Expected weak places, written before attacking
1. The lemma's count: E used twice, the top-end bound, the junction cases.
2. "Mixed" read backwards (cut pieces).
3. Theorem B: "long" is one-directional, and X is read from the other end.
4. The page-five repair may be unnecessary (order I of page two also has G lowest).
5. Page six: the gap above the new root; which way a free end moves.

## Repair: Theorem B (number 3 above)
The join asks X to have its root on place 1, which is page two's Theorem 3: X′ is X with a *start* cut off the arm that
**carries X's root, read from that root**. "X any tree of three long arms rooted at the end of one" only gives that arm
long read from X's meeting node, and "long" does not survive reversal (an arm long from the meeting node may end
`… 0 0`; read from the root U then begins `0 0 0` and Statement D says nothing). **Write:** "the arm that carries the
root is long read from the root". Page five §2 has the same wording. (The short start of `LONG_ARMS_SHORT.md` may
weaken what is needed; not examined here.)

## Page five's end places
Confirmed as a gap **in page five's text**: it cites page two's Theorem 2, which has o(X) ≤ r(Y) + 3. But page two's
Theorem 1, **order I** (blocks G, U, Y, A, used exactly when o(X) ≥ r(Y) + 4) also has G lowest, with g on depth 0 or 1
and G's far end free. So the two orders together already put the far end of R on every low place for *every* colour
pattern, and inside out the top places. Built by program: 60 trees with o(X) ≥ r(Y) + 4, far end on the asked place
(`orderI.py`). So page seven §3 is correct but not needed for this; the sentence "which needs a colour condition" should
be changed.

## The lemma, by hand
- Place formula, sum condition ζx + ζy = 2M ∓ (Dx − Dy): right.
- |ζx − Lu| ≤ KΔ + 3 + β(x block); β(x block) + |Dx − Dy|, and at the top also β(y block), stay within 2E.
- Bottom: 2q + 1 ≥ Lμ − 4KΔ − 3 − 2E ≥ 17. Top: the same count. Much room.
- Pinned-pinned: neighbours force p = d; with a junction between, d − p ∈ {−1, 0, 1}. {1, 2} and 0 0 work.
- Three edge cases (junction as pinned end, unused end of a piece with a free cut end, the unused tip): fine.
- Theorem A: E ≤ 9n/25,000 + 1 ≤ n/2000; the lemma's bound holds from about n = 186,000; pieces have ≥ 300 nodes and at
  least 65 middle letters, so are mixed in both directions; the three ranges of places overlap (0.025 L < 0.029 L, and
  at the top 0.47 n < 0.475 L).

## By program (`work_long_arms_7_A/`, no code shared with the authors' certificate or build programs)
| what | result |
|---|---|
| `cert.py`: both certificates from page three's conditions, own variables (lengths), own matching of edges to boundaries | smallest margins 0.0109375 and 0.0015625; s0 ≥ 0.06 holds with them; 100,000 random points each, none outside every cell |
| `build.py`: own rough-to-real placement per the lemma, random biased pieces, Δ to 22, imbalance pushed to the bound (2E up to 0.79 Lμ), tree tested as a graceful α-labelling from the definition | ends: 190 trees to 58,777 nodes; inner: 45 trees to 53,192 nodes; 0 failures |
| `worst.py`: worst-margin corner of c10, n = 209,999, E = 103 | built and right (182 s) |
| `six.py`: page six's rule in exact fractions, own checker; heights 1–4 (60 trees, 600 positions) and 1–6 (18 trees, 200) | every labelling built is a rough labelling with open gap; missing length within 11·8^h W |

Long pieces are labelled by reader B's `check_lobster_every_B/lib.h`, used only as an oracle: every whole tree is tested.
Statement D and that labeller were not re-examined. Theorem B was read, not built. Page six §4 (rough to real for tall
skeletons) rests on the lemma and was not built here. Skipped samples in `build.py` are draws with margin under 0.004 or
L over 60,000 (the worst corner is covered by `worst.py`).

## Own lead
The remark on order I: page two's two orders, taken together, give "the far end of R on every place up to K" with **no**
colour condition on X and Y, whenever X is a long arm and Y is mixed. So Theorem 2 of page two can drop
o(X) ≤ r(Y) + 3 for places near the ends; only the middle places need the certificate. Whether order I also allows
composite X or Y (and so weakens Theorem 3's colour condition) is worth one look: it needs A = X minus its first letter
with its root on place r(Y), which a composite X offers only if r(Y) ≤ K of X.

## Run
`python3 cert.py`; `g++ -O3 -std=c++17 -o oracle oracle.cpp` (or set `ORACLE`);
`python3 build.py ends 150 5`; `python3 build.py inner 15 2` (also seeds 3, 4); `python3 worst.py`;
`python3 orderI.py`; `python3 six.py 1 60 4 600`; `python3 six.py 2 18 6 200`. Needs numpy, scipy.
