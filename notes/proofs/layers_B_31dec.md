# Trees with few classes of nodes: every length is nearly right, however large the tree (reader B, 31 Dec 2026)

**Theorem.** Sort the nodes of a rooted tree into T classes (none empty). Each class is named in one of three ways:

* **regular:** it does not contain the root; the parents of its nodes all lie in one other class p; every node of p has the same number m ≥ 1 of children in it;
* **path:** its nodes can be listed v₁, …, v_q with each the parent of the next;
* **remaining:** anything.

Suppose no circle of regular classes is each the parent class of the next. Let P be the number of path classes and B the number of edges from a node of a remaining class up to its parent. Then the n nodes can be numbered 0, …, n−1, each once, so that for every k

  **the k-th shortest edge has length within 12T + B − 4 of k.**

So also within 12T + B + 3P + 2, the bound of [`LAYERS.md`](../../src/blurred/LAYERS.md). No dependence on n, degrees or depth. By hand; no step rests on a program.

*Why it matters.* The trees T_b (a path of b nodes, b children at each, b leaves at each child; n ≈ b³) have T = 3 and error at most **32 for every b**, where the ["take nodes out and pay for them" count](exponent_down_B_31dec.md) cannot go below order n^(1/3).

![](../../figures/layers.png)

*The writer's figure: T₄'s timetable, and T₂ with its real numbering ([script](../../src/figs/layers.py)).*

**Reader B's check:** passed. The writer's numbering and argument are right once "regular" excludes the root's class ([referee A](../../tools/meet/referee/layers_A.md)'s gap; section 5). The ideas are the writer's. No status is set here.

## 0. The counting lemma

Nodes are placed one at a time, parents' numbers not needed first. A **low** node takes the next of 0, 1, 2, …, a **high** node the next of n−1, n−2, …. The **time** of a node is how many were placed before it. For an edge, its **tag** is the time of its child and its **slot** is n−1−length.

**Lemma.** Let G be a set of edges joining a low and a high node with the parent placed first, and H a set of edges given up. Then the error is at most 1 + (most edges of G open at once) + |H| + max_x |#slots<x − #tags<x|, the last over all other edges. (*Open at x:* parent's time < x ≤ child's time.)

*Proof.* Let E = max_x |#slots<x − #tags<x| over **all** edges. The tags are all times 0..n−1 but the root's, so #tags<x is x or x−1 for 0 ≤ x ≤ n−1, and #slots<x is within E+1 of x. Hence the j-th smallest slot is within E+1 of j−1, and the k-th shortest length, n−1 minus the (n−k)-th smallest slot, is within E+1 of k.
For an edge of G with, say, the child high: let the low number of the parent be p, placed at time s, and the child the q-th high one (counting from 0), placed at time t. The slot is p+q. At time s there were p low nodes and at most q high ones, so s ≤ p+q; at time t there were q high and at least p low, so p+q ≤ t. Thus s ≤ slot ≤ tag = t, and the edge is counted in the slots but not the tags below x only if it is open at x, and never the other way round. The same with low and high exchanged. An edge of H changes the difference by at most 1. ∎

## 1. The numbering

For a class with q nodes put N = ⌊q/2⌋: it gets N low and N high nodes, and if q is odd one **odd node** w besides. Let u ≤ T be the number of odd nodes, C ≤ T the number of classes with N ≥ 1, R the number of regular classes. The root's class is not regular, so **R ≤ T − 1**, and R ≤ T − P − (number of remaining classes).

**Who is low and who is high.** Take the classes parent class first (possible: no circle).
* Path or remaining class: in its listed order low, high, low, high, …; the last is the odd node if q is odd.
* Regular class o with parent class p and m children each. Let p have N_p low, N_p high nodes and ε ∈ {0,1} odd nodes. Then o has q = m(2N_p+ε) nodes, so **N = mN_p + εμ with μ = ⌊m/2⌋**, and o has an odd node exactly when ε = 1 and m is odd. If ε = 1, the odd node w_p of p receives μ of the high and μ of the low nodes of o as children (and w_o, if there is one). Number the high nodes of o i = 1..N; the i-th goes to w_p if ⌊iμ/N⌋ > ⌊(i−1)μ/N⌋. The others go in order to the *low* nodes of p: the first m to the first, the next m to the second, and so on. The low nodes of o are dealt the same way, with the same i going to w_p, the others to the *high* nodes of p.

The order of the nodes of o within its low list and within its high list is the order i; it is the order in which they are placed.

**Times.** The odd nodes are placed first, as low nodes: numbers and times 0..u−1. Let n′ = n − u = Σ 2N. (If n′ = 0 every class is a single node, n = T, and there is nothing to prove.) For a class with N ≥ 1 let h = n′/N and give its i-th low node the **ideal time** (i−1)h, its i-th high node ih. Sort all these nodes by ideal time, **high before low at equal times**, and place them in this order.

## 2. Ideal against real

Note Σ 1/h = Σ N/n′ = ½. Let v have ideal time y. In a class with N ≥ 1, the number of its low nodes placed before v is at least the number with ideal time < y and at most the number ≤ y (v not counted), so it lies in y/h + [0, 1]; for high nodes in y/h + [−1, 0]. Summing over the C classes,

**(1)** a low node has number u + y/2 + [0, C]; a high node has n−1 minus a number in y/2 + [−C, 0]; its time is u + y + [−C, C].

([a, b] stands for some number from a to b.)

## 3. The regular classes, on ideal times

The **ideal tag** of an edge is the ideal time y of its child. Its **ideal slot** is (s+y)/2 if the parent is not an odd node and has ideal time s; if the parent is odd, y/2 for a high child and n′ − y/2 for a low one.

**Children of parents that are not odd** (N_p ≥ 1). Put M = 2mN_p and g = 2n′/M, so a node of p recurs every mg. Let the i-th high node of o be the r-th not dealt to w_p: r = i − ⌊iμ/N⌋, so i(N−μ)/N ≤ r < i(N−μ)/N + 1. As N − μ = mN_p, its ideal time y = in′/N lies in ((r−1)g, rg]. Write r = (j−1)m + a with 1 ≤ a ≤ m; the parent is the j-th low node of p, at (j−1)mg. So the ideal slot is in ((e−1)g/2, eg/2], e = 2(j−1)m + a.
The r-th such low node has ideal time y − n′/N, in ((r−2)g, rg] because n′/N ≤ g. Its parent is the j-th high node of p, at jmg. So its ideal slot is in ((e−2)g/2, eg/2], e = (2j−1)m + a.
**The two kinds of e together are 1, 2, …, M, each once.** Hence for 0 ≤ x ≤ n′, with z = 2x/g ≤ M:

* slots: the edge with index e is surely below x if e < z, and possibly only if e < z+2. So #ideal slots<x ∈ z + [−1, 2].
* tags: among the high nodes, between x/g − 1 and x/g + 1 have ideal time < x; among the low ones between x/g − 1 and x/g + 2. So #ideal tags<x ∈ 2x/g + [−2, 3].

Here g = n′/(mN_p), so both are Dx + the bracket with D = 2mN_p/n′.

**Children of an odd parent** (μ ≥ 1). Put G = n′/μ ≥ n′/N. The a-th high one (a = 1..μ) has i = ⌈aN/μ⌉, so ideal time in [aG, aG+G); the a-th low one in [aG−G, aG).
* slots, x ≤ n′/2: only high children (slot y/2) can be below x; surely if a ≤ 2x/G − 1, possibly only if a < 2x/G. Count in 2x/G + [−2, 0].
* slots, x > n′/2: all μ high ones, and the low ones with y > 2(n′−x): all a > (2(n′−x))/G + 1 and none with a ≤ 2(n′−x)/G. Since 2(n′−x)/G = 2μ − 2x/G, the total is in 2x/G + [−1, 1].
* tags: high ones in x/G + [−2, 0], low ones in x/G + [−1, 1]; together 2x/G + [−3, 1].

Here the density is D = 2μ/n′.

**Sum.** The densities of one class add to 2(mN_p + εμ)/n′ = 2N/n′, so those of all regular classes add to D ≤ 1. Per regular class, #ideal slots<x is Dx + [−3, 3] and #ideal tags<x is Dx + [−5, 4] (summing its two groups; a missing group contributes nothing). All ideal slots and tags lie in [0, n′], so summed over all regular classes, for every real x:

**(2)** S(x) = D·c(x) + [−3R, 3R], Q(x) = D·c(x) + [−5R, 4R], where c(x) is x moved into [0, n′] and S, Q count ideal slots, ideal tags below x.

## 4. The count

* **H, given up:** the edge above each odd node (at most u), the B edges, and for each path class the edge above v₁. So |H| ≤ u + B + P.
* **G:** the other edges v_i v_{i+1} inside path classes. By the tie rule v₁, v₂, … are placed in this order (ideal times 0, h, h, 2h, 2h, …), and they alternate low, high. So at most one edge per path is open at a time: at most P.
* **The rest** are exactly the edges above the non-odd nodes of regular classes. Compare real with ideal by (1). Parent not odd (it joins a low and a high node, so slot = sum of the low number and the other's count from the top): slot = ideal + u + [−C, C]. Parent odd, high child: slot = parent's number + child's count from the top, so ideal + [−C, u−1]. Parent odd w, low child c: length = number(c) − w, so slot = n′+u−1 − number(c) + w = ideal + [−C−1, u−2]. So always **real slot = ideal slot + [−C−1, u+C]** and **real tag = ideal tag + u + [−C, C]**.

Therefore #slots<x − #tags<x ≤ S(x+C+1) − Q(x−u−C) ≤ D(u+2C+1) + 8R, and it is ≥ S(x−u−C) − Q(x−u+C) ≥ −2CD − 7R. So its size is at most u + 2C + 1 + 8R.

By the lemma the error is at most 1 + P + (u+B+P) + (u+2C+1+8R), that is

  **error ≤ 2u + 2C + 8R + B + 2P + 2.**

With u, C ≤ T and R ≤ T − P − Q (Q the number of remaining classes, P + Q ≥ 1 since the root is somewhere): ≤ 12T + B + 2 − 6P − 8Q ≤ **12T + B − 4**. ∎
For T_b: u ≤ 3, C ≤ 3, R = 2, P = 1, B = 0: at most 32.

*A consequence.* Take as classes the nodes that symmetries fixing the root carry to each other. All are regular but the root alone (Q = 1, B = 0, C ≤ T−1), so error ≤ 12T − 8: **a tree whose best error is F has at least (F+8)/12 such classes, for every root.**

## 5. Referee A's points

* **The root's class (the one gap).** A class holding the root and other nodes could pass the printed test for "regular"; then the number of nodes is mq_p + 1 and the numbers do not fit. Repaired in the statement: a regular class does not contain the root (the writer's program already did this).
* "Within T of its ideal time" means: real time = u + ideal + [−C, C] (section 2).
* N_p = 0: there are no children of non-odd parents. μ = 0: there is no odd-parent group. m ≥ 1 is in the statement. All covered above.

## 6. What the best constant per class could be

* **For trees:** unknown, and no positive lower bound can be had cheaply. A graceful numbering has error 0, so if the Graceful Tree Conjecture holds, the best constant is 0. A proof that some family needs error ≥ cT, c > 0, T large, would disprove the conjecture.
* **For this numbering:** between about 2.4 and 12. A hill climb over paths with regular classes (n ≤ 1,500, about 150 s; [`climb.py`](../../tools/meet/referee/work_layers_B/climb.py), [output](../../tools/meet/referee/work_layers_B/climb.out)) found error 27 at T = 12 and at most 2.43 per class. A search says nothing about the largest possible.
* **Where 12 comes from:** 8 per regular class from section 3 and 4 per class from the odd nodes and the drift in (1). The 8 adds worst cases of slots and tags, and of two groups, that probably cannot all occur together.

## 7. Own check

[`check.py`](../../tools/meet/referee/work_layers_B/check.py), written from this page (I had read `layers.py`; nothing is imported). It asserts: the numbers fit; (1); the slot and tag shifts; the four per-class ranges of section 3 at every ideal slot and tag; D ≤ 1; |H| ≤ u+B+P; at most P open; the difference bound; the lemma; the final bound and 12T+B−4. It tests the hypothesis itself by taking **every** partition of every small tree and every allowed naming.

| run | result |
|---|---|
| every parent list, every partition, every allowed naming, n ≤ 6 (307,726 cases) | no failure; largest error 4 |
| the same, n = 7, in three parts (8,590,134 cases; `seven0.out` to `seven2.out`) | no failure; largest error 5 |
| 41,500 random class trees, class size about ≤ 3,000 (the 1,500 largest without the per-class ranges) | no failure; largest (error − B)/T 1.8 |
| T₁₀, T₃₁ (n = 1,110 and 30,783) | errors 2 and 5 |
| control: the same with ideal times shuffled | errors 141 and 4,010 against the bound 32 |

## 8. Lean

It can be put into Lean with nothing beyond counting: finite sets, sorting a list by a rational key with a tie rule, floors, and inequalities (the rationals can be cleared by cross-multiplying). No ordering theorem, rounding lemma, fixed point or probability.

## 9. Prior work

* [Rofa, arXiv:2312.16235](https://arxiv.org/abs/2312.16235) (opened, introduction): a *rooted symmetric tree* has equal degree on each level; that all are graceful is credited there to Bermond and Sotteau (1976; that paper not opened). For those trees the theorem here is much weaker. It adds several kinds of children at a node, paths, and exceptions at a fixed price each.
* [Superdock, arXiv:1402.6570](https://arxiv.org/abs/1402.6570) (opened, abstract and introduction): graceful with the root numbered 0 for some diameter-6 and deeper families, among them all depth-3 trees whose inner nodes each have an odd number of children; whether every diameter-6 tree is graceful was open when it was written (2015).
* No error bound in terms of the number of classes was seen in either, or in the writer's two searches.

## Words

| word | plain meaning | example |
|---|---|---|
| class; regular | nodes treated alike; every node of the parent class has equally many children in it | the leaves of T₂ |
| low, high | numbered from 0 upward, from n−1 downward | |
| time, tag, slot | how many numbers are out; when an edge's child is placed; n−1 minus its length | |
| odd node | the one left over in a class of odd size; placed first | none in T₂ |
| ideal time | the moment the class's own even timetable gives a node | the marks in the figure |
| error | the largest gap between k and the length of the k-th shortest edge; 0 means graceful | |
