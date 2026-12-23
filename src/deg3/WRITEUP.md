# Branches with at most 3 edges at a node: one long attempt at the slots Conjecture

> **Status (23 Dec 2026).** The end lemma (n ≥ 2) and the 19-node explanation of §2, called "not refereed" below, are **Proved** (ledger row 219; clean proofs in [`backlog_23dec`](../../notes/proofs/backlog_23dec.md) §5, §6). The rest is unrefereed.

**What was found.** Three things, and one wall.

1. **The 19-node exception has a short hand explanation.** In the one branch that breaks "every slot balance
   allows" past 18 nodes, the [balance rule](../../GLOSSARY.md#balance-rule) pushes both busy nodes on the
   root's side away from the outer end when the root stands on slot 2. That leaves two leaves at the outer end, and
   then a small counting fact, the [end lemma](../../GLOSSARY.md#end-lemma), forces one node of the other side to
   be joined to the root and to two leaves. No child of the root has two leaves, so slot 2 is impossible; slot 10
   is its mirror. The argument is written out in §2. It needs the shape of the tree, not just the degrees: a
   check that only knows degrees does not rule slot 2 out.
2. **One move nearly always applies, and its share grows with size.** For a branch with the root on an allowed
   slot, there is almost always a labelling in which a leaf sits at one end of the longest or the shortest arc (a
   [corner leaf](../../GLOSSARY.md#corner-leaf)). Taking it away always leaves a labelling of the smaller branch
   with the root on the same or the next slot. Share of (branch, slot) pairs with such a labelling: 96.0% at 14
   nodes, 97.9% at 15, 98.9% at 16, 99.5% at 17 (all branches), 99.95% and 100% on 400 random branches each at 20
   and 21 nodes. At 30 and 40 nodes a randomized search finds one at 141 of 159 and 84 of 104 allowed slots
   (samples of 20 and 10 branches); the rest are unresolved, none shown impossible (§3).
3. **"Every leaf comes off" in slot form** is close to true at 20 and 21 nodes (98.8% and 99.2% of (branch, slot)
   pairs on samples): for each leaf of the branch, the root can stand on that slot in some labelling from which
   that leaf comes off alone. The weak leaf is a leaf on the root itself (95%).

**The wall.** Every move except a cut at the root needs a second request on the smaller branch: "root on slot t
**and** node u at an end of its side". Balance-allowed requests of that kind fail often at small sizes (a third
at 14 nodes, one in seven at 18), and taking away a corner leaf adds no third request only when that leaf is u
itself or a leaf of u sitting opposite u. So a chain of corner moves closes only along a caterpillar-like walk;
§5 says exactly where it stops and what statement would close it. Gluing two
solved pieces along one cut edge, with up to three requests per piece, reaches only 65–84% of allowed slots
(**Fails** as a complete method), and growing a labelling leaf by leaf from the root reaches about a third.

**Status.** The slots Conjecture (README §41) is still a **Conjecture**. Nothing here is a proof of it. The end
lemma and the 19-node explanation are complete arguments written by one hand and not refereed, so they are not
marked Proved. All shares are **Observations** with the bounds given.

Picture: ![why slot 2 fails at 19 nodes](../../figures/deg3_nineteen.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| line | a [labelling with a gap that has every arc above it](../../GLOSSARY.md#alpha-labelling) (an α-labelling) | [picture](../../figures/gloss_corner_leaf.png), left |
| side | the nodes left of the gap and the nodes right of it; the root's side holds the nodes at even depth | 6 nodes, gap between 3 and 4: sides {0,1,2,3}, {4,5} |
| place | position on its own side, counted from the outer end (0 = farthest from the gap) | node 5 above is place 0 of the right side |
| slot | the root's place | root on node 2 = slot 2 |
| sum of an arc | place of left end + place of right end; the sums are 0, 1, …, n−2, each once; sum 0 is the longest arc | arc 0–5 above has sum 0 |
| corner leaf | a leaf, not the root, at an end of the longest arc (sum 0) or of the shortest arc (sum n−2) | [picture](../../figures/gloss_corner_leaf.png) |
| end lemma | if places 0, …, k−1 of one side hold leaves, the node at place 0 of the other side is joined to places 0, …, k | [picture](../../figures/gloss_end_lemma.png) |
| request | "root on slot t", optionally "and node u at place p" | "root on 2 and u on place 0" |
| port | a place where a new leaf can be hung so that the result is again a line | — |
| move | a way to see a line of a big branch as built from lines of smaller branches: cut at the root, cut one other edge, corner leaf, a leaf that comes off, a leg | §1 table |

## 1. Which moves are needed (exhaustive 14–17 nodes; 400 random branches at 20 and 21)

`lines.cpp` lists every line of a branch and tags each line with the moves that apply to it; `verify_moves.py`
re-checks the tags from the definitions (28,732 lines from 6 branches, 0 mismatches); the slot sets agree with the
stored exact tables on 8,814 branches at 8–14 nodes. Shares of (branch, allowed slot) pairs, one of each mirror
pair, that have at least one line with the move ([table](tables/moves.txt), [picture](../../figures/deg3_moves.png)):

| nodes | pairs | a leaf comes off | one edge cut, not at the root | corner leaf | cuts at the root only |
|---|---|---|---|---|---|
| 14 | 18,520 | 99.34 | 96.63 | 96.04 | 39.30 |
| 15 | 44,398 | 99.79 | 98.45 | 97.85 | 38.70 |
| 16 | 106,702 | 99.92 | 99.33 | 98.91 | 38.09 |
| 17 | 257,058 | 99.97 | 99.80 | 99.47 | 37.43 |
| 20 (sample) | 2,142 | 100 | 100 | 99.95 | 33.94 |
| 21 (sample) | 2,252 | 100 | 100 | 100 | 33.57 |

Pairs with no move at all: 64, 37, 30, 19 at 14–17 nodes, none in the samples. Read: cuts at the root are dying
(they also reach only about half the slots of a root with two children when the two parts carry exact slot
sets: 56.0% at 12 nodes, 51.6% at 18), and the three local moves (leaf off, one deep cut, corner leaf) each
tend to 100%. The corner leaf is the move with the simplest bookkeeping (§4), so it was chosen for the attempt.

## 2. The 19-node exception, by hand

Branch `((()((()())(()())))(()((()())(()()))))`: root r with two children a, a′; each a has a leaf x and a child d;
each d has two children c, each with two leaves. Root's side (even depth): r, x, x′, d, d′ and 8 leaves, f = 13
nodes on places 0–12. Other side: a, a′ and the four c, g = 6 nodes.

**End lemma** (one writer; one referee, [`three_C`](../../tools/meet/referee/three_C.md): no gap once the condition "k smaller than the number of nodes on that side" is added, as here). *If places 0, …, k−1 of one side hold leaves, and k is smaller than the number of nodes on that side, then for s = 0, …, k
the arc of sum s joins place s of that side to place 0 of the other side.* Proof: the arc of sum s joins places
(i, s−i). For s = 0 that is (0, 0). If it holds below s ≤ k, then each place i < s holds a leaf whose only arc is
already the one of sum i, so i = s. ∎ ([picture](../../figures/gloss_end_lemma.png))

**Slot 2 is impossible** (one writer, not refereed). Weights (edges − 1, the root's missing parent edge not
counted): r 1, d and d′ 2, all c and a 2, leaves 0. The other side is full of weight-2 nodes, so it adds 0. On
the root's side the balance rule reads (t − 6) + 2(p_d − 6) + 2(p_d′ − 6) = 0, that is t + 2(p_d + p_d′) = 30.
With t = 2: p_d + p_d′ = 14, so both are at places ≥ 2, and place 2 is the root, so both are ≥ 3. Places 0 and 1
then hold leaves (x's or depth-4 leaves). By the end lemma with k = 2, the node w at place 0 of the other side is
joined to places 0, 1 and 2: two leaves and the root. A neighbour of r is a or a′, which has only one leaf (x).
Contradiction. Slot 10 is the mirror (turn the line inside out). Odd slots fail balance already.

**Relation to Shiue and Lu (2012, Ars Combin. 103).** Their prefix conditions look at the s shortest edges;
by inside-out these are the s longest here. At slot 2 the three longest arcs form a single star at w, which
their Lemma 2.6 (never two or more separate stars) does not forbid, and they do not form paths, so Lemma 2.3
does not apply. What rules slot 2 out is the shape of the tree (w is a child of the root with only one leaf),
not a prefix condition alone. Checked by reading the argument, not by computation.

**What it needs.** `rigid19.py` drops the tree and keeps only degrees and sides: it then finds solutions at
t = 2 (d-places (3, 11) and (4, 10), always with sums 0, 1, 2 in column 0). So the parent of the two corner leaves
is what kills it. The same forcing tried on the next member of this family (three heavy nodes, 25 nodes) leaves room, so the
argument does not extend; that fits the data (no exception that is not a tail at 20 and 21 nodes).

## 3. The corner-leaf statement at bigger sizes

**Candidate (C).** *From some size on, for every branch with at most 3 edges at a node and every slot the
balance rule allows (tails aside), some line has the root on that slot and a corner leaf.*

Evidence: §1 (96.0% → 99.5% exhaustive at 14–17, 99.95% and 100% on samples at 20 and 21). At 30 nodes, 20
random branches (seed 1), 159 allowed slots up to mirror: a randomized search (`corner.cpp`, `bigtest.py 30 20 2000000 3 1`) found a corner-leaf
line at 141 and a plain line at 126; the slots it missed sit at 0–2, where the search is weakest.
At 40 nodes (10 random branches, seed 2, `bigtest.py 40 10 4000000 4 2`), 104 allowed slots: a corner-leaf line
was found at 84, a plain line at 77, together 88; nothing was proved impossible; the 16 unresolved slots are all
at 0–4, where this search is weakest, and several of these branches end in a long bare tail at the root (where
the end slots are lost anyway, README §41). A SAT encoding (`satline.py`, `bigsat.py`) settles every slot at 19
nodes in seconds but timed out on all 8 slots of the first 30-node branch at 30 s each, so it is not the tool at
these sizes. (C) at 40 nodes is therefore unresolved, not contradicted.

(C) implies the slots Conjecture from the same size on, *if* its smaller instances can be supplied — which is
the wall of §5.

## 4. What taking away a corner leaf does

Let ℓ be a corner leaf with neighbour u.

* ℓ at the outer end (place 0) of the root's side: removing it shifts every place on that side down by one; the
  root goes from slot t to t − 1; u stays at place 0 of the other side.
* ℓ at the outer end of the other side: the root keeps slot t; u stays at place 0 of the root's side.
* ℓ at the inner end (an end of the arc of sum n − 2, the last place of its side): no place below it moves, so
  the root keeps slot t; u is at the last place of its side.

In each case the rest is a line (the lengths that remain are 1, …, n−2 after the shift). Conversely, given a line
of the smaller branch with u at an end of its side, hanging a leaf on u at the matching end gives a line. So:

> line of T with root on t and corner leaf ℓ at u  ⇔  line of T − ℓ with root on t (or t−1) and u at an end.

## 5. The induction, and the missing step

Wanted: for every big branch T and allowed slot t, a line with the root on t. Step: pick a leaf ℓ of T; by §4 it
suffices that T − ℓ has a line with root on t (or t−1) **and its neighbour u at an end of its side**. That is a
request with two marks. Next step: to supply it, take away a corner leaf ℓ′ of T − ℓ with neighbour u′; now T − ℓ
− ℓ′ must put the root on its slot, u′ at an end, **and** u still at an end (shifted by one) — unless ℓ′ = u
(u was a leaf of T − ℓ) or ℓ′ is a leaf of u. Then only one end-mark survives. So a chain of corner moves keeps
two marks exactly when it walks along the tree, each time eating the marked node or a leaf hanging on it. It
stops when the marked node u is not a leaf and has no leaf neighbour.

**The missing step**, stated exactly: a statement of the form "every allowed request (root on t, u at an end of
its side) has a line, for u in a class 𝒰 of nodes" that (i) holds for every branch from some size on and (ii) is
closed under one corner move, i.e. whenever u ∈ 𝒰 has no leaf to eat, some other move hands the two-mark request
to smaller requests of the same kind.

A useful fact for that search: a node u at place 0 of its side is automatically an end of the longest arc (that
arc joins the two places 0). So for a two-mark request (root on t, u at the outer end) the corner move is free of
new marks exactly when u is a leaf, or the node w at the other place 0 (a neighbour of u) is a leaf: remove that
leaf, and the request on the smaller branch again has two marks (root, and w or u at an outer end). That is the
caterpillar-like walk. It stalls when no line for the request puts a leaf of u opposite u.

Is the plain two-mark statement at least true for big branches? Requests "root on t, u at an end of its side",
over all non-root u and both ends, filtered by the balance rule with both marks fixed (`balance3.feasible`), SAT
for each (`twomark.py`):

* 14 nodes, 6 random branches: 64.3% have a line (u a leaf 218/390, u next to a leaf 234/318, other 232/356).
* 18 nodes, 4 random branches (seed 7): 85.3% (u a leaf 310/408, u next to a leaf 336/384, other 398/432).

So it fails often at these sizes but the share rises with size, as the one-mark slot sets did. A two-mark
**candidate** ("from some size on, every balance-allowed two-mark request has a line") is consistent with this
coarse look; it would still need the stalled case above handled by a move other than a corner leaf (a cut of
the arc u–w is the obvious one) to close the induction.

## 6. Methods that failed (kept as negative results)

* **Gluing at one cut edge** (`crossbuild.py`, `crosstest.py`): requests = (piece, up to K marks); pieces of at
  most M nodes solved by full search; the cut is on the path between marks, or anywhere with at most K marks per
  piece. Every built line checked from the definition. Share of allowed slots reached, 40 branches:
  16 nodes 69.8 / 76.5 / 84.4% (M = 6 / 8 / 10, K = 2, path cuts); 20 nodes 65.2 / 73.4% (M = 6 / 8). Any cut,
  K = 2: 72.1 / 76.5% at 16, 75.8 / 78.3% at 20. K = 3, M = 6: 73.2% at 16, 77.3% at 20. **Fails** as a complete
  method (it does not tend to 100%).
* **Growing from the root by hanging leaves at ports** (`grow.cpp`, checked against brute force `growcheck.py`):
  159 of 474 slots at 6–12 nodes; 69/198 at 8 and 10 nodes, the same from any starting node. **Fails.**
* **Cuts at the root only:** 39% → 34% (table above). **Fails**, and gets worse with size.
* **Slot form of "every leaf comes off alone"** (`lines.cpp` loff column, `leafoff.py`): every leaf of the branch,
  at that slot, comes off alone in some line: 80.1% (14), 87.4% (15), 92.4% (16) of pairs, exhaustive;
  98.8% (20) and 99.2% (21) on the samples. By leaf: beside a branch node 100%, beside another leaf 99.9–100%,
  only child 99.8–100%, on the root 95.2–95.7%. **Fails** at every size checked, but heading towards true except
  on the root's own leaves. Not pursued as the hypothesis because removing a leaf in the middle leaves no
  request on the smaller branch that it can be asked for.

## 7. Not checked

* (C) at 60 and 100 nodes was not run, and at 30 and 40 nodes the misses were not resolved: the randomized
  search stops short at slots 0–4 and the SAT encoding times out from 30 nodes. A better solver for single
  requests at 40+ nodes is the first thing to build next.
* Literature on corner-leaf or end-leaf induction for α-labellings of trees with maximum degree 3: only the
  references already in README §41 (Brinkmann et al. 2012; Huang–Kotzig–Rosa 1982). The end lemma is elementary
  and is surely folklore; no novelty is claimed.
* No Lean.

## Commands

```sh
cd src/deg3
g++ -O2 -o lines lines.cpp && g++ -O2 -o corner corner.cpp
python3 gen3.py 20 400 20 | ./lines > out_r20.txt          # random branches; or a file of names
python3 minestat.py out_r20.txt                            # move shares (table of §1)
python3 rigid19.py 2                                       # 19-node branch, degrees only, slot 2
python3 balance3.py '((()((()())(()())))(()((()())(()()))))'
python3 satline.py '((()((()())(()())))(()((()())(()()))))' 0 2 4 6
python3 bigtest.py 40 10 4000000 4 2                        # corner-leaf lines at 40 nodes (randomized search)
python3 bigsat.py 19 5 60 1                                # same by SAT (practical below 30 nodes)
python3 twomark.py 14 6 3                                  # two-mark requests
python3 crosstest.py FILE 8 40 100000 wide 2               # gluing builder
python3 ../figs/deg3_figs.py                               # figures
```
