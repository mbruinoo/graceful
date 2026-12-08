# band2: unequal arms by a two-pointer walk

## Finding

**Every tree D(β; s_1..s_k) with β ≥ 1 — centre c with β leaves and k arms, arm i a vertex with
s_i ≥ 1 leaves, sizes arbitrary — has a buildable band placement with c at 0, built by an explicit
walk.** A complete argument is written below (§2–§4); status **Proved** only once two referees find
no gap. Replay (`recipe.py` simulates every insertion with Lemma IC and checks the receiver;
`bandlib.verify` independently checks gracefulness, the tree, and a greedy peel by the definition of
a removable leaf): every multiset with k ≤ 7, sizes ≤ 6, β = 1, 2, 3 (1715 each, `sweep_all.out`);
random vectors at k = 10, 30, 60, 100 with sizes ≤ 6 (β = 1, 2) and k = 30, 60, 100 with sizes
≤ 30 (β = 1, 3), all OK (`sweep_rand.out`).

This covers the target of the brief and contains Theorem A (equal arms) as a special case, by a
different build. It does **not** use criterion (f): once the right move was seen, the chain
condition was not needed.

The idea, in one picture: in any placement, after feeding a receiver at a usable gap, *both* gaps
beside the new point are usable. Choosing which one moves the *other* receiver one label down or up.
So a build from the band star is a walk of two pointers, one in the bottom block (b) and one in the
top block (t): feeding top label t moves b by ±1, feeding bottom label b moves t by ±1. Leaves are
charged to arms like steps of a rook walk: a step along t is charged to row b, a step along b to
column t. Lemma C (README §15) is the special case "always the same side".

## 1. Step 1 and step 2 (what was tried first)

* **Deal copies (Fails, every case).** Sort arms, copy j holds the arms with s_i > j, each copy the
  word T..T B..B of arms/recipe.py; 32 variants (top/bottom split, order, alignment). Not graceful
  for all 60 random vectors at k = 10, 30, 60 and for near-equal vectors (one to three 4s among 3s,
  k = 11, 31, 61) (`deal.out`). Copies of different sizes do not tile the length blocks J_h.
* **CP-SAT band search (`bandsat.py`, graceful + (i) + (ii) + chain).** Band placements found for
  every vector tried at k = 5..7 (`bandsat_small.out`), often with p = 1 or 2 (the two largest arms
  alone in the bottom block), and for 3 of 3 random vectors at k = 12 (p = 2; p = 1 infeasible)
  (`bigsat.out`), ~20 s per p. The pairwise chain encoding does not scale; k = 20–40 was not
  reached by search. Superseded by §2, which answers the k = 20–40 question constructively.
* While reading the band criterion: a band placement satisfying (i), (ii) is a skew-merged
  permutation of the band lengths (B increasing, T decreasing), I(v) is the set of T-points forming
  an increasing pair with v, and the chain condition is "no 4-cycle B1 T1 B2 T2", i.e. exactly
  acyclicity of the forced removal order (so (f) is necessary as well as sufficient for peeling band
  leaves only). Recorded; not used further.

## 2. Two-pointer lemma

Labels 0..m, gap g usable with length r, receivers L = g−r, R = g+r−1 (Lemma IC).
* Feed L (new leaf at label g on L). Gap g is usable with r, receivers L and the vertex at old label
  R−1; gap g+1 is usable with r+1, receivers L and the vertex at old label R+1.
* Feed R. Gap g is usable with r+1, receivers old L−1 and R; gap g+1 usable with r, receivers old
  L+1 and R.
*Proof.* The brackets that crossed g now straddle the new point and cross both neighbouring gaps
(lengths r+1..m+1); the new bracket crosses only the gap on its receiver's side, with length r;
nothing else crosses. Lemma IC gives the receivers; relabel. ∎
Consequence: r never decreases along such a walk, so the pointers only see vertices outside the
growing middle region.

**Band star.** c at 0, bottom labels 1..p, top labels p+1..p+q (all c's neighbours), gap p+1, r = p+1:
L = c (b = 0), R = top index t = p+1. Every new point lands strictly between the blocks, so the
bottom labels never change and the top vertices keep their order. Write the state as (b, t): b the
bottom label of L, t the top index of R. Then (H) feeding the top vertex t moves b to b±1 (choice of
gap), (V) feeding the bottom vertex b moves t to t±1. A feed is allowed only when the pointer is
inside its block (1 ≤ b ≤ p, 1 ≤ t ≤ q); outside, the pointer points at c or a band leaf and is just
carried. The result is a band placement whose arm vertices are the block labels fed s_i times;
unfed block labels are the centre leaves.

## 3. The walk (rook staircase)

b goes up, t goes down from (0, p+1). A *turn* is an arm on which the walk changes direction:
turns alternate top (C, a run of H steps) and bottom (R, a run of V steps), starting with C.
* Odd arm: run 1. Even turn arm: run 2; its middle step passes one label of the other block
  (*straight* label), which is filled by an even arm (fed entirely by excursions while the walk is
  there) or a centre leaf. The last turn: run 1 (odd) or 0 (even), or run 2 with its straight label
  inside the block; beyond that the run may overshoot the block end.
* Every arm gets its remaining s_i − run leaves (even) by excursions: H+ H− (column) or V− V+ (row)
  while the walk stands on it.
* Bookkeeping: rows used = #R-turns + straight rows, columns used = #C-turns + straight columns,
  p = max(rows used, columns used − 1); unused block labels and straight labels not filled by arms
  are centre leaves. Needed centre leaves = (straight labels left to centre leaves) +
  |rows used + 1 − columns used|.
* **Start gadget** (only needed when all arms are even and E ≡ 3 mod 4): the first turn is an even
  arm with run 2 whose straight row 1 holds an even arm F; at row 1 step V up to t = p+2, feed an
  extra even arm G at top label p+2 completely by excursions, step V back. G costs nothing in the
  count. (Found by `walkbrute.py`: (2,2,2) at β = 1 is `H+V+H+H−V−H+`.)

**Counting (β = 1 suffices; extra centre leaves go above p+1).** Let O = #odd arms, E = #even arms;
δ = 1 if the number of turns T is odd (walk ends on a C-turn). With S straight labels split sr rows /
sc columns the cost is (unfilled straights) + |1 − δ + sr − sc|.
* E = 0: no straights, cost 1 − δ ≤ 1.
* E odd: x = (E+1)/2 even turns, last turn even with run 0; x−1 straights, filled by the other
  (E−1)/2 even arms. With O ≥ 1 the x−1 even non-last turns can be put on C or R positions so that
  sr − sc is any value of parity x−1 in {−1, 0, 1} (enough positions of each kind); one of those lies
  in [δ−2, δ], so cost ≤ 1. With O = 0 the split is forced, sr − sc = ⌈(x−1)/2⌉ − ⌊(x−1)/2⌋ and
  δ = x mod 2: cost 0 for x odd; for x even (E ≡ 3 mod 4) use the gadget and the E−1 case below.
* E even ≥ 2: x = E/2 even turns, last turn even with run 2 and its straight inside; x straights,
  filled by the other E/2 even arms. O ≥ 1: free split as above, cost ≤ 1. O = 0: forced split;
  x odd gives sr − sc = 1, δ = 1, cost 1; x even gives sr = sc = x/2, δ = 0, cost 1.
  (Gadget with E−1 even: the first turn is even with run 2 and its straight is an even arm, as the
  gadget needs; for E−1 = 2 the single turn is that run-2 last turn.)
So a walk exists for every (O, E) with β ≥ 1; the plan depends only on (O, E) and works for any
sizes of the given parities, since runs never exceed 2 and the rest is excursions.
`countgrid.py` (sizes 1/2, i.e. no longer runs) confirms a plan for every O, E ≤ 40; `recipe.py`'s
`plan` searches the same skeleton space (also runs 3/4) and picks the cheapest.

Example β = 1, arms 3, 1, 2: p = 1, bottom [3], top [2, 1, centre leaf]; walk
H+ (top 1-leaf arm) V+ (bottom) H+ H− (top 2-arm, excursion) V+ V+ (bottom); edges
`0-1 0-8 0-9 0-10 2-9 1-7 3-8 6-8 1-5 1-4`. The β = 1, four arms of 3 tree (n = 18, which needs three
conveyor runs in the README's sense) is `H V H V` plus excursions — each change of side is a new run
there, so "number of runs" and "buildable by one walk" measure different things.

## 4. What the argument still needs from a referee

* The two-pointer lemma and "new points land between the blocks" (so block labels are stable).
* That excursions out of the block (b > p, t = p+2 or t ≤ 0) are harmless: the pointer is carried,
  never fed. The simulator asserts the intended receiver at every step.
* The case count of §3 was written by hand after the code; `plan` picks its own (cheapest) skeleton,
  so the hand rules themselves are not replayed one by one — a referee should check them, in particular the capacity claim for O ≥ 1 (positions of each kind suffice
  for any split of the even turns within ±1).

## 5. Step 4: one level deeper (definition only, no computation)

The walk works in *any* placement, not only bands: the left pointer moves over the labels left of
the gap, the right pointer over those right of it, and r never decreases, so the pointers only move
outward. Hence a "band inside a band" has to be built inside-out: for a leafy tree whose skeleton is a
spider c – m_i – h_i, the natural definition is a seed placement of the tree minus the hubs' leaves
in which all hubs sit in the two outer blocks and a usable gap has its receivers in those blocks;
then the same rook walk feeds the hubs, with the inner placement playing the role of the band.
Straight labels are now inner vertices of the seed between hubs, which costs runs; whether a seed
with hubs outside always exists is the open step. Not tried on examples (time).

## 6. Dead ends and limits

* Deal copies: Fails, not graceful in every case (§1).
* Pairwise CP-SAT chain search: too slow beyond k ≈ 12.
* Pure staircase without gadget/long last run: no plan for all-even vectors with k ≡ 2, 3 (mod 4)
  at β = 1 (e.g. (2,2), (2,2,2)); fixed as above.
* β = 0 (no centre leaf): the plan exists for 1151 of 1715 multisets with k ≤ 7, sizes ≤ 6
  (`sweep_all.out`); e.g. (1,3) has none. β = 0 trees are not leafy at c, so Conjecture L does not
  need them.
* Literature not searched for the walk or the two-pointer lemma; gracefulness of diameter-4 trees
  is Classical (Hrnčiar–Haviar 2001). No novelty claimed.

## Files (`run.sh` rebuilds all outputs)
`bandlib.py` (band labelling, fast criterion, independent verifier) · `deal.py` · `bandsat.py`,
`bigsat.py` · `walkbrute.py` (exhaustive abstract walks, small vectors) · `recipe.py` (plan, walk,
Lemma IC simulation) · `sweep.py`, `plancheck.py`, `countgrid.py` · `EXPECTED.txt`.
