# Two nodes at once: what decides them, and why the corner-leaf chain does not close

**What was found.**

1. **The balance rule is never enough for two nodes, at any size.** Ask for the root r on a given place and a second
   node u at the outer end of its side. There are families that balance allows at every size and that fail at every
   size. The simplest: hang a bare path of m nodes on u. Then the longest arcs are forced, one after the other, into a
   [staircase that seals off the corner](../../GLOSSARY.md#sealed-corner). So u's other neighbour must stand on one of
   the first m places of its side, wherever balance would put it. Written by hand for all sizes in §1 (one writer, not
   refereed). Checked against the exact tables: no violation, and in 99% of these requests balance allows a place it
   forbids.
2. **A rule that fits the data, and gets better with size.** *Balance plus forced arcs:* from both ends of the list
   of lengths, place every arc that has only one possible position, allow one free choice, and recheck balance with
   everything placed. It is sound by construction (it only rejects what has no line), and the requests it allows but
   that have no line fall off with size. They are 13.5, 9.1, 5.9, 3.6, 2.3 and 1.5% at 14 to 19 nodes, then about 0.3%
   at 22 to 28 nodes, 0.09% at 36, and no exception among 283, 145, 94 and 57 sampled requests at 40, 50, 60 and 80 (§2). Their number still
   grows, because the number of requests grows faster. Most survivors pin both ends at once: u at the outer end and r
   on one of the last two places (21 of 23 at 24 nodes, 18 of 26 at 28, 2 of 4 at 36).
3. **The corner-leaf chain does not close, and the reason is in the labellings themselves.** The right bookkeeping is
   one node held at each end (an [end pin](../../GLOSSARY.md#end-pin)): taking away a corner leaf never makes more
   (argued, §3). But a held node that is not a leaf and has no leaf beside it stops the chain. A third of the true
   requests with u held at the outer end and u not next to a leaf reach a smaller request by any of five moves (31 to
   36% at 16 to 19 nodes, all trees). With a node of that kind held at both ends, 2.6% have a line with a corner leaf
   or a split at the root (14 nodes, falling). Even allowing every split of the line into an outer and an inner piece,
   whatever extra nodes it holds, only 29% do. Most of their lines are [rigid](../../GLOSSARY.md#rigid-line): no leaf
   on any corner and no split. The smallest is the path of 7 nodes with r at one end on place 2 and u two steps in.
   It has exactly one line, and that line is rigid.

So the true two-node statement is not "balance decides". On the data it is close to "balance plus forced arcs
decides", from about 30 nodes on with rare exceptions. But it cannot be carried by corner leaves and cuts, because
the requests the chain produces include ones whose every line is rigid. An induction needs a move that changes the
line and does not only shrink it.

**Status.** The slots Conjecture (README §41) stays a **Conjecture**. The bare-path lemma and the end-pin bookkeeping
are complete arguments by one writer, not refereed. All shares are **Observations** with the bounds given.
"Balance decides two-node requests from some size on" **Fails**, and so does "corner leaves and cuts close the
chain" as a complete method.

![the sealed corner](../../figures/gloss_sealed_corner.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| line, side, place, slot, arc sum | as in [`src/deg3`](../deg3/WRITEUP.md#words): a labelling with a gap that has every arc above it; places counted from the outer end of each side; an arc between places i and j has sum i + j, and the sums 0, 1, …, n − 2 each occur once (sum 0 is the longest arc) | — |
| outer end, inner end | place 0 of a side; the last place of a side, next to the gap | u at the outer end = u on place 0 |
| request | "r on place t and u at the outer end of its side" (by turning the line inside out, the inner end is the same question) | [picture](../../figures/gloss_rigid_line.png) |
| piece of u | the part of the tree on u's side of an edge u–r | a bare path of 4 nodes in the [picture](../../figures/gloss_sealed_corner.png) |
| sealed corner | the longest arcs use up the first places of both sides exactly, with no arc to spare; then the next length has no arc | [picture](../../figures/gloss_sealed_corner.png) |
| forced-arc rule P(k) | place every arc that has one possible position (twin leaves counted once), from both ends of the list of lengths; branch on at most k open choices; reject when a length has no position or balance fails with what is placed | P(1) is the candidate of §2 |
| end pin | a node held at the outer end or at the inner end of its side | w in the [picture](../../figures/gloss_end_pin.png) |
| corner class | requests "r on t, at most one end pin at each end" | — |
| leaf / next to a leaf / stalled | kinds of a pinned node: it is a leaf; it is not, but has a leaf neighbour; neither | u in the rigid path line is stalled |
| clean split | the line splits in its gap into an outer piece (the longest arcs) and an inner piece joined by one arc ("glued" in [`src/slots`](../slots/WRITEUP.md#5-how-far-an-induction-gets)) | — |
| rigid line | a line with no leaf on any of the four corner places (the two outer ends and the two inner ends) and no clean split | [picture](../../figures/gloss_rigid_line.png) |
| moves E, I, R, U, P | E: a corner leaf at the outer end (u itself, or a leaf of u opposite it); I: a leaf of r at the inner end; R: a clean split at r; U: a clean split at u; P: a clean split on the path from u to r | §3 |

## 1. Step 1: every two-node request, exactly, to 19 nodes

[`survey.cpp`](survey.cpp) takes every tree with at most 3 edges per node ([`trees.py`](trees.py)), every node r with at
most 2 edges (the root of a branch), every other node u, and every place t of r, one of each symmetric copy. It
decides exactly whether some line has r on t and u at the outer end. Each line it finds is checked from the
definition, and the balance rule is asserted against every line found (never violated). No request was left open
(no time limit). [Table](tables/share.txt):

| nodes | requests balance allows | have a line | u a leaf | u next to a leaf | u stalled |
|---|---|---|---|---|---|
| 12 | 55,638 | 56.5% | 41.8% | 67.2% | 60.9% |
| 14 | 385,183 | 69.7% | 53.5% | 79.0% | 76.1% |
| 16 | 2,606,421 | 79.4% | 64.9% | 86.1% | 86.1% |
| 18 | 17,382,097 | 84.6% | 72.6% | 89.3% | 90.5% |
| 19 | 44,705,810 | 86.1% | 75.1% | 90.2% | 91.6% |

This agrees with the deg3 worker's samples (64.3% at 14, 85.3% at 18). The share rises, but one corner of it never
moves. With u a leaf and a neighbour of r, only 15.9% to 10.7% have a line, falling: a leaf at the outer end has its
only arc as the longest one, so r must be at the other outer end. A whole family behaves like that.

**Lemma (bare-path piece; argued, all sizes, one writer, not refereed).** *Let u stand at the outer end of its side. Let
v be a neighbour of u, and let the rest of u's neighbourhood be a bare path u = x₀, x₁, …, x_{m−1} (each xᵢ with
i < m − 1 has exactly the two path neighbours, besides v for x₀; x_{m−1} is a leaf). Then v stands on one of the
places 0, 1, …, m − 1 of its side.*

*Why.* Follow the arcs by sum, s = 0, 1, 2, …. Suppose the arcs of sums 0, …, s − 1 are the path edges x₀x₁, …,
x_{s−1}x_s, and they fill the first places of both sides with no gaps (true for s = 0). The arc of sum s joins places
i and s − i. Both cannot lie beyond the filled places, because the filled places already add up to s − 1. So one end
is a filled node with an arc left: either x_s, whose next edge goes to x_{s+1} on the first free place of the other
side, or x₀ = u, whose edge to v puts v on place s. So either v appears on a place s ≤ m − 2, or the staircase
reaches the leaf x_{m−1} after sum m − 2. Then sum m − 1 can only be the arc u–v, so v is on place m − 1. ∎

For m = 1 this is the [corner leaf](../../GLOSSARY.md#corner-leaf) fact. The same forcing works when the path ends in a
node with two leaves (the twins are placed one after the other). [`pathlemma.py`](pathlemma.py) checks both forms
against the exact tables for u a neighbour of r ([table](tables/pathlemma.txt)): 0 violations among 60, 238, 1,040,
4,860 and 23,777 requests at 8, 10, 12, 14 and 16 nodes. Balance allows a place ≥ m in 43, 205, 979, 4,739 and 23,532
of them. So the lemma is strict, and these requests fail at every size. They are counterexamples to
"balance decides" for every n: e.g. r with the piece of u a bare path of 4 nodes and a second branch of 5 nodes,
10 nodes in all, r on the last place ([picture](../../figures/gloss_sealed_corner.png)).

[`pocket.py`](pocket.py) ([table](tables/pocket.txt)) shows the same by the shape of the piece of u when r and u are neighbours, u at the outer end
and r on the last place. Pieces of 1, 2 or 3 nodes always fail. Pieces that are a bare path, or a path ending in two
leaves, fail from some size on (the piece `((((()()))))`, a path of 4 nodes ending in two leaves: 16/23, 28/46, 33/98,
29/207, 16/451 have a line at 13 to 17 nodes).
Pieces with a branch point early fill up (`((())())`: 70/98 → 1,506/2,179 at 13 → 17).

How it came out against what I expected: I expected the end lemma and the Shiue–Lu prefix conditions to explain
most failures. The end lemma is the case m = 1 above. The long bare paths, which are forced but not at a bounded
depth, were the surprise.

## 2. A rule that fits: balance plus forced arcs

The obvious next rules are bounded look-ahead: place the first k and last l sums in every possible way, then check
balance (R(k, l), [`rulek.cpp`](rulek.cpp)). They **Fail** as a final rule. Paths of every length need every depth,
and at 14 nodes R(8, 0) still leaves thousands of exceptions. Searching deeper only helps by becoming the full search
(P(8) at 14 nodes leaves 295 of the 116,535). The rule that matches the lemma is forcing without a depth bound:

**P(k)** ([`prop.h`](prop.h), [`rulep.cpp`](rulep.cpp)): look at the smallest and the largest sum not yet placed. If one
of them has no possible arc, reject. If one has exactly one (twin leaves counted once), place it and repeat. Otherwise
branch on the smaller list, at most k times. After every step check balance as an interval (heaviest nodes on the
free places farthest out and farthest in), and at the end exactly with all placed nodes pinned. P(k) only rejects
requests with no line (every step is forced or exhausted). At 20 nodes all 361 requests it rejected were confirmed
to have no line by the exact search.

**Candidate R2 = P(1).** Share of the requests that P(1) allows which have no line ([table](tables/rule.txt)):

| nodes | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|
| allowed by P(1) | 310,521 | 830,535 | 548,872 | 577,151 | 603,094 | 586,544 |
| no line | 41,873 | 75,425 | 32,205 | 20,975 | 13,805 | 8,714 |
| share | 13.5% | 9.1% | 5.9% | 3.6% | 2.3% | 1.5% |
| balance alone | 30.3% | 24.8% | 20.6% | 17.5% | 15.4% | 13.9% |

14 and 15 exhaustive; 16 to 19 are random samples of the exact table (25, 10, 4 and 1.5% of the lines).

Beyond 19 nodes, [`big.cpp`](big.cpp) draws a random tree, a random r with at most 2 edges, a random u and a random place
t. It keeps the request if balance allows it, asks P(1), and runs the exact search on what P(1) allows. The search
uses both ends, balance pruning and random restarts, and every line found is checked from the definition. Two kinds
of random tree: uniform random branches (U, `src/deg3/gen3.py`) and random recursive trees with at most 3 edges per
node (R, not uniform). [`bigruns.sh`](bigruns.sh), [table](tables/big.txt):

| nodes | kind | allowed by P(1) | no line | unresolved |
|---|---|---|---|---|
| 20 | R | 2,639 | 15 (0.57%) | 0 |
| 22 | R | 5,323 | 18 (0.34%) | 0 |
| 24 | U | 5,185 | 23 (0.44%) | 0 |
| 26 | R | 1,362 | 4 (0.29%) | 0 |
| 28 | U | 10,626 | 26 (0.24%) | 0 |
| 30 | U | 367 | 0 | 0 |
| 32 | R | 916 | 0 | 0 |
| 36 | U | 4,593 | 4 (0.09%) | 0 |
| 40, 50, 60, 80 | R | 283, 145, 94, 57 | 0 | 0 |

So the share keeps falling, but more slowly after 20 nodes, and it is not 0 at 36. Absolute counts at 14 to 19 grow
by a factor of about 1.6 to 1.8 per node (the requests by about 2.5). For the one-node question the exceptions died out by
20 nodes; for two nodes they have not by 36. Where the survivors are: at 18 nodes 83% have r within two places of
an end of its side, 46% have u five or more steps from r; at 24, 28 and 36 nodes 21 of 23, 18 of 26 and 2 of 4
have r on one of the last two places while u is at the outer end. That is, both ends are pinned at once, and each end's forcing alone passes.

## 3. Step 2: does the chain close?

**End pins (argued, all sizes, one writer, not refereed).** *Take a line whose outer end holds at most one pinned
node and whose inner end holds at most one. Remove a corner leaf ℓ (not r). The smaller line again has at most one
pinned node at each end.* Why: a leaf at the outer place of one side has its only arc to the outer place of the
other side (sum 0). Removing it frees its own corner and leaves its neighbour w on the other outer corner, held
there. If the pinned node at that end was ℓ, it is replaced by w. If it was w, nothing changes. The inner end is the
same after turning inside out. So "r on t with at most one end pin per end" (the corner class) is closed under
corner leaves, and it never needs more than three marked nodes. ([picture](../../figures/gloss_end_pin.png))

A clean split at r also stays in the class: each piece is rooted at its end of the joining arc and keeps its own end
pin. So the only question is whether every true request in the class has a line with a corner leaf (not r) or a
clean split at r. All lines of all trees, [`k3.cpp`](k3.cpp) (`CUT=1`), [table](tables/corner_class.txt):

| pins (outer, inner) | 10 nodes | 12 | 13 | 14 |
|---|---|---|---|---|
| none | 88.7% | 93.3% | 95.2% | 96.8% |
| a leaf, anything | 100% | 100% | 100% | 100% |
| none, next to a leaf | 78.2% | 79.6% | | 84.8% |
| none, stalled | 41.2% | 47.4% | | 55.3% |
| next to a leaf, next to a leaf | 70.7% | 72.3% | | 74.6% |
| next to a leaf, stalled | 39.9% | 41.7% | | 45.1% |
| stalled, stalled | 6.5% | 4.1% | | 2.6% |
| all with one pin / two pins | 75.2 / 71.3% | 75.4 / 68.6% | 77.1 / 67.9% | 79.1 / 67.6% |

Allowing *any* clean split, even ones that would add pins (`ANY=1`), stalled–stalled reaches 37.1% at 12 nodes and
29.3% at 14, and one stalled pin 65.7 and 69.8%. So for these requests the labellings themselves have no corner leaf
and no split: they are rigid. The same picture with two-mark moves only, [`closure.cpp`](closure.cpp), over every tree to
19 nodes ([table](tables/closure.txt)). Share of true requests (r on t, u at the outer end) that some move E, I, R, U
or P takes to a smaller true request with at most two marks:

| nodes | 12 | 14 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|
| u a leaf | 100% | 100% | 100% | 100% | 100% | 100% |
| u next to a leaf | 70.1% | 72.5% | 78.2% | 80.8% | 82.8% | 84.4% |
| u stalled | 36.7% | 31.1% | 31.5% | 32.6% | 34.1% | 35.7% |

Of the stalled ones reached at 19 nodes, most (83%) come by a split on the path from u to r (P); a corner leaf at u's
end (E) never applies, by definition.

**The smallest stuck request, with a picture** (no request is stuck in this sense below 7 nodes: `FAIL=1 CUT=1 ANY=1 out/k3`). Path of 7 nodes, r at one end on place 2, u two steps in at the outer
end. It has exactly one line ([`lines.cpp`](lines.cpp)): A = 2 6 0 4, B = 1 3 5 (node names along the path from r = 0).
Its four corners hold nodes 2, 1, 4, 5, none of them a leaf. The line does not split. It is true and in the corner
class, and the corner-leaf chain reaches it: hang a leaf on u and ask for that leaf opposite u. But no move takes it
to anything smaller. ![rigid](../../figures/gloss_rigid_line.png)

**The missing step, stated exactly.** A move that takes a line of a request in the corner class with a stalled pin
(or one whose lines are all rigid) to a line of a smaller request in the class, without being a sub-line. Two
candidates, untested: a leaf moved from one node to another with the arc lengths kept (the classical transfer,
GLOSSARY [Transfer](../../GLOSSARY.md#transfer)), and replacing a stalled pin u by the node opposite it across the
longest arc, which is a neighbour of u and may have a leaf.

## 4. Step 3 and 4

Step 3 (state the induction hypothesis, throw it at 30 to 60 nodes) was not reached as such, because the chain does
not close (§3). What was thrown at large sizes is the rule R2 = P(1) of §2, with an exact solver that settled every
sampled request at 20 to 80 nodes (none left unresolved). Step 4: the reason it
does not close, in terms of the smallest example, is the rigid 7-node path line above. The family behind it is the
stalled pin, and its share does not shrink (stalled–stalled falls to 2.6% at 14 nodes).

## 5. Methods that failed (kept as negative results)

* **"Balance decides two-node requests from some size on."** **Fails** at every size. Smallest standing family: the
  bare-path piece of §1. Balance-allowed requests with no line stay at 13.9% at 19 nodes and 8 to 14% at 20 to 32
  nodes on samples.
* **Bounded look-ahead R(k, l) and P(k) with fixed k as the final rule.** **Fails**: paths of every length need every
  depth. P(1) is kept only as a rule whose exceptions fall in share.
* **Corner leaves plus clean splits at the root, in the corner class.** **Fails** as a complete method: 67.6% of
  true two-pin requests at 14 nodes, flat from 12. With every clean split allowed: 74.9%.
* **Two-mark moves E, I, R, U, P** ([`closure.cpp`](closure.cpp)): stalled requests 31 to 36% at 14 to 19 nodes. **Fails.**

## 6. Not checked

* Whether P(1)'s exceptions die out: the samples at 22 to 36 nodes still have 0.09 to 0.44%; no exhaustive check above 19.
  The random recursive trees are not uniform.
* Pockets that end in larger bushes: the lemma covers paths and paths ending in two leaves; whether every forced piece
  is of this kind was not proved.
* The two move candidates of §3 were not tried.
* Literature: the bare-path lemma is a forcing argument of the same kind as the end lemma of
  [`src/deg3`](../deg3/WRITEUP.md#2-the-19-node-exception-by-hand). Shiue and Lu (Ars Combin. 103, 2012) have
  conditions on the s shortest arcs forming paths (Lemma 2.3, known here only from ledger row 189). Whether it contains
  this lemma was not checked. No novelty is claimed. No Lean.

## Commands

```sh
cd src/pair
./run.sh 18                                   # exact two-node tables out/s18 (about 5 minutes; 19: 17 minutes); run.sh N for N = 4..19
for n in 4 5 6 7 8 9 10 11 12 13 14; do python3 trees.py $n > out/t$n; out/survey < out/t$n > out/s$n; done
python3 share.py 12 13 14 15 16 17 18 19       # section 1 table
python3 pathlemma.py 8 10 12 14 16; python3 pocket.py 9 10 11 12 13 14 15 16 17
g++ -O3 -march=native -std=c++17 -o out/rulep rulep.cpp; out/rulep 0 1 2 < out/s14       # section 2 (samples: awk 'BEGIN{srand(11)} rand()<0.25' out/s16)
./bigruns.sh                                  # section 2, 20 to 80 nodes
g++ -O3 -march=native -std=c++17 -o out/closure closure.cpp; out/closure 19              # section 3, needs out/s4..s19 (3 by hand inside)
g++ -O3 -march=native -std=c++17 -o out/k3 k3.cpp; CUT=1 out/k3 < out/t14               # corner class
g++ -O2 -std=c++17 -o out/lines lines.cpp; out/lines '(([(((())))]))' 2                  # the rigid line
LIST=1 out/rulep 2 < out/s14 | python3 where.py               # where the exceptions are; for the samples: out/big 28 3000 22 3000000 > out/e.txt; python3 ex.py out/e.txt
g++ -O3 -march=native -std=c++17 -o out/rulek rulek.cpp; LIST=1 out/rulek 2,2 8,0 < out/s14 | python3 grow.py   # bounded look-ahead
cd ../.. && python3 src/figs/pair_figs.py     # figures
```
