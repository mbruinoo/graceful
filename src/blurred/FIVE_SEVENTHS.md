# Every tree has a numbering with at least 3n/4 different edge lengths (31 Dec 2026)

**Result.** Every tree on n ≥ 4 nodes can be numbered 0, …, n−1, each number once, so that its edges have **at least ⌈3n/4⌉ different lengths**.
This holds for every n. The best bound for all trees and all n found in print is 5n/7
([Rosa and Širáň 1995](https://doi.org/10.1002/jgt.3190190207), Theorem 14). (For n ≤ 3 every tree is graceful.)
The method is theirs: cut the tree into two, number each part with one colour low and one high, and nest one inside the other.
What is added: all but one of their end trees already reach 3/4, and the one that does not, three paths of two nodes at a node
(7 nodes, call it **Y**), can be cut around except in one explicit family, which is numbered directly.

**Standing:** argument complete and programs pass; **not yet refereed**, so no status word is set. It is computer-assisted: finite lists (§5).

![two numbered trees joined by an edge, one inside the other: all their lengths stay apart](../../figures/five_sevenths.png)

*The joining step on a real case ([script](../../src/figs/five_sevenths.py)).*

## 0. Words

| word | plain meaning | example |
|---|---|---|
| bipartite numbering | colour the nodes in two colours, every edge joining two; one colour gets all the low numbers | path 0–3–1–2 |
| size | how many different edge lengths a numbering has | path 0–3–1–2: 3 |
| Y | the 7-node tree: a middle node with three paths of two nodes | at most 5 in a bipartite numbering (6 otherwise) |
| centre z, branch | a chosen node, and a piece hanging at it | |
| copy | a branch that is a Y joined to z by Y's middle node | |
| end tree | a tree with a centre all of whose branches have at most 3 nodes | |
| k, q, r, s, t | numbers of branches at z: copies; 3-node paths hung by the middle; 3-node paths hung by an end; 2-node paths; single leaves | |

## 1. The two gluings (Rosa and Širáň, Lemmas 1 and 2)

* **Join.** T₁, T₂ joined by an edge, each numbered bipartitely: put T₂'s numbers as one block between T₁'s low and high numbers
  (complement T₂ first if its low colour is the wrong one). Lengths inside T₂ are unchanged; those inside T₁ all grow by |T₂|.
  So the sizes **add**.
* **Share a node.** T₁, T₂ share only z, and each numbers z with 0: reverse T₁'s numbering (A₁ → |A₁|−1−f, B₁ → 2|A₁|+|B₁|−1−f, where A₁ is z's colour),
  which keeps its size and puts z at the top of its low block; then nest T₂ there. The sizes add. (z ends at |A₁|−1, which is 0 if T₁ is a star centred at z.)

From their Propositions 3–5 we use two numberings with z numbered 0:
* z with s paths of two nodes and t leaves: size ≥ T(s) + t, where T(s) = ⌊(5s+1)/3⌋ (and T(0) = 0);
* z with q and r paths of three nodes (middle, end): size ≥ α(q,r) = ⌈7(q+r)/3⌉ − θ if r ≤ 2q+1, else ⌈2q + 5r/2⌉ − θ, where θ = 1 if r is even and positive, else 0.

Both are one "share a node" step from the whole end tree, so **every end tree has a numbering of size ≥ α(q,r) + T(s) + t**.
Their 40-tree lemma, left to the reader in the paper, is not used here.

Note α(q,r) − 9(q+r)/4 ≥ max(−3/4, (q+r)/12 − 1), and T(s) ≥ 3s/2 with T(s) − 3s/2 ≥ s/6 − 1/3.

## 2. The case split

**Claim.** Every tree T ≠ Y on n ≥ 4 nodes has a bipartite numbering of size ≥ ⌈3n/4⌉.
Induction on n. For n ≤ 14 it is checked on all 5,443 such trees (§5). Let n ≥ 15.
Call an edge **good** if both sides have at least 4 nodes and neither side is a copy of the tree Y.

1. **A good edge.** Both sides have the claim by induction; *join*. 3a/4 + 3b/4 = 3n/4. ∎
2. **No edge with 4 nodes on both sides.** Every edge has a side of at most 3 nodes; pointing each edge to its big side gives a node with all branches ≤ 3. T is an end tree: §4(a).
3. **Such edges exist, none good.** Take one, y–a, with the side X containing a a copy of Y; the other side has n−7 ≥ 8 nodes.
   * a is not the middle of X. Otherwise a lies on a path c–v–w of X (c the middle, a = v or w). Cut c–v: one side is a 5-node path, the other has n−5 ≥ 10 nodes. That is a good edge. So **every such Y hangs by its middle: a copy**.
   * Two copies are disjoint (they have equal size and n ≥ 15). If they hang at different nodes z ≠ z′, an edge of the path z…z′ has a copy and its node on each side, 8 or more each: good. So **all copies hang at one node z**.
   * Any other branch B at z has at most 3 nodes: if |B| ≥ 4, the edge to B has ≥ 8 nodes on the other side, so B would be a copy.

So T is z with k ≥ 1 copies and q, r, s, t small branches, and n = 1 + 7k + 3q + 3r + 2s + t: §3 and §4(b–d). ∎

## 3. A numbering for k copies and s paths of two nodes

Colour z and the v's (second node of each path) one colour, a = s+3k+1 nodes, and the rest the other. Give z's colour the number a−1−x and the other a+y.
An edge's length is then x+y+1, so **count the different values of x+y**. Put x(z) = 0, K = s+k.

| branch | first node (joined to z): y | its v: x | the v's leaf: y |
|---|---|---|---|
| i-th 2-node path, i = 1..s | i−1 | i (this v is the leaf) | — |
| j-th copy, j = 1..k, its path h = 1,2,3; m = 3(j−1)+h−1 | middle: s+j−1 | s+m+1 | K + π(m) |

π(m) = m if k is odd, and (m+1) mod 3k if k is even. The values x+y:
* edges at z: all of Z = {0, …, s+k−1};
* the 2-node paths: the odd numbers 1, 3, …, 2s−1;
* middle to v: 2s+u for every u ≤ 4k not divisible by 4;
* v to leaf: 2s+u for u = k+1, k+3, …, 7k−1 (k odd); u = k+2, …, 7k−2 and u = 4k (k even).

Let U be the set of all the u. It has every u ≤ 4k except the multiples of 4 up to k, and the even numbers above 4k, so |U| ≥ 4k − ⌊k/4⌋ + 3k/2 − 1 ≥ 21k/4 − 1.
* k ≤ s: Z lies below 2s+1; add the odd numbers in [s+k, 2s), at least (s−k)/2 of them. Size ≥ **23k/4 + 3s/2 − 1**.
* k > s: Z overlaps 2s+U only for u ≤ k−s−1, where U has at most 3(k−s)/4 numbers. Size ≥ **11k/2 + 7s/4 − 1**.

With s = 0 the exact size is (11k+1)/2 for k odd, and 11k/2 − [4 divides k] for k even. z has x = 0; reversing numbers it 0.

## 4. The end

**(a) End trees.** α(q,r) + T(s) + t ≥ ⌈3n/4⌉ unless q+r+2s+3t < 25 (from the inequalities of §1). The 349 that fail are on the list in §5.

**(b) q = r = 0, k ≥ 1.** *Share a node*: §3 with s = 0, and the (s, t) star. §3 gives ≥ ⌈3(7k+1)/4⌉ for every k except 2 and 4, where the search gives numberings with z = 0. The star part adds T(s)+t ≥ 3(2s+t)/4. ∎

**(c) q+r ≥ 1, k ≥ 10.** *Share a node*: §3 (k copies, s paths) and the (q, r, t) end tree. Above 3(7k+2s)/4 = 21k/4 + 3s/2, §3 has at least 3/2 to spare
(k/2−1 or (k+s)/4−1), and α(q,r) ≥ 9(q+r)/4 − 3/4. Together that pays the 3/4 for z. The t leaves give t. ∎

**(d) q+r ≥ 1, k ≤ 9.** Either the same as (c) works, or *join* the k copies (size 5 each) around the end tree (q,r,s,t): size 5k + α + T(s) + t.
The second works whenever q+r+2s ≥ 52. In the box k ≤ 9, q+r+2s ≤ 51 the two formulas fail for 363 quadruples (k,q,r,s), at most 83 nodes;
each has a numbering with z = 0 on the list, and t leaves are added by *share a node*. ∎

With case 1 of §2 this proves the claim. Y itself is graceful (6 ≥ 6), so **every tree on n ≥ 4 nodes has at least ⌈3n/4⌉ different lengths**.

## 5. What is machine-only, and the checks

Run in [`five7/`](five7): `g++ -O3 -o best best.cpp && python3 check.py && python3 recipe.py`
([check output](five7/check.out), [recipe output](five7/recipe.out)). [`best.cpp`](five7/best.cpp) only searches; [`check.py`](five7/check.py) re-checks every numbering it returns.

| machine-only list | size |
|---|---|
| all trees on 4–14 nodes except Y (tree counts match the known ones) | 5,443 |
| end trees the formulas miss | 349 |
| 2 and 4 copies alone | 2 |
| (k,q,r,s) the formulas miss | 363 |

All are small and the search meets ⌈3n/4⌉ on them in seconds; the lists could be cut down by hand but have not been.
Also checked: §3 for k ≤ 60, s ≤ 120; the inequalities of §1.
[`recipe.py`](five7/recipe.py) runs the **whole argument** as an algorithm (finds the edge or the centre, builds the numbering from §§1–3, re-checks it):
all trees on 15 and 16 nodes, 1,400 centre trees, end trees with q, r, s ≤ 8, random trees to 20,000 nodes, chains of Y's. It never fell below 3/4 and never met a tree outside the case split.
The labellings of Rosa–Širáň Propositions 3 and 5 are re-implemented there and their claimed sizes asserted on every use.

## 6. What a referee should attack

1. §2 case 3 (that all the Y's end up as copies at one node).
2. §3's counting, especially the overlap when k > s.
3. "Share a node" being used only when both parts number z with 0.
4. The bounds that make the lists in §4(a) and (d) finite.

## 7. Where 3/4 sticks

* For bipartite numberings the trees on 4 nodes reach at most 3 of 4, so this induction, with end pieces that small, stops at 3/4.
  On all trees up to 16 nodes ([`stick.py`](five7/stick.py), [output](five7/stick.out); a search, so sizes are lower bounds) it found more than 3/4 on all but
  Y, the two trees on 4 nodes and two on 8 (6 of 8). The next lowest shares are 10/13 (one tree) and 7/9.
* **Lead, not tried:** take "good" to mean both sides ≥ 5 (or 9) and repeat: end trees then have longer branches, and one would hope for a similar three-way split. Bipartite numberings cannot pass about 5/6 (their Theorem 10).
* Routes 1 (measure our own layouts) and 2 (local repair) of the [brief](../../notes/briefs/2026-12-31_beat_five_sevenths.md) were **not run**: route 3 answered the question.

## 8. Prior work

* [Rosa, Širáň 1995](https://doi.org/10.1002/jgt.3190190207): read in the author's verified transcription. Both gluings, the two end-tree numberings and the induction are theirs; bound 5/7; upper bound about 5/6 for bipartite numberings.
* [Barrientos, Krop, arXiv:1402.0196](https://arxiv.org/abs/1402.0196): Theorem 2.24 gives at least max{3m/4 + (d−ν)/8 + 3/2, ν} different lengths **for lobsters** (m edges, diameter d, ν twice a maximum matching), and their Corollary 2.15 gives ⌊(5m+2)/6⌋ for lobster shells. Pages 1–16 read; proofs not checked. Not a bound for all trees.
* [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331): (1−ε)n for large n; far stronger there, silent for small n.
* No 3n/4 bound for all trees and all n was found in what was read ([earlier search](../../notes/lit_nearly_31dec.md), one more web search today). Unread: Brankovic–Rosa–Širáň 2005 (trees with at most 3 edges at a node).
