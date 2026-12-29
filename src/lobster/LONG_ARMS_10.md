# Branches that differ a little in length: the size conditions no longer depend on height

**Found.** At a junction, four ways of ordering the two branches each give a set of places where the root can go, each
set with holes. If one branch is a little longer than the other, every hole of one order is filled by another. So the
places that work are **everything except the two ends**, at every height, and nothing has to be counted or added up.
[Page eight](LONG_ARMS_8.md)'s condition "parent stretches at most 1/(100·8^H) of an end stretch" becomes "at most
1/100", for trees whose branches differ in this way.

**Status.** An argument, complete on this page on top of page eight's §2 (rule) and §3 (rough to real) and Statement D
(README §43.4, **Proved**, computer-assisted). §§1-2: referee A found that they stand ([report](../../tools/meet/referee/long_arms_7_A.md),
Verdict 3); reader B is at work. One difference from page eight's rule: the free root of the second branch may sit anywhere in its block
(at least the margin from both ends), not only in the middle.

![the four orders at one junction](../../figures/long_arms10_rows.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, branch, parent stretch, end stretch, height, rough labelling, root on top at t | as on [page eight](LONG_ARMS_8.md) | three paths at one node: height 1 |
| S, B | the number of nodes on the stretches of the shorter and the longer branch of a junction | 100 and 125 |
| W | the most nodes on a parent stretch | 4 |
| Pos | the set of places t at which page eight's rule, with its safety margins, puts the root | upper picture: all but the ends |
| hole | a stretch of places missing from a set | an end stretch of s nodes has one around s/2 |

## 1. Theorem

Let T be built from one branch of height H ≥ 1, ℓ the fewest nodes on an end stretch, e ≥ 1. Suppose

1. every parent stretch has at most W ≤ ℓ/100 nodes;
2. if a branch of a junction is itself a junction, its parent stretch has at least 4 times as many nodes as the one above;
3. at every junction: **B − S ≥ 6W**, **B ≤ 2S − 10W**, and if the shorter branch is an end stretch, **B ≤ 1.5S − 6W**;
4. every parent stretch has at least 2^H (320 e + 1200) nodes;
5. page eight's condition 5 (no three bare spine nodes in a row, not 15 letters all 1 and 3 or 0 and 2 in turn; in every
   initial part of a stretch the two colours differ by at most e).

**Then T has an [α-labelling](../../GLOSSARY.md#alpha-labelling).**

Such trees exist at every height: end stretches are free, so every junction can be given B = 1.25 S.

*Example.* W = 1,000. Two end stretches of 100,000 and 125,000 nodes under a parent stretch of 1,000: they differ by
25,000 ≥ 6,000, and 125,000 ≤ 144,000. (Condition 4 asks more than 1,000 nodes; the example shows condition 3.)

**What still grows with H.** Conditions 1 and 3 compare lengths and do not mention H. Conditions 2 and 4 together force
the lowest parent stretches to have 4^(H−1)·2^H·(320e+1200) nodes, so the smallest trees still grow like 8^H (page
eight: about 128^H). Condition 4 comes from the rounding step (page eight §3), condition 2 from the safety margins.

**Against page eight.** Page eight allows equal branches and ratios up to 2.9; this page does not (|B − S| < 6W, or a
ratio near 2 or more). Neither contains the other.

## 2. Proof

Rule, margins and (a)–(d) are page eight §2. Put μ = (fewest nodes on a parent stretch)/20. A branch N needs margin
m(N) = μ + (sum of the parent stretches above it). By 2 the stretches along a path down add to at most 4W/3, so
m(N) ≤ 1.4 W =: M. Set A = 3W.

**Claim.** For a junction N with parent stretch w and shorter branch S,
Pos(N) ⊇ [w + c(S), |N| − d(S)], where for an end stretch c = d = m ≤ M, and for a junction c(N) = w + c(S),
d(N) = d(S). So c ≤ M + 4W/3 ≤ A and d ≤ M ≤ A.

**The two ingredients.** An end stretch L of s nodes: Pos(L) ⊇ [m, s/2 − m/2] ∪ [s/2 + m/2, s − m] (page eight §2). Its
only interior hole is within M/2 of s/2. The root of a branch F can be set **free** at any x in
I(F) = [A, |F| − A]: for an end stretch directly; for a junction because x may be anywhere at least m inside the root's
block [t − w(F), t] with t in Pos(F) (by 2, w(F) > 2 m(F)), and Pos(F) covers [c(F), |F| − d(F)] by the claim.

**The four rows** (from page eight's table; t is the root of the first branch, x the free root of the other):

| row | first branch | other goes | root z | needs t in | and x in I(other) means |
|---|---|---|---|---|---|
| R1 | S | above | t + w | Pos(S) | x = S + 2w − z |
| R2 | B | below | S + t + w | Pos(B) | A ≤ t ≤ S − A |
| R3 | B | above | t + w | Pos(B) | B − S + w + A ≤ t ≤ B + w − A |
| R4 | S | below | B + t + w | Pos(S) | A ≤ t |

(In R4 and R1 the other bounds on x hold since B − S ≥ 6W.) By induction Pos(S) and Pos(B) are full apart from their ends
and, for an end stretch, the hole at its middle.

**Cover [w + c(S), |N| − d(S)].**
* [w + c(S), S + w − A]: R1 with t = z − w.
* [B + w + A, |N| − d(S)]: R4 with t = z − B − w.
* [S + w − A, B + w − A]: R3 with t = z − w. Its x-range allows this since 2S − B ≥ w + 2A. If B is an end stretch, its
  hole is not met: t ≥ S − A > B/2 + M/2 because 2S − B ≥ 10W.
* [B + w − A, B + w + A]: R2 with t = z − S − w, which lies in [B − S − A, B − S + A]. It is inside [A, S − A] because
  B − S ≥ 6W and 2S − B ≥ 6W; and it is below B's middle hole because S − B/2 ≥ 5W > A + M/2.

That covers everything except the holes that R1 and R4 inherit from S when S is an end stretch.
* R1 misses z = w + t with t within M/2 of S/2. **R3 builds it** with the same t: its x-range asks
  t ≥ B − S + w + A, which holds since 1.5 S − B ≥ 6W; and if B is an end stretch, t is at least (B − S)/2 − M/2 ≥ 2W
  below B/2, outside B's hole.
* R4 misses z = B + w + t with t within M/2 of S/2. **R2 builds it** with t' = B − S + t, within M/2 of B − S/2. It asks
  t' ≤ S − A, true since 1.5 S − B ≥ 6W; and t' is (B − S)/2 ≥ 3W above B/2, outside B's hole. ∎ (claim)

So the whole tree has a rough labelling with (a)–(d) and margins as on page eight (the margin conditions of the rule are
page eight's, unchanged), and page eight §3, which uses only (a)–(d) and conditions 4 and 5, gives the α-labelling. ∎

## 3. What happens when lengths coincide

With equal branches the holes of the orders fall on the same places (lower picture). Page eight's way is to add up what
is lost. Adding can be made finer (each branch's set used once, on paper), but the worst case does not stay bounded:
the sets were computed exactly ([`pos.py`](longarms10/pos.py)) for equal branches built to lose as much as possible.

| what | observed |
|---|---|
| lengths drawn at random (complete skeletons, heights 3 to 7) | at most two small interior holes, often none |
| all subtrees of one height identical | share lost the same at heights 6 to 16 |
| equal branches, from independent families, w = 0.002 of an end stretch | share lost 0.009, 0.012, 0.018, 0.029, 0.050, 0.083, 0.137, 0.173 at heights 1 to 8 |
| the same with w = 0.1 (end stretches 0.51 to 1.49, parent stretches 1/8 of the one below) | **nothing left at height 9** (512 end stretches) |
| the other branch's line turned upside down (free, and allowed) | at w = 0.1, about 0.6 left lost, not all |

**This is a failure of the bookkeeping, not of the rule.** On the height-9 tree with nothing left,
[page nine's program](longarms9/relax.py), which follows where the free points really are instead of keeping fixed
margins, still built 2 of the 8 root positions it had time for. So: an invariant of page eight's kind (a fixed margin and
a count of what is lost) does not give a height-free theorem for equal branches at w = 0.1, as far as these trees go; at
smaller w it is open whether the growth stops. Status: **Observation**, the trees found by search.

## 4. Checks

`sh src/lobster/longarms10/run.sh`.

* [`check.py`](longarms10/check.py): the claim at **every junction** of random trees meeting 1 to 3, heights 1 to 8:
  no failure (1,120 trees). Controls, each with holes in all 40 trees at heights 1, 4, 6: equal branches; ratio 2.3 to
  2.7; ratio 1.6 to 1.9 also over an end stretch. Equal parent stretches at every level (condition 2 broken): holes at
  heights 4 and 6.
* [`tight.py`](longarms10/tight.py): one junction with the conditions at their exact limits: only the two ends lost.
* [`real.py`](longarms10/real.py): page six's program builds 880 of 880 asked positions in [3W, size − 3W] (heights 1 to
  4), and page eight's whole-number step solves 3,892 cut edges with none out of range. No piece is labelled here.

## 5. Parent stretches as long as the end stretches: the cut parent stretch (coarse)

End stretches 1; every parent stretch w. [`cut.py`](longarms10/cut.py) reads off root positions on a grid of the two cut
places and re-checks every hit; [`cut2.py`](longarms10/cut2.py) does height 2 from stored height-1 labellings (margin at
least 0.005 to 0.01). Shares of all root positions, all **lower bounds**:

| | w = 0.3 | w = 1 | w = 2 |
|---|---|---|---|
| height 1, one rule | .35 | 0 | 0 |
| height 1, with the parent stretch cut in two | .54 | .49 | .25 |
| height 2, one rule | .09 | 0 | |
| height 2, with the cut | .27 | .27 | |

Three orders carry height 1 at w = 1. Write A for the first branch's root block, u for the junction, R1 (next to u) and
R2 (holding the root) for the two parts of the parent stretch, F for the other branch.

| order | cut edge from R1 to R2 | adds |
|---|---|---|
| F, …, A, u, R1 with R2 just above F | R1's end free | .21 |
| …, A, u, R1, F with R2 at the very bottom | R1's end free | .16 |
| F, …, A, u, R1 with R2 just above F | R2's end free | .11 |

Together they give one interval 0.17 to 0.66 of the length (bar a sliver at 0.33). At w = 2 one order (R2 at the very
bottom, F just above it, R1's end free) gives 0.25 to 0.50. **Not done:** a property that reproduces itself; the height-2 sets are scattered.
(The w = 0.3 numbers at height 1 are from a fine grid in the branch cut; w = 1 and 2 from a fine grid in the parent cut.)

## 6. Open, and prior work

* **Nearly equal branches** (|B − S| < 6W) and **ratios from about 1.5 or 2 up to page four's range**, without the 8^H.
  Nearly equal is the case where the holes coincide.
* Removing condition 2 needs the free points followed exactly, not by margins.

Method: the joining rule of Kotzig 1973, Lemma 5, as on pages six and eight. Prior work: as on
[page six](LONG_ARMS_6.md#7-prior-work); not found in what we have read.
