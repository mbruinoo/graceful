# Every place of every node: caterpillars with at most 3 edges per node

Brief: [`notes/briefs/2026-12-23_caterpillar_positions.md`](../../notes/briefs/2026-12-23_caterpillar_positions.md) (target A).

**Newer and stronger: [`THEOREM.md`](THEOREM.md)**, all caterpillars with at most 3 edges per node whose nodes with two neighbours lie on one side, any spacing.

**What was found.**

1. **A statement for all sizes.** In an [evenly leafed caterpillar](../../GLOSSARY.md#evenly-leafed-caterpillar) (at most 2 bare spine nodes in a row, at most 3 with a leaf in a row, bare nodes spread evenly) with 16 or more nodes, **every node takes every place of its side** (it is enough that *some* spine word of the tree has these properties: the spine may end at a leaf or one step before) in some
   [α-labelling](../../GLOSSARY.md#alpha-labelling). The proof [halves the caterpillar](../../GLOSSARY.md#halving-a-caterpillar) again and again (§3); the cases to 53 nodes are checked by computer.
2. **So any two such caterpillars, joined by any edge, have an α-labelling** (§4), each with 16 or more nodes. In general these trees are not caterpillars.
3. **The table for all caterpillars with at most 3 edges per node** (§2). From 16 to 23 nodes there are exactly two exceptions, both forced by the [balance rule](../../GLOSSARY.md#balance-rule): the end of a path of 4k + 1 nodes misses the middle; and if v has 2 neighbours and every other
   inner node has 3, v misses every second place.
4. **The same construction works far outside the class.** Random caterpillars with a leaf at 5, 20, 50 or 80% of the spine nodes: every node and place tried at 200 and 500 nodes was built and checked (§5).
5. **Where halving cannot work:** v at the end of a bare tail of more than half the nodes, middle place (§6). This is what keeps item 1 from covering all caterpillars. A second rule gets past this spot: [`TAIL.md`](TAIL.md).

**Status.** Items 1 and 2: **Proved**, with a computer-checked base (23 Dec 2026, ledger row 228: referee A found no gap, [`tools/meet/referee/catpos_A.md`](../../tools/meet/referee/catpos_A.md); reader B's clean proof and own check, [`notes/proofs/catpos_23dec.md`](../../notes/proofs/catpos_23dec.md); the class is "some spine word in W(2)"). Item 3: **Observation** (all nodes of all such caterpillars, 16 to 23 nodes); that the two families are exceptions is argued for all sizes (§2).
Item 4: **Observation** (samples). For paths, item 3 is Classical (Cattell 2007; Flandrin, Fournier, Germa 1983). The joining rule is Classical (Kotzig; Koh, Tan, Rogers 1979). Kotzig 1973 has been read in full (ledger row 221): it has no sets for caterpillars. The Graceful Tree Conjecture stays open.

![halving](../../figures/catpos_halving.png)

From [`INTUITION.md`](../../INTUITION.md) this uses the line and the brackets only.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word | the spine written as 0 (bare node) and 1 (node with one leaf). Either the spine may include the end leaves or not: 1… and 00… can be the same tree | 1001 01101 in the picture |
| side | the nodes left of the gap, or right of it | 7 and 7 |
| place | position on its own side, counted from the outer end, first place 0. Along an edge, the two places add up to n − 1 − length; so an α-labelling = places on each side, and sums 0, 1, …, n − 2 once each | node 5 has place 5, node 11 has place 2 |
| depth | places left between the node and the gap: size of side − 1 − place | node 5: 1 |
| turning inside out | replace every place by the depth. Still an α-labelling (Classical) | — |
| full | the node takes every place of its side | — |
| index i(v) | which spine node v is, from 0; a leaf has the index of its spine node | 6 in the picture |
| surplus | in a stretch of the word: bare nodes at even steps minus bare nodes at odd steps. It is the difference of the two sides of that stretch | 0 1 0 has surplus 2 |
| evenly leafed, class W(β) | no 000, no 1111, surplus between −β and β in every stretch. "Evenly leafed" is β = 2 | [picture](../../figures/catpos_even.png) |
| J | the statement carried by the induction (§3) | — |

## 2. The table

Exact lists of all labellings to 19 nodes; 20 to 23 nodes by joining along one spine edge, which only yields true labellings ([`closure.cpp`](closure.cpp), [output](tables/closure19.txt)). The exact lists agree in form with the older tables of [`src/slots`](../slots/WRITEUP.md) ([`table.py`](table.py)).
Counts of (word, node) that are not full; a tree appears under several words.

| nodes | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| not full | 114 | 162 | 140 | 121 | 111 | 21 | 11 | 0 | 18 | 0 | 11 | 0 | 20 | 0 | 13 | 16 open |

![the two exceptions](../../figures/catpos_two_exceptions.png)

At 16 to 23 nodes every entry is of one of these two kinds:

* **A.** *v is an end of a path of 4k + 1 nodes: not the middle place.* All inner nodes have weight (edges − 1) 1, so by the balance rule the inner nodes' distances from the middle add up to 0, hence those of the two ends too (same side). If one is in the middle, so is the other. Contradiction. (Known for paths.)
* **B.** *v has 2 neighbours, all other inner nodes have 3: v takes places of one parity only.* The rule reads x(v) + 2·Σ x(u) = 0, where x is the distance from the middle. Every 2x(u) is an integer whose parity depends only on the size of u's side. So the parity of the place of v is fixed. ∎

At 24 nodes 16 pairs stay open for joining alone, all with long bare tails (§6); not shown impossible.

## 3. The step

**Class.** Words in W(β), closed under taking stretches. For v write R for its side; for a cut w = x|y after c letters write R_x, R_y for the parts of R. P is the side of the last node of x, Q the other side, so the first node of y lies in Q.

**J(w, v)**, for j = β + 3: *for every place t of v, and for every choice of one demand at each end that carries one, there is an α-labelling with v on t that meets the demands.* The left end carries a demand if i(v) ≥ 1; it is either "the first spine node is not on places 0, …, j − 1" or "it is not on the
last j places". The right end carries the same for the last spine node if v is not at the last spine step. *J implies that v is full.*

**Lemma (one cut).** *Let w = x|y with i(v) > c ≥ 2, R_x ≤ R_y and Q_y − P_x ≤ j. Let both sides of x and of y have at least j nodes. If J holds for (y, v) and for (x, last node of x), it holds for (w, v).*

*Proof.* First let t ≥ R_x. In y the node v has index at least 1, so the left end of y carries a demand. Take a labelling of y with v on t − R_x, the first node of y on a place d < Q_y − j ≤ P_x, and the last node as follows: if w asks "not on the last j places", ask the same of y; otherwise ask anything.
Then take a labelling of x with its last node on place P_x − 1 − d, that is at depth d, and the first node not on places 0, …, j − 1 if w asks that; otherwise ask anything. Put x outside and y inside (Kotzig's joining rule): places in x stay, places in y grow by the size of the part of x on the same side,
and the cut edge gets the missing sum. Now v is on t. Demands:
* first node "not on the first j": arranged in x. "Not on the last j": its place is less than the part of its side in x, and at least j places of that side belong to y.
* last node "not on the last j": arranged in y. "Not on the first j": its place is at least the part of its side in x, which is at least j.

If t < R_x, let t′ = |R| − 1 − t. Then t′ ≥ R_y ≥ R_x. Solve t′ with "first" and "last" exchanged in the demands and turn inside out. ∎

By reading the word backwards the same holds for v in x: if c ≥ i(v) + 2, c ≤ L − 2 (L letters), R_x ≥ R_y and P_x − Q_y ≤ j.

**Lemma (a cut exists).** *Let w be in W(β) with n ≥ 2·n₀ + 6 + 3β nodes, n₀ ≥ 3β + 6. For every v one of the two forms applies, and both pieces have at least n₀ nodes.*

*Proof.* Let D(c) = R_x − R_y. Each further letter moves 0 or 1 nodes of R over, so D grows by 0 or 2. Let c₀ be the last cut with D ≤ 0. Then D(c₀) ≥ −1 and 1 ≤ D(c₀ + 1) ≤ 2. In any stretch the two sides differ by at most β. So for a cut with D ≤ 0, Q_y − P_x ≤ |D| + β
(if P = R: Q_y ≤ R_y + β; if P ≠ R: Q_y = R_y and P_x ≥ R_x − β). For D ≥ 0 in the same way P_x − Q_y ≤ D + β.
* i(v) > c₀: cut at c₀, |D| ≤ 1.
* i(v) < c₀: cut at c₀ + 1 ≥ i(v) + 2, D ≤ 2.
* i(v) = c₀: cut at c₀ − 1; there −3 ≤ D ≤ 0.

So always ≤ β + 3 = j. Further |R| ≥ (n − β)/2, so R_x, R_y ≥ (|R| − 3)/2 and a piece has at least 2·(|R| − 3)/2 − β ≥ n/2 − 3 − 3β/2 ≥ n₀ nodes. A piece with n₀ nodes has sides of at least (n₀ − β)/2 ≥ j. The pieces are far from the ends, so c ≥ 2 and c ≤ L − 2. ∎

**Theorem.** *(β = 1) J holds for all words of W(1) with 17 or more nodes. (β = 2) J holds for all words of W(2) with 21 or more nodes. Every node of an evenly leafed caterpillar with 16 or more nodes is full.*

*Proof.* By the two lemmas, J for all sizes n₀, …, 2n₀ + 5 + 3β gives J for all sizes from n₀ on. That is 17 to 42 for β = 1 and 21 to 53 for β = 2; both ranges are computed below. Fullness at 16 to 20 nodes is in the table of §2. ∎ (Base by computer.)

**The base.**

| | β = 1, j = 4 | β = 2, j = 5 |
|---|---|---|
| exact lists | to 19 nodes | to 19 nodes |
| joining along one spine edge ([`closure3.cpp`](closure3.cpp)) | to 42; meets every demand at 17–19 and from 26 on | to 33; meets every demand from 30 on |
| what joining left open, by search ([`request.cpp`](request.cpp)) | 1,836 demands at 20–25 nodes, all found | 198,546 demands at 20–29 nodes, all found; 12 more, all at 20 nodes, are impossible |
| remaining sizes | — | 34 to 53: pairs without a usable cut (up to 46 nodes) from the table, all met; from 47 on every pair has a usable cut |
| labellings found by search, checked by a separate program ([`verify.py`](verify.py)) | 0 wrong | 0 wrong |
| second program, separate method for the sets ([`second.py`](second.py)): 17 to 37 nodes, 17,318 demands left to search | all found, 0 wrong; from 38 on [`cuts.py`](cuts.py) finds a usable cut for every word and node | referee A's own program: agrees on the whole base, 21 to 53 |

So both rest on two separate programs.

## 4. What it gives

* **Two caterpillars.** If b is a node of X, c a node of C, and both are full, both take depth 0. So by the joining rule X and C with the edge bc have an α-labelling. This holds for *any* two evenly leafed caterpillars with 16 or more nodes each and *any* edge between them.
* **With Theorem J** ([`notes/note_root_positions`](../../notes/note_root_positions/note.md)): if also near(C) ≤ far(X) ≤ far(C), b is full in the joined tree.
* **With Corollary V**: evenly leafed caterpillars hung by any nodes on one node v, in an order in which the i-th has more than t_i nodes on its root's side (t_i: how many nodes of the earlier ones lie on v's side), give a graceful labelling with v on 0.
* **How far joining two caterpillars reaches** (at most 3 edges per node, exact sets, [`reach.py`](reach.py), [table](tables/reach.txt)):

| nodes | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|
| trees that are no caterpillar | 84 | 189 | 425 | 937 | 2,088 |
| two caterpillars joined by an edge | 83 | 184 | 401 | 849 | 1,782 |
| of these with an α-labelling by joining | 82 | 184 | 397 | 845 | 1,772 |
| of these with a full node by Theorem J | 14 | 35 | 76 | 191 | 478 |

The share of trees that are two joined caterpillars falls with size. Three or more caterpillars joined at different nodes of the middle one need two nodes of it at chosen places.

## 5. Large sizes

[`construct.cpp`](construct.cpp) runs the step backwards: halve until at most 34 nodes, then search. Every labelling is checked from the definition ([output](tables/large.txt)).

| caterpillars | 100 nodes, 2 of each kind | 200 nodes, 3 of each | 500 nodes, 3 of each |
|---|---|---|---|
| W(1) | all nodes, all places (one of each mirror pair): 5,000 of 5,000 | 120 of 120 | 120 of 120 |
| W(2) | — | 120 of 120 | 120 of 120 |
| a leaf at each spine node with chance 1/2 | 5,016 of 5,016 | 120 of 120 | 120 of 120 |
| chance 0.2 | 5,059 of 5,059 | 120 of 120 | 120 of 120 |
| chance 0.05; 0.8 | — | 240 of 240 | 240 of 240 |

At 200 and 500 nodes: 40 random (node, place) pairs per caterpillar.

## 6. What stops the step for all caterpillars

* **Long bare stretches.** In a bare path the two ends are always at mirror places (q = m − 1 − p on m places), so J fails: there is no freedom. If v ends a bare tail of more than half the nodes, every cut in the tail asks for a depth one too large when v is to stand in the middle.
  With one leaf in the word this leaves pairs open at 24, 25, 28, 29, 32 nodes, with exact sets to 21 nodes ([table](tables/one_leaf.txt)); it looks endless.
* **A lead for the bare tails: pieces that interleave.** For the word 0 1 0…0 with v at the far end in the middle there are 4, 11, 164, 3,147 labellings at 8, 12, 16, 20 nodes. None comes from a nested cut inside the tail; 2, 2, 12, 92 come from cutting off the first node. But at 16 and 20 nodes 17 and 245 of them split
  inside the tail in a looser way: each piece still uses one solid block of lengths, while its nodes do *not* fill a solid block of places ([`tailcuts.py`](tailcuts.py), [table](tables/tailcuts.txt)). Moving one side of a piece s places in and the other s places out leaves all its lengths as they are. This wider joining rule is not worked out here; I would try it next.
* **Long leafed stretches.** 0 1…1 has v = last node in family B.
* **Surplus growing with size.** j would have to grow with n; J with a fixed j does not give that. §5 suggests that the statement is still true.
* **Conjecture** (evidence §2, §5): *from 16 nodes on, A and B are the only exceptions among caterpillars with at most 3 edges per node.*
* Wide nodes (more than one leaf at a spine node) were not looked at. The wide-node rule forbids more there.

**The brief's end conditions.** The exceptions stop at 15 nodes apart from A and B. The induction does ask for two nodes at once, but only for "not at the extreme places", and that closes.

## 7. Not checked

No Lean. Literature: two searches (hits: Rosa, Hrnčiar and Haviar for ends, Chung and Hwang, Luiz, Campos and Richter for place 0), no statement on every place of every node of a caterpillar. Guesses before each run: [`expected.md`](expected.md).

## 8. Commands

```sh
cd src/catpos; for p in closure closure3 request construct; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
out/closure 19 24 > tables/closure19.txt                                                    # 4 minutes, section 2
D0=20 DUMP=out/m1.txt DIST=1 out/closure3 19 42 2 3 1 4 > out/c1.txt; out/request 200000 200 < out/m1.txt > out/r1.txt; python3 verify.py 2 3 1 4 out/r1.txt 20
D0=20 DUMP=out/m2.txt DIST=1 out/closure3 19 33 2 3 2 5 > out/c2.txt; out/request 20000 400 < out/m2.txt > out/r2.txt; python3 verify.py 2 3 2 5 out/r2.txt 20       # 10 minutes
D0=34 DUMP=out/m3.txt N0=21 N3=53 DIST=1 out/closure3 19 33 2 3 2 5 > out/c3.txt            # about an hour
python3 second.py 2 3 1 4 17 37 out/s_miss.txt; out/request 20000 1000 < out/s_miss.txt > out/s_cert.txt; python3 verify.py 2 3 1 4 out/s_cert.txt 17; python3 cuts.py 2 3 1 4 17 38 42
python3 words.py rand 500 3 7 > out/w; out/construct out/w 40 1                             # section 5
```

The found labellings are in the scratch store: `catpos/cert_beta1.txt.gz`, `catpos/cert_beta2.txt.gz`. Logs of the base: [β = 1](tables/base_beta1.txt), [second program](tables/base_beta1_second.txt), [β = 2](tables/base_beta2.txt).
