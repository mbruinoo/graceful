# Referee B: slot sets and the balance rule

Under review: [`src/slots/WRITEUP.md`](../../../src/slots/WRITEUP.md). 22 Dec 2026. Own code: [`work_slots_B/`](work_slots_B/).

## Verdicts

| item | verdict | literature |
|---|---|---|
| Lemma 1, balance rule | **NO GAP FOUND** | **Partly known.** The same count taken mod 2 is Theorem 1.1 of Brinkmann, Crevals, Mélot, Rylands, Steffen 2012. The exact form was not found (moderate search) |
| Remark under Lemma 1 on Rosa's parity condition | **FALSE as argued**: trees with every degree odd are never obstructed. Repair below | The right condition is the "parity property" of Brinkmann et al.; its main case is Huang, Kotzig, Rosa 1982 |
| Lemma 2, tails and slot 0 | **NO GAP FOUND** | Not found as a statement about any tree (moderate search). Paths are Classical (Rosa 1977) |
| Lemma 3, a crowd freezes the root | **NO GAP FOUND** | Not found (light search) |
| Marked joining rule (a leaf comes off alone) | **NO GAP FOUND** | Not found (light search). The unmarked rule is Classical (README §39) |
| Lemma 4, wide node (§6, added later) | **NO GAP FOUND** | Diameter 4: **Classical** (Huang, Kotzig, Rosa 1982). The bound for k > 0: not found (light search) |
| "Balance allows no slot" = parity property, at most 3 edges at a node | **Equivalent for all sizes**, by hand below (my argument, not refereed) | Not found |
| **Conjecture H(3), "from 19 nodes on"** | **FALSE at 19 nodes**, one branch. It holds for every branch on 20 nodes (676,157) and on 21 nodes (1,563,372) | The part about trees with no line is **known as a question**, with data to 36 nodes that agree. The part about roots and slots was not found |

**The counterexample.** The branch `((((()())(()()))())(((()())(()()))()))` has 19 nodes and at most 3 edges at every node. Its root has two
equal branches, so it is not a tail. Balance allows the root the slots 0, 2, 4, 6, 8, 10, 12. It reaches 0, 4, 6, 8, 12.
**Slots 2 and 10 are missing.** It is the only exception among the 293,547 branches on 19 nodes, apart from 41 tails.
Two unrelated programs agree: a full run through all 194,870,181 lines, and a constraint solver that reports slot 2 impossible.

**Repair.** Say "from 20 nodes on" and call it a guess. The branches that are neither tails nor S = balance number 34, 10, 3, 1, 0, 0 on
16 to 21 nodes. That trend supports the Conjecture, but the starting size was read off too early once already.

**The literature risk named in the write-up is real, and it is now mostly settled.** Brinkmann et al. ask, as Question 6.2, whether for trees with
at most 3 edges at a node and at least 15 nodes "no line with a gap" is the same as their parity property. Their data to 36 nodes say yes.
H(3) implies a yes from its starting size on. The converse fails: their question says nothing about where a given root can stand. So **H(3) is stronger than their question, their data
confirm its unrooted part to 36 nodes, and they neither confirm nor refute the rest.** The exact relation is in Part 3.

## Part 1. The proofs

Notation: f and g nodes on the two sides, n = f + g, places counted from the outer end. An arc between places i and j has length n − 1 − i − j.

### Lemma 1 (balance)

*In my own words.* The lengths are 1 to n − 1, so the sums i + j are 0 to n − 2, once each, total (n − 1)(n − 2)/2. Write i = (f − 1)/2 + x and
j = (g − 1)/2 + y, where x and y are the distances from the middle. Each arc contributes (n − 2)/2 + x + y. There are n − 1 arcs, so the
x's and y's, summed over arcs, give 0. A node with d arcs is counted d times: Σ d·x = 0 over all nodes. Each side uses every place once, so
Σ x = 0 on each side. Subtract: Σ (d − 1)·x = 0, and leaves drop out. ∎

* Checked on every line with a gap to 13 nodes, both roles of the sides: 129,875 lines, 0 wrong. This covers every alpha-labelling of every tree to 13 nodes.
* A second program works tree by tree with labels, to 9 nodes: 50,480 labelled lines, 0 wrong.
* One node, stars, paths and the root on either side are all included. For one node the sum is empty.

**The remark on parity is wrong.** The write-up says that if every degree is odd, the number of odd terms is forced, and that this is how
parity enters. If every degree is odd, each side has an odd number of nodes, because its degrees add up to n − 1, which is odd. Then all distances are
whole numbers and nothing is forced: which terms are odd depends on the places. None of the 6 such trees to 9 nodes is forbidden by balance.

*Repair.* The obstruction needs one side with all degrees odd and the other with all degrees even. Let the odd side have m nodes. Modulo 2, Σ d·(place)
is m(m − 1)/2 on that side and 0 on the other, whatever the places. This must agree with (n − 1)(n − 2)/2. In labels it reads: m(m − 1)/2 and n(n − 1)/2 must have
the same parity. Rosa's 1967 parity condition is about graphs with all degrees even, so it is the wrong name here.

**Balance says more than parity.** For all trees to 14 nodes I compared "balance has no solution at all" with the parity property. They agree to 10 nodes.
The first difference is on 11 nodes: the spider with five legs of 2. Its centre has factor 4 and nothing on its side can offset it, so it would have to
stand in the middle of a side of 6. At 13 nodes 7 more branches differ. With at most 3 edges at a node the two conditions are the **same**: by hand in Part 3,
and by machine for all degree data on 3 to 35 nodes ([`degdata.py`](work_slots_B/degdata.py)).

### Lemma 2 (tails)

*In my own words.* Let b have the single neighbour c, and n ≥ 2. If b has place 0, the arc with sum 0 joins the two nodes at place 0, so it is b–c and c is outermost on the
other side. Remove b: its side moves up by one place, every other sum falls by 1, and the sums are 0 to n − 3 again. The gap stays, and c still has place 0.
Backwards, put b in front of its side. For the last slot, replace each place by its mirror image on both sides: a sum s becomes n − 2 − s.
So every slot set is symmetric, and slot 0 is missing exactly when the last slot is. Longer tails follow by repeating the step. ∎

* When c is a single node, b and c are both at place 0 and the statement holds.
* Checked on 20,299 branches to 13 nodes, 0 wrong. All slot sets to 14 nodes are symmetric.

### Lemma 3 (crowd)

*In my own words.* The side of b holds b, x and the L leaves, so f = L + 2. The other side holds z, w and x′. The three nodes that are not leaves have factors
1 (b), 1 (x) and L + 1 (w). Two different places on a side of L + 2 have distances that add up to at most L in size. The distance of w is −1, 0 or 1, so
(L + 1)·|distance of w| ≤ L forces 0. Then w has place 1 and uses the sums 1 to L + 2. The sums 0 and L + 3 remain for b–z and x–x′. Each of
these sums can be made in only one way, so b has place 0 or f − 1. Both occur. ∎

* Full slot sets for L = 1 to 7 agree.
* For L = 1 balance already gives {0, 2}. The write-up claims a difference from balance only for L ≥ 2, which is right.

### Marked joining rule

*In my own words.* In the joined line the arcs of X keep their sums 0 to n(X) − 2, the arc b–c gets n(X) − 1, and the arcs of C get n(X) plus their old sums. The leaf y comes
off alone exactly when every other arc has its end on y's side further in than y if its sum is larger, and further out if its sum is smaller.
If y is in X, all of C is further in and has larger sums, as needed. The arc b–c has a larger sum, so its end on y's side must be further in. This holds for c. It
fails for b exactly when y stands between b and the gap of X. If y is in C the picture is reversed: the end b is always further out, and c is further out exactly when y is on the
gap side of c. ∎

* Checked with labels only, by deleting the leaf and testing gracefulness: 20,490 joined lines to 10 nodes, 134,652 leaves, 0 wrong.
* X or C may be a single node. Then b or c is itself a leaf of the joined line, and the rule still holds if "comes off its own part alone" is read as true.
* **Wording.** Point 3 of the summary says there is an exact joining rule "for the marks". It is given only for mark A (a leaf comes off alone). For mark B
  (ready at p) there is none. Say "for the first mark".

### The Conjecture

My program ([`slotsets.cpp`](work_slots_B/slotsets.cpp)) reproduces the write-up's tables wherever I compared them: all branches to 14 nodes, and at most
3 edges on 9 to 18 nodes (full, no slot, S = balance, tails, rest). Beyond them:

| nodes | branches | lines | S = balance | tails, both ends missing | rest |
|---|---|---|---|---|---|
| 17 | 56,011 | 7,155,212 | 55,960 | 41 | 10 |
| 18 | 127,912 | 50,744,092 | 127,868 | 41 | 3 |
| **19** | 293,547 | 194,870,181 | 293,505 | 41 | **1** |
| **20** | 676,157 | 1,495,232,301 | 676,116 | 41 | **0** |
| **21** | 1,563,372 | 366,425,757 (a 4 % sample) | 1,563,331 | 41 | **0** |

The row for 21 is exact too. The sampled lines found most slots, and the solver settled each of the 1,780 slots still open (up to inside-out): 1,739 are
reached, 41 are impossible, the end slots of the 41 tails ([`finish.py`](work_slots_B/finish.py)). The same two steps at 19 nodes give the full run's answer.

* **Why the 19-node branch?** All six nodes on the far side have 3 edges, so the 18 sums must split into six triples, one per node. That is rigid. I followed this shape
  upwards: all 208 branches on 22 nodes in which every node at odd depth has exactly 3 edges have S = balance. The sister shape, 2 edges at every node at odd
  depth, gives only tails on 17, 19 and 21 nodes.
* **Harder samples** ([`adv.py`](work_slots_B/adv.py)): 68 branches on 23, 25 and 27 nodes whose root has two equal branches, and 29 of the rigid shape on 25 and 28 nodes. All 732 slots tested that balance
  allows were found (one of each mirror pair). The same script finds the 19-node exception.
* **Not checked:** limits of 4 or more edges, the pairs, the shares in §4 and §5 and the builder tables were not re-run.

## Part 2. Literature

**Strength: moderate.** About 20 web searches. I read the relevant parts of Gallian's survey DS6 (2023 and 2026 editions) and Superdock
([arXiv:1403.1564](https://arxiv.org/abs/1403.1564)), and searched three more arXiv papers for the key words.
**I could not open the central paper myself**: this environment blocks its hosts. What I say about it comes from text excerpts returned by the search tool for its PDF,
and from Gallian's summary. The two agree on the parity theorem and on the ranges of the search; Question 6.2 rested on the excerpts alone.
Since then the author obtained the [paper](https://dmtcs.episciences.org/569) and a helper read it ([ledger row 184](../FINDINGS.md)). That reading agrees with the excerpts on Theorem 1.1, the ranges and
Question 6.2.1, and it finds no integer balance rule, no wide-node rule and no slot sets there.

### Balance rule: partly known

* **Brinkmann et al. 2012, Theorem 1.1** (also in [Gallian](https://www.combinatorics.org/ojs/index.php/eljc/article/viewFile/DS6/pdf)): in a tree with an alpha-labelling the edge
  parity equals the vertex parity. Vertex parity is the sum of (degree × label) mod 2. This is Lemma 1 read mod 2, by the same double count.
* Their **parity property**: within each side all degrees have the same parity, and the two parities of the theorem differ. Such trees have no alpha-labelling. They credit one case to
  **Huang, Kotzig, Rosa 1982**: take a tree on 4k nodes with every degree odd and put a node on every edge (Superdock, Theorem 2.76). It is the first example, the spider with three legs of 2, and its relatives.
* **S.-L. Wu**, *A necessary condition for the existence of an α-labeling* (preprint, cited by Gallian): the gcd of all degrees and the number q of edges divides q(q − 1)/2. This too is a divisibility condition on
  the degrees and the number of edges. For trees it is empty, because leaves have degree 1.
* Huang, Kotzig, Rosa also treat the subdivided double star (Superdock, Theorem 2.75: alpha-labelling exactly when the two branch numbers differ by at most 1). Balance explains part of it. Whether they used the exact
  sum I could not see.
* **The exact identity, with factors (degree − 1) and distances from the middle, was not found.** It is one line away from the printed proof. Cite Brinkmann et al. and do not present it as more than a sharpening.

### Slot-0 statement: not found in general

* For paths: every node can take label 0 in an alpha-labelling except the middle of the path on 5 nodes (Rosa 1977, as Theorem 2.7 in Superdock).
* The step "remove the node labelled 0 when it is a leaf" is standard. The statement for any tree was not found. Unopened places where it could be: Kotzig 1973, and Chen, Lu, Yeh 1997.

### The Conjecture: unrooted part known as an open question, rooted part not found

What Brinkmann et al. have (excerpts):

* All trees to 26 nodes; at most 3 edges at a node to 36 nodes; at most 4 to 32; at most 5 to 31.
* **Conjecture 6.1(2):** trees of maximum degree 3 or 4 miss at most one edge length.
* **Question 6.2:** for maximum degree 3 and at least 15 nodes, or maximum degree 4 and at least 26 nodes, is the parity property equivalent to having no alpha-labelling?
* Their remark: the known trees of maximum degree 3 with at least 15 nodes and no alpha-labelling are exactly those with the parity property. They occur on 15, 23 and 31 nodes.
* Table 1 (row 184): 1, 1, 1, 2, 1, 1, 2, 6 such trees on 7, 8, 9, 10, 12, 15, 23, 31 nodes, none on other sizes to 36. My own runs give the same numbers to 16 nodes, and none on 17 to 21.

Compared with H(3):

| | their Question 6.2 | H(3) here |
|---|---|---|
| speaks about | does the tree have any line with a gap? | which slots does each root (with at most 2 branches) reach? |
| obstruction | parity property | balance, and slot 0 for tails |
| starts at | 15 nodes | 19 nodes in the write-up; 20 is the first size not refuted |
| exhaustive data | 36 nodes | 21 nodes (this report) |

* **H(3) from size N on implies a yes to their question for maximum degree 3 from size N on.** Proof in Part 3.
* **The converse does not follow.** A yes says only that a tree has some line. The 19-node branch shows the difference: its tree has lines, and still two slots are missing.
* **Their data** agree with H(3) in its unrooted part to 36 nodes. My runs agree with theirs: trees with no line on 7, 8, 9, 10, 12 and 15 nodes, no such tree on 11, 13, 14 and 16 to 21.
* The **tails** have no counterpart in what I could read. They concern one slot of one root, which their count does not record.
* For at most 4 edges their question starts at 26 nodes, so exceptions are to be expected up to about there. This fits the write-up's remark that the end is not in sight at 17 nodes.

### Paths, and the suspected slip about 9 nodes

Two exact programs agree: the middle of the 9-node path reaches slots 0, 2, 4 and **misses 1 and 3**. Balance allows all five. The write-up is right.

Cattell 2007 (publisher's abstract page, as excerpted) lists these exceptions for alpha-labellings: an end of a path of length 4s (labels s, 3s); the middle of the 5-node path (0, 4); the node next to an end of
the 6-node path (1, 4). **The middle of the 9-node path is not in that list.** Either the excerpt is incomplete or the printed list misses a case; I could not open the paper to tell. The version in
Superdock (Theorem 2.8) also mixes conventions: its P4 and P4k count edges, but its P6 must count nodes, since on 7 nodes nothing is missing. It gives only slot 0 for the middle of the 5-node path, where the last
slot is missing too. Do not quote either list without a check.

### Others

* **Rosa, Širáň 1995** (the title ends in "gracesize", not "gap"): trees with n edges keep at least 5(n + 1)/7 lengths. Abstract level only. No slot statement seen.
* **Brankovic, Murch, Pond, Rosa 2005:** Conjecture that every tree of maximum degree 3 with a perfect matching has an alpha-labelling; checked below 30 nodes. H(3) implies it from its starting size on, as far as
  the parity property goes: a tree with that property has one side of nodes of degree 2 only, f = g + 1, and so no perfect matching.
* **Bonnington, Širáň 1999:** at least 5n/6 lengths for maximum degree 3 and at least 12 nodes. No slot statement seen.
* **Shiue, Lu 2012**, *Trees which admit no α-labelings*: spiders with k equal legs of q edges have none when k > 4(q − 1), by matrices. Abstract only. This is close to the "no common cause found" of §1 and worth reading.
* **Kotzig 1973:** depth sets (Superdock, Definition 2.6). As quoted, no result for all roots of all trees.

**Could not open:** Brinkmann et al. 2012 (DMTCS, HAL and slides; excerpts only), Rosa 1967 and 1977, Kotzig 1973, Huang–Kotzig–Rosa 1982, Rosa–Širáň 1995, Bonnington–Širáň 1999, Brankovic et al. 2005, Cattell 2007 (excerpts
only), Shiue–Lu 2012, Wu's preprint, Chen–Lu–Yeh 1997.

## Part 3. Added on request: the wide node, and the exact relation to Question 6.2.1

### Lemma 4 (wide node): NO GAP FOUND

*In my own words.* Let c have place r. Its g − k arcs use sums between r and r + g − 1. Three groups are left: the r sums below r (small), the f − 1 − r sums above r + g − 1 (large),
and k sums in between (middle). They belong to the other f − 1 nodes on c's side, and each of these has at least one arc.

* A small sum starts at a place below r. If k₁ middle arcs start below r, at least r − k₁ places there carry a small arc. The r small sums total r(r − 1)/2, and their starting places
  total at least (r − k₁)(r − k₁ − 1)/2. The far ends therefore total at most k₁r − k₁(k₁ + 1)/2, which is at most k₁r. If r is less than k₁ the bound k₁r holds trivially.
* If the far ends use h₁ different places other than 0, then h₁(h₁ + 1)/2 ≤ k₁r, so h₁ ≤ √(2k₁r). Turned inside out, the large sums give h₂ ≤ √(2k₂(f − 1 − r)).
* By Cauchy–Schwarz, h₁ + h₂ ≤ √(2(k₁ + k₂)(f − 1)) = √(2k(f − 1)).
* A neighbour of c that is not a leaf is the far end of a small, a large or a middle arc: at most 2 + h₁ + h₂ + k of them. ∎

For k = 0 this gives h ≤ 2. The write-up's step "both together are at most √(2k(f − 1))" is right, but should name Cauchy–Schwarz.

**Checks** ([`wide.py`](work_slots_B/wide.py)): every node of all 5,442 trees on 5 to 14 nodes, never wrong. The formula forbids 25, 40 and 58 of the 44, 82 and 147 trees with no line on 12, 13 and 14 nodes.
The write-up's 59 at 14 nodes is for its exact count, which is a little stronger than the formula; both can be right. All 281 trees of diameter 4 to 14 nodes: a line exactly for the caterpillars.
Legs of 2 and one leg of 3 at a centre: no line for 3, 4 and 5 legs of 2, a line for 2 (solver). From 6 legs on the formula decides.

**Diameter 4 is Classical.** Huang, Kotzig, Rosa 1982: a tree of diameter 4 is a caterpillar or has no bipartite graceful labelling. It is quoted as Theorem 1-16 in
[Van Bussel's thesis](https://utoronto.scholaris.ca/bitstreams/e11c2e3d-505e-456e-8ea4-9ff766756f1a/download) (seen as a search excerpt). A special case, credited to Rosa 1967, is Theorem 2.77 in
[Superdock](https://arxiv.org/abs/1403.1564). Caterpillars: Rosa 1967. Replace "I believe this is known" by this citation. The bound with k > 0 was not found (two searches; row 184 says it is not in Brinkmann et al.).
Shiue–Lu 2012, on trees of diameter at most six, is the most likely place and is unread.

### (a) At most 3 edges at a node: balance has no solution exactly when the tree has the parity property

By hand, for all sizes. Let one side have f places and a₁, a₂, a₃ nodes with 1, 2, 3 edges; let the other have g places and b₁, b₂, b₃. Counting edges on each side gives a₂ + 2a₃ = g − 1 and b₂ + 2b₃ = f − 1.
The value of a side is the sum of (edges − 1) × distance from the middle. Balance asks for two values that add up to 0. Mirroring a side changes the sign of its value.
Call a side **E** if all its nodes have 2 edges, **O** if all have 1 or 3, **M** if both kinds occur.

* **E** has the value 0 only.
* **O** has the values 2·(sum of the distances of a₃ places). Moving one node by one step changes that by 2, so all steps between the extremes occur. The value 0 occurs when a₃(f − 1) is even; otherwise 1 and −1 occur.
* **M, f odd.** Values 1 and −1 always occur. The value 0 occurs unless a₁ = a₃ = 1. *Why:* if only one of a₁, a₂, a₃ is odd, put one such node in the middle and the rest in mirror pairs: value 0. Then swap a node with 2 edges
  and a neighbour of the other kind: value 1 or −1. If all three are odd, put one of each kind on the three middle places with the leaf in the middle: value 2 − 1 = 1; the rest in mirror pairs. For 0, if a₁ ≥ 3: a 3-edge node at 1, a 2-edge node at −2, leaves at −1, 0, 2.
  If a₃ ≥ 3: a leaf at 1, the 2-edge node at −2, 3-edge nodes at −1, 0, 2.
* **M, f even, a₂ even.** Values 1 and −1 occur: all in mirror pairs, then one swap; or, if a₁ and a₃ are odd, a 3-edge node and a leaf on the two middle places.
* **M, f even, a₂ odd.** Values 1/2 and −1/2 occur: put a 2-edge node beside the middle, and a leaf or a 3-edge node, whichever is odd in number, opposite.

Now the pairs:

* **E + E** cannot happen, since a tree has leaves.
* **O + O:** all degrees are odd, so f and g have the parity of n − 1. Then n is even and f, g are odd. Both sides reach 0.
* **M + M:** f, g both odd, or one odd and one even: a₂ or b₂ is even where the even side needs it (from the edge counts), so both sides reach 1 and −1. Both even: a₂ and b₂ are odd, both reach 1/2 and −1/2.
* **O + M:** let g be the O side. Then 2b₃ = f − 1, so f is odd. If O reaches only odd values, use 1 and −1. If O reaches 0, M does too, unless a₁ = a₃ = 1. In that case M's value is the distance from its leaf to its 3-edge node, so 2 occurs, and O reaches −2
  because g = f + 1 and 1 ≤ b₃ < g.
* **E + M:** let g be the E side. Then f = g + 1 and a₁ = a₃ + 2. M reaches 0. For f odd this is the case above, since a₁ is not 1. For f even a₂ is even: mirror pairs, or, if a₁ and a₃ are odd (so a₁ ≥ 3), a 3-edge node at 1/2, 2-edge nodes at 3/2 and −5/2, leaves at −1/2, −3/2, 5/2.
* **E + O:** let g be the E side. Then f = g + 1 and 2a₃ = f − 2, so f is even. The value 0 occurs exactly when a₃ is even, that is, when f is not divisible by 4.

So balance fails only for E + O with f divisible by 4. The parity property needs one odd and one even side, and E is the only even side when there are at most 3 edges. With n = 2f − 1 its parities f(f − 1)/2 and n(n − 1)/2 differ exactly when f is divisible by 4. The two conditions are the same. ∎

These are the trees with 4j nodes of 1 or 3 edges and a node put on every edge; they have 8j − 1 nodes. *Checks:* the statements about O, and about M except the zeros for f even, for all 2,299 sides with f ≤ 22 ([`parity3.py`](work_slots_B/parity3.py)); the equivalence itself for all degree data to 35 nodes; on the
tables, balance forbids every slot only at 7 and 15 nodes among the sizes to 21. **With 4 or more edges at a node it fails**: the spider with five legs of 2.

### (b) The corrected Conjecture and Question 6.2.1

*Corrected Conjecture, H(3) from N on:* for every tree on n ≥ N nodes with at most 3 edges at a node and every root with at most 2 edges, the root reaches every slot balance allows, except the two end slots when the root is the top of a tail whose stem cannot stand on slot 0.

* **It implies a yes to Question 6.2.1 for all n ≥ N.** The parity property always excludes a line (their theorem). For the other direction take a tree without it. By (a) balance has a solution. If some node has 2 edges, take it as the root; it is not the top of a tail, so it reaches the slot it has in that solution.
  If no node has 2 edges, there are n/2 + 1 leaves, more than 4 once n ≥ 8, so in the balance solution some leaf is on no end slot. Take it as the root: its slot is not one of the two exceptions. Either way the tree has a line. ∎
* **If H(3) were proved from some N ≤ 22, it would settle their question from 15 nodes on**, because the sizes 15 to 21 are done by search (theirs to 36, mine to 21).
* **A yes to their question does not imply H(3).** It gives each tree at least one line, so each root at least one slot. H(3) asks for every slot.
* **What their data say:** they confirm that consequence of H(3) for every size to 36. They do not test which slots a root reaches.
* Our 19-node branch is no counterexample to their question: its tree has lines.

## What to change in the write-up

1. Conjecture: "19" becomes "20", with the 19-node counterexample recorded and the results for 20 and 21 nodes added. CLAUDE.md asks for **Fails** on the old wording.
2. Replace the first bullet under Lemma 1 by the repair above; credit Brinkmann et al. 2012 and Huang–Kotzig–Rosa 1982, not Rosa 1967.
3. Literature section (now §8): state Question 6.2 and the 36-node data, and say that the "no slot" part of H(3) is theirs.
4. Summary point 3: the joining rule is for the first mark only.
5. §6: cite Huang–Kotzig–Rosa 1982 for diameter 4, and name Cauchy–Schwarz in Lemma 4.

## Commands

```sh
cd tools/meet/referee/work_slots_B && mkdir -p /tmp/sl
g++ -O3 -march=native -fopenmp -o /tmp/sl/slotsets slotsets.cpp
for n in $(seq 1 14); do /tmp/sl/slotsets $n 99 d > /tmp/sl/all_$n.txt; done          # seconds
for n in 17 18 19; do /tmp/sl/slotsets $n 3; done                                      # under 2 minutes; prints the exceptions
SAMPLE=4 /tmp/sl/slotsets 21 3 > /tmp/sl/s21.txt; python3 finish.py /tmp/sl/s21.txt      # 21 nodes, about 5 minutes; needs ortools
/tmp/sl/slotsets 20 3                                                                  # under 10 minutes on 4 cores
FAM=3 /tmp/sl/slotsets 22 3; FAM=2 /tmp/sl/slotsets 21 3
python3 balance_lines.py 1 13; python3 check.py /tmp/sl 9                              # needs networkx
python3 solve.py '((((()())(()()))())(((()())(()()))()))' 0 1 2 3 4 5 6                # needs ortools
python3 wide.py /tmp/sl; python3 parity3.py 22      # wide.py also needs slotsets 15 3 d and 16 3 d saved as d3_15.txt, d3_16.txt
python3 degdata.py 3 35; python3 adv.py twin 19 1 30; python3 adv.py fam 25 4 80
```
