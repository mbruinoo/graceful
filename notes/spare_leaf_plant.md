# Rule 2 (plant): not proved; what it rests on (2 January 2027 UTC)

Brief: [plant](briefs/2027-01-02_spare_leaf_plant.md). Target: [one spare leaf](spare_leaf.md), rule 2, *n·L(T↑) ≥ L(T)*.

**Found.** No counterexample and no proof for all trees. The weak form of rule 2 ("L(T) > 0 gives L(T↑) > 0") splits in two, and the first part is a known open conjecture.

* **Every node but the root has an odd number of neighbours, n even.** Then L(T↑) = Z(T), the number of graceful labellings of T itself with 0 on the root. So rule 2 reads n·Z(T) ≥ L(T). Its weak form needs Van Bussel's 2004 conjecture for these trees: every node can carry 0.
* **All other trees.** L(T↑) has a second part, D. Up to 12 nodes D is 0 only for the star with an even number (4 or more) of leaves, rooted at one of them. There Z(T) > 0 anyway.

So the induction of the target page is right, but its rule 2 is not free of Van Bussel's conjecture. This holds for the statement "every node next to a leaf can carry 0" as well (section 2).

**Rule 2 holds for every double star with a middle as root** (section 4). There n·L(T↑)/L(T) is exactly 1 + i/(j+1), for n even, 2i leaves on the far middle and j ≥ 0 on the root. So it comes as near to 1 as you like, from above.

![top: a labelling of a double star with a spare leaf, and one of the planted tree; bottom: the counts by number and length left out, for two trees with 6 nodes](../figures/spare_leaf_plant.png)

*Bottom row: blue squares add up to L(T), orange squares to L(T↑). On the left, parity empties every orange square but the corner.*

| what | status |
|---|---|
| **1.** L(T) and L(T↑) are two lines of one table (section 1) | argument, unrefereed; second program to 7 nodes |
| **2.** Nodes other than the root all of odd degree, n even: L(T↑) = Z(T) | argument, unrefereed |
| **3.** For all other trees D > 0, except the star with 4, 6, 8, … leaves rooted at one of them | **Observation**, all rooted trees to 12 nodes; second program to 7 |
| **4.** Rule 2 for T a star rooted at a leaf, or a double star rooted at a middle, every size | argument, unrefereed; formula checked to 199 nodes, its counts by a second program to 7 |
| **5.** Rule 1 when S is a star on its middle with k leaves: L(T∨S) ≥ (k+1)!·L(T) = L(S)·L(T). A single edge is k = 1 | argument, unrefereed |
| **6.** No map from the labellings of L(T) to those of L(T↑) moves a bounded number of nodes | argument, unrefereed |
| **7.** Every single class obeys it: N(a,a) ≤ L(T↑) for each a | **Fails**, smallest at 6 nodes: the tree at bottom left, 6 against 4 |
| **8.** Top rule: with a leaf at the root, n·Z(T) ≥ L(T) already | **Fails**, smallest at 8 nodes, for example the root with 2 leaves and a path of two edges ending in the middle of 3 leaves (ratio 0.889). D repairs it |
| **9.** Rule 2 with piles of leaves at the root (section 5) | **Observation**, no failure |

## 1. One table

T has n nodes, root v. Let **N(a,b)** count the numberings with 0 on v, the other nodes on 1, …, n without a, and lengths 1, …, n without b. Write Z = N(n,n).

* **L(T) = Σ N(a,a).** The spare leaf takes number a and length a.
* **L(T↑) = Z + D, D = Σ N(n+1−b, b)** over b = 1, …, n. The new root r is on 0, so the top number n+1 is next to it.
  * *Spare leaf on n+1.* Then v is on some c ≤ n, and T has the numbers 1, …, n and the lengths 1, …, n without c. Length n does not fit, so c = n. Turn T over: Z.
  * *v on n+1.* The spare leaf has number b and length b. Turn T over (x becomes n+1−x): v on 0, number n+1−b and length b left out. ∎

The brief asked which classes carry the inequality: those on the other diagonal, and the corner.

## 2. Parity, and Van Bussel's conjecture

The two end numbers of an edge add up to something of the parity of its length. Sum over all edges: Σ degree·number ≡ Σ length. If every node but v has odd degree, both sides are n(n+1)/2 less the one left out, so **a ≡ b mod 2**. On the other diagonal a + b = n+1, which is odd for n even. So D = 0. ∎

(For n even the root then has odd degree too, since the degrees add up to 2(n−1). So these are the trees with all degrees odd.)

*What follows.* "Every node next to a leaf can carry 0" ([statement S](one_leaf.md)), used at the new root of T↑ with its leaf, says L(T↑) > 0. So for these T it says Z(T) > 0. **S contains Van Bussel's conjecture for all trees with all degrees odd.** His exceptions all have a node of degree 2, so none is among them. The other direction, his conjecture gives S, was known.

## 3. What is left of the weak form

If v has a leaf y, nothing is needed: L(T−y) ≥ 1 gives Z(T) ≥ 1 (the spare leaf becomes y), so L(T↑) ≥ 1. With [rule 1](spare_leaf.md), two statements remain, both for v without a leaf:

1. All degrees odd: Z(T) ≥ 1. Open, a case of Van Bussel's conjecture.
2. Otherwise: D ≥ 1 or Z ≥ 1. By item 3, D does it alone outside one family of stars. I have no argument.

*Tried for 2.* Turn all numbers but the root's over, x to n+1−x. Edges away from v keep their lengths. If the numbers next to v form a set that is symmetric under this, a labelling in N(a,a) goes to one in N(n+1−a, a), which is what D needs. Without the symmetry the lengths at v collide.

## 4. Double stars: an exact count

**Leaves at the root.** Write T = T₀ with j leaves hung on the root, T₀ with m edges and no leaf there, n = m+1+j. A leaf at the root has number = length. So only the labellings of T₀ whose numbers and lengths are *the same set* in 1, …, n matter. Let **E_n** count them (the positive consistent labellings of [this page](every_length_spare.md), largest number at most n). Then

> L(T) = (j+1)!·E_n,  Z(T) = j!·E_(n−1),  and the top rule is n·E_(n−1) ≥ (n−m)·E_n.

*In words:* take a random set of m numbers in 1, …, n. The average number of labellings on it does not grow with n. For a star every set has m! of them: the n-to-one map of the brief is "swap the spare leaf with the leaf on top".

**T₀ = a neighbour x with p leaves, m = p+1.** Let M be the largest leaf number. Length M comes from a leaf l with x = l + M, so x is the largest number and l → x−l maps the leaf numbers to themselves. So they are pairs with sum x, and also x/2 if p is odd. Up to the factor p!, with H = ⌊n/2⌋:

* **p = 2i+1:** E_n = C(H, i+1). For n even, E_n/E_(n−1) = H/(H−i−1) = n/(n−m): the top rule is an equality. For n odd, E_n = E_(n−1).
* **p = 2i:** E_n = Σ_(x≤n) C(⌊(x−1)/2⌋, i).
  * n even: E_n = 2·C(H, i+1), and C(H−1, i) = ((i+1)/H)·C(H, i+1) of these have x = n. So n·E_(n−1)/((n−m)·E_n) = (n−i−1)/(n−2i−1) = 1 + i/(j+1).
  * n odd: the claim m·E_n ≥ n·C(H, i) becomes (2i+1)(2H−i+1) ≥ (i+1)(2H+1), and the difference is 2i(H−i) ≥ 0. ∎

j = 0 is the star rooted at a leaf. For p and n even D = 0, so 1 + i/(j+1) is the true ratio of rule 2. With i = 1 it is the 1.03 of the target page.

**Rule 1 with a star (item 5).** Take a labelling of T with its spare leaf on a. Add the leaves n+1, …, n+k at the root, and give the k+1 numbers a, n+1, …, n+k to the k+1 root leaves in any order. All (k+1)!·L(T) results are different. ∎

## 5. No map that moves few nodes

Take the double star with p = 2i, n even, j ≥ 1. The left side of rule 2 counts labellings with x = n and leaf numbers A = B ∪ (n−B), for any i numbers B below n/2. Choose B with all sums of two different members different and all differences different (powers of 2, n large). On the other side D = 0, so x = x′ < n and the leaf numbers A′ are i pairs with sum x′. At most two pairs inside A have sum x′: one b + b′, and one b + (n − b′). So A and A′ share at most i + 2 numbers. **At least i − 2 of the 2i leaves must move**, for *every* labelling on the other side. Turning it over changes nothing, since A = n − A. ∎

So rule 2 is an average and not a small repair, even where the count is two lines. This is the end named in the brief. *Not excluded:* a map that moves many nodes by one simple rule, or small repairs that start from a well chosen labelling (enough for the weak form).

**Piles of leaves (item 9).** `rule2.cpp` counts E_n and D for all T₀ with m edges, then all n at once:

| m (edges of T₀) | 2, 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| n up to | 60 | 40 | 30 | 22 | 17 | 14 | 12 |
| least ratio of rule 2 | 1.018 | 2.08 | 1.08 | 1.12 | 1.28 | 1.37 | 1.03 |

With only odd degrees (away from the root) and n even it goes further: m = 8, 9, 10 to n = 20, 16, 16, m = 11 to 12, m = 13 to 14. In this table the least value is reached by such a tree for every m except 2 and 4, where none exist. The tightest one that is not near a star: the root joined to the middles of three stars with 2 leaves each, 10 nodes, ratio 1.03.

## 6. For the next unit

* **Treat the trees with all degrees odd alone.** There rule 2 is one sentence: *the spare leaf is on the top number in at least one labelling out of n*. A counterexample to rule 2 should be looked for there first; they are few (68 rooted trees at 12 nodes, 190 at 14).
* Item 3 is a clean target: a node of degree 2, 4, … away from the root should give an argument for D ≥ 1.
* A proof of rule 2 must use D: the top rule alone fails (item 8).

## Guess and result

Guess, written before any run: (1) every class obeys it: **wrong**, from 6 nodes on, though rarely (10 of 719 trees at 10 nodes, 29 of 4,766 at 12). (2) No bounded map, two big stars show it: **right**, one big star is enough. (3) Existence not proved for all T, settled when v has a leaf: **right**. (4) Rule 1 with an edge easy, also with a star: **right**. Not guessed: the parity split and its link to Van Bussel.

## Words

| word | meaning | example |
|---|---|---|
| T↑, planted; L(T); T∨S | as on [the target page](spare_leaf.md) | top right |
| Z(T) | graceful labellings of T with 0 on the root | corner of the tables |
| N(a,b) | labellings with number a and length b left out | tables, bottom row |
| D | the part of L(T↑) with the spare leaf not on top | orange squares |
| weak form | only "> 0 gives > 0" | |
| T₀, m, j | T without the j leaves at its root; T₀ has m edges | top left: m = 5, j = 2 |
| E_n | labellings of T₀ with numbers and lengths the same set in 1, …, n | top left: {1, 3, 5, 7, 8} |
| top rule | n·Z(T) ≥ L(T) | |
| double star | two joined nodes, each with leaves | top left |

No literature search in this unit. Van Bussel 2004 as recorded in [one leaf](one_leaf.md), paper not re-opened.

## Programs ([`src/glue/plant`](../src/glue/plant), `sh run.sh DIR`, about a minute)

`classes.cpp` (the table N), `rule2.cpp` (section 5), `top.cpp` (item 8), `check.py` (second program: sections 1, 2, 4, and both C++ programs on small trees). `twostars.cpp` is a side measurement: with the root between two stars the farthest labelling has to move about n/2 nodes, to 26 nodes. Figure: [`src/figs/spare_leaf_plant.py`](../src/figs/spare_leaf_plant.py).
