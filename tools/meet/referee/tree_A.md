# Referee report tree_A

All six items get a verdict. **No item is FALSE. T1, T3, T4, T6(a)–(e): NO GAP FOUND. T2: NO GAP FOUND once the
derivation below is supplied** (the ledger has none, and T1 alone does not give it). **T5: NO GAP FOUND in the
formulas, one wording problem, and one statement labelled Observation that has a short proof** (given below).
Each written argument covers every size; none depends on an unproved or uncited fact.

Independent tests (my own code, no shared code with the authors; scripts in the appendix): every graceful line on
m ≤ 10 dots (line counts 1, 2, 4, 12, 40, 164, 752, 4020, 23576 for m = 2..10, matching NOTES), plus my own
constructions of every chain in T3 and T6.

Notation: a line on m dots has slots 0..m−1. A bracket *passes over* slot x if its ends lie strictly on either side
of x. For each other bracket of length v, k_v is how many removed slots it passes over, and f(v) = v − k_v is its
length after the removal.

---

## T1. Bracket rule (FINDINGS row 26)

**Claim.** Let a graceful line have m ≥ 2 dots and a leaf ℓ on slot x whose bracket has length d. Removing ℓ and
closing the gap gives a graceful line if and only if every other bracket of length greater than d passes over x and
no bracket of length less than d does. Corollary: a leaf on an end slot peels if and only if d = m − 1.

**Verdict: NO GAP FOUND.** The row's argument is right but skips the induction behind "forces". The missing lines:

* Only ℓ's own bracket has an end on x. Closing the gap shortens a bracket by 1 exactly when it passes over x, so
  f(v) ∈ {v − 1, v}. Removing a leaf leaves a tree, so the result is graceful iff f maps {1..m−1} \ {d} one-to-one
  onto {1..m−2}.
* Upward: f(1) ≥ 1, so f(1) = 1. If f(u) = u for all u < v (with v < d), then f(v) ≤ v and the values below v are
  taken, so f(v) = v.
* Downward: f(m−1) ≤ m−2, so f(m−1) = m−2. If f(u) = u − 1 for all u > v (with v > d), then f(v) ≥ v − 1 and the
  value v is taken by v + 1, so f(v) = v − 1.
* The converse is immediate. The corollary holds because no bracket passes over an end slot.

**Test.** Rule against a direct peel, every leaf of every graceful line on m ≤ 10: 132,526 leaves at m = 10,
0 disagreements.

## T2. Sorted-gap form (FINDINGS row 30)

**Claim.** Take a graceful line on n dots. Gap g (0 ≤ g ≤ n) is the gap just before slot g. Insert a new leaf in gap
g (so it sits on slot g of the new line) and hang it on old dot v. Let k be the number of old brackets crossing the
gap. The new line is graceful iff the crossing brackets are exactly those of lengths n−k..n−1 (the gap is sorted)
and v ends up at distance n−k from the new leaf.

**Verdict: NO GAP FOUND, with the derivation supplied here.** It does not follow from T1 as a corollary, because T1
assumes the larger line is already graceful. It follows from the same forcing run the other way:

* Old brackets crossing the gap grow by 1 and the rest keep their length: f(v) = v + c_v with c_v ∈ {0, 1}. Let e be
  the new bracket's length.
* The new line is graceful iff f maps {1..n−1} one-to-one onto {1..n} \ {e}.
* Upward: for every t < e, target t is hit by t or t−1. By induction t−1 is already used (on itself), so the
  preimage is t with c_t = 0. So c_v = 0 for v < e.
* Downward: target n is hit only by n−1, with c = 1. For t > e, target t is hit by t or t−1, t is already used, so
  c_{t−1} = 1. So c_v = 1 for v ≥ e.
* So the crossing set is {e..n−1}, which means k = n − e and the gap is sorted. The converse is direct.
* Edge case: an inner gap with k = 0 needs distance n, which is impossible, and the condition correctly rejects it.

**Test.** Every gap × every parent dot × every graceful line on n ≤ 10: 3,020,638 inserts, 0 disagreements.

## T3. Double-star peel (FINDINGS row 29)

**Claim.** For all a, b ≥ 0, take the line A, L, B, y_1..y_b, w, x_1..x_a (A has a leaves x, B has b leaves y; A, B
and L hang on w). It is graceful, and L peels with bracket b + 2.

**Verdict: NO GAP FOUND, for every a, b ≥ 0** (a = 0 or b = 0 included).

* Slots: A 0, L 1, B 2, the y's 3..b+2, w b+3, the x's b+4..a+b+3.
* Lengths: B–y 1..b, B–w b+1, L–w b+2, A–w b+3, A–x b+4..a+b+3. That is a+b+3 brackets on a+b+4 dots, all
  distinct.
* Peeling L (slot 1, d = b+2): every longer bracket starts at A on slot 0 and passes over slot 1. Every shorter
  bracket lies in slots 2 and up. So T1 applies.
* a = b = 0 gives the star on 4 dots and is still fine.
* "By symmetry a+2" holds: swap the names A and B.

**Test.** Built and checked directly (graceful before and after the peel, bracket b+2) for a, b ≤ 60.

## T4. Exact two-leaf rule (src/stuckwhy/NOTES.md (b))

**Claim.** In a graceful line on m ≥ 4 dots, take leaves with bracket lengths d1 < d2 on slots x1 and x2. Removing
both and closing up gives a graceful line iff:

1. every v < d1 has k_v = 0;
2. every v > d2 has k_v = 2;
3. k_{d1+1}, …, k_{d2−1} form a word in the blocks "1" and "02".

**Verdict: NO GAP FOUND.** "Repeat from the next free target" is a correct induction. Written as an invariant:

* f(v) = v − k_v maps {1..m−1} \ {d1, d2} one-to-one onto {1..m−3}. Removing two leaves of a tree with m ≥ 4 leaves
  a tree.
* Lengths below d1: forced to f(v) = v, by the upward induction of T1.
* Middle: keep a next free target τ and a next unprocessed length u, with τ = u − 1 and every target below τ taken.
  Start at u = d1 + 1. While u < d2, target τ can only come from u (k = 1) or from u+1 (k = 2):
  * if u+1 = d2, only u is possible;
  * if u+1 is the preimage, then u is left with u as its only free value, so k_u = 0 (the block "02");
  * either way the invariant τ = u − 1 holds again.
  The block "02" cannot run past d2, because at u = d2 − 1 the length u+1 = d2 has been removed.
* From u = d2: target d2 − 1 can only come from d2 + 1 with k = 2, and then by induction every v > d2 has k = 2.
* Conversely, conditions 1–3 give a one-to-one map onto 1..m−3.

**Test.** Rule (my own parser of the block word) against a direct double removal, every leaf pair of every line,
m ≤ 10: 298,544 pairs, 0 disagreements.

Side note, outside the items: NOTES gives 218,864 pairs and stuck counts 2, 4, 30, 166, 1110, 7558 for m = 5..10.
With "stuck" read as "no single leaf peels", I get 2, 6, 36, 202, 1312, 8870. Their definition or filter must
differ. NOTES should state it.

## T5. Charge statements (src/stuckwhy/NOTES.md (a), (c))

**Claim (a).** The excess is e = c(x) + d − (m−1), where c(x) is the number of brackets passing over slot x. A single
peel needs e = 0.
**Argued:** yes, it follows from T1 with c(x) = m − 1 − d. **Observed:** e = 0 is sufficient for m ≤ 7 and not from
m = 8. I confirm 0 counterexamples for m ≤ 7, 24 at m = 8 (as stated), 312 at m = 9 and 3104 at m = 10.

**Claim (c).** For a pair that satisfies T4, let t be the number of middle "1"s whose bracket passes over x2, plus
the number of "02" blocks. Then e1 = −t − [the long leaf's bracket misses x1] and
e2 = t + [the short leaf's bracket passes over x2]. So e1 ≤ 0 ≤ e2 and e1 + e2 ∈ {−1, 0, 1}.
**Verdict: NO GAP FOUND; the formulas are fully argued by counting.** Write n1 and n2 for the middle 1s over x1 and
over x2, B for the number of 02 blocks, I = [long bracket over x1] and J = [short bracket over x2].

* d2 − d1 − 1 = n1 + n2 + 2B.
* c(x1) = (m−1−d2) + n1 + B + I, so e1 = −(n2 + B) − (1 − I).
* c(x2) = (m−1−d2) + n2 + B + J, so e2 = (n2 + B) + J.

**Wording problem:** "t = 0 with both indicators 1 (each leaf bracket 'interlocked' with the other leaf's slot)".
Both indicators equal to 1 means the long bracket *misses* x1 and the short bracket *passes over* x2. Only one of
the two brackets covers the other leaf's slot, so "each … interlocked" misdescribes it.

**Dichotomy, labelled Observation in NOTES: it has a short proof** (NO GAP FOUND in what follows):

* Suppose t = 0 and I = 1. Then every bracket longer than d1 passes over x1: the ones above d2 by rule 2, every
  middle one (all are 1s on x1), and the long leaf's bracket. No shorter bracket passes over x1 (rule 1). By T1 the
  short leaf peels alone.
* Suppose t = 0 and J = 0. Symmetrically the long leaf peels alone.
* So in a stuck line every two-leaf peel has t ≥ 1, or t = 0 with I = 0 and J = 1. That is the stated dichotomy,
  for all m. Status could be raised from Observation, subject to the second referee.

**Test.** Both formulas and the dichotomy on every T4-valid pair, m ≤ 10 (56,854 pairs at m = 10), 0 failures.

## T6. src/families/WRITEUP.md

**(a) Caterpillars: NO GAP FOUND.**
* Each end insert adds a new longest bracket without changing the old lengths, and each run hangs on the same end
  vertex. So spine vertex s_i gets 1 + (d_i − 1) = d_i neighbours.
* Nit: "the last vertex of run R_i is s_{i+1}" should say "for i < r"; the last vertex of R_r is a leaf.
* Test: every spine-degree sequence with 1 ≤ r ≤ 6 and degrees 2..5, plus 200 random caterpillars with up to 60
  spine vertices. 5,660 chains; at every step the line is graceful and the tree is the intended caterpillar.

**(b) Converse: NO GAP FOUND.**
* "After any end insert the ends are v and its parent": by T1's corollary (or T2 with k = 0) the new bracket must
  be the longest, so the parent is on the other end. The writeup states this without citing the reason; one line
  should be added.
* After the switch the old parent is inner for good, so the distinct parents form a path, and every other vertex is
  a leaf. That includes the starting dot that never becomes a parent: it is inner after the first insert, so it can
  never become a parent.
* Scope: "inserts" means single inserts. A two-leaf step with both leaves on end slots is impossible, since it would
  need a length n+1 bracket between them.
* Test: every line reachable by end-only single inserts from the 2-dot line, up to 12 dots (2,046 lines). All are
  caterpillars, and every end insert had its parent at distance n.

**(c) L ≡ 0 (mod 3): NO GAP FOUND.**
* I rechecked the three bracket classes: x–A gives g..g+t−1; path brackets with i ≤ 2g−2 jump the block and give
  g+t..3g−2+t; brackets with i ≥ 2g−1 stay and give 1..g−1.
* Slots 0..g−1 hold exactly q_0, q_2, …, q_{2g−2}, because g ≤ ⌈M/2⌉. Every odd q sits on a slot of at least M/2,
  which is at least g.
* After step 2, A–w is the longest bracket, so steps 3–4 are end inserts.
* L = 0 (g = 1) also works, although the text assumes g ≥ 2.
* Zigzag start: building from p_L may land A on the top slot; mirror the whole chain. Harmless, but not said.
* Test: all a, b ≤ 20 with L ≤ 60, plus (0,150,99) and (150,3,99). At every step the line is graceful, and the final
  tree equals T(a,b,L).

**(d) L ≡ 2 (mod 3): NO GAP FOUND.**
* I rechecked the five classes:
  * x–A: g−1..g+t−2;
  * y–B: g+t+1..g+2t;
  * the two brackets at q_{2g−2}: g+t−1 and g+t;
  * jumping both blocks, plus B–w: g+2t+1..3g−2+2t;
  * jumping neither: 1..g−2.
* The written reason "index at most 3g−3 ≤ 4g−5" is obscure. The clean reason: q_{2j+1} sits on slot M − j, which
  is at least 3g/2 and so at least g + 1 for g ≥ 2.
* Test: all a, b ≤ 20 with L ≤ 60 (L ≡ 2), plus (0,150,101), (150,3,101), (40,37,131), (33,90,203). Every step
  graceful, exactly min(a,b) two-leaf steps, and the final tree is correct.

**(e) Section 6 (a = b, and |a − b| = 2, every L): NO GAP FOUND.**
* Both bracket counts are correct: 1..2t+2 for a = b, and 1, odd 3..2t+3, even 2..2t, 2t+2, 2t+4 for b = a+2. The
  nesting lemma is the section 1 end-insert step, and w stays on slot 0 throughout.
* Nit: in case a = b, inserting y_t on slot t+2 puts y_t next to B. The displayed order "y_1 … y_t" is therefore
  reversed. The leaves are interchangeable, so nothing breaks.
* Test: a ≤ 20 and 0 ≤ L ≤ 60, both cases. Every step graceful, and the D counts are a and a+1.

**Wording across T6:** the writeup says "Observation with a complete argument … not refereed". That matches what is
there. No claim overreaches, and the Rosa 1967 credit for caterpillars is the standard one. I did not re-check
section 4 or the "where the nesting route ends" data; they are not in my brief.

---

## Appendix: my scripts (scratch only, not committed as files)

* `t.py M`: enumerates every graceful line on m ≤ M dots by placing lengths M−1..1 with a union-find tree check. It
  tests T1 and T2 (every gap and parent) and T4 (my own block-word parser against direct double removal). It also
  tests the T5 excess formulas, the dichotomy and the e = 0 sufficiency counts. About 12 s at M = 10.
* `fam.py`: rebuilds every chain in T6(a), (c), (d), (e) and the T3 line from the formulas in the text, using named
  vertices. It asserts gracefulness after every step, that each step puts its new vertices on the stated slots, and
  that the final edge set is the intended tree.
* `conv.py`: closure of the 2-dot line under end-only single inserts, up to 12 dots, with a caterpillar test.
