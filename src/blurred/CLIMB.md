# Every tree has a numbering with at least 10n/13 different edge lengths (31 Dec 2026)

**Result.** Every tree on n nodes can be numbered 0, …, n−1 so that its edges have **at least min(n−1, ⌈10n/13⌉) different lengths**.
This replaces the 3n/4 of [`FIVE_SEVENTHS.md`](FIVE_SEVENTHS.md) (and 5n/7 of [Rosa and Širáň](https://doi.org/10.1002/jgt.3190190207)), and the argument is shorter:
no special formulas for mixed end trees. The one new step: **number the centre 0, nest the branches around each other, and the centre edges
catch the lengths the nesting leaves unused.**

**Standing:** argument complete and programs pass; **not refereed**, so no status word. Computer-assisted (§6).

![a centre numbered 0 with four nested branches: the centre edges take lengths no branch uses](../../figures/climb_ten_thirteenths.png)

*A real case ([script](../figs/climb.py)). 14 nodes is below the hand part's range; it shows the step, not the bound.*

## 0. Words

| word | plain meaning | example |
|---|---|---|
| bipartite numbering | two colours, every edge joining two; one colour gets all the low numbers | path 0–3–1–2 |
| size | how many different edge lengths a numbering has | |
| the five | the two trees on 4 nodes, the 7-node Y (three paths of two nodes at a node), and two 8-node trees: Y with one more leaf at its middle, and a node with two paths of two nodes and one node with two leaves | bipartite size 3, 3, 5, 6, 6 |
| good edge | both sides have at least 4 nodes and neither side is one of the five | |
| irreducible branch | a branch in which every sub-branch has under 4 nodes or is one of the five | 12 of them |
| b | nodes of a branch with the same colour as its root | a node with two leaves: b = 1 |
| caught length | a length no branch uses that a centre edge has | dashed arcs above |

## 1. Statement used in the induction

Every tree on n ≥ 4 nodes, **not one of the five**, has a bipartite numbering of size ≥ 10n/13. (The five, and n ≤ 3, are graceful, which gives the min.)
For n ≤ 16 this is checked on all 32,500 such trees. Let n ≥ 17.

## 2. The case split

* **A good edge.** Both sides satisfy the statement; Rosa and Širáň's join (nest one numbering inside the other) adds the sizes. ∎
* **No good edge.** Every edge has a side of at most 8 nodes (under 4, or one of the five) and then the other side has at least 9. Point each edge to its big side.
  No node has two edges pointing away from it (the small side of one would hold the big side of the other), so there is a node z that all edges point to. Every branch at z has at most 8 nodes.
  Inside a branch B, cut any edge: the side away from z has complement of 9 or more nodes, so, the edge not being good, that side has under 4 nodes or is one of the five.
  So **every branch at z is irreducible**. ∎

There are 12 irreducible branches. Apart from the leaf and the 2-node path they fall into 8 classes (w = nodes, b, lost = w − best size with the root's colour high):

| class | w | b | lost | e.g. |
|---|---|---|---|---|
| c | 3 | 1 | 1 | node with two leaves |
| p | 3 | 2 | 1 | 3-node path hung by an end |
| s1, s2, s3 | 4 | 1, 2, 3 | 1 | the rooted trees on 4 nodes |
| Y | 7 | 4 | 2 | Y hung by its middle |
| A, B | 8 | 4, 5 | 2 | the two 8-node trees |

**Checked for all 12** ([`climb.py`](climb/climb.py), all numberings): with the root's colour high, the best size is reached **with the root at any of the b places of its colour's block**.

## 3. The numbering at z

Leaves and 2-node paths at z (t and s of them) take Rosa and Širáň's numbering with z = 0, size ≥ ⌊(5s+1)/3⌋ + t; it is joined to the rest at z
(their second gluing: sizes add). The rest, H (branches of size ≥ 3, W nodes in all, plus z), is numbered so:

z gets 0. Nest the branches, **smallest w first outermost**. Branch i takes the next free low numbers for the non-root colour and the next free high numbers for the root colour.
* Its edges have lengths M + d, where M counts the nodes nested inside it and 1 ≤ d < w. So **different branches never share a length**, and M itself is used by none.
* Put S_j = w_1 + … + w_j and C_i = b_1 + … + b_{i−1}. The unused lengths are W − S_j (j < number of branches).
* The root of branch i, at depth d in its block, is numbered W − C_i − d. So its centre edge **catches** the unused length W − S_j exactly when C_i + d = S_j.
  By the check in §2 any depth 0 ≤ d < b_i is free to choose. Centre edges have different lengths anyway.

So, with h the number of blocks [C_i, C_i + b_i) that contain some S_j:  **size(H) = W − lost + h.** The result is bipartite with z = 0. ∎

## 4. Counting h

Let c be the number of branches in classes c and p, m that in s1–s3, G that in Y, A, B. Then **h ≥ c/3 + m/4 + G/2 − 5/2**.

* *Small branches* (w = 3, then w = 4) come first, have b ≤ 3, and the S_j are at least 3 apart there: every S_j below β = Σ(b over small branches) is in its own block.
  β < Σw over small, so these S_j are 3, 6, …, 3c, 3c+4, …. If β ≤ 3c+3 there are at least β/3 − 1 ≥ (c+m)/3 − 1 of them. Otherwise at least c + (β−3c)/4 − 1 ≥ c/2 + m/4 − 1.
* *Big branches* have b ≥ 4: pair consecutive blocks. A pair covers 8 or more consecutive numbers below W; the S_j are at most 8 apart, so it contains one,
  except possibly the first pair when it starts at 0. So at least ⌊G/2⌋ − 1. ∎

## 5. The end

Want size(H) + ⌊(5s+1)/3⌋ + t ≥ 10(1 + W + 2s + t)/13. Since ⌊(5s+1)/3⌋ + t ≥ 10(2s+t)/13 − 1/13, it is enough that **13·size(H) ≥ 10(W+1) + 1**.
By §3 and §4 that holds whenever

  (1/39)·(number of c, p) + (9/52)·(s1–s3) + (3/26)·(Y) + (9/26)·(A, B) ≥ 679/156.

(Each coefficient is what one branch of the class adds: 3w/13 − lost + its share in h. All are positive; that is the whole point.)
The mixes below that line are a finite box: **211,725,040** of them. [`box.cpp`](climb/box.cpp) computes size(H) for every one: **1,209** are short.
For each, with s and t added, the trees on 17 or more nodes still short (after also trying other nesting orders, which are just as valid) are **7,426**, on at most 212 nodes.
Each has a bipartite numbering of size ≥ ⌈10n/13⌉, found by search and re-checked. ∎

## 6. Machine-only, and the checks

`cd src/blurred/climb && g++ -O3 -pthread -o box box.cpp && ./box > box.out && g++ -O3 -o best13 best13.cpp && python3 climb.py` (about 2 minutes; [output](climb/climb.out)).

| machine-only | size |
|---|---|
| all trees on 4–16 nodes (bipartite ≥ ⌈10n/13⌉; the five graceful) | 32,505 |
| every depth free in each of the 12 branches | 12 branches, all numberings |
| the box of §5 | 211,725,040 mixes (one program, C++; its 1,209 short rows are recomputed in Python) |
| the short trees | 7,426 |

The completeness of the box rests on the hand bound of §5 and on one program. `climb.py` also tests the hand bound of §4 on 20,000 random mixes, and runs **the whole recipe** on
3,000 random centre trees and on random trees to 20,000 nodes: all reach ⌈10n/13⌉.

**A referee should attack:** §2's sink argument; §3's "catches" (the unused lengths, and that centre edges never repeat); §4's two counts; that §5's box covers every *shape* in a class.

## 7. What stops at 7/9, and leads

* **The exact family: a node with many copies of "node with two leaves".** §3 gives it 2q + about q/3 = 7q/3 lengths on 3q+1 nodes. Larger g does not help: this branch has 3 nodes and is there for every g.
  So the brief's g = 5, 6, 8, 9, 12 were **not** run: they cannot pass 7/9 with this numbering, and between 10/13 and 7/9 they only lengthen the list of bad trees.
  (10/13 is also the next small tree: one 13-node tree has exactly that bipartite share, as far as the search of the earlier unit found.)
* **That limit is the rule's, not the tree's.** The same node with q such branches (q odd) has a one-colour-low numbering of size **(5q+1)/2** on 3q+1 nodes, about 5/6.
  Colour z with the leaves (a = 2q+1 nodes), give that colour a−1−x and the branch nodes a+y, so a length is x+y+1. z has x = 0; branch i = 0..q−1 has leaves x = i+1 and q+i+1
  and y = (q−1)/2 + i for i ≤ (q−1)/2, else i − (q+1)/2. Then i+y runs through q consecutive numbers: the lengths are all of 1 … (5q+1)/2. ∎ (checked for q < 400.)
### 7a. Diameter four: 5n/6, and no more (not refereed)

**Claim.** Let every branch at z be a leaf, a 2-node path, c (node with two leaves) or s1 (node with three leaves). Then there is a one-colour-low numbering, z at an end of
its block, with at least **5(n−1)/6 − 4** different lengths. [Rosa and Širáň](https://doi.org/10.1002/jgt.3190190207) (Theorem 10) bound such numberings at about 5/6, so "nearly all lengths different" is impossible.

* **c and s1.** q children of z, each with 2 or 3 leaves, sorted 3s first; n₁ nodes with z. z and the leaves form the low colour (a nodes, z at x = 0, label a−1−x), children a+y; a length is x+y+1.
  Give the x values 1, 2, … level by level: every child's first leaf, then every child's second, then the third leaves. For q odd take y as above: i+y runs through q consecutive numbers,
  so within a level all lengths differ, and the next level sits q higher (the third level 2q higher), past it. All leaf edges differ, the z edges are 1 … q, and the only repeats are
  level one against them, (q−1)/2. For q even do this to q−1 children and give the last y = q−1: at most 3 more repeats. So the size is at least n₁−1 − q/2 − 3, and n₁−1 ≥ 3q.
* **Leaves and 2-node paths** (t and s) take Rosa and Širáň's numbering with z = 0: at least ⌊(5s+1)/3⌋ + t.
* The second gluing adds the sizes (first part outer, second nested at z). ∎ ([`diam4.py`](climb/diam4.py): q ≤ 200 and 4,000 whole trees built and counted; output in `diam4.out`.)
* The same count shows why not more: for q children with k leaves and z at x = 0 the lengths add up to (k²+k+1)q²/2 + O(q), so at most q·√(k²+k+1) of them differ
  (k = 2: 0.882 of n).

**What it opens, not done.** These four branch types can now be one gluing piece at 5/6, leaving the nesting rule only the branches with b ≥ 2 (p, s2, s3, Y, A, B). On 3,000 large
mixes of those, nesting alone had a lowest share of 0.7908 (copies of Y; a measurement, not a bound). So a ratio near 0.79 looks within reach. It needs a hand bound for those six classes, and
any ratio above 10/13 adds the 13-node tree (above 7/9, five 9-node trees) to the list of bad trees, so §2 changes too.

## 8. Part 2: past 5/6, a mixed outer part

In a nesting, the inner part may be any numbering. For the outer part take any numbering f and a threshold: the inner block goes there, edges crossing it grow by the inner size, the others do not.
Only the crossing lengths are sure to stay apart from a large inner part.

**Observation (all trees to n = 10, all numberings and thresholds; [`outer.cpp`](climb/outer.cpp), [output](climb/outer.out)).**
The most different crossing lengths equals the best bipartite size, on every tree, although a mixed numbering with no threshold often has more (11 of 106 trees at n = 10).

So mixing the outer part gives nothing on these trees. What blocks a third gluing: the edges that do not cross keep their lengths, and those fall among the inner part's.
A tree cut into many pieces therefore has at most one mixed piece (the innermost), and past 5/6 needs either a gluing that controls which lengths the inner part leaves free, or no gluing at all.
No third gluing was found; the search for one was this measurement and hand attempts (two interleaved copies, side by side), not a wide one.
