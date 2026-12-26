# Rainbow methods: can they put a chosen node on a chosen number?

**What was found (26 Dec 2026).** Yes, exactly and for every number, when the numbers go round a circle. On the line,
only for the number 0 and only for trees with many nodes of 8 or more edges. So no tool can be used as it stands for
[README §42](../README.md), but the circle theorem has the shape we want, and what stops it on the line can be said
exactly: the lengths near the two ends of the list have too few places, and an α-labelling must sort its busy nodes by position.

1. **The pinned statement exists on the circle, with no spare numbers.** Müyesser and Pokrovskiy
   ([arXiv:2509.05280](https://arxiv.org/abs/2509.05280), Lemma 4.9 and Theorem 2.3): numbers in Z_n, the edge ij coloured
   i + j, a tree with a bounded number of edges per node, n large. Put a small "core" of nodes on any numbers you like. If one
   sum condition holds, the placement extends to a rainbow copy on all n numbers.
2. **An [α-labelling](../GLOSSARY.md#alpha-labelling) is the same kind of object on a circle, plus one restriction.** The sums
   never wrap, so the only thing the line adds is that each side must fill an interval (§3).
3. **That restriction has an exact price** (§4). Unless nodes with many edges stand towards the ends of their sides,
   almost every arc lies within about √n of one zigzag. For a path this is always so.
4. **Small test** (§6), v pinned, exchanging two numbers at a time, 1 to 4 seconds a try. Without the intervals: 80 to 200
   nodes nearly always finish, in under a second. With them: 34 of 36 at 30 nodes, about half at 50, none of 24 at 80. At 20 and 36
   nodes, where every k was tried, no number of v's side was excluded.

![one tree as arcs and as dots; places per length on the line and round a circle](../figures/rainbow_line_cycle.png)

**Status.** §3, §4, §5 and the corollary in §2 are complete arguments by one writer, **not refereed**, so not marked Proved;
the corollary also rests on their theorem. §6 is an **Observation** on samples. No novelty claimed; the literature was searched
for pinned rainbow copies only.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| rainbow copy | a tree drawn on the numbers so that no two edges have the same colour; colour = length on the line | [picture](../figures/rainbow.png) |
| pinned | one chosen node v must get one chosen number k | red node on 5 above |
| host | which numbers and which colour rule | line: \|i − j\|; circle: i + j mod n |
| core | a few nodes placed by hand before the rest | v and about 12 nodes of each number of edges |
| reserve | small pieces kept back to finish exactly | hanging paths of 2 nodes (Dumas) |
| switch | the same numbers dealt out again to the same places, giving the same lengths | §5 |
| offsets a, b | distance of a node from the gap on its own side, from 0; an edge has length a + b + 1 | numbers 6 and 7 above: a = 0, b = 0, length 1 |

## 1. The papers

All from arXiv, 26 Dec 2026. "Read" says how much. The proofs were not checked.

| paper | statement used here | pinned? | host | exact? | trees |
|---|---|---|---|---|---|
| Müyesser, Pokrovskiy [2509.05280](https://arxiv.org/abs/2509.05280) (statements, §§1–2, §3 in part, 4.8–4.9, §6) | Thm 2.3, Lemma 4.9 | **yes, any small core** | sums in an abelian group of order n; also sets missing at most n^(1−µ) elements | **exact** | at most Δ edges per node, n ≥ n₀(Δ) |
| Dumas, preprint ([our notes](papers_read_7.md); not on arXiv, not reopened) | Prop 6.2, Thm 8.1 | **yes, v on 0** | **line**, graceful, not α | **exact** | n large, n/a hanging 2-paths **and** n/a nodes with 8 or more edges |
| Letzter, Pokrovskiy, Williams [2511.11331](https://arxiv.org/abs/2511.11331) ([our notes](papers_read_8.md); 5.4 and 5.6 reread) | Lemma 5.6 | v on 0 | line | (1+ε)n | all branches at v of bounded size |
| Adamaszek, Allen, Grosu, Hladký [1608.01577](https://arxiv.org/abs/1608.01577) (§§1, 3 in part, 5) | Thm 4; §5.2 sketches an α version, "not checked" | no | line | (1+γ)n | at most ηn/log n edges per node |
| Montgomery, Pokrovskiy, Sudakov [2001.02665](https://arxiv.org/abs/2001.02665) (§§1–2) | Thm 2.1; Thm 2.3 puts a node with 2n/3 leaves on 1 | only that one | circle, **2n + 1 numbers for n + 1 nodes** | all n colours | all, n large; Thm 2.3 from n = 10⁶ |
| the same [1803.03316](https://arxiv.org/abs/1803.03316) (§§1–2) | Thm 1.1 | no | any colouring with at most k edges of a colour at a node | (1−o(1))n/k nodes | all |
| Keevash, Staden [2004.09947](https://arxiv.org/abs/2004.09947) (§1) | Thm 1.1 | no | none: a decomposition, no colouring | exact | all, n large |
| Li [2610.34877](https://arxiv.org/abs/2610.34877) (§§1–2, statements) | number of graceful labellings to e^O(log⁴ N) | no | line | exact, but the **tree is not chosen** | — |
| note on spiders [2611.29448](https://arxiv.org/abs/2611.29448) (p. 1) | 0 on every node of k legs of 4 edges | v on 0 | line | exact, by formula | that family |

* The line method of Adamaszek and others gives the two ends of nearly every edge *complementary* intervals, mirror
  images about the middle (their §3.1). §4 explains why something like it is forced.
* A third-party review page (Pith) says the proof of Lemma 5.4 of 2511.11331 has a gap. Seen in a search summary only, not judged here.
* **Not opened:** the paper behind the finish of 2509.05280 (the "random Hall–Paige" theorem, its reference [30]; not tried).
  No paper was refused. MathSciNet and zbMATH not searched.

## 2. What the circle theorem gives for one pinned node

Their sum condition is Σ deg(u)·f(u) = sum of the colours, with Σ f = sum of the numbers, taken over the core. With all of Z_n
used and colour 0 left out, both right sides are equal, so subtracting gives **Σ (deg(u) − 1)·f(u) = 0 in Z_n**. That is
our [balance rule](../GLOSSARY.md#balance-rule), read mod n.

**Corollary (mine; not refereed; rests on their Lemma 4.9).** Fix Δ. For n large, a tree with at most Δ edges per node has a
rainbow copy on Z_n with colours 1, …, n − 1 and v on k exactly when g = gcd(n, all deg(u) − 1 with u ≠ v) divides (deg(v) − 1)k.
With at most 3 edges per node: **always, every node on every number.**

*Argument.* Needed: the displayed sum. Enough: take a core with v in it, at most 12 nodes of each degree, and two leaves
other than v set aside. The equation for the other core nodes, f(v) = k, has at least n^(m−2) solutions (m = core size without the two leaves),
because the possible left sides are the multiples of g. A clash (two equal numbers, two equal colours, a colour 0) is a
second equation in at most 4 unknowns; some degree d ≥ 2 has 6 nodes in the core, so an unknown with non-zero, bounded
coefficient stays outside it, and clashes remove only O(n^(m−3)). Then the two leaves fix the sum of the numbers in n ways, O(1) of them bad.
Lemma 4.9 finishes. For Δ = 3 the numbers deg(u) − 1 are 0, 1, 2. If another node has 2 edges, g = 1. If not, g is at
most 2, and g = 2 needs n even. Then v cannot have 2 edges (the number of nodes with 3 or 1 edges is even), so (deg(v) − 1)k is even.

*Check.* One random node v per tree, every k: 40 trees at 13 nodes (520 requests) and 25 at 20 nodes (500), at most 3 edges per node, all found.

## 3. An α-labelling is a circle copy on two intervals

Sides of p and q nodes, p + q = n, offsets a in 0..p−1, b in 0..q−1. Length minus 1 is a + b, between 0 and n − 2. So a + b never
reaches n − 1, and "all lengths different" is the same as "all a + b different mod n − 1". Hence:

> α-labellings of T with v on k = rainbow copies of T between two copies of Z_(n−1), colour a + b, all n − 1 colours used, v on k,
> **with one side filling [0, p−1] and the other [0, q−1].**

Drop the last line and it is the bipartite circle problem of their Conjecture 6.2, which they expect their method to settle for
bounded degree (no proof given). So the whole difference between line and circle is the two intervals.

## 4. What the intervals cost

**Places.** Colour c has min(c + 1, p, q, n − 1 − c) places on the line, n − 1 on the circle. Lengths 1 and n − 1 have one.
In the [picture](../figures/rainbow_line_cycle.png) these are two opposite corners. No random choice works there.

**Spread.** Let x = a − (p−1)/2 and y = b − (q−1)/2 be the distances from the middle of each side. In every α-labelling

> Σ over edges of pq·(x/p − y/q)² = (n−1)/12 · (2n − n²/(pq)) + n·[ (1/p) Σ_a (deg − (n−1)/p)·x² + (1/q) Σ_b (deg − (n−1)/q)·y² ].

*Argument.* The numbers x + y are the n − 1 colours shifted to have mean 0, so Σ (x + y)² = (n−1)((n−1)² − 1)/12. Write
2xy = (x+y)² − x² − y², use Σ over edges x² = Σ over nodes deg·x², and Σ x² = p(p²−1)/12 on a filled interval.
It is the α form of the identity in README §30; credit there. [`identity.py`](../src/rainbow/identity.py): 0 failures on
every α-labelling at 3 to 9 nodes.

*Reading it.* x/p = y/q is one zigzag from corner to corner. With p = q the left side is the sum of squared distances
(x − y)², and the first term gives a mean of (n − 2)/6.
* If the number of edges has nothing to do with x², the mean stays near n/6: **arcs lie within about √n of the zigzag.**
* For a path with n even the bracket adds at most about n/12, so the root mean square distance is at most about √n/2 in *every* α-labelling.
* Spread of order n needs busy nodes at both ends of each side and leaves in the middle, in proportion to n.

On the circle there is no such identity: every colour looks the same from every number, so an even random copy exists. The
proofs start from one and then repair. On the line that start does not exist; it has to be a profile with busy nodes outside.

## 5. The finishing step in α form

* **Dumas's switch leaves the α form.** He finishes with 2-paths (a; x, y), lengths |a − x|, |x − y|, and trades two rows by swapping x and y when
  a + c = x + y. But x and y are on different sides of the gap. More is true: **no exchange of two hanging 2-paths exists in α form.**
  In offsets, rows (a; x, y), (c; z, w), all numbers of a side different, sums a+x, x+y, c+z, z+w.
  Exchange only the middle nodes: a + z can equal only x + y, and z + y can equal only a + x, so z − x = y − a = a − y, hence a = y, impossible.
  Exchange only the ends: x + w equals none of x + y and z + w. Exchange both: a + z equals neither a + x nor c + z.
* **Three leaves can.** Parents on offsets a₁, a₂, a₃; leaves on a₂ + t, a₃ + t, a₁ + t. Moving each leaf one parent round
  gives the same three sums. Example: parents 0, 1, 3 with leaves 3, 5, 2 (sums 3, 6, 5) becomes 5, 2, 3 (sums 5, 3, 6). Two leaves cannot.
  [`switches.py`](../src/rainbow/switches.py) (all numbers below 7) agrees: 0, 0 and 210 switches.

| technique | what it needs | does the line give it? |
|---|---|---|
| random copy of almost all of the tree (2001.02665, 2509.05280 Lemma 3.5) | every colour equally often at every number | no; only with a profile sorted by edges (§4) |
| mirror intervals (1608.01577) | room γn | yes with room, α sketched; stops at zero room |
| sum condition on a small core (2509.05280) | group; about 6 free nodes per degree | yes: the balance rule, now in whole numbers, plus the spread identity |
| exact finish, leaves or long paths (random Hall–Paige) | leftover numbers and colours look random in a **group** | not known; this is the missing lemma |
| exact finish, 2-paths (Dumas) | hanging 2-paths; nodes with 8 or more edges for the longest arcs | graceful form yes, α form no |
| the few longest arcs by a table (Dumas) | nodes with 8 or more edges | not with 3; and α needs a table for the shortest too |
| spare numbers for half the vertices (2001.02665) | 2n + 1 numbers | no: every number is used |

## 6. The test

[`switch.cpp`](../src/rainbow/switch.cpp), guesses first in [`expected.md`](../src/rainbow/expected.md), all runs in [`tables/runs.txt`](../src/rainbow/tables/runs.txt).
Random trees with at most 3 edges per node, one random node v, k at 0, 1, ¼, ½, ¾ and the end of its side. One step exchanges two
numbers (v's never), and a worse result is accepted now and then. Every finished copy is checked from the definition.

| host | 30 nodes | 50 | 80 | 120 | 200 |
|---|---|---|---|---|---|
| line, α | 34/36 | 21/36 (4 s, best setting) | 0/24 (4 s, same setting) | 0/12 | — |
| the same without intervals | 36/36 | 30/30 | 30/30 | 24/24 | 23/24 |
| circle, all n numbers used | 36/36 | 24/24 | — | 15/24 (1.2 s) | 0/24 |
| line, graceful | 34/36 | 11/18 | — | — | — |

* So two things make it hard: no spare numbers (row 2 against 3), and then the line (row 3 against 1). Times and settings differ between cells; compare roughly.
* It misses by 1 or 2 lengths at 80 nodes, 2 or 3 at 120. The work grows fast: this is a search, **not a rule**.
* **Which k.** All of them. 36 nodes, 10 trees, every k: 178 of 180 in 5 seconds. The two misses were the two ends for one leaf; one was found in a longer run, and
  turning the labelling over (a → p − 1 − a, b → q − 1 − b) gives the other. At 20 nodes 403 of 403 (40 trees). The ends take longest.
* **One pass, never changing anything**, leaves out 19 to 23% of the nodes with random choices, 14 to 18% aiming at the mirror place
  (30 to 200 nodes; best of 200 tries about 13% and 7%).
* The finished α-labellings have a root mean square of x/p − y/q of 0.23 to 0.29 at 50 nodes. Unsorted degrees would give 0.11. The search does sort.
* **Wrong guesses.** Paying for the balance rule during the search helped little (4 of 24 against 1 of 24). One to four spare numbers per side at 80 nodes hardly helped
  (at most 2 of 24), nor did 6 at 120. I had expected both to make it easy.

## 7. Is anything usable for §42?

**Not today.** The one exact pinned theorem on the line needs many nodes with 8 or more edges, and our trees have at most 3. The brief's end
condition is not met either: Lemma 4.9 needs no room, and §3 says exactly what separates it from us.

**The lead, for trees in which a fixed share of the nodes are leaves** (not for paths or long bare runs, by §4):

> *Missing lemma.* Two intervals [0, p−1], [0, q−1], colours 0..n−2. Leave out parents, numbers and colours at random, not evenly but
> following a fixed profile that is positive away from the two corners. Then every small correction of these sets that satisfies the one sum condition
> has a perfect matching parent + leaf = colour.

It is the line form of the random Hall–Paige theorem, with the three-leaf switch as its likely repair step. Besides it one needs a profile for the given
numbers of leaves and busy nodes, and both corners filled by hand with nodes of at most 3 edges. If all three hold: every node on every
number the balance rule allows, in α form, **for n beyond a size nobody could compute**. It would say nothing at 14 to 14,000 nodes. It would be the slots
Conjecture (README §41) for leaf-rich trees and large n, so it is a research project, not a unit.

**Not checked:** any proof in the papers; whether the missing lemma is known in additive combinatorics (as a statement on Latin-square-like tables on
intervals); line runs longer than 4 seconds at 80 nodes and more; caterpillars or lobsters as separate classes.

## 8. Commands

```sh
g++ -O3 -march=native -std=c++17 -o /tmp/switch src/rainbow/switch.cpp
/tmp/switch alpha 30 1 6 2; T0=0.15 T1=0.15 /tmp/switch alpha 50 1 6 4     # host nodes seed trees seconds
/tmp/switch cycbip 80 1 5 3; /tmp/switch harm 30 1 6 2; ALLK=1 T0=0.15 T1=0.15 /tmp/switch alpha 36 1 5 5
/tmp/switch alpha 100 1 6 1 guided; MU=0.3 /tmp/switch alpha 50 1 4 1.5; SP=3 /tmp/switch spare 80 1 4 1.5
python3 src/rainbow/identity.py 9; python3 src/rainbow/switches.py 7; python3 src/figs/rainbow_line_cycle.py
```
