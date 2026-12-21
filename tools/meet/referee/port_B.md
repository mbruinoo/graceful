# Referee report port_B: ports and families2, endgame rule, Y(k,2) last move, Younso comparison

**Result.** No item is false as a theorem. The two-port lemma, the four families F, G, W, Z and the coverage claim
stand as written; one side remark is false ("first at L = 91" should be L = 76) and does not touch the coverage. The
sorted-gap evolution rule and the near-miss repair gap stand as written. The Y(k,2) last move was argued only for the
final line and the near-miss step; the single-insert part was only checked by script. It has a three-line argument
for every k, supplied below. The Younso comparison reproduces exactly (1,152, 384, 144). Its logical claims hold;
one direction had no witness, and one is supplied. One table entry is wrong ({5..9} should be {3..9}).
Every check below uses my own code in [`work_portB/`](work_portB/). I did not open `port_A.md`, `work_portA` or any
other referee report on these items.

| # | item | verdict |
|---|---|---|
| 1a | port lemma, two-port lemma (`src/families2/WRITEUP.md` §1) | **NO GAP FOUND** |
| 1b | families F, G, W, Z: lines, bracket counts, chains, ports (§2–4) | **NO GAP FOUND** (G and W arguments terse but complete enough; all four replayed) |
| 1c | fixed bases L = 4 and L = 19 (§5) | computer facts, **replayed: all correct** |
| 1d | coverage: every T(a,b,L) except L ≡ 19 (mod 60), L ≥ 79 | **NO GAP FOUND** (given T6a, T6c–e, R3 and items 1a–1c) |
| 1e | correction: L ≡ 1 (mod 15), d odd, two odd stars below d left out by families1, "first at L = 91" | **FALSE** as worded: first at **L = 76**, smallest (1,5,76). The rest of the correction is right; L = 76 is covered by G, so 1d is unaffected |
| 2a | sorted-gap evolution rule after a T2 insert (`src/endgame/WRITEUP.md` §3.2) | **NO GAP FOUND** |
| 2b | the near-miss never lacks a repair gap (§3.3) | **NO GAP FOUND** |
| 3 | Y(k,2): explicit final line, tip x and a B-leaf in by one near-miss after single inserts, every k (`src/lastleaf/WRITEUP.md` §3) | **GAP, REPAIRED**: the single-insert part was only checked (k ≤ 24); argument for every k below |
| 4a | counts 1,152 / 384 / 144 (`src/defect/WRITEUP.md` §1.1) | **reproduced exactly** |
| 4b | all 144 joint moves are one-band moves (up band width 1, repair by B2) (§1.3) | **NO GAP FOUND**; table §1.3 row 2 has a wrong shadow ({5..9} should be {3..9}) |
| 4c | "neither implies the other" (§1.4) | **GAP, REPAIRED**: true, but the direction "ours does not imply his" had an argument and no example; an example is given below |

---

## 1. `src/families2/WRITEUP.md`

### 1a. Port lemma and two-port lemma

*Claim.* (Port lemma) If gap g is an H-port of a line on m dots (shadow = the k longest brackets, leaf on H at g has
length m − k), then after that insert the gap on the far side of the new dot from H (g if g ≤ h, g+1 if g > h) is
again an H-port, with the same k. (Two-port lemma) If gA, gB are A- and B-ports with kA ≠ kB, inner = larger shadow,
and go < gi, ho ≥ gi, hi ≥ go (or the mirror image), then after a leaf at either port both tracked gaps are again
ports in the same position, so every word in x, y goes in by T2 inserts.

*Argument check.* I re-derived both. Port lemma: for g ≤ h the new bracket [g, h+1] has both ends ≥ g, so it does not
cross gap g. The k shadow brackets grow by one and stay the top k. The distance becomes (m+1) − k. Two-port lemma,
leaf at gi: S_o ⊂ S_i because both are top sets and ko < ki. The new bracket joins gi and hi, both ≥ go, so it does
not cross go. The new dot lies in [go, ho], so the distance go–ho grows by one. Leaf at go: the new bracket go–ho
crosses gi because go < gi ≤ ho. A bracket of S_i ∖ S_o does not cross go, so both its ends are ≥ go. Both ends shift
and it still crosses the shifted gi. A bracket outside S_i does not cross gi and, being outside S_o, has both ends on
one side of go, so it still misses the shifted gi. The new shadow is (S_o + 1) ∪ {m − ko} ∪ (S_i ∖ S_o): the top
ki + 1. hi ≥ go, so hi shifts with gi and the distance is unchanged. The order go < gi, ho ≥ gi, hi ≥ go and
ki > ko survive both moves (ki grows only in the second case, ko never). No step is missing.

*Independent check* (`python3 portlemma.py 8 5`, `python3 portlemma.py 9 4`). Every graceful line on m ≤ 8 dots
(975 lines, cumulative over m = 2..8; per m 1, 2, 4, 12, 40, 164, 752, the known counts), every hub, every port:
three port-lemma inserts in a row, each graceful and each tracked gap a port again: 7,164 ports, 0 failures. Every
ordered pair of distinct hubs and ports with kA ≠ kB: 36,348 pairs, 30,940 in two-port position (either
orientation). Every word of length 5 from each, every line rechecked from scratch: 990,080 words, **0 failures**.
Not asked but useful: each of the 5,408 pairs *not* in position fails on some word, so the position hypothesis is
not slack. Extended to m = 9 with words of length 4: 4,995 lines, 35,916 ports, 156,824 pairs in position, 2,509,184 words, **0 failures**; again all 27,316 pairs out of position fail on some word.

**Verdict: NO GAP FOUND.**

### 1b. Families F, G, W, Z

*Claims.* F (L ≡ 1, 2 mod 4): the fold line on L+3 dots is built by the stated chain (singles and two-leaf steps,
all graceful by the balance lemma c = O + |H| − 1). It has an A-port at gap E and a B-port at gap z + q,
q = (F_e+2)/3, in two-port position iff L ≡ 1, 10 (mod 12). G (L ≡ 4 mod 12, L ≥ 16): base T(1,0,L), chain ending
D(p_L, x), B-port at E, A-port at z + q with q = (L+20)/12. Core count (C): outside-in zigzag of (A, w, p_1..p_k)
with x left of p_{2e_B}, B left of p_{e_B} is graceful iff 5e_B = 2(k−1). Z (L ≡ 1 mod 15): core with k = L, chain
of end inserts then D(x, B), A-port at the right end, B-port just left of x. W (L ≡ 25 mod 30): core with
k = (L−3)/2 wrapped by the outside-in zigzag of p_{k+1}..p_L, merge chain, A-port right of w, B-port left of x.

*Argument check.* F: I redid the balance lemma (zig brackets N′−1 down to F+|H|+1 because both blocks are read
outside-in, the fold gives 1..F−1, hubs F+1, F+2, the jump must be F) and the end count: odd fold dots
(L+3)/4 = (r+3)/2 for L odd, (L+2)/4 for L even. That is exactly the (r−1)/2 odd zig dots plus B and A. The B-port
computation: a fold bracket of length ℓ has right end z + ⌊ℓ/2⌋, so it crosses z + q iff ℓ ≥ 2q. The leaf length is
F_e + 2 − q = 2q, which gives q = (F_e + 2)/3 and the residues 1, 10 (mod 12). Correct. G: the same balance with the
fold starting to the right; even fold dots number L/4 = (r+3)/2. Last step: only zig, A–w, B–w cross the two gaps
right of w, leaving holes F+1, F+2, filled by p_L–p_{L−1} and x–A. Correct. (C): the gap left of an even p_e is
crossed exactly by the brackets A–w, w–p_1, …, p_e–p_{e+1} (e + 2 longest); the two holes are k − e_x and
k − e_B + 1, and B–w = e_B/2 + 1, x–A = k + 1 − e_x/2 fill them iff 5e_B = 2(k − 1). Correct. W: the wrap lemma
(connector = core size iff ℓ = o_R − 1) is right, and the merge chain keeps the balance: a core dot right of p_k
alone, a left wrap dot alone, or a (core-left, wrap-right) pair. The G and W texts are terse ("as in F, with the
roles swapped"; the merge rule in one sentence), but each reading I tried is determined and works.

*Independent check* (`families.py`). I built every final line and every chain from the WRITEUP text alone (no code
of the authors). For each, every chain line is the restriction of the final line; checked graceful from scratch,
and every new dot a leaf on an old one. Then all A- and B-ports of the final line by brute force, two-port position,
and random words grown at the tracked ports (every line checked graceful).

| family | L checked | chain as written | two-port pair | words |
|---|---|---|---|---|
| F | every L ≡ 1, 2 (mod 4), 5 ≤ L ≤ 250 | all graceful | exactly at L ≡ 1, 10 (mod 12) | all graceful |
| G | 16, 28, …, 292 (24 values) | all graceful | all, B-port at E (e.g. 3 at L = 16) | all graceful |
| Z | 16, 31, …, 316 (21 values) | all graceful | A-port right end, B-port left of x | all graceful |
| W | 25, 55, …, 325 (11 values) | all graceful | A-port right of w, B-port left of x | all graceful |

**Verdict: NO GAP FOUND** (arguments for all sizes, as written; the table is my computer check).

### 1c. Fixed bases (computer facts, replayed)

`fixed.py` re-parses the chain strings stored in `src/families2/gen2.py` (data only) with my own parser and checks
them with my own checker.
* L = 4, from the WRITEUP text: line `B p1 A p3 p2 p4 w`, chain B–w, p1, p2, p3, D(A, p4): graceful at every step.
  A-port 6, B-ports 3 and 7; two-port pairs (6,3) and (6,7); 30 random words graceful.
* L = 19: bases (4,1) and (3,2): chains graceful at every step, every new dot a leaf. Two-port pairs (24,15) and
  (19,14), 30 random words each. T(1,2,19) direct chain: graceful at every step.
These are search results, now replayed. The exhaustive negative "no two-port base with a0 + b0 ≤ 4 at L = 19" was
not re-run; it is not needed for any claim, because the bases found suffice.

### 1d. Coverage

*Claim.* With T6a (a = 0 or b = 0), T6c–T6e (L ≢ 1 mod 3; a = b; b = a+2), R3 and items 1a–1c, every T(a,b,L) has a
chain except possibly L ≡ 19 (mod 60), L ≥ 79.

*Check of the arithmetic.* L ≡ 1 (mod 3) means L mod 12 ∈ {1, 4, 7, 10}. F takes 1, 10 (L ≥ 10; L = 1 is R3). G
takes 4 for L ≥ 16, the fixed base takes L = 4. In L ≡ 7 (mod 12) the classes mod 60 are 7, 19, 31, 43, 55: R3
(7 and 13 mod 15) takes 7 and 43, Z takes 31, W takes 55 (≡ 25 mod 30). The fixed bases take L = 19 (with
T(a,b) ≅ T(b,a), T6e for (1,1), (1,3), (2,2), (2,4), (3,3), and the direct chain for (1,2)). Bases with a0 = 1 give
a ≥ 1, the A/B swap gives b ≥ 1. `coverage.py` confirms over a, b ≤ 60, L ≤ 3000, from the stated scopes only: the
uncovered L are exactly 19 (mod 60), L ≥ 79. Each has uncovered set exactly {a, b ∈ U(L)} at 79, 139, 199,
smallest (1,2). The same holds with R3 alone in place of families1 ("R4 and F1 are no longer needed").

**Verdict: NO GAP FOUND.**

### 1e. The correction about L ≡ 1 (mod 15)

*Claim.* families1 (R3, R4, F1 with d = ⌈(L−1)/6⌉) leaves out the open triples with L ≡ 1 (mod 15), d odd and both
stars odd and below d, "first at L = 91 (for example (1,5,91))".

*Check.* d odd at L = 16, 31, 76, 91, … At 16 and 31 the only such pairs are a = b or b = a+2, which are not open.
At **L = 76** (h = 25, d = 13) the pair (1,5) is open (b − a = 4) and is covered by none of R3 (76 ≡ 1 mod 15), R4
(both odd) and F1 (no star ≥ 13). families1 leaves 10 such pairs at L = 76 (a ≤ b ≤ 60), all with both stars odd and
below d. So the class description is right and the first instance is (1,5,76), not (1,5,91). L = 76 ≡ 4 (mod 12) is
covered by G, so nothing downstream changes. 91 is the first L at which Z is the only new family available.

**Verdict: FALSE as worded; smallest counterexample to "first at L = 91" is (1,5,76).** Suggested wording: "first at
L = 76 (for example (1,5,76), covered by G); the first such L not covered by F or G is 91."

## 2. `src/endgame/WRITEUP.md`

### 2a. Sorted-gap evolution rule

*Claim.* T2 insert at a sorted gap g0 with count k0 (leaf at distance m − k0). In the new line the two gaps beside the
new dot are sorted, with counts k0 + 1 (parent's side) and k0, and both are ports of the parent. An old sorted gap
with count k stays sorted iff k < k0 and the new bracket misses it (count k), k > k0 and the new bracket covers it
(count k + 1), or k = k0 (count k0 or k0 + 1). No other gap is sorted.

*Argument check.* The written argument (a new top set of size t ≤ k0 uses only grown lengths; one of size t > k0
contains the new bracket and all grown lengths) is complete. I added the converse cases: k < k0 with the gap covered
gives a hole at m − k..m − k0 + 1, and k > k0 with the gap missed lacks m − k0. Both match the "iff". The k0 = 0
remark is right, and the port distances (m − k0 + 1 and m − k0) check.

*Independent check* (`python3 endgame.py 10`). Every graceful line on m ≤ 10 dots, every sorted gap, every dot at
the T2 distance: 200,444 inserts (cumulative m = 2..10). Predicted and actual sorted-gap sets with counts:
**0 mismatches**. The two new gaps are ports of the parent in every case.

**Verdict: NO GAP FOUND.**

### 2b. The near-miss never lacks a repair gap

*Claim.* After the first leaf of N (sorted gap with count k0, leaf at distance D = m − 1 − k0), the gap between the
new dot and its parent has exactly B1's shadow: the new D-bracket plus the grown top k0 (lengths D + 2..m). So N can
fail only for want of a first parent or of a dot at distance D + 2.

*Argument check.* That gap is crossed by the brackets that crossed g0 (the top k0, grown) and by the new bracket,
which always crosses the gap on its own parent's side. Nothing else crosses it. With n = m + 1 and k = k0,
n − k = D + 2 = M + 1, so B1's range condition holds with equality. Correct. One edge remark: when k0 = 0 the band is
at the top and D + 2 = m + 1 exceeds every distance, so the failure is always "no dot at D + 2". That is consistent
with the claim and with bandfix's "a band at the top cannot be repaired".

*Independent check* (same run). Every one-short insert on every graceful line m ≤ 10: 204,744 inserts. Every one is
a one-band line (D doubled, D + 1 missing). The parent-side gap has the B1 shadow in every case. Every dot at
distance D + 2 from it gives a graceful line: 200,804 repairs, 0 failures. In 71,074 cases no dot is at that
distance.

**Verdict: NO GAP FOUND.**

## 3. `src/lastleaf/WRITEUP.md` §3: Y(k,2), every k

*Claim.* For n = k + 8 and 3 ≤ s ≤ n − 5, the line c 0, u 1, w n−3, A n−2, B n−1, B-leaves 2 and s+1, x on s,
A-leaves on {3..n−4} ∖ {s, s+1} is graceful. Removing x and the B-leaf on s+1 gives a graceful line on m = n − 2 dots.
x then goes in one dot short at the sorted gap s (count s + 1) on w, and the B-leaf repairs at s + 1 at distance
D + 2 from B, so the last move is one near-miss. The line before it is reached from one edge by single inserts.

*Argument check.* The bracket counts for the final line, for the line before, for the shadow of gap s (lengths
m−1−s..m−1, the s+1 longest) and for the distances D = m − 2 − s and D + 2 = n − 2 − s are all right. The ranges
need s ≥ 3 (so n − 2 − s ≤ n − 5) and s ≤ n − 5 (so n − 3 − s ≥ 2 and gap s ≤ m − 3), both given.

**Gap.** The single-insert part (c–B, then A, u, B's first leaf, w, then A's leaves) is stated as "only checked, not
argued" (k ≤ 24). **Repair, every k.** The lines in that chain are restrictions of the line before the move,
c 0, u 1, b₁ 2, A-leaves 3..m−4, w m−3, A m−2, B m−1. The first five are [c, B], [c, A, B], [c, u, A, B],
[c, u, b₁, A, B] and [c, u, b₁, w, A, B], with lengths {1,2}, {1,2,3}, {1..4} and {1..5} (c–u 1, u–w 2, B–b₁ 3,
c–A 4, c–B 5 in the last). Restricting to any j of the A-leaves gives c 0, u 1, b₁ 2, A-leaves 3..j+2, w j+3,
A j+4, B j+5, whose lengths are c–u 1, A-leaves 2..j+1, u–w j+2, B–b₁ j+3, c–A j+4, c–B j+5: exactly 1..j+5. So
every line of the chain is graceful for every k and in any order of A's leaves. Each new dot is a leaf on an old
dot, and a graceful single insert is a T2 insert by T2. ∎

*Independent check* (`python3 ylast.py 40`). Every k ≤ 40 and every s: 861 cases. The final line, the line before,
the sorted shadow, one band after x (D doubled, D + 1 missing), the B1 shadow at s + 1, the distances, and the
single-insert chain (every order of A's leaves for k ≤ 5, three random orders above): 0 failures.

**Verdict: GAP, REPAIRED.** The comparison clause "no chain ends with a T2 insert of x for k = 5..8" is an
Observation from `pairmine` and was not re-run here.

## 4. `src/defect/WRITEUP.md` §1: Younso's two-edge arm

### 4a. Counts

`younso_check.py` uses my own enumerator `glab.cpp`, which prints every graceful labelling of a tree. P: edges AB,
BC, BD, Cu, Dr, four leaves at A; target P + r–x–y.

| quantity | WRITEUP | mine |
|---|---|---|
| graceful orders of P | 1,152 (48 up to the A-leaves) | **1,152 (48)** |
| graceful first insertions of x at r | 384 | **384** |
| second insertions of y at x | 0 | 0 |
| joint insertions, adjacent slots | 0 | 0 |
| initial orders with a separated joint insertion | 144 | **144** (and exactly 144 separated joint moves, one per order) |
| target: graceful bijections, up to the A-leaves | 16,608, 692 | 16,608, 692 |
| target lines reducible to an edge by single peels | 12 (up to the A-leaves) | 288 bijections = 12 |
| target bijections ending a chain with y | 96 | 96 |

The rooted-type counts (486 and the 10- and 11-vertex extension) were not re-run.

### 4b. All 144 joint moves are one-band moves

*Claim.* For each of the 144 joint moves, P + x is a one-band line with an up band of width 1 (M + 1 doubled, M
missing), made as B5 says, and y repairs it as B2 says. None is N or its mirror `Uwnim`; T4 does not apply.

*Check.* For all 144: exactly one length doubled (D) and one missing (M = D − 1). y's gap has shadow
{every bracket ≥ e} minus one D-bracket, with e ≤ M and y at distance e: B2 holds. Three shapes, 48 each:

| D, M | shadow of x's gap in P | x-bracket in P + x | y-bracket | x, y slots apart |
|---|---|---|---|---|
| 3, 2 | {2, 4..9} (top {4..9} plus row 2) | 4 | 2 | 2 |
| 4, 3 | **{3..9}** | 4 | 2 | 2 |
| 5, 4 | {4, 6..9} (top {6..9} plus row 4) | 6 | 4 | 4 |

Rows 1 and 3 agree with the WRITEUP table. **Row 2 is misprinted there as "top set {5..9}".** The actual shadow is
the top set {3..9} (k = 7), and x at distance 4 is one dot too far (the T2 distance is 3). That is the first half of
the mirror move, and it is the only shape consistent with B5. With {5..9}, x at distance 4 would be one short and
make a down band. The conclusions stand: no shape is N (all up bands); only row 2 has a top-set shadow, and its
repair has e = 2 = M − 1, not M, so none is `Uwnim`; x has degree 2 in the target, so T4 does not apply. The p. 5
two-slot-test remark was not checked (it needs Younso's text).

**Verdict: NO GAP FOUND** for the claim; one table entry to correct ({5..9} → {3..9}).

### 4c. "Neither implies the other"

*Claims.* His statement H(P, r): for every graceful line of P and every graceful insertion of x at r, no graceful
insertion of y at x follows, and no adjacent joint insertion exists. Ours O(T): no chain of graceful single inserts
from one edge reaches a line of T. Two claims: H(P, r) does not imply O(P + arm), and O(T) does not imply H(P, r)
for the arms of T.

*Check.* H does not imply O: witnessed in the WRITEUP and confirmed above. H holds for his (P, r) (0 and 0 in 4a),
and O fails for his target (12 reducible lines). The other direction is argued in the WRITEUP only in words ("a line
of P that is not chain-built is not covered by ours"). That is a reason to expect independence, not a proof of it.
**Repair: an explicit example** (`younso_logic.py`). T = 0-6 0-1 1-2 2-3 3-4 3-5 6-7 7-8 7-10 8-9 10-11 (one of the
12-dot trees of FINDINGS row 33). Of its 3,640 graceful lines, 0 reduce to an edge, so O(T) holds. For the arm
r = 7, x = 8, y = 9: of the 384 graceful lines of P = T − {8, 9}, there are 128 successive insertions x then y and 88
adjacent joint insertions. So H(P, 7) fails. Example: P line 0 2 5 11 4 6 10 7 3 1, x at slot 3, then y at slot 6.
The arm 7–10–11 gives the same counts. By O(T) none of these lines of P is chain-built, which is exactly the WRITEUP's
reason. The remaining §1.4 statement ("if T has no chain then no chain-built line of the smaller tree takes x and
then y") is immediate and correct.

**Verdict: GAP, REPAIRED** (claim true; the missing example is supplied).

---

## What is argued for all sizes and what is only checked

* Argued for all sizes, and re-derived here: port and two-port lemmas; F, G, W, Z (lines, chains, ports); the
  coverage arithmetic; the sorted-gap rule; the near-miss repair gap; the Y(k,2) final line and near-miss step, and
  now the single-insert part.
* Computer facts, replayed here: the fixed bases at L = 4 and L = 19 and the direct chain T(1,2,19); the Younso
  counts.
* Not re-run: the exhaustive negatives of families2 §5–7, the Y-family parity table, `pairmine`, the 486 rooted
  types.

## Files (all in `work_portB/`, own code)

| file | what | command |
|---|---|---|
| `common.py` | lines, shadows, ports, chain checker, T(a,b,L) | — |
| `portlemma.py` | 1a brute force over all graceful lines | `python3 portlemma.py 8 5`; `python3 portlemma.py 9 4` |
| `families.py` | 1b F, G, W, Z from the text | `python3 families.py F 5 250 2` (also `G 16 300`, `Z 16 320`, `W 25 330`) |
| `fixed.py` | 1c replay of the L = 4 and L = 19 chains | `python3 fixed.py` |
| `coverage.py` | 1d, 1e | `python3 coverage.py` |
| `endgame.py` | 2a, 2b | `python3 endgame.py 10` |
| `ylast.py` | 3 | `python3 ylast.py 40` |
| `glab.cpp`, `younso_check.py`, `younso_logic.py` | 4 | `g++ -O2 -o glab glab.cpp; python3 younso_check.py ./glab; python3 younso_logic.py ./glab` |
