# Graceful labellings of trees with any number of long arms

**Now Proved** (README §43.9): clean proof in [`long_arms_B_29dec.md`](../../notes/proofs/long_arms_B_29dec.md). Status lines below were written before.

**Found.** Take a long lobster stretch and join lobster arms to it, one after another (arms of at least 26 nodes, as long
as you like; "mixed" below is also needed). The tree has an
[α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful, provided the stretch that follows each arm has
at least **18 more nodes** than the arm. The arms can branch again in the same way, to any depth. These trees are not
within any fixed distance of a [spine](../../GLOSSARY.md#spine).

**Status: an argument** (29 Dec 2026). [Referee A](../../tools/meet/referee/long_arms_onA.md): stands, with wording repairs
(made here). No reader B yet. It uses Statement D (README §43.4, **Proved**, computer-assisted)
and a table of 20 small labellings. The case of an arm longer than the stretch after it is **not** covered.

![one graft on 33 nodes with a real labelling](../../figures/long_arms_graft.png)

*The shape of one graft. This example is smaller than the theorem asks; its labelling was found by search, with each piece on its own block of numbers.*

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, letter | a lobster written by its spine from one end: 0 = bare spine node (1 node), 1 = with a leaf (2), 2 = with a leg of 2 nodes (3), 3 = with a node that carries two leaves (4); no three 0s in a row | 3 1 0: 7 nodes |
| mixed | the letters from the sixth to the fifth from the end are not all 1s and 3s, and are not 0 and 2 in turn | … 1 1 2 1 … |
| side, place, depth | the two colour classes; position 0, 1, 2, … on the own side; depth = size of the side − 1 − place | side of 5: place 1 is depth 3 |
| root | the chosen node of a tree of the family | the last spine node of a stretch |
| graft | the step below: a new node u joined to the roots of two trees and to the start of a stretch | picture above |
| P | for every e in 0, 1, 2, 3, 4 some α-labelling has the root on depth e (turned inside out: on place e) | |

## 1. The family K and the theorem

* **Base.** A mixed stretch with at least 26 nodes, rooted at its last spine node.
* **Graft.** T and B in K with roots t and b, and a mixed stretch S with **nodes(S) ≥ nodes(B) + 18**. Add a new node
  u and join it to t, to b and to the first spine node of S. The root of the new tree is the last spine node of S.

T has any size. B can itself be a tree made by grafts. No node gets more than 3 edges.

> **Theorem.** Every tree of K has property P. So it has an α-labelling.

**What is inside K.** A main path carrying any number of lobster arms (B = base), at nodes u₁, u₂, …, u_k. The pieces of
the path (before u₁, strictly between uᵢ and uᵢ₊₁, and after u_k) are mixed stretches, read along the path; the first has at
least 26 nodes. Each arm is a mixed stretch of at least 26 nodes, joined to uᵢ by the far end of its word. The piece after uᵢ
has at least 18 more nodes than the arm at uᵢ (nodes counted with everything that hangs on the spine). At the last junction
the arm and the final piece can change names, so there it is enough that either is longer by 18, **provided both have at least
26 nodes and are mixed read from either end**: the letters from the sixth to the sixth from the end are mixed. ("Mixed" alone is not the same
read backwards: all 1s except a 2 in the fifth place from the end is mixed one way only.)

**Not within a fixed distance of a spine.** At one graft let T, B and S all have long spines, longer than 2D. A path
passes into at most two of the three, so some node of the third is more than D from it. Grafts can be repeated along the
main path and inside the arms.

## 2. Proof

**What is used.**
* **Statement D** (README §43.4): in a stretch with at least 26 nodes, the first spine node can be put on place p and
  the last on q, when p, q are both counted from the bottom or both from the top, min ≤ 4, if the min is 0 the max is
  at least 5, p ≠ q on one side, and the count mod 2 does not exclude the pair.
* **A mixed stretch is never excluded**, and neither is it with its first one or two letters removed (Lemma 1 of
  [`lobster_deg3_27dec.md`](../../notes/proofs/lobster_deg3_27dec.md) §2, part of the **Proved** Statement D: an excluded
  pair needs the letters from the fourth to the fourth from the end to be all 1/3, or 0 and 2 in turn). The letters from the
  sixth to the fifth from the end of S are among those letters of S and of S without one or two letters. This holds also
  when the last spine node is on an extreme place (e = 0).
* **Stacking** (same file, §1) and, for two pieces, the joining rule (Kotzig 1973, Lemma 5, **Classical**): pieces
  labelled alone take consecutive blocks of places on both sides, lowest first; a cut edge between neighbouring blocks
  needs *depth of the lower end = place of the upper end*; an edge that skips one block needs in addition that the
  skipped block's nodes on the lower end's colour are added to the depth.

**Base.** Given e, ask for the first spine node at depth 5 and the last (the root) at depth e ≤ 4. Each side has at
least 8 nodes, the pair is one of D's, and the stretch is mixed. ∎

**The table** ([`utable.txt`](longarms/utable.txt), tested from the definition by [`utest.py`](longarms/utest.py)).
Let U be u (a bare spine node) followed by the first m letters of S, and x the last spine node of U. For m = 1 (4
words) and for m = 2 (16 words) there is an α-labelling of U with u on a place d ≤ 4 and at a depth p ≤ 4, and x at a
depth δ, where **δ = 0 if m = 1 and δ ≤ 2 if m = 2**. For m = 1:

| first letter of S | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| u on place d | 0 | 0 | 1 | 1 |
| u at depth p | 0 | 1 | 0 | 0 |

**Graft.** Given e ≤ 4. Let β₁ be the number of nodes of B on the colour of b and β₀ on the other. Colour u with 0 (so
b and the first node s₁ of S have colour 1) and let σ₀, σ₁ be the numbers of nodes of S on each colour.

*Choose m.* m = 1 if σ₀ ≥ β₁ + 7, otherwise m = 2. In the second case σ₁ ≥ β₀ + 12, because
σ₀ + σ₁ ≥ β₀ + β₁ + 18.

*Three pieces.* U, then B, then A = S without its first m letters, low to high.

* T has a labelling with t at depth d (property P).
* B has one with b on place p (property P, turned inside out).
* The edge u–b joins neighbouring blocks: depth of u in U = p = place of b. ✓
* The edge from x to the first node a of A skips B: a must be on place δ + β, where β is the number of nodes of B on
  x's colour (β₁ for m = 1, β₀ for m = 2).
* *A has room.* For m = 1, a's side of A has at least σ₀ − 1 ≥ β₁ + 6 nodes (the first letter has at most one node of
  colour 0). For m = 2, a has colour 1, and the first two letters have at most 4 nodes of colour 1, so a's side has at
  least σ₁ − 4 ≥ β₀ + 8 nodes. In both cases a's side has at least (place of a) + 6 nodes, so a is at depth ≥ 5.
* A has at least 26 nodes and is mixed. By D there is a labelling with a on that place and the last spine node at depth
  e (a pair counted from the top: a depth ≥ 5 and a depth ≤ 4).

So W = the tree u, B, S has an α-labelling with u on place d (U is the lowest block) and the new root at depth e (A is
the highest). Join t to u: t at depth d, u on place d. In the joined tree the root keeps its depth e. ∎

## 3. Corollaries

* **Any graceful tree can be hung on.** Join the root of a tree of K to the node numbered 0 in a graceful labelling of
  any graceful tree G, of any size: the result is graceful (joining rule with depth 0).
* Two trees of K joined root to root have an α-labelling.

## 4. Checks

One command: `sh src/lobster/longarms/run.sh` (about a minute on 4 cores).

[`build.cpp`](longarms/build.cpp) builds random trees of K, labels them by the proof's construction (it takes m from the
room actually there and finds U by search, not from the table; long pieces by
reader B's constructive labeller, [`lib.h`](../../notes/proofs/check_lobster_every_B/lib.h)), and tests each whole tree
from the definition: α-labelling, root at the depth asked.

| trees | how made | nodes | result |
|---|---|---|---|
| 120 | grafts at random, arms grafted again, nesting up to 10 | 1,016 to 4,945 | 120 right |
| 120 | a main path with 3 to 10 lobster arms | 1,004 to 3,311 | 120 right |

Half the random grafts have nodes(S) within 1 of the limit nodes(B) + 18. Both m = 1 and m = 2 occur. The first run
caught a misreading of the table (δ is not always 0 for m = 2), and the bound became 18 (from 16).

## 5. Prior work

Method: the joining rule of Kotzig 1973 and the stacking of pieces used in README §§42 and 43.5; the pieces are
labelled by §43.4. Nearest results here: §43.5 and §44 join one large lobster or caterpillar to one other tree. Gluing
and product constructions (Huang, Kotzig, Rosa 1982; Koh, Rogers, Tan 1980) give other trees. Younso's preprint
2612.01789 claims all large trees graceful (**not checked**, not peer reviewed): if right, it contains "graceful" for all
large members of K, but not "α-labelling". Of its four cases the one we could follow, a bounded number of branch nodes,
does not contain K. The α results for trees with very few leaves (Zhang, hexagon 2612.06107, seen, not checked) do not
reach K, where a fixed share of the nodes are leaves. Two web searches (29 Dec) found no statement of this kind; not a
thorough search.

## 6. What is not done

* **Arms longer than the stretch after them** (between the two junctions). The method needs the long stretch on top,
  because the root must stay near an extreme. Nothing suggests an obstruction: a complete search on random W = arm,
  u, stretch with u on a place ≤ 4 and the far end at a depth ≤ 4 found a
  labelling for all 60 requests with the arm once or twice the stretch (arm + stretch: 20 + 20, 26 + 13, 36 + 18 nodes;
  [`short2.cpp`](longarms/short2.cpp)). So the brief's Pair lemma does not **Fail** there; it is just not proved.
  Cutting the arm too does not help by itself: whichever branch holds the top block must be at least as large as what
  it skips.
* Stretches that are not mixed (combs: all letters 1 or 3; or 0 and 2 in turn). The count mod 2 can then exclude a
  depth.
* Arms with fewer than 26 nodes, legs that are bare paths, three bare spine nodes in a row.
* Referee, reader B, Lean.
