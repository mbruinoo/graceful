# Refereed arguments, 20 Dec 2026

**Result.** Of the 26 items sent to referees (T1–T6e from the tree meet, G1–G5c from `src/rankdeg`, with G1 split
into three), none is false as a theorem. Both referees found no gap in 21 of them as written. One written
intermediate form is false (G1b, the "equivalent form" in `src/rankdeg/NOTES.md` §1a; the theorem it served, G2,
stands with the corrected form). Four written arguments had gaps, each repaired by the referees in a few lines: the
forcing step of the bracket rule (T1), the missing derivation of the sorted-gap form (T2), non-unit two-rod moves
(G4a), and the circular case split in Lemma R2 (G5c-R2). A 27th item, the stuck-line dichotomy (T5b), was labelled
Observation in the notes and now has a short argument, written by both tree referees independently. Every argument
below covers all sizes.

Sources: referee reports [`referee/tree_A.md`](referee/tree_A.md), [`referee/tree_B.md`](referee/tree_B.md),
[`referee/graph_A.md`](referee/graph_A.md), [`referee/graph_B.md`](referee/graph_B.md); briefs
[`refbrief_tree.md`](refbrief_tree.md), [`refbrief_graph.md`](refbrief_graph.md). The places repaired in the notes are
marked "(corrected after referee report, 20 Dec 2026)". In this file the status of each item is given as the two
verdicts, quoted, and the phrase "two referees, no gap found" where both say so for the argument as written here.

**Attribution note, 21 Dec 2026.** The suffix criterion of T1/T2 and the order-preservation lemma are stated in
A. Younso, hexagon:2612.01478v1 (12 Dec 2026, p. 4); a block-word test close to T4 is on its p. 5. The arguments
below were written independently. See README §24 and FINDINGS row 63.

## Table

| item | claim (short) | where | tree_A / graph_A verdict | tree_B / graph_B verdict |
|---|---|---|---|---|
| T1 | bracket rule for a single peel | FINDINGS row 26 | NO GAP FOUND (induction supplied) | GAP, repaired |
| T2 | sorted-gap form of an insert | FINDINGS row 30 | NO GAP FOUND, with the derivation supplied | GAP (nothing written), repaired |
| T3 | double-star peel, all a, b ≥ 0 | FINDINGS row 29 | NO GAP FOUND | NO GAP FOUND |
| T4 | exact two-leaf rule | `src/stuckwhy/NOTES.md` (b) | NO GAP FOUND | NO GAP FOUND |
| T5 | charge formulas | `src/stuckwhy/NOTES.md` (a), (c) | NO GAP FOUND (one wording problem) | NO GAP FOUND |
| T5b | dichotomy for stuck lines | `src/stuckwhy/NOTES.md` (c) | argument written by both referees independently | same |
| T6a | caterpillar chain | `src/families/WRITEUP.md` §1 | NO GAP FOUND | NO GAP FOUND |
| T6b | end inserts build only caterpillars | WRITEUP §1 | NO GAP FOUND (one line to add) | NO GAP FOUND, one line added |
| T6c | T(a,b,L), L ≡ 0 (mod 3) | WRITEUP §2 | NO GAP FOUND | NO GAP FOUND |
| T6d | T(a,b,L), L ≡ 2 (mod 3) | WRITEUP §3 | NO GAP FOUND | NO GAP FOUND |
| T6e | a = b and b = a+2, every L | WRITEUP §6 | NO GAP FOUND | NO GAP FOUND |
| G1a | b_j = 2R_j + c(j) − (M−j) | `src/rankdeg/NOTES.md` §1a | NO GAP FOUND | correct (inside "GAP, repaired" for G1) |
| G1b | "equivalent form" b_j = R_j + #{over gap j, length ≤ j} | NOTES §1a | **FALSE** | GAP (false form), repaired |
| G1c | EG parity clause = "e even" | NOTES §1b | NO GAP FOUND | correct |
| G2 | Younso's Theorem 1 (b is the degree sequence of H) | NOTES §1a, `check.py` | NO GAP FOUND | NO GAP FOUND |
| G3a | side conditions; smallest failure (3,0,1,2) | `src/rankdeg/GRAPHICAL.md` §1 | NO GAP FOUND | NO GAP FOUND |
| G3b | threshold sequences are realised | GRAPHICAL §2a | NO GAP FOUND (wording flag) | NO GAP FOUND |
| G3c | Robin Hood Lemma ⇔ Conjecture G | GRAPHICAL §2b | NO GAP FOUND, given the three classical facts | NO GAP FOUND |
| G3d | 1^{2k} has a unique realisation | GRAPHICAL §3 | NO GAP FOUND | NO GAP FOUND |
| G4a | swings; no two-rod exchange keeps degrees | `src/rankdeg/ROBINHOOD.md` §1 | NO GAP FOUND for unit exchanges; small GAP, repaired | NO GAP FOUND, with one small repair |
| G4b | drop identity | ROBINHOOD §2 | NO GAP FOUND | NO GAP FOUND |
| G4c | big-gap corollary | ROBINHOOD §2 | NO GAP FOUND | NO GAP FOUND |
| G4d | circulants realise k^M | ROBINHOOD §2 | NO GAP FOUND | NO GAP FOUND (side condition missing) |
| G5a | Theorem F (fractional Conjecture G) | `src/rankdeg/POLY.md` §2 | NO GAP FOUND in the argument; citation unchecked | NO GAP FOUND; citation checked |
| G5b | LP feasible ⇔ EG (sorted, even sum) | POLY §2 | NO GAP FOUND (wording flag) | NO GAP FOUND (two wording overclaims) |
| G5c-R1 | k^M realised | POLY §5 | NO GAP FOUND | NO GAP FOUND |
| G5c-R2 | k^a (k−1)^{M−a} realised | POLY §5 | **GAP**, repaired | GAP in the case split, repaired |

Definitions for the T items. A graceful line of a tree on m dots puts the dots on slots 0..m−1 so that the bracket
lengths (slot differences along edges) are 1..m−1, each once. Peeling a leaf: lift it out and close the gap. A
bracket *passes over* slot x if its ends lie strictly on either side of x. For a set of removed slots, k_v is the
number of them that the bracket of length v passes over, and f(v) = v − k_v.

Definitions for the G items. A bracket vector on K = M+1 dots (slots 0..M) has one bracket of each length d = 1..M,
starting at a_d ∈ [0, M−d]; not necessarily a tree. δ_i = number of bracket ends on slot i.
b_j = Σ_{i>j} (δ_i − 1) for j = 0..M−1. R_j = brackets lying wholly right of gap j (a_d ≥ j+1), c(j) = brackets over
gap j (a_d ≤ j < a_d + d). A shift-closed graph on vertices 0..M−1 has rods t_d: diagonal d holds the edges
(0,d), …, (t_d−1, t_d−1+d). Top edge (t_d−1, t_d−1+d); next edge (t_d, t_d+d).

---

## T1. Bracket rule

**Statement.** Let a graceful line of a tree have m ≥ 2 dots, and let ℓ be a leaf on slot x whose bracket has length
d. Removing ℓ and closing the gap gives a graceful line if and only if every other bracket of length greater than d
passes over x and no bracket of length less than d does. Corollary: a leaf on an end slot peels if and only if
d = m − 1.

**Argument.**
* Only ℓ's own bracket has an end on x, because ℓ is a leaf. Closing the gap shortens a bracket by 1 exactly when
  it passes over x, so f(v) ∈ {v − 1, v}. Removing a leaf of a tree leaves a tree, so the result is graceful iff f
  maps {1..m−1} ∖ {d} one-to-one onto {1..m−2}.
* Upward (v < d): f(1) ≥ 1, so f(1) = 1. If f(u) = u for all u < v, then f(v) ∈ {v−1, v} and v−1 = f(v−1) is
  taken, so f(v) = v. So no bracket shorter than d passes over x.
* Downward (v > d): f(m−1) ≤ m−2, so f(m−1) = m−2. If f(u) = u − 1 for all u > v, then f(v) ∈ {v−1, v} and
  v = f(v+1) is taken, so f(v) = v − 1. So every bracket longer than d passes over x.
* Converse: the conditions give the image {1..d−1} ∪ {d..m−2}, a bijection.
* Corollary: no bracket passes over an end slot, so there is no bracket longer than d, so d = m − 1; conversely
  d = m − 1 meets both conditions. Edge case m = 2: both dots are leaves with d = 1 = m − 1, and the peel leaves one
  dot.

Both referees wrote the same two inductions; the text above follows tree_B's (it states the converse and the m = 2
case). Tests: tree_A, every leaf of every graceful line on m ≤ 10 dots (132,526 leaves, counted over m = 2..10),
0 disagreements; tree_B, the same range (111,410 leaves at m = 10), 0 disagreements.

Referees: tree_A "**Verdict: NO GAP FOUND.** The row's argument is right but skips the induction behind "forces"."
tree_B "**Verdict: GAP, repaired.** The row's argument is correct in outline. It does not show the step "the lengths
must land on 1..n−2 without repeats, which forces …"." With the inductions written above: two referees, no gap found.

## T2. Sorted-gap form

**Statement.** Take a graceful line on n dots and a gap g ∈ {0..n} (the gap just before slot g). Let C be the set
of old brackets with one end below g and the other at or above g, and k = |C|. Put a new leaf on slot g (dots at
slots ≥ g move up one) joined to old dot v. The new line is graceful iff the lengths in C are exactly n−k..n−1 (the
gap is sorted) and the new bracket has length n − k (v ends at distance n−k from the new leaf).

**Argument (tree_B, from T1).**
* (⇐) The brackets in C grow by one and the others keep their length. The lengths become 1..n−k−1 and
  n−k+1..n, and the new bracket supplies n−k. The new graph is a tree.
* (⇒) The new line is graceful on n+1 dots, and deleting the new leaf gives back the old graceful line. So by T1
  the brackets of the new line that pass over slot g are exactly those longer than d, the new bracket's length. A
  bracket passes over g in the new line iff it is in C. So C is exactly the set of new lengths d+1..n, k = n − d,
  their old lengths are n−k..n−1 (sorted), and d = n − k.
* Edge case: k = 0 happens only at g = 0 or g = n, because every inner gap of a tree line is crossed. Then d = n,
  so v is at the far end: the end insert. An inner gap with k = 0 would need distance n, which is impossible, and
  the condition correctly rejects it.

**Other argument (tree_A, direct).** Old brackets crossing the gap become f(v) = v + c_v with c_v ∈ {0,1}; let e be
the new length. Graceful iff f maps {1..n−1} one-to-one onto {1..n} ∖ {e}. Upward, each target t < e is hit by t or
t−1, and t−1 is already used by itself, so c_t = 0 for t < e. Downward, target n is hit only by n−1 with c = 1, and
for t > e target t is hit by t or t−1 with t already used, so c_{t−1} = 1; so c_v = 1 for v ≥ e. Hence the crossing
set is {e..n−1}, k = n − e, sorted. tree_A notes that T2 is not a corollary of T1 in the direction T1 assumes (the
larger line already graceful); tree_B's route applies T1 to the new line after assuming it graceful, which is the
same forcing.

Tests: tree_A every gap × every parent × every line, n ≤ 10, 3,020,638 inserts; tree_B 2,593,360 inserts; 0
disagreements each.

Referees: tree_A "**Verdict: NO GAP FOUND, with the derivation supplied here.**" tree_B "**Verdict: GAP (nothing
written), repaired; it follows from T1 for all n.**" With either derivation above: two referees, no gap found.

## T3. Double-star peel

**Statement.** For all a, b ≥ 0: let A have a leaves x, B have b leaves y, and let A, B and a leaf L hang on w
(n = a + b + 4 dots). The line A, L, B, y_1..y_b, w, x_1..x_a is graceful, and L peels with bracket b + 2. By
symmetry (swap A and B, mirror) there is also a peel with bracket a + 2.

**Argument.** Slots: A 0, L 1, B 2, the y's 3..b+2, w b+3, the x's b+4..a+b+3. Lengths: B–y 1..b, B–w b+1,
L–w b+2, A–w b+3, A–x b+4..a+b+3; that is 1..n−1 once each. L is on slot 1 with d = b+2. Every longer bracket
(A–w, A–x) starts at slot 0 and ends at slot ≥ b+3, so it passes over slot 1. Every shorter bracket has both ends
≥ 2. By T1, L peels. a = b = 0 gives K_{1,3} on the line A L B w, still fine.

Tests: a, b ≤ 60 (tree_A), a, b < 40 (tree_B).

Referees: tree_A "**Verdict: NO GAP FOUND, for every a, b ≥ 0** (a = 0 or b = 0 included)." tree_B "**Verdict: NO
GAP FOUND.**" Two referees, no gap found.

## T4. Exact two-leaf rule

**Statement.** In a graceful line on m ≥ 3 dots (tree_A states m ≥ 4; at m = 3 the rule holds trivially, the two
leaves of the 3-path leave one dot), take two leaves with bracket lengths d1 < d2 on slots x1 and x2. For each other
bracket let k_v ∈ {0,1,2} be the number of {x1, x2} it passes over. Removing both leaves and closing up gives a
graceful line iff
1. every v < d1 has k_v = 0;
2. every v > d2 has k_v = 2;
3. the word k_{d1+1} … k_{d2−1} is a concatenation of blocks "1" and "02".

**Argument.**
* Only the leaves' own brackets end at x1 or x2 (for m ≥ 3 neither leaf is the other's parent). So
  f(v) = v − k_v, and the result (a tree) is graceful iff f maps S = {1..m−1} ∖ {d1, d2} one-to-one onto {1..m−3}.
* v < d1: the upward induction of T1 gives f(v) = v, so k_v = 0.
* v > d2: f(m−1) ≤ m−3 forces k = 2; inductively f(v) = v − 2, because v−1 and v are taken by v+1 and v+2. So
  the lengths above d2 fill d2−1..m−3.
* The middle lengths d1+1..d2−1 must therefore fill d1..d2−2 exactly. Invariant: the next free target is τ = u − 1,
  where u is the next unprocessed length, and every target below τ is taken. Start with u = d1 + 1. Target τ can
  only come from u (k_u = 1) or from u+1 (k_{u+1} = 2). In the second case u cannot go to τ (taken) or below, so
  k_u = 0: the block "02". Either way the invariant holds again. A block cannot run past d2: if u+1 = d2 only the
  "1" option is available. So the word parses into "1" and "02" (uniquely).
* Converse: a "1" maps its length to τ, a "02" maps its two lengths to τ+1 and τ, so the middle maps onto
  d1..d2−2; with the two outer ranges, f is a bijection.

Edge cases (tree_B): d2 = d1 + 1 gives the empty word; d2 = m − 1 gives no upper range.

Tests: every leaf pair of every line; tree_A 298,544 pairs (range m ≤ 10, definition of that count not
reproduced, see `src/stuckwhy/NOTES.md`), tree_B 218,864 pairs (m = 10), 0 disagreements each.

Referees: tree_A "**Verdict: NO GAP FOUND.** "Repeat from the next free target" is a correct induction." tree_B
"**Verdict: NO GAP FOUND.** The written forcing is terse, so here it is in full." Two referees, no gap found.

## T5. Charge statements

**Statement (a).** For a leaf on slot x with bracket d in a line on m dots, let c(x) be the number of brackets
passing over x and e = c(x) + d − (m−1) its excess. A single peel needs e = 0. (Not a theorem: e = 0 is sufficient
for m ≤ 7 and not from m = 8; both referees reproduce 24 counterexamples at m = 8, 312 at m = 9, 3,104 at m = 10.
This part is an Observation.)

**Argument (a).** By T1 the brackets over x are exactly the m − 1 − d longer ones, so c(x) = m − 1 − d.

**Statement (c).** For a pair satisfying T4, write n1, n2 for the number of middle "1"s whose bracket passes over x1,
respectively x2; B for the number of "02" blocks; t = n2 + B; I = [the long leaf's bracket d2 passes over x1];
J = [the short leaf's bracket d1 passes over x2]. Then e1 = −t − (1 − I) and e2 = t + J. Hence e1 ≤ 0 ≤ e2 and
e1 + e2 = I + J − 1 ∈ {−1, 0, 1}.

**Argument (c).** d2 − d1 − 1 = n1 + n2 + 2B (each middle length is a "1" over one slot or half of a "02").
Brackets over x1: the m−1−d2 above d2 (rule 2), the n1 middle 1s, one per "02" block (the "2"), and I; none below
d1 (rule 1). So c(x1) = (m−1−d2) + n1 + B + I and e1 = c(x1) + d1 − (m−1) = −(n2 + B) − (1 − I). Likewise
c(x2) = (m−1−d2) + n2 + B + J and e2 = (n2 + B) + J.

Wording problem (tree_A), corrected in `src/stuckwhy/NOTES.md`: "both indicators 1" means the long bracket *misses*
x1 and the short bracket *passes over* x2; only one of the two brackets covers the other leaf's slot, so "each leaf
bracket interlocked with the other leaf's slot" misdescribes it.

Tests: both formulas on every T4-valid pair, m ≤ 10, 0 failures (both referees).

Referees: tree_A "**Verdict: NO GAP FOUND; the formulas are fully argued by counting.**" tree_B "**Verdict: NO GAP
FOUND.**" Two referees, no gap found (formulas); the sufficiency counts for (a) remain Observations.

## T5b. The dichotomy for stuck lines (new item)

**Statement.** A line is *stuck* if no single leaf peels. In a stuck line, every two-leaf peel (in the notation of
T5(c)) has t ≥ 1, or t = 0 with I = 0 and J = 1 ("both indicators 1": the long bracket misses x1 and the short
bracket passes over x2). For all m.

**Argument.**
* Suppose t = 0 and I = 1. Then every bracket longer than d1 passes over x1: those above d2 by rule 2 of T4, the
  long leaf's bracket d2 because I = 1, and every middle bracket, because with t = 0 there are no "02" blocks and
  no middle "1" over x2, so every middle length is a "1" over x1. No shorter bracket passes over x1 (rule 1). By
  T1, the short leaf peels alone.
* Suppose t = 0 and J = 0. Then no bracket shorter than d2 passes over x2: none below d1 (rule 1), not the short
  leaf's bracket (J = 0), no middle one (all are 1s over x1). Every bracket longer than d2 passes over x2 (rule 2).
  By T1, the long leaf peels alone.
* In a stuck line neither happens, so t = 0 forces I = 0 and J = 1.

The counts in `src/stuckwhy/tdist.py` (m = 10: 862 peels with t = 0, 6,346 with t ≥ 1) remain Observations.
Test: both referees, every T4-valid pair m ≤ 10, 0 violations.

Status: argument written by both referees independently (tree_A, tree_B). tree_A: "Status could be raised from
Observation, subject to the second referee." tree_B: "Recommendation: upgrade the dichotomy from Observation to an
argued statement."

## T6a. Caterpillar chain

**Statement.** Every caterpillar (spine s_1..s_r obtained by deleting the leaves, spine degrees d_i ≥ 2) has a chain
of single end-slot inserts from a 2-dot line to a graceful line of it: start with [s_1, y], y a leaf of s_1; run R_i
has k_i = d_i − 1 steps; in odd runs the new vertex goes on the top slot and hangs on the vertex at slot 0, in even
runs it goes on slot 0 and hangs on the vertex on the top slot. For i < r the last vertex of R_i is s_{i+1}.

**Argument.** In a graceful line on m dots, a new top dot joined to slot 0 makes a bracket of length m and moves no
old bracket; a new slot-0 dot joined to the top shifts every old dot by one, so old lengths are unchanged, and the
new bracket again has length m. During a run the vertex hung on stays at its end. When the side switches, the vertex
at the opposite end is the last one added, s_{i+1}. So s_i gets 1 + (d_i − 1) = d_i neighbours (tree_A), and every
other vertex, including the last of R_r, is a leaf. d_i ≥ 2 holds because the spine ends have a leaf besides their
spine neighbour (tree_B). n ≤ 2 is trivial.

Tests: 5,660 caterpillars (every spine-degree sequence r ≤ 6, degrees 2..5, plus 200 random with up to 60 spine
vertices), every step graceful (both referees).

Referees: tree_A "**(a) Caterpillars: NO GAP FOUND.**" (nit: "for i < r") tree_B "**(a) Caterpillar chain. NO GAP
FOUND.**" Two referees, no gap found.

## T6b. Converse

**Statement.** A chain of single inserts, all at end slots, starting from the 2-dot line, builds a caterpillar.

**Argument.**
* After any end insert the two end dots are the new vertex v and its parent t. Reason (the added line): the new line
  on m+1 dots has a bracket of length m, which must join slot 0 to slot m; v is a leaf on an end slot, so by the
  corollary of T1 (or T2 with k = 0) its bracket is that longest one, and its parent is on the other end.
* So the next insert hangs on t or on v. After a switch the old parent is inner for good, so the distinct parents
  t_1, t_2, … form a path (each new parent is a child of the previous one). Every other vertex is a leaf, including
  the starting dot that never becomes a parent: it is inner after the first insert.
* Scope: two-leaf steps with both new dots on end slots are impossible, since the longest bracket would join the two
  new leaves.

Tests: tree_A, every line reachable by end-only single inserts up to 12 dots (2,046 lines), all caterpillars;
tree_B, 3,000 random chains up to 26 dots.

Referees: tree_A "**(b) Converse: NO GAP FOUND.**" tree_B "**(b) Converse. NO GAP FOUND, one line added.**" With
the added line: two referees, no gap found.

## T6c. T(a,b,L) with L ≡ 0 (mod 3)

**Statement and argument.** As in [`../../src/families/WRITEUP.md`](../../src/families/WRITEUP.md) §2 (L = 3g − 3,
M as there). After step 2 the brackets fall in three classes:
* x–A: g..g+t−1;
* path brackets q_i q_{i+1} with i ≤ 2g−2 jump the x block: g+t..3g−2+t;
* path brackets with i ≥ 2g−1 stay: 1..g−1.
Together 1..3g−2+t on 3g−1+t dots. Slots 0..g−1 hold exactly q_0, q_2, …, q_{2g−2}, because g ≤ ⌈M/2⌉; every odd
q sits on a slot of at least M/2, which is at least g (tree_A; tree_B gives the same via ⌊(3g−3)/2⌋ ≤ 2g−2). After
step 2, A–w is the longest bracket, so steps 3–4 are end inserts (T6a). L = 0 (g = 1) also works with the last range
empty; the text's "g ≥ 2 because L ≥ 3" omitted it (now corrected). If building the zigzag from p_L lands A on the
top slot, mirror the whole chain.

Tests: tree_A all a, b ≤ 20 with L ≤ 60, plus (0,150,99), (150,3,99); tree_B all a, b ≤ 15, L ≤ 60, plus large
cases; every step graceful and the final tree correct.

Referees: tree_A "**(c) L ≡ 0 (mod 3): NO GAP FOUND.**" tree_B "**(c) L ≡ 0 (mod 3). NO GAP FOUND.**" Two referees,
no gap found.

## T6d. T(a,b,L) with L ≡ 2 (mod 3)

**Statement and argument.** As in WRITEUP §3. After t D-steps the five bracket classes are:
* x–A: g−1..g+t−2;
* y–B: g+t+1..g+2t;
* the two brackets at q_{2g−2}: g+t−1 and g+t;
* path brackets with i ≤ 2g−4, and B–w, jumping both blocks: g+2t+1..3g−2+2t;
* path brackets with i ≥ 2g−1, jumping neither: 1..g−2.
Total 2t + (2g−3) + 2 + (g−2) + 1 = 3g−2+2t brackets (tree_B's count), exactly 1..3g−2+2t on 3g−1+2t dots.
Every right-half dot q_{2j+1} is right of both blocks: it sits on slot M − j, which is at least 3g/2 and so at least
g + 1 for g ≥ 2 (tree_A's clean reason; the text's "index at most 3g−3 ≤ 4g−5" is replaced). g ≥ 2 because L ≥ 2.
Step 4 is end inserts on B.

Tests: tree_A all a, b ≤ 20 with L ≤ 60, plus (0,150,101), (150,3,101), (40,37,131), (33,90,203), exactly min(a,b)
two-leaf steps; tree_B as for T6c.

Referees: tree_A "**(d) L ≡ 2 (mod 3): NO GAP FOUND.**" tree_B "**(d) L ≡ 2 (mod 3). NO GAP FOUND.**" Two referees,
no gap found.

## T6e. WRITEUP §6: a = b and b = a + 2, every L

**Statement and argument.** Case a = b: start [w, A], insert B on slot 1; for t = 1..a insert x_t on slot 1 (on A)
and y_t on slot t+2 (on B). After t steps the line is w · x_t … x_1 · B · y_t … y_1 · A (the text had y_1 … y_t;
corrected). Brackets B–y 1..t, w–B t+1, A–x t+2..2t+1, w–A 2t+2: exactly 1..2t+2 on 2t+3 dots. Case b = a+2: odd
lengths 1, 3..2t+3 come from B, even lengths 2..2t, 2t+2, 2t+4 from A, w and B, as written. In both, w stays on
slot 0, and the path w–p_1–…–p_L is added by the nesting lemma, which is the alternating end insert of T6a: each
new bracket joins the two ends, so it is the new longest and old lengths do not change. tree_B: it is enough that w
is on an end in S's final line.

Tests: a ≤ 20 and L ≤ 60, both cases, every step graceful, D counts a and a+1 (tree_A); tree_B as for T6c.

Referees: tree_A "**(e) Section 6 (a = b, and |a − b| = 2, every L): NO GAP FOUND.**" tree_B "**(e) §6, a = b and
b = a+2, every L. NO GAP FOUND.**" Two referees, no gap found.

---

## G1a. The crossing identity

**Statement.** For every bracket vector and every j ∈ [0, M−1]: b_j = 2R_j + c(j) − (M−j).

**Argument.** The dots right of gap j are slots j+1..M, M−j of them. Their degrees sum to the number of bracket ends
right of the gap: 2 for a bracket wholly right, 1 for a crossing bracket.

Referees: graph_A "G1 identity 2R+c−(M−j) | NO GAP FOUND". graph_B: "(i) is correct." Two referees, no gap found.

## G1b. The "equivalent form" (false as written; corrected)

**Written claim (false).** b_j = R_j + #{brackets over gap j with length ≤ j}. Counterexamples: graph_A, M = 3,
brackets 2–3, 0–2, 0–3 at j = 1 (b_1 = 2, form gives 1); graph_B, the star K_{1,3} line 2–3, 1–3, 0–3 at j = 1
(the smallest with every δ ≥ 1), and the path line 0–4–1–3–2 at j = 1. graph_B: wrong on 15,446 of 40,319
(vector, gap) pairs with M ≤ 7. The slip: brackets of length ≤ j can lie wholly right of gap j.

**Corrected statement.** b_j = R_j + #{d ≤ j : a_d + d > j}: R_j plus the brackets of length ≤ j whose right end is
right of gap j (crossing it or lying wholly right).

**Argument.** Σ_{i>j} δ_i = #{d : a_d > j} + #{d : a_d + d > j}. Every one of the M − j brackets with d > j has
a_d + d ≥ d > j. Subtract M − j.

Referees: graph_A "**FALSE** (counterexample M = 3); T1 itself survives with the corrected form". graph_B
"**Verdict: GAP (repairable, repaired below).**" Corrected form: both referees give the same proof; two referees,
no gap found.

## G1c. Parity clause

**Statement.** For any M brackets on slots 0..M, Σ_j b_j ≡ Σ lengths − M(M+1)/2 (mod 2). For a leaf inserted into
a gap of a graceful line on m+1 dots, with k old brackets over the gap and new bracket d, Σ b′ ≡ e := k + d − (m+1).
So the EG parity clause on b′ (Σ b′ even) is exactly "e even". e is the excess of `src/stuckwhy/NOTES.md` (a) on
the new line of m+2 dots.

**Argument.** Σ_j b_j = Σ_i i(δ_i − 1) = Σ_i iδ_i − M(M+1)/2, and Σ_i iδ_i = Σ (left + right) = Σ (2·left + length)
≡ Σ lengths. After the insert, M′ = m+1; the k crossing brackets grow by 1, the others keep their length, the leaf
adds d: the length sum is m(m+1)/2 + k + d, and (m+1)(m+2)/2 − m(m+1)/2 = m+1. "The parity part of EG" means only
the sum clause (graph_B). Test: graph_A, every bracket vector on ≤ 8 dots, every new slot and parent, 409,110
inserts, 0 mismatches.

Referees: graph_A "G1 parity clause = "e even" | NO GAP FOUND". graph_B "**(iii) is correct.**" Two referees, no gap
found.

## G2. Theorem 1 of Younso

A. Younso, "A ranked-degree obstruction to graceful leaf insertion", hexagon:2612.01473v1, 12 Dec 2026 (AI-generated
and unverified by its own statement).

**Statement.** For a bracket vector (a_1..a_M) on slots 0..M, let H be the graph on 0..M−1 with edges (i, i+d) for
1 ≤ d ≤ M−1 and 0 ≤ i < a_d. Then H is simple and deg_H(j) = b_j for every j.

**Argument.**
1. i < a_d ≤ M−d gives i + d ≤ M−1, so every edge lies in 0..M−1; d ≥ 1 rules out loops; a pair u < v determines
   d = v − u and i = u, so each pair arises at most once.
2. deg_H(j) = #{d : a_d > j} + #{d ≤ j : a_d > j − d}: edges (j, j+d) need a_d > j; edges (j−d, j) need d ≤ j and
   a_d > j − d. (d = M never qualifies: a_M = 0.)
3. The first term is R_j; the second is #{d ≤ j : a_d + d > j}. By G1b (corrected), this is b_j.

graph_B adds: the statement is not new in substance; it is the identity above. Tests: every bracket vector M ≤ 7,
0 disagreements (both referees, independent generators).

Referees: graph_A "NO GAP FOUND (own proof below); the NOTES §1a write-up of it carries the G1 error". graph_B
"**Verdict: NO GAP FOUND** (in the statement; my own proof follows)." Two referees, no gap found.

## G3a. Side conditions

**Statement.** For δ_0..δ_m ≥ 0 with Σδ = 2m and M = m: b is nonincreasing with 0 ≤ b_j ≤ M−1 iff every δ_i ≥ 1,
and positive profiles are in bijection with such b. Without positivity an EG-passing b can fail to come from a
bracket vector; the smallest failures are (3,0,1,2) and its mirror (2,1,0,3) on 4 dots.

**Argument.** b_{j−1} − b_j = δ_j − 1 (1 ≤ j ≤ m−1), b_{m−1} = δ_m − 1, b_0 = m − δ_0. So nonincreasing ⇔ δ_j ≥ 1
for inner j; b_{m−1} ≥ 0 ⇔ δ_m ≥ 1; b_0 ≤ M−1 ⇔ δ_0 ≥ 1; the remaining bounds follow from monotonicity. The inverse
δ_0 = m − b_0, δ_j = b_{j−1} − b_j + 1, δ_m = b_{m−1} + 1 sums to 2m. For (3,0,1,2): b = (0,1,1) is graphical, but
deg 0 = 0 forces every rod empty; equivalently, slot 0 of degree 3 forces brackets 1, 2, 3 to start at 0, putting
degree ≥ 1 on slot 1. For the mirror: b = (1,1,2) needs edges (0,2), (1,2); shift-closure turns (1,2) into (0,1),
so deg 0 ≥ 2. At 3 dots a zero slot forces b = (0,1) (odd sum) or b_0 = 2 > M−1, so nothing passes EG.

Tests: all profiles on ≤ 8 dots (graph_B), table counts matched.

Referees: graph_A "NO GAP FOUND". graph_B "**Verdict: NO GAP FOUND.**" Two referees, no gap found.

## G3b. Threshold sequences are realised

**Statement.** If b is a nonincreasing threshold sequence (the degree sequence of a threshold graph), the threshold
graph labelled by nonincreasing degree is shift-closed.

**Argument.** Classical fact: in a threshold graph the vicinal preorder (u ≽ v iff N(v) ⊆ N[u]) is total
(Chvátal–Hammer 1977; Mahadev–Peled, *Threshold Graphs and Related Topics*, 1995). graph_B checks that this gives
the form used, "deg u ≥ deg v ⇒ N(v)∖{u} ⊆ N[u]": ≽ implies degree ≥; if deg u ≥ deg v but v ≽ u, the degrees are
equal and the inclusion becomes an equality, so u ≽ v too. Now take an edge (i, j), i < j, and i′ ≤ i, j′ ≤ j,
i′ ≠ j′. deg i′ ≥ deg i and j ≠ i′ (since i′ ≤ i < j), so j ∈ N(i′); then deg j′ ≥ deg j, so i′ ∈ N(j′). So the
graph is shifted, and with i′ = i−1, j′ = j−1 shift-closed. Ties are harmless: only degree comparisons are used
(graph_B); equal-degree vertices are twins (graph_A).

Wording flag (both), corrected in GRAPHICAL §2a: threshold sequences are those with EG equality for k = 1..m(b),
m(b) = max{k : b_k ≥ k−1} (Hammer–Ibaraki–Simeone), not "every EG inequality tight".

Tests: every threshold graph from the 2^{M−1} build words, M ≤ 10 (graph_A), each with exactly one shift-closed
realisation for M ≤ 8 (graph_B).

Referees: graph_A "NO GAP FOUND (wording flag on the definition of threshold)". graph_B "**Verdict: NO GAP FOUND.**"
Two referees, no gap found.

## G3c. Robin Hood Lemma ⇔ Conjecture G

**Statement.** Robin Hood Lemma (if c is nonincreasing with a shift-closed realisation, i < j, and
b = c − e_i + e_j is nonincreasing, then b has one) ⇔ Conjecture G (every nonincreasing graphical b of length M
has a shift-closed realisation).

**Classical facts.**
1. Graphical partitions form a down-set in dominance (majorisation): b ⪯ c, c graphical ⇒ b graphical.
   E. Ruch, I. Gutman, J. Combin. Inform. System Sci. 4 (1979) 285–295; restated by Merris.
2. The maximal graphical partitions are exactly the threshold partitions. P. L. Hammer, T. Ibaraki, B. Simeone,
   Congr. Numer. 21 (1978); SIAM J. Alg. Disc. Meth. 2 (1981) 39–49; U. N. Peled, M. K. Srinivasan, Linear Algebra
   Appl. 114/115 (1989); R. Merris, T. Roby, "The lattice of threshold graphs", JIPAM 6(1) (2005) art. 2.
3. If b ⪯ c, b is reached from c by unit transfers c → c − e_i + e_j (i < j), every intermediate nonincreasing.
   R. F. Muirhead (1903); Marshall–Olkin–Arnold, *Inequalities*, 5.D; sharpest: T. Brylawski, "The lattice of
   integer partitions", Discrete Math. 6 (1973) 201–219 (every interval has a maximal chain of covers, and covers
   are such transfers).

**Argument (⇒).** Take b sorted and graphical. The graphical partitions of Σb with at most M parts and parts ≤ M−1
form a finite set; pick c maximal in dominance among those ⪰ b. Anything above c is above b, so c is maximal
outright, hence threshold (fact 2). Dominance gives c no more nonzero parts than b, so c fits in length M padded
with zeros (this also answers the "fixed length" point of graph_B). c is realised (G3b). Fact 3 gives a chain of
sorted unit transfers c → … → b; each intermediate x has x_M ≥ c_M ≥ 0 by the partial-sum inequalities, so entries
stay in range. Each step is an instance of the lemma.

**Argument (⇐).** A step c → c − e_i + e_j (i < j, result nonincreasing) lowers partial sums k ∈ [i, j−1] by one, so
b ⪯ c. By fact 1, b is graphical; by Conjecture G, b is realised.

Citations: graph_A could not open any source (arXiv and doi.org refused from that session) and gave the facts from
its own knowledge. graph_B could not open Hammer–Ibaraki–Simeone, Peled–Srinivasan or Ruch–Gutman, and confirmed
fact 2 through Merris–Roby (https://emis.univie.ac.at/journals/JIPAM/article471.html) and its restatement in
arXiv:1508.00045 (https://arxiv.org/abs/1508.00045). Both ask that GRAPHICAL.md cite Brylawski for fact 3 (done).

Test (not of the reduction): Conjecture G itself, every sorted graphical b realised for M ≤ 9 (graph_A brute force).

Referees: graph_A "NO GAP FOUND, given the three classical facts; citations not checked against source texts (no
network)". graph_B "**Verdict: NO GAP FOUND.**" Two referees, no gap found (as a conditional equivalence).

## G3d. 1^{2k} has a unique realisation

**Statement.** The perfect-matching sequence 1^{2k} (M = 2k) has exactly one shift-closed realisation: t_k = k, all
other rods 0.

**Argument.** deg 0 = #{d : t_d ≥ 1} = 1, so exactly one rod d has t = t_d ≥ 1. The covered vertices are
[0, t) ∪ [d, d+t); degree ≤ 1 forces disjointness, t ≤ d; covering all 2k vertices once forces 2t = 2k and
[0,k) ∪ [d, d+k) = [0, 2k), so d = k. Test: M = 2, 4, 6, 8 (both).

Referees: graph_A "NO GAP FOUND". graph_B "**Verdict: NO GAP FOUND.**" Two referees, no gap found.

## G4a. Swings; no two-rod exchange keeps all degrees

**Statement.** (1) A unit rod exchange t_d += 1, t_e −= 1 (d ≠ e) whose degree change is −e_i + e_j with i < j is
a swing: the removed top edge of diagonal e and the added next edge of diagonal d share exactly one vertex w, with
other ends i (removed) and j (added); the three cases w < i, i < w < j, j < w of ROBINHOOD §1 are exhaustive.
(2) No change of two rods keeps every degree; so a degree-preserving move changes at least three rods.

**Argument.** (1) The added edge contributes +1 at its two ends, the removed one −1 at its two ends. Zero
coincidences give four changes; two coincidences mean the same edge, hence the same difference, d = e. So exactly
one end coincides. The four coincidence types are in the table of ROBINHOOD §1; the fourth (removed left = added
right) forces j < i. In the middle case |w−i| = |j−w| would mean d = e. (2) Unit case: both coincidences would be
needed, hence d = e. Any amount (repair, both referees): if t_d += s and t_e −= s keep the degrees, the generating
polynomials of the added and removed blocks are z^x(1 + z^d)(1 + z + … + z^{s−1}) and
z^y(1 + z^e)(1 + z + … + z^{s−1}); cancelling gives z^x(1 + z^d) = z^y(1 + z^e), so x = y and d = e. Changes of
unequal size on two rods change the degree sum.

Tests: every rod vector M ≤ 7 (graph_A) / every shift-closed graph M ≤ 8, 46,230 graphs (graph_B), every pair of
rods and every amount: 0 degree-keeping two-rod changes, every unit −e_i + e_j move a swing.

Referees: graph_A "NO GAP FOUND for the unit-exchange statement; small GAP in "so any degree-preserving move changes
≥ 3 rods" (repaired below)". graph_B "**Verdict: NO GAP FOUND, with one small repair.**" With the polynomial line:
two referees, no gap found.

## G4b. Drop identity

**Statement.** Let r(v) (a(v)) be the number of diagonals whose top (next) edge contains v. For 0 ≤ v ≤ M−2:
deg v − deg(v+1) = r(v) − [(0, v+1) ∈ E] = a(v+1) − [(v, M−1) ∉ E].

**Argument.** Split N(v) into forward differences F(v) = {d : t_d > v} and backward B(v) = {d ≤ v : t_d > v−d}.
F(v+1) ⊆ F(v) with F(v) ∖ F(v+1) = {d : t_d = v+1}: the diagonals whose top edge is (v, v+d). For d ≤ v,
B(v+1) ∩ [1, v] ⊆ B(v), so B(v+1) ∖ B(v) ⊆ {v+1}, with equality iff t_{v+1} ≥ 1, i.e. (0, v+1) ∈ E. And
B(v) ∖ B(v+1) = {d ≤ v : t_d = v−d+1}: the diagonals whose top edge is (v−d, v). A top edge cannot contain v twice
(d ≥ 1), so the two removal sets count r(v) without overlap: first form. Second form: apply the first to the
complement-reverse graph (t_d ↦ M−d−t_d, v ↦ M−1−v, deg ↦ M−1−deg), which sends next edges to top edges and the
non-edge (v, M−1) to the edge (0, M−1−v); both referees re-derived each of these.

Tests: both forms, every graph M ≤ 7 (graph_A) / M ≤ 8 (graph_B), 0 failures.

Referees: graph_A "NO GAP FOUND". graph_B "**Verdict: NO GAP FOUND.**" Two referees, no gap found.

## G4c. Big-gap corollary

**Statement.** If t realises a sorted c and g = c_i − c_{i+1} ≥ M/2 (0 ≤ i ≤ M−2), then t has a swing i → i+1, so
c − e_i + e_{i+1} is realised.

**Argument.** By G4b, r(i) ≥ g and a(i+1) ≥ g. Let W_r be the far ends of the top edges at i, W_a those of the next
edges at i+1; far ends from distinct diagonals are distinct (i + d = i − d′ is impossible), so |W_r| = r(i),
|W_a| = a(i+1). The edge {i, i+1} is on diagonal 1 and cannot be both its top and its next edge, so removing i+1
from W_r and i from W_a costs at most one element. The trimmed sets lie in the M−2 other vertices and their sizes
sum to at least 2g − 1 ≥ M − 1, so they share some w: {i, w} is a top edge, {i+1, w} a next edge, on different
diagonals. For M ≥ 4, g ≥ 2, so the result stays sorted (graph_A); graph_B notes sortedness is not needed for the
swing itself. Sharpness (graph_B): c = (4,4,1^6), M = 8, i = 1 has 4 realisations and none has a swing 1 → 2.

Tests: every realisation of every sorted c with 2g ≥ M, M ≤ 7 (26 cases, graph_A) / M ≤ 8 (160 cases, graph_B).

Referees: graph_A "NO GAP FOUND". graph_B "**Verdict: NO GAP FOUND.**" Two referees, no gap found.

## G4d. Circulants realise regular sequences

**Statement.** For 0 ≤ k ≤ M−1 with kM even, k^M is realised by filling the diagonal pairs d, M−d for
d = 1..⌊k/2⌋, plus t_{M/2} = M/2 if k is odd. (The side condition k ≤ M−1 was missing in ROBINHOOD; added.)

**Argument.** For 1 ≤ d < M/2, vertex v gets [v ≥ d] + [v ≤ d−1] + [v ≤ M−1−d] + [v ≥ M−d] = 2 from the pair.
Diagonals d and M−d are distinct for d < M/2, with t_d = M−d, t_{M−d} = d in range. For k odd, M is even and
t_{M/2} = M/2 is a perfect matching. Counting: k even needs k/2 ≤ ⌊(M−1)/2⌋ pairs; k odd needs (k−1)/2 ≤ M/2 − 1
pairs plus the matching. Distinct diagonals give a simple union.

Tests: the construction coded from the text, M ≤ 40, all k (graph_A); M ≤ 8 (graph_B).

Referees: graph_A "NO GAP FOUND". graph_B "**Verdict: NO GAP FOUND.**" (with "one side condition is missing from the
wording"). Two referees, no gap found.

## G5a. Theorem F (fractional Conjecture G)

**Statement.** Every nonincreasing graphical b of length M is the degree vector of some x ∈ [0,1]^E, nonincreasing
along each diagonal.

**Argument.**
1. Classical: the convex hull of the degree partitions (nonincreasing degree sequences, zeros allowed) of graphs on M
   vertices has as its extreme points exactly the 2^{M−1} threshold partitions. A. Bhattacharya,
   S. Sivasubramanian, M. K. Srinivasan, "The polytope of degree partitions", Electron. J. Combin. 13 (2006) R46,
   https://doi.org/10.37236/1072, arXiv:math/0512402. So b = Σ λ_k c_k, a convex combination of sorted threshold
   sequences.
2. Each c_k has a 0/1 shift-closed realisation x^(k) (G3b), nonincreasing along each diagonal.
3. x = Σ λ_k x^(k) works: [0,1] bounds and diagonal monotonicity are convex conditions, and the degree map is
   linear.

Citation: graph_A could not open the paper (network refused) and marks the citation "unverified, not wrong";
independently, by LP for M ≤ 8, every sorted graphical b lies in the convex hull of the sorted threshold sequences.
graph_B checked the theorem against the arXiv abstract and the Crossref record: it is about degree partitions and
its extreme points are exactly the threshold partitions.

Referees: graph_A "NO GAP FOUND in the argument; the BSS citation could not be checked against the paper (network
refused); its consequence is machine-checked M ≤ 8". graph_B "**Verdict: NO GAP FOUND.**" Two referees, no gap
found in the argument; the citation was checked by one referee (abstract and Crossref, not the full text).

## G5b. LP feasibility equals Erdős–Gallai

**Statement.** For nonincreasing integer b with entries in [0, M−1] and even sum, the LP {x ∈ [0,1], monotone along
diagonals, degree = b} is feasible iff b passes Erdős–Gallai. The even-sum hypothesis is needed: b = (1,1,1) has
odd sum but the triangle with weights ½ realises it (graph_B).

**Argument.** ⇐ is Theorem F (with the EG theorem: EG plus even sum means graphical; P. Erdős, T. Gallai, Mat. Lapok
11 (1960) 264–274). ⇒ (both referees; Koren's facet theorem is not needed): a feasible x is a fractional graph, so
b ∈ conv(degree sequences). For the fixed sorted b and each k, let A be the first k vertices, B = {i > k : b_i ≥ k},
C the rest. The inequality Σ_A − Σ_C ≤ k(k−1) + k|B| holds for every degree sequence (count the edges at A), so it
holds at b, where it is exactly EG at k.

Wording (both), corrected in POLY.md: what is shown is that a sorted b has a Farkas certificate iff some EG
inequality fails, not that every certificate vector is an EG inequality; and "with even sum" was missing from the
opening.

Tests: every sorted b with entries in [0, M−1] and even sum, M ≤ 8 (graph_A, 3,235 at M = 8): LP-feasible ⇔ EG.

Referees: graph_A "NO GAP FOUND (a simpler ⇒ proof is given; Koren's facet theorem is not needed); wording flag on
"every Farkas cut is an EG inequality"". graph_B "**Verdict: NO GAP FOUND.**" (with "two wording overclaims"). Two
referees, no gap found.

## G5c-R1. Lemma R1

Same statement and argument as G4d: for 0 ≤ k ≤ M−1, kM even, the circulant with S = {1..⌊k/2⌋} ∪ {M/2 if k odd}.
d ≤ ⌊k/2⌋ ≤ (M−1)/2 < M/2 < M−d makes all diagonals distinct; for k odd, ⌊k/2⌋ ≤ M/2 − 1. k = M−1 with M even gives
K_M.

Referees: graph_A "**(c) Lemma R1** … **NO GAP FOUND.**" graph_B "**R1 verdict: NO GAP FOUND.**" Two referees, no
gap found.

## G5c-R2. Lemma R2 (repaired case split)

**Statement.** Every graphical b = k^a (k−1)^{M−a} with 0 < a < M has a shift-closed realisation.

**Argument.** (k−1)M + a = Σb is even.
* *Case 1: (k−1)M even, and not (k = M−1 with M even).* Then a is even. Take a (k−1)-regular circulant (G4d) on
  diagonals avoiding a/2 and M − a/2, and add the rod t_{a/2} = a/2: a perfect matching on vertices 0..a−1, edges
  (i, i+a/2), which raises exactly the first a degrees by one. The rod lies in range since a < M; a/2 ≠ M/2. The
  circulant needs ⌊(k−1)/2⌋ half-differences from [1, (M−1)/2] other than a/2, plus diagonal M/2 if k−1 is odd.
  These exist except when k = M−1 and M is even (graph_A, graph_B).
* *Case 2: (k−1)M odd, or k = M−1 with M even.* Apply complement-reversal t_d ↦ M−d−t_d once (GRAPHICAL §2c); it
  sends b to b′ = (k′)^{a′} (k′−1)^{M−a′} with k′ = M−k, a′ = M−a.
  * If (k−1)M is odd, M is odd and k is even (k ≥ 2), so k′ is odd, (k′−1)M is even, and k′ ≤ M−2: case 1 applies
    to b′.
  * If k = M−1 with M even, then k′ = 1 and a is even (parity), so a′ is even: case 1 applies with the empty
    0-regular circulant plus the rod t_{a′/2} = a′/2 (M = 2 has no instance).

**The repaired gap.** The written split sent "(k−1)M odd, or k ≥ M−2" to complement-reversal and claimed the image
falls in the first case. When M is odd and k = M−2, the image has k′ = 2 and (k′−1)M = M odd, so it is sent back:
the argument loops. Smallest instance M = 3, b = (1,1,0); next M = 5, b = (3,3,2,2,2), which case 1 realises
directly (the pentagram, diagonals 2 and 3 full, plus the edge (0,1)). Literal routing loops on 381 of 10,070
graphical sequences with M ≤ 40 (graph_A) and on 211 of 4,165 with M ≤ 30 (graph_B). `src/rankdeg/nearreg.py` never
followed the prose: it tries case 1 and applies complement-reversal once, to case 1, only when the circulant does
not exist, which is the repaired split. Re-run 20 Dec 2026: `python3 nearreg.py 40`, 10,699 sequences (its count
includes a = M), 0 failures; `python3 nearreg.py 60`, 36,049 sequences, 0 failures. graph_A tested the repaired
split from scratch for M ≤ 60, graph_B for M ≤ 30, 0 failures each.

Referees: graph_A "**GAP**: the written case split loops; repaired below; `nearreg.py` already does the right
thing". graph_B "**R2 verdict: GAP in the case split (the construction is right; the routing is circular).
Repaired.**" With the split above: two referees, no gap found (both wrote this same repair).

---

## Citations that a referee could not open

* Bhattacharya–Sivasubramanian–Srinivasan (G5a): graph_A could not open it; graph_B checked the abstract and the
  Crossref record, not the full text.
* Hammer–Ibaraki–Simeone 1978/1981, Peled–Srinivasan 1989, Ruch–Gutman 1979 (G3c): neither referee opened them.
  Merris–Roby 2005 (JIPAM) was opened by graph_B.
* Muirhead 1903, Marshall–Olkin–Arnold 5.D, Brylawski 1973 (G3c fact 3): not opened by either referee; both name
  Brylawski as the sharpest source.
* Chvátal–Hammer 1977, Mahadev–Peled 1995 (G3b): standard sources, not opened.
* Younso, hexagon:2612.01473v1 (G2): refereed as a statement; both referees give their own proof.
