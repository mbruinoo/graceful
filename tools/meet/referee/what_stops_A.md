# Referee A on "what stops §43.10" (29 Dec 2026)

Report on [`WHAT_STOPS.md`](../../../src/lobster/WHAT_STOPS.md). Brief:
[`what_stops_referee_A`](../../../notes/briefs/2026-12-29_what_stops_referee_A.md).

**Expected to fail (written first):** the block count under "condition 4 with 2^(H+1)", since a node with three branches
is not a tree of height H + 1; and the case where all three branches are single stretches.

| Item | Verdict |
|---|---|
| §1 top junction, with at least one branch a junction | **stands** (one sentence of the rounding to fix) |
| §1 as stated, all three branches single stretches | **gap: false** (7 nodes); small repair |
| §2 at most 2^(k+2) places | **stands** |
| §3 parity counterexample | **stands** |

## §1

**Gap: three single stretches.** "Height at most H ≥ 1" allows all three to be single stretches. Then there is no parent
stretch, conditions 1–4 are empty and ℓ is tied to nothing. Three stretches of the one letter 1 satisfy condition 5
(e = 1), and the tree is the spider with three legs of 2 nodes, 7 nodes, which has no α-labelling (§3 with a = 4; Rosa
1967). The proof breaks because μ = w_min / 20 is undefined. **Smallest repair:** ask for a number w, at least every
parent stretch, with 2^(H+1) (320 e + 1200) ≤ w ≤ ℓ / (100·8^H); or ask that at least one of the three is a junction.

**u of width 0: stands.** It sits at the top of A; the boundary A|u gets A–u, and the old boundary above A becomes the
boundary above u at the same position with the same blocks on each side. No free end moves. The two new halfway
conditions give x₃ = |F₃| − t and x₂ = |P| − t as written.

**Free roots and holes: stands.** β(P) + c(F₂) + c(F₃) ≤ 3 (8^(H+1) W − 3W) + 6W < 24 · 8^H W ≤ 0.24 ℓ < |P|. The bound
holds in absolute length, so the size ratio does not enter.

**Rounding with H + 1: the conclusion stands, the count of §3 does not carry over as written.** §3 of the proof file
uses K < 4·2^H blocks for a tree of height H. At the new top node K can reach 10.5·2^H − 5 (16, 37, 79 for H = 1, 2, 3),
more than 4·2^(H+1) from H = 2 on. The inequality needed still holds: an end stretch used with a free root is one
block, junctions number at most 3·2^H − 2 and pieces 7.5·2^H − 3, so
8K + 2E + 20 ≤ 2^H (30 e + 90) ≤ 2^H (32 e + 120) ≤ μ. **Fix:** replace "applies unchanged" by this count.

**Own program** ([`top.py`](work_what_stops_A/top.py); the authors' and reader B's code not run or imported): 600
triples at the theorem's sizes, H = 1–3, e up to 500, half with all three of height H and full, size ratios up to 10⁹.
All joined; halfway and (b)–(d) re-checked; holes at most 0.028 ℓ; at sampled free ends, with the colour differences
chosen against them, place ≥ 147 and depth ≥ 145 (needed: 8 and 7); 8K + 2E + 20 ≤ μ every time. **Control** (one free
root moved by one unit): 60 of 60 fail. Not done: whole trees with real piece labellings.

## §2

The junction's root is a single-node block, so its place is the number of nodes of its colour in the blocks below. That
is fixed by which of the other k + 2 blocks are below: at most 2^(k+2). Holds for k bounded and one block per plain
node, as stated. (The census table and percentages were not rerun.)

## §3

The count is right: the edge sums total (a − 1)(2a − 3), the places total (a − 1)², the difference is (a − 1)(a − 2), and
the white share (a − 1)(a − 2)/2 is odd for a ≡ 0 mod 4. Exhaustive search
([`alpha.py`](work_what_stops_A/alpha.py)): a = 4 (7 nodes) and a = 8 (15 nodes) have no α-labelling; each is the only
tree of its kind with that a. Control: a = 6 and a = 10 (11, 19 nodes) do have one. The comb construction gives stretches
reading 0 2 0 2 …, ending 2 0 0, so the other conditions can be met.
