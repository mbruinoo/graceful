# Referee report tree_B (brief: tools/meet/refbrief_tree.md)

**Result.** No item is false. T3, T4, T5 and T6 (a)–(e) have written arguments that cover all sizes; I found no gap
that affects a conclusion. T1 states its key step ("which forces …") without the forcing, and T2 has no written
derivation. Both are filled in below, in a few lines each, and both claims then hold for all sizes. T5 undersells
itself: the "dichotomy" it labels as an Observation follows from (b) and T1 in two lines (given below). There are two
cosmetic slips in WRITEUP §2 and §6. All items were reached in the time allowed.

Independent tests (my own code, sharing nothing with the repo's checkers, in the scratchpad, not committed): I
enumerated every graceful line on m dots directly (for each length d = m−1..1 choose an edge (i, i+d), keep the
choice only if no cycle forms). This gives 1, 2, 4, 12, 40, 164, 752, 4020, 23576 lines for m = 2..10, matching
`src/stuckwhy/NOTES.md`.

| Item | Verdict |
|---|---|
| T1 bracket rule | GAP (missing lines, repaired below; then complete for all n) |
| T2 sorted-gap form | GAP (no derivation written; derivation below, follows from T1, all n) |
| T3 double-star peel | NO GAP FOUND (all a, b ≥ 0) |
| T4 exact two-leaf rule | NO GAP FOUND (written forcing is terse but correct; spelled out below) |
| T5 charges | NO GAP FOUND for the formulas; the dichotomy is provable, not only observed |
| T6 (a)–(e) | NO GAP FOUND (two cosmetic slips noted) |

---

## T1. Bracket rule (FINDINGS row 26)

**Claim.** Let a graceful line of a tree on n ≥ 2 dots be given, and let ℓ be a leaf on slot x whose bracket has
length d. Delete ℓ and move every dot above x down by one. The result is a graceful line (of T − ℓ) if and only if
every bracket of length > d has one end below x and one above x, and no bracket of length < d does. Corollary:
a leaf on an end slot peels iff d = n − 1.

**Verdict: GAP, repaired.** The row's argument is correct in outline. It does not show the step "the lengths
must land on 1..n−2 without repeats, which forces …".

**Missing lines.** A bracket other than ℓ's has no end at x (ℓ is a leaf), so after the deletion its length becomes
f(v) = v − k_v, where k_v = 1 if it passes over x and 0 otherwise. T − ℓ is a tree, so the new line is graceful iff
f is a bijection from S = {1..n−1} \ {d} to {1..n−2}.
(i) *v < d, upward.* f(1) ≥ 1 forces k_1 = 0. If f(u) = u for all u < v, then f(v) ∈ {v−1, v} and v−1 = f(v−1)
is taken, so f(v) = v.
(ii) *v > d, downward.* f(n−1) ≤ n−2 forces k = 1. If f(u) = u − 1 for all u > v, then f(v) ∈ {v−1, v} and
v = f(v+1) is taken, so f(v) = v − 1.
(iii) *Converse.* The conditions give the image {1..d−1} ∪ {d..n−2}, which is a bijection.
Corollary: no bracket passes over an end slot, so there is no bracket longer than d, so d = n − 1. Conversely
d = n − 1 satisfies both conditions trivially. Edge case n = 2: both dots are leaves, d = 1 = n − 1, and the peel
gives one dot. This is fine.

**Test.** I checked every leaf of every graceful line, m ≤ 10, with the rule against the direct deletion:
111,410 leaves and 0 disagreements. Every end-slot leaf that peels has d = m − 1.

## T2. Sorted-gap form (FINDINGS row 30)

**Claim (as in `src/peelgap/peelgap.py`).** Take a graceful line on n dots and gap g ∈ {0..n} (just before slot g).
Let C be the set of brackets with one end below g and the other end at or above g, and let k = |C|. Put a new leaf
on slot g (the dots at slots ≥ g move up one) joined to dot v. The new line is graceful iff the lengths in C are
exactly n−k..n−1 ("sorted") and the new bracket has length n − k.

**Verdict: GAP (nothing written), repaired; it follows from T1 for all n.**

**Derivation.** (⇐) The brackets in C grow by one and the others keep their length. The lengths become
1..n−k−1 and n−k+1..n, and the new bracket supplies n−k. The new graph is a tree. (⇒) The new line is graceful
on n+1 dots, and deleting the new leaf gives back the old graceful line, so by T1 the brackets of the new line that
pass over slot g are exactly those longer than d, the new bracket's length. A bracket passes over g in the new line
iff it is in C. So C is exactly the set of new lengths d+1..n, and k = n − d. Their old lengths are
n−k..n−1, which is the sorted condition, and d = n − k.
Edge cases: k = 0 happens only at g = 0 or g = n, because every inner gap of a tree line is crossed. Then d = n,
so v is at the far end, which is the end insert. **Wording:** the row says "v ends at distance n−k from it". The
precise version is "the new bracket has length n−k". These are the same thing.

**Test.** I checked all n ≤ 10, every graceful line, every gap and every v, rule against direct check:
2,593,360 inserts and 0 disagreements.

## T3. Double-star peel (FINDINGS row 29)

**Claim.** Let A have a leaves, B have b leaves, A–w, B–w, and L a leaf on w, with n = a + b + 4. Then the line
A, L, B, (b leaves), w, (a leaves) is graceful, and L peels with bracket b + 2, for all a, b ≥ 0.

**Verdict: NO GAP FOUND.** The slots are A 0, L 1, B 2, B-leaves 3..b+2, w b+3, A-leaves b+4..a+b+3. The
lengths are B–leaves 1..b, B–w b+1, L–w b+2, A–w b+3 and A–leaves b+4..a+b+3, which is exactly 1..n−1. L is on slot 1.
Every longer bracket (A–w and A–leaves) starts at slot 0 and ends at or beyond slot b+3, so it passes over slot 1.
Every shorter bracket has both ends ≥ 2. By T1, L peels. This holds for a = 0 and b = 0 as well (a = b = 0 is
K_{1,3} on the line A L B w). The mirrored line gives bracket a + 2. The post-peel list in the row is correct.

**Test.** I built and checked the line and the peeled line for all 0 ≤ a, b < 40: all graceful.

## T4. Exact two-leaf rule (`src/stuckwhy/NOTES.md` §1(b))

**Claim.** Take a graceful line on m ≥ 3 dots and two leaves with bracket lengths d1 < d2, on slots x1 and x2.
Deleting both and closing the gaps gives a graceful line iff the following three conditions hold.
(1) No bracket of length < d1 passes over x1 or x2.
(2) Every bracket of length > d2 passes over both.
(3) For v = d1+1..d2−1, let k_v ∈ {0, 1, 2} be the number of the two slots that bracket v passes over. The word
k_{d1+1} … k_{d2−1} then lies in {1, 02}*.

**Verdict: NO GAP FOUND.** The written forcing is terse, so here it is in full. Only the leaves' own brackets end at
x1 or x2: for m ≥ 3 neither leaf is the other's parent. So f(v) = v − k_v ∈ {v−2, v−1, v}, and we need a bijection
from S = {1..m−1} \ {d1, d2} onto {1..m−3}.
* v < d1: the same upward induction as in T1 gives f(v) = v.
* v > d2: downward, f(m−1) ≤ m−3 forces k = 2, and inductively f(v) = v − 2, because v−1 and v are taken by v+1
  and v+2. So the lengths above d2 fill d2−1..m−3.
* The middle d1+1..d2−1 must therefore fill d1..d2−2 exactly. Invariant: the next free target is T, and every
  length ≤ T has been used. Target T can only come from T+1 (k = 1) or T+2 (k = 2). In the second case T+1
  cannot go to T or T−1, so k_{T+1} = 0, and the invariant holds again with T+2. A block cannot straddle d2:
  if T+1 = d2 the middle is already exhausted, and if T+2 = d2 the 02 option is unavailable. So the word parses
  into 1 and 02. The parse is unique.
* Converse: the block images are T for a 1, and T+1, T for a 02, so the middle maps onto d1..d2−2. With the other
  two ranges this is a bijection, and removing two leaves of a tree leaves a tree.
Edge cases: if d2 = d1 + 1 the word is empty. If d2 = m − 1 there is no upper range. At m = 3 the two leaves of
the 3-path give one dot. This is fine.

**Test.** I checked all leaf pairs of all graceful lines, m ≤ 10: 218,864 pairs (the same count as NOTES) and 0
disagreements.

## T5. Charges (`src/stuckwhy/NOTES.md` §1(a), (c))

**Claims and what is argued.**
* *Single peel needs e = 0*, where e = c(x) + d − (m−1). This is **argued**: by T1 the brackets over x are exactly
  the m−1−d longer ones. *e = 0 is not sufficient from m = 8* is **observed**. I reproduce it: 24 at m = 8,
  312 at m = 9 and 3,104 at m = 10 neutral leaves that do not peel, and none for m ≤ 7.
* *Formula (c).* For a pair satisfying T4, let n2 be the number of middle 1-brackets over x2 and b the number of 02
  blocks, and set t = n2 + b. Let I2 = [bracket d2 passes over x1] and I1 = [bracket d1 passes over x2]. Counting
  gives c(x1) = (m−1−d2) + I2 + n1 + b and c(x2) = (m−1−d2) + I1 + n2 + b, with d2 − d1 − 1 = n1 + n2 + 2b.
  Hence e1 = −t − (1 − I2) and e2 = t + I1, which are the stated formulas. So e1 ≤ 0 ≤ e2 and e1 + e2 = I1 + I2 − 1
  ∈ {−1, 0, 1}. This is **argued, complete, for all m.** NOTES says it "follows from (b) by counting". It does.
* *Dichotomy* ("every two-leaf peel of a stuck line has t ≥ 1, or t = 0 with both indicators 1"). NOTES labels it
  Observation, but it is **provable**. Suppose t = 0. If I2 = 1, then every bracket longer than d1 passes over x1:
  those above d2 by (2), bracket d2 by I2, and the middle ones because there are no 02 blocks and no 1s over x2.
  No shorter bracket passes over x1, by (1). So the short leaf peels alone by T1. If I1 = 0, the long leaf
  peels alone in the same way. In a stuck line neither happens, so t = 0 forces I2 = 0 and I1 = 1, which are the
  "both indicators 1". The counts (862 against 6,346 at m = 10) remain Observations.
* §1(a)'s "a stuck line is one where every leaf is charged or neutral in the wrong place" is a restatement, not
  a result.

**Verdict: NO GAP FOUND.** Recommendation: upgrade the dichotomy from Observation to an argued statement (the
lines above).

**Test.** I checked m ≤ 10, every pair satisfying the rule: formula mismatches 0, dichotomy violations 0.

## T6. `src/families/WRITEUP.md`

**(a) Caterpillar chain. NO GAP FOUND.** Take a spine s_1..s_r obtained by deleting the leaves. Every d_i ≥ 2,
because the ends of the spine are non-leaves and so have a leaf besides their spine neighbour. So every k_i ≥ 1
and s_{i+1} exists. An end insert joined to the opposite end makes the new longest length, and the old lengths
are unchanged (or all shifted by one). The run bookkeeping is correct: during an odd run, s_i is on slot 0 and is
hung on, and the last dot of the run sits on top and becomes s_{i+1}. The construction does not cover n ≤ 2, which
is trivial.

**(b) Converse. NO GAP FOUND, one line added.** The step "the two end dots are v and its parent" needs this: the
new line has a bracket of length m (the new top length), which must join slot 0 to slot m, and the new end dot v
is a leaf whose only bracket is its own. So v's parent is at the other end. From there the parents form a path,
and every non-parent is a leaf, as written. Also, a two-leaf step with both new dots on end slots is impossible,
because the longest bracket would join two new leaves. So "end inserts only" means single inserts, as the text
implies.

**(c) L ≡ 0 (mod 3). NO GAP FOUND.** I rechecked the bracket count for step 2 line by line: x's give
g..g+t−1, the left-anchored path brackets i ≤ 2g−2 give g+t..3g−2+t, and i ≥ 2g−1 give 1..g−1. Every odd-index dot
is right of the block because ⌊(3g−3)/2⌋ ≤ 2g−2. Slip: the text says "g ≥ 2 because L ≥ 3", but the claim
includes L = 0 (g = 1). The same count works there (the last range is empty), and T(a,b,0) is a caterpillar
anyway.

**(d) L ≡ 2 (mod 3). NO GAP FOUND.** I rechecked the D-step invariant: inserting x_t at g and y_t at g+t+1 does
reproduce the stated arrangement. The bracket count is as written. The total number of brackets is
2t + (2g−3) + 2 + (g−2) + 1 = 3g−2+2t, so nothing is double-counted or missed. The condition that the right-half dots
lie right of the y block reduces to g ≥ 2, which L ≥ 2 gives.

**(e) §6, a = b and b = a+2, every L. NO GAP FOUND.** Both star lines check: for a = b, B–y 1..t, w–B t+1,
A–x t+2..2t+1, w–A 2t+2. For b = a+2, odd lengths come from B and even lengths from A, w and B as written. The
nesting lemma is an alternating end insert. Cosmetic slip: in the a = b display the y's read y_1 … y_t, but
inserting y_t on slot t+2 puts it next to B, so the order is y_t … y_1. The lengths are unaffected. Also, "a chain
if S has one in which w stays on an end" asks for more than is needed: w only has to be on an end in S's final
line.

**Test.** My own chain replayer checks every step's line for gracefulness and checks the final tree's structure.
* (a): 5,660 caterpillars (all spine-degree sequences of length ≤ 6 with degrees 2..5, plus 200 random with up
  to 50 spine vertices). All clean.
* (b): 3,000 random end-insert chains of up to 26 dots are all caterpillars.
* (c), (d), (e): all 0 ≤ a, b ≤ 15 and 0 ≤ L ≤ 60, plus (0,150,101), (150,3,99), (40,37,120), (3,90,119),
  (30,30,200), (30,32,199) and (41,39,301). 0 failures.

## Summary of wording issues
* Row 26: add the two inductions (T1 above). Row 30: add the derivation (T2 above).
* NOTES §1(c): the dichotomy is provable. Its status word undersells it.
* WRITEUP §2 "g ≥ 2 because L ≥ 3" omits L = 0. §6 has the y order slip in the a = b display. In the nesting
  lemma, "stays on an end" is stronger than needed.
* No classical fact is used without citation in these items. Rosa 1967 for caterpillars is cited correctly.
