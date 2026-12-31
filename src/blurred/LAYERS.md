# Trees with few classes of nodes: an error that does not grow with n, at any depth (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_layers.md).

**Theorem.** (Read by [referee A](../../tools/meet/referee/layers_A.md), whose repair *not containing the root* is in; clean proof with the sharper bound 12T + B − 4 by [reader B](../../notes/proofs/layers_B_31dec.md).) Sort the nodes of a tree into T classes. Call a class **regular** if it does not contain the root, all parents of its nodes lie in one other class p, and every node of p has the same number m of children in it. A class that is not regular may be a **path**: each of its nodes is the parent of the next. Let B be the number of edges from nodes of the remaining classes up to their parents. If the "parent class" links of the regular classes contain no circle, the tree can be numbered 0..n−1, each number once, so that

  **the k-th shortest edge has length within 12T + B + 3·(number of path classes) + 2 of k, for every k.**

No logarithm, no dependence on n, on the degrees or on the depth. The numbering is explicit; by hand; no step rests on a program.

*Why it matters.* The trees T_b (a path of b nodes, b children at each, b leaves at each child; n ≈ b³) are the family on which the ["take nodes out and pay for them" count](../../notes/proofs/exponent_down_B_31dec.md) cannot get below n^(1/3). They have T = 3, so their error is **at most 41 for every b**. For them the floor was a floor of the method only.
In every tree one may take as classes the nodes that symmetries fixing the root carry to each other: all are regular but the root's own. So **a tree whose best error is F has at least about F/12 such classes, for every root.**

![](../../figures/layers.png)

*Left: when the nodes of T₄ are placed. Right and below: T₂ with its real numbering ([script](../figs/layers.py) re-checks it).*

**What this does to the brief.** Its step 3, "evenness passes down", is right, and exactly so, when the children of a class carry equal loads. For uneven trees of three layers it is **not** settled: section 5 says what breaks. The aim "every tree of depth D" stays open.

## 1. The idea

A low node at time s and a high node at time t, each with m children spread evenly between s and t at the other end, use tags and slots with the same law (the [shared stretch](../../notes/proofs/exact_split_B_31dec.md)). *It does not matter that the children are leaves.*
If all nodes of a class have m children, cut the whole time into equal blocks, one for each pair (low, high) of the class; the low node at the start, the high node at the end. Then the children of all low nodes together are evenly spread over **all** time, and so are those of the high nodes. So the children's class can be placed in the same way, with blocks m times as short. The blocks nest, and nothing is lost on the way down.

The other worry, that heavy nodes push light ones out of place, disappears by one remark: **write down for every node its ideal time, then sort.** Each class has a perfectly regular timetable; below time y there are y ideal times up to one per class. So every node is really placed within T of its ideal time, however heavy it is.

## 2. The numbering

*Low* nodes take 0, 1, 2, …, *high* nodes n−1, n−2, …; time = how many numbers are given out; tag of an edge = time of its child; slot = n−1−length.

A class o with q nodes has N_o = ⌊q/2⌋ low and as many high nodes; if q is odd, one more, the **odd node** w_o. The odd nodes, u ≤ T of them, come first and get 0, …, u−1. Let n′ = n − u = Σ 2N_o. The other nodes get ideal times: with h = n′/N_o,

  the i-th low node of the class (i−1)·h, the i-th high node i·h, i = 1..N_o.

Sort all by ideal time (ties: high before low) and let each take the next free number at its end.

**Who is whose child.** Go through the classes, parents' class first. In a class that is not regular, make the nodes in their order low, high, low, high, …; the last one is odd if q is odd. For a regular class o with parent class p and m children each: the high nodes of o go to the *low* nodes of p and to w_p, the low ones to the *high* nodes of p and to w_p.
* If p has an odd node, it gets μ = ⌊m/2⌋ of the high nodes and μ of the low ones, evenly: the i-th if ⌊iμ/N_o⌋ > ⌊(i−1)μ/N_o⌋. If m is odd as well, it also gets w_o.
* The others go in order, m to the first node of p on that side, m to the second, ….

*The numbers fit:* if p has 2N_p + ε nodes, ε = 0 or 1, then o has 2mN_p + εm, so N_o = mN_p + ε⌊m/2⌋, and w_o exists exactly when ε = 1 and m is odd.

## 3. Proof

**Ideal against real.** Below time y (0 ≤ y ≤ n′; "<" or "≤") a class has between y/h and y/h+1 low ideal times, and between y/h−1 and y/h high ones. Since Σ 1/h = ½: *a low node of ideal time y has number u + y/2 + [0,T]; a high one n−1 minus a number in y/2 + [−T,0]; its real time is u + y + [−T,T].* (1)
([a, b] stands for some number between a and b.)

**Regular class, parents not odd: the plan.** Let N_p ≥ 1, g = n′/(mN_p); a block of p has length mg. Take the r-th of the high children that do not go to w_p. If it is the i-th of all, then i(1−μ/N_o) ≤ r < i(1−μ/N_o)+1, and 1−μ/N_o = mN_p/N_o, so its ideal time y = i·n′/N_o is in ((r−1)g, rg].
Its parent is the j-th low node, at (j−1)mg, where r = (j−1)m + a, 1 ≤ a ≤ m. So its ideal slot (sum of the two times, halved) lies in ((e−1)g/2, eg/2] with e = 2(j−1)m + a.
The r-th low child has ideal time one step n′/N_o ≤ g earlier, in ((r−2)g, rg]; its parent is the j-th high node, at jmg. Its ideal slot lies in ((e−2)g/2, eg/2] with e = (2j−1)m + a. **The numbers e are 1, 2, …, 2mN_p, each once.** So

  #ideal slots < x = 2x/g + [−1, 2], #ideal tags < x = 2x/g + [−2, 3], for 0 ≤ x ≤ n′. (2)

**Children of an odd parent.** With G = n′/μ, the a-th high one has ideal time in [aG, aG+G), the a-th low one in [aG−G, aG). The parent has a number < u, planned as 0. High children have ideal slots y/2, low ones ideal length y/2, slot n′ − y/2. For x ≤ n′/2 only high ones count: 2x/G + [−2, 0]. For x > n′/2 all μ high ones, and of the low ones those with y > 2(n′−x): 2x/G + [−1, 1]. Ideal tags: 2x/G + [−3, 1]. (3)

**From ideal to real.** Let D be the sum of the densities 2/g and 2/G over all classes; D·n′ is a number of nodes that are not odd, so D ≤ 1. Then by (2), (3): ideal slots below x: Dx + [−3T, 3T]; ideal tags: Dx + [−5T, 4T]. By (1), for a parent that is not odd the real slot is the ideal one + u + [−T, T].
High child of an odd parent: + [−T, u]. Low child of an odd parent: real length y/2 + [0, u+T], so slot n−1−length = ideal + [−T−1, u]. So all real slots are the ideal ones + [−T−1, u+T], the real tags the ideal ones + u + [−T, T]. Hence

  #slots < x − #tags < x ≤ D(x+T+1) + 3T − D(x−u−T) + 5T ≤ 10T + u + 1 ≤ 11T + 1,

and in the same way ≥ −9T. (Below 0 and above n′ the counts are constant, and this only helps.)

**All edges** ([counting lemma](../../notes/proofs/exact_split_B_31dec.md), section 1: error ≤ 1 + open edges + edges given up + the largest slot–tag difference of the rest).
* Edges from an odd node up to its parent: given up, at most T. The B edges: given up.
* A path v₁, v₂, …, in this order low₁, high₁, low₂, high₂, …: ideal times 0, h, h, 2h, …, so with the tie rule they are placed in this order; every edge joins low and high; at most one is open at a time. The last edge, if v_q is odd, and the edge above v₁ are given up. At most 3 in all.
* All others: at most 11T + 1.

Sum: 1 + T + B + 3·(paths) + 11T + 1. ∎ For T_b: 12·3 + 3 + 2 = 41.

## 4. Runs

[`layers.py`](layers.py) ([output](layers.out), about 20 s) builds the numbering and asserts (1), the fit of the numbers and the final bound in every run, and for classes of fewer than 60 placed edges that slots and tags differ by at most 4 on the plan.

| what | result |
|---|---|
| all rooted parent lists on 2–7 nodes (873), classes = nodes equivalent by symmetry | no failure, largest error 5 |
| 1,491 random class trees on a path of 1–8 nodes, 2–7 classes, m from 1 to 7 | no failure, largest error 2.2 per class |
| T_b, b = 2, 3, 5, 10, 11, 20, 31, 50 (n = 14 to 127,550) | **error 2 for even b, 5 for odd b**; n^(1/3) goes up to 50 |
| a path of 7, then 3, 4, 5, 6, 7 children, level by level (n = 20,692; 6 classes) | error 7 |
| two kinds of children at every node, 6 levels, 3, 20 or 200 of them (n = 583,881; 9 classes) | error 16 |

## 5. Uneven trees: where it stops

*Not a proof that nothing works; it says what this plan needs and what it lacks.*

**The break.** Take a low node v and a high node v′ sharing a stretch, m children each, and give each child of v c leaves, each child of v′ c′ leaves. All children of v are high, so their leaves go low; those of v′ go high. Over the stretch mc low numbers are used against mc′ high ones. Then "both ends equally" fails, and the m children of each that were even in *time* are not even in *slots*: they are off by a constant share, about m|c−c′|/(c+c′) up to a factor.
A factor 2 inside a class is therefore *not* harmless: neither order nor the filling lemma repairs it, since the sides of the children are forced by their parents.

**One load can be repaired** (sketch, not written out):
* *Unequal shares.* If in the stretch low and high numbers are used in the ratio P : Q, a shared stretch still works when the low node gives children in the share Q and the high one in the share P ([pair box](../../notes/proofs/below_half_B_31dec.md)). With m : m′ children the two demands (children, and their leaves) agree exactly when m²c = m′²c′.
* *Sorting.* Pair hubs that are neighbours in the order of c. The differences then add up to at most one factor 2 over the whole class, and the excess leaves can go into lone stretches, which use both ends equally.

**Two loads at once cannot, by these means.** Smallest family where I have no plan with a power of log n: a root; hubs; at hub i, m children with a_i leaves each and m with b_i leaves each, with a_i and b_i varying independently within a factor 2. One ratio P : Q must serve both kinds, and no single order has both a and b nearly equal for neighbours. (If only few pairs (a_i, b_i) occur, the theorem applies.)
*Lead:* give the hubs times so that every stretch of time holds every range of a and every range of b in proportion (a discrepancy question in two coordinates), and match excess over longer and longer stretches. Then the leaves' stretches lie inside stretches of moving density, and the exact filling is what I could not write down.

## 6. Prior work

* **Classical:** trees in which all nodes of one level have the same number of children are graceful, error 0 (Bermond and Sotteau 1976; as quoted in the introduction of [Rofa, arXiv:2312.16235](https://arxiv.org/abs/2312.16235); the 1976 paper not opened). The theorem is weaker there; it adds several kinds of children at a node, paths, and exceptions at a fixed price.
* [Superdock, arXiv:1402.6570](https://arxiv.org/abs/1402.6570): graceful trees of depth 3 when every inner node has an odd number of children, and variants (abstract and introduction opened). Whether all trees of diameter 6 are graceful was open when it was written (2015).
* Two web searches (symmetrical trees and generalizations; bounded depth, diameter 6, distribution of lengths) gave no error bound of this kind. A short search.
* Shared stretch and counting lemma: [below_half_B](../../notes/proofs/below_half_B_31dec.md), [exact_split_B](../../notes/proofs/exact_split_B_31dec.md). Alternating sides and running each class at constant speed: the helm's sketch in the brief.

**Lean:** the proof needs nothing beyond counting (finite sets, sorting, floors, inequalities).

## 7. Where to attack

1. (2): the ranks after w_p has taken its share, and that e runs through 1..2mN_p.
2. Exact ties in ideal time between classes (only the order inside a path is used).
3. A class whose parent class is a path or a B class: only its times are used, so nothing changes.
4. In (1) numbers of odd nodes are < u and all others ≥ u, so the lengths in (3) are positive.

## Words

| word | plain meaning | example (figure) |
|---|---|---|
| class; regular | a set of nodes treated alike; every parent has equally many children in it | path (black), hubs (blue), leaves (orange) |
| low, high; time, tag, slot | numbered from the bottom, from the top; how many numbers are out; when an edge's child is placed; n−1−length | |
| ideal time | the moment the timetable gives a node, fractions allowed | the marks on the left |
| block | the stretch between a low node and the high node of its pair | between two grey lines |
| odd node | the one left over when a class has an odd number of nodes | none in T₂ |
| stretch, shared or lone | where a node's children are spread | |
