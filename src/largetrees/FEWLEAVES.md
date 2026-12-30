# Six-leg spiders: three comparable legs are enough (30 Dec 2026)

**Found** (first draft; [referee A](../../tools/meet/referee/fewleaves_A.md) passed it with small repairs, now made; no second reader yet). Let a spider have six legs, three of which have a, b, c nodes (not counting the centre) with **a < b, b + 6 ≤ c ≤ 2a − 5**.
Then, given that every three-leg spider has a graceful labelling with the centre on 0 (Panpa, Imnang and Wasuanankul 2025,
Theorem 3.2), the spider is graceful: **the other three legs are arbitrary**. Without that paper: it is graceful if the other
three legs satisfy the same inequalities (their own a, b, c; the two triples are not compared with each other). No tower and no
"large": with that paper the three free legs can have 1 node each and the three chosen ones at least 12, 13 and 19 (48 nodes in all);
without it both triples need this (at least 89 nodes). In our notes spiders are settled up to five legs (same paper); a six-leg
result of this kind was not found in what we have read (a quick search, not a review).

The engine is one lemma about three legs.

**Lemma (one referee, no second reader yet).** If a < b and b + 6 ≤ c ≤ 2a − 5, the spider with legs of a, b, c nodes has
an α-labelling with 0 on the centre.

![the rule on the spider with legs of 12, 13 and 19 nodes](fewleaves_three_legs.png)

*(In the picture the centre carries the largest of the lower numbers; reading the labelling "inside out" puts it on 0: in each colour, replace
place s by (number of nodes of that colour) − 1 − s, which turns each edge sum s into n − 2 − s.)*

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| places | colour the nodes in two colours, adjacent nodes differing; number each colour 0, 1, 2, … separately. An α-labelling is the same as such a numbering in which the **sums** along the edges are 0, 1, …, n − 2, each once (label = place for one colour, n − 1 − place for the other) | path of 2 nodes: places 0 and 0 |
| block | a piece of path (or the single centre node) labelled by itself, then stacked: its places are raised by the number of nodes of each colour in the blocks below | |
| boundary, cut edge | the dividing line between neighbouring blocks; a tree edge joining two different blocks, not necessarily neighbouring ones | |
| h(n), g(n) | n/2 rounded down, rounded up | h(13) = 6, g(13) = 7 |

## 1. Two facts used

**Stacking** (Kotzig 1973, Lemma 5, in the form of [`LONG_ARMS_8.md`](../lobster/LONG_ARMS_8.md) §3). A block with N nodes below it
and n of its own then uses the edge sums N, …, N + n − 2. So the stacked tree is α-labelled exactly when each boundary with M nodes
below it has its own cut edge, of sum M − 1.

**Ends of a path.** In an α-labelling of a path of n nodes the two end places add to h(n − 1). (Count each edge sum at its two
ends: twice the sum of all places, minus the two end places, is (n − 1)(n − 2)/2.) And an end can be given every place
0, …, h(n − 1), except place s when n = 4s + 1 with s ≥ 1 (Kotzig 1973, Theorem 4; Cattell 2007, who states it for labels).
[`pathends.py`](pathends.py) confirms both for n ≤ 18 by exhaustion. So a path block is fixed, as far as its cut edges care,
by **one** end place, and the other is then h(n − 1) minus it.

## 2. Proof of the lemma

Leg nodes are numbered 1, 2, … outwards from the centre u, and node j has colour j mod 2 (u has colour 0). Put
α = h(a), β = h(b), β′ = g(b), γ = g(c), and take even numbers p = 2k and q = 2Q, chosen below.

Six blocks, from the bottom: **A_c** (nodes 1 … p of leg c), **A_b** (nodes 1 … q of leg b), **E_c** (the rest of leg c),
**E_b** (the rest of leg b), **W** (all of leg a), **u**. Five cut edges, one per boundary, from the bottom:
A_c–E_c, A_b–E_b, u–A_c, u–A_b, u–W. The nodes below these boundaries number p, p + q, c + q, b + c, a + b + c.

The centre gets place α + β + h(c), the largest of its colour, so the labelling is an α-labelling with the centre at an end of
its half, and the inside-out rule (above) puts it on 0.

The five sum conditions, solved in the order shown, give the end places inside each block:

| cut edge | what it forces | place |
|---|---|---|
| u–W | node 1 of W | g(a) − 1 (the top; the far end is on 0) |
| u–A_b | node 1 of A_b | x = β′ + γ − 1 − α − k |
| A_b–E_b | node q + 1 (its end in E_b) | β′ − 1 − α |
| u–A_c | node 1 of A_c | y = γ + 2Q − 1 − α − β |
| A_c–E_c | node p + 1 (its end in E_c) | y − Q |

(For A_b–E_b: the far end of A_b is on Q − 1 − x, and the condition returns k + x − γ. For A_c–E_c: the far end of A_c is on
k − 1 − y.) Each block is a path with one end place prescribed, so §1 finishes it provided the place is between 0 and h(n − 1)
and is not the excepted one.

**Choice 1:** Q = α + β + 1 − γ, k = γ − 1. The places are: W: g(a) − 1; A_b: β′ − α, allowed because β′ + γ ≤ 2α + β, that is
γ + (b mod 2) ≤ 2α; E_b: β′ − 1 − α, allowed because Q ≤ α; A_c: Q, allowed because α + β + 3 ≤ 2γ; E_c (1 or 2 nodes): 0.

**Choice 2** (used only if E_b has b − q = 4(β′ − 1 − α) + 1 nodes, the excepted case): Q = α + β + 2 − γ, k = γ − 2. The places
are: A_b: β′ − α + 1; E_b: β′ − 1 − α, now on 4(β′ − 1 − α) − 1 nodes, not excepted; A_c: Q + 1, allowed because α + β + 6 ≤ 2γ;
E_c (3 or 4 nodes): 1. The two ranges: A_b's place is in range by the same inequality as in choice 1, γ + (b mod 2) ≤ 2α; E_b's
by Q ≤ α, which here says γ ≥ β + 2. And k ≥ 1 (p ≥ 2) because γ ≥ 3.

No other block can meet the exception: A_c and A_b have even length, W's place is h(a − 1), and E_c has 1 to 4 nodes.

**The inequalities** follow from a < b, b + 6 ≤ c ≤ 2a − 5: β′ ≥ α + 1 (b > a); γ + 1 ≤ a − 1 ≤ 2α (c ≤ 2a − 5); γ ≥ β + 3
(c ≥ b + 6); α + β + 6 ≤ b + 6 ≤ c ≤ 2γ; γ ≤ a − 2 ≤ α + β, so Q ≥ 1. Then 1 ≤ q < b, 2 ≤ p < c, and all blocks are non-empty. ∎

## 3. The theorem

Huang, Kotzig and Rosa 1982, Lemma 2.1 (Classical): an α-labelled tree with a node v on 0 and a graceful tree with a node w on 0,
glued v to w, give a graceful tree. So: **S(a, b, c) of the lemma, glued at its centre to *any* tree H that has a graceful
labelling with 0 on w, is graceful.** H = a three-leg spider (Panpa and others, Theorem 3.2; or our lemma, without them) gives the
six-leg statement above. H = a path gives five legs, already covered by Panpa and others.

So no size threshold is needed for six-leg spiders of this kind (the smallest one has 48 nodes).

## 4. Checks

* [`verify6.py`](verify6.py): builds six-leg spiders by the rule (both triples), glues them, and checks the labelling from the
  definition. `python3 verify6.py 1 1500 100 75` labels 1,500 random spiders up to 668 nodes; a second run, legs to 140 nodes,
  40 spiders up to 849 nodes; no failure. (The path blocks are found by search and by stacking shorter paths; every one is
  re-checked.)
* [`lemmacheck.py`](lemmacheck.py) 300: the range and exception conditions of the rule, computed independently of the table
  above ([`three.py`](three.py)), hold for all 4,064,785 triples with a ≤ 300.
* **Machine-only:** nothing in the proof. Cattell's and Panpa and others' theorems are cited, not re-proved; the Wiley page of the
  latter could not be opened today (our [notes on it](../../notes/papers_read_3.md) record an earlier reading and a rebuild on
  678 spiders).

## 5. What resists

**Three nearly equal legs.** Three legs of 4 nodes at one node have **no** α-labelling with 0 on the centre (exhaustive,
[`brute3.py`](brute3.py)); the same for (2,2,2), (3,3,3), (3,4,4), (4,4,5), (4,4,6). So the lemma cannot drop its gaps altogether.

![three legs of 4 nodes](fewleaves_444.png)

*Observation* (search, `three.py`, a ≤ 140, c ≤ 2a): the same six blocks in the same order, with other cut points (odd ones are needed), work for
**every** triple with b − a, c − b and 2a − c all at least 3 (392,084 triples, no failure); so the constants 6 and 5 are slack in
the proof, not in the picture. With a gap of 0, 1 or 2 some triples fail. Larger equal legs do have the labelling in small cases
((5,5,5), (6,6,6), (7,7,7)), so for long nearly equal legs another arrangement is wanted.

**Not reached from the brief.**
* **Seven and more legs.** Two triples use up the gluing: it needs 0 on the centre of both halves. A search for the same kind of
  stacking with each leg in at most two pieces ([`spiderstack.cpp`](spiderstack.cpp)) found every one of 300 random six-leg
  spiders and none of the sampled seven- and eight-leg ones (24 and 7 samples, mostly legs of comparable length). That is a weak
  search, not an obstruction.
* **More than one branch node** (trees with at most k leaves in general), and lengths very different (part 3 of the brief: not
  attempted beyond §3, where three of the six legs are free).
* Six legs none of whose triples meets the inequalities: for instance six nearly equal legs.

## Method and prior work

Stacking is Kotzig's (1973); the path facts are Kotzig's and Cattell's; the gluing is Huang, Kotzig and Rosa's (1982). Spiders
with at most five legs: Panpa, Imnang and Wasuanankul (2025), who note that their method stops there. Spiders with legs that grow
geometrically: Shan and Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) (2026). That six legs would follow if every five-leg
spider had a graceful labelling with 0 on the centre is Proposition 3.8 of [arXiv:2607.12597](https://arxiv.org/abs/2607.12597). Legs differing by at most one: Bahls,
Lake and Wertheim (2010). Not checked: whether the three-leg lemma (0 on the centre **in an α-labelling**) is in print.

## Question for a second reader

Break the lemma of §2 (the table and the two choices), check the use of the path facts at their exceptions, and check that
Panpa and others' Theorem 3.2 is proved for every three-leg spider including a = b = c (there they cite others).
