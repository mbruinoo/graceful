# Where can the root of a branch stand?

> **Correction (23 Dec 2026).** Written before its referee reports ([`slots_A`](../../tools/meet/referee/slots_A.md), [`slots_B`](../../tools/meet/referee/slots_B.md)). The candidate of item 1 **Fails** at 19 nodes, `((()((()())(()())))(()((()())(()()))))`; it stands as a **Conjecture** "from some size on". The balance rule, Lemmas 2 and 3 and the wide-node rule are **Proved**; README §41. False below, and marked there: the remark on Rosa's parity condition.

**What was found.** A [branch](../../GLOSSARY.md#branch) has a [slot set](../../GLOSSARY.md#slot-set): the slots its root can take in a line with a gap under every arc. One simple count, the **balance rule**, says which slots are out of the question. For large branches without crowded nodes it seems to be nearly the whole truth.

![share of branches that reach all slots balance allows](../../figures/slots_fill.png)

1. **The surviving candidate (Conjecture, §3).** *Take a branch on 19 or more nodes with at most 3 edges at every node, the edge above the root counted. Its root reaches every slot that balance allows. The one exception is a bare tail on top of a smaller branch whose root cannot stand on slot 0: there exactly the two end slots are missing.* At 18 nodes 127,868 of 127,912 branches follow the balance rule exactly, 41 are such tails, and 3 are left over. At 16 nodes 34 were left over, at 17 nodes 10. **[Corrected 23 Dec 2026:** "19 or more nodes" **Fails** at 19 nodes; the Conjecture now says "from some size on". README §41.**]**
2. **Three small facts for all sizes** (**Proved**; refereed 23 Dec 2026 by [`slots_A`](../../tools/meet/referee/slots_A.md) and [`slots_B`](../../tools/meet/referee/slots_B.md), §2): the balance rule; a tail passes on "slot 0 or not"; a family with a growing crowd of leaves in which the root keeps only the two end slots for ever. So a limit on the edges at a node is needed.
3. **Marks cost little in large branches (§4).** Ask in addition that a given leaf [comes off alone](../../GLOSSARY.md#comes-off-alone): with at most 3 edges at a node, 98.1 % of the slots remain at 16 nodes. [Ready](../../GLOSSARY.md#ready) at a given inner node p: 99.4 % at 15 nodes, and no branch loses everything at 14 or 15 (Observation). There is an exact joining rule for the marks.
4. **Why some branches have no slot at all, and how to get one (§6).** A **wide node**, joined to all or nearly all nodes of the other side, can have only few neighbours that are not leaves (argued, all sizes). So a tree of diameter 4 has a line with a gap only if it is a caterpillar. But most "no slot at all" stops of the builder are not of this kind: the slots exist and the rules miss them. With those slots found by search, the builder of [`src/two`](../two/WRITEUP.md) makes more trees: at 100 nodes crowded ones go from 96.7 to 100 %, lobsters from 90 to 93.3 %.
5. **What does not work yet (§5).** The candidate is not carried by joining alone. A cut needs one more marked node than it gives back when the marked nodes stand close together. This is a precise gap, and it is open.

Status: 1 and 3 are search results. The number 19 in 1 is read off the trend: no size above 18 was searched completely. **[Corrected 23 Dec 2026:** 19, 20 and 21 nodes have been since; one exception at 19 besides the tails, none at 20 and 21 (README §41).**]** Nothing here proves the Graceful Tree Conjecture, and the literature risk in §8 is real.

## Words

| handle | plain meaning | small example |
|---|---|---|
| line, gap (throat) | a drawn graceful labelling; a place between two slots that every arc passes over | path 0–2–1, gap between 1 and 2 |
| side | the nodes left or right of the gap; all at even distance from each other | in 0–2–1: {0, 1} and {2} |
| place | how far a node is from the outer end of its own side, counted from 0. For the root this is its slot | in 0–2–1: node 0 has place 0, node 1 place 1, node 2 place 0 |
| S(B), f, g | slot set of B; f nodes on the root's side, g on the other; n = f + g | bare leg of 5: S = {0, 2}, f = 3 |
| full | S(B) is everything, 0 to f − 1 | bare leg of 4 |
| [balance](../../GLOSSARY.md#balance-rule) | §2, Lemma 1 | the picture there |
| tail | nodes above a branch, one after another, with nothing else on them; the root is the top one | b in the picture of Lemma 2 |
| wide node | a node joined to all nodes of the other side except k, with k small | the centre of a tree of diameter 4: k = 0 |
| stem | a branch whose root has two or more branches and cannot stand on slot 0; tails on it miss both ends | `((())(()))`, slot 1 only |
| crowd | many leaves on one node | w in the picture of Lemma 3 |
| at most D edges | every node of the branch has at most D edges, the edge above the root counted | D = 3: every node has at most two branches below |
| [marked slot set](../../GLOSSARY.md#marked-slot-set) | the slots that remain when y must come off alone, or when the line must be ready at p | §4 |
| glued | the line splits into an outer piece and an inner piece in its gap, each on 2 or more nodes | §5 |
| branch names | nested brackets, the root outermost; `*` is the marked node | `((())())`: root with a leg of 2 and a leaf |

## 1. Which slots: the exact tables

All rooted branches to 16 nodes, and to 18 nodes with at most 3 edges at a node ([`sets.cpp`](sets.cpp)). The program runs through every line with a gap. Such a line is a choice of one arc for each value 0, 1, …, n − 2 of (place + place), without a ring.

| nodes | branches | full | no slot | only the middle missing | S = balance |
|---|---|---|---|---|---|
| 8 | 115 | 58 | 9 | 14 | 71 |
| 12 | 4,766 | 3,051 | 285 | 360 | 3,090 |
| 14 | 32,973 | 25,049 | 1,089 | 1,666 | 25,116 |
| 16 | 235,381 | 203,312 (86 %) | 3,579 (1.5 %) | 6,508 | 203,427 |

* **The 285 with no slot.** "No slot" belongs to the tree and not to the root: some root has a slot exactly when the tree has a line with a gap. The 285 are 44 trees on 12 nodes with different roots. Number of such trees on 7 to 13 nodes: 1, 2, 5, 11, 22, 44, 82. The smallest is the spider with three legs of 2, which balance forbids. Of the 285 none is forbidden by balance, so another cause is at work: for more than half of these trees (25 of 44) it is the wide node of §6. The other 19 are not explained.
* **The 360 that miss only the middle.** Balance explains 6. A crowded node on the root's side, my first guess, is not more frequent among them (24 %) than among full branches (26 %). **No common cause found.** They thin out with size: with at most 3 edges at a node 63 at 13 nodes, 32 at 16, 8 at 17, 2 at 18 (balance cases not counted).
* **What decides is crowding.** At 16 nodes 1.4 % of the branches whose largest degree inside the branch is 3 are not full, 30 % at degree 6, 60 % at degree 9.
* **Bare paths, any root.** S = balance for all of them to 18 nodes, except two: the root next to an end on 6 nodes, and the middle of 9 (Observation).

**The joining rule as a lower bound.** Cut a branch of the root off and join it again, with exact sets for both parts. That gives the whole slot set for 1,164 of 4,766 branches at 12 nodes (24 %), and for 1,026 of the 2,924 whose root has two or more branches (35 %). A root with one branch gets at most two slots this way. So the cut must be allowed deeper in the branch (§5).

## 2. Three facts for all sizes (argued, not refereed)

**[Corrected 23 Dec 2026:** refereed since, no gap in the three lemmas; **Proved**, README §41.**]**

**Lemma 1 (balance).** *In a line with a gap, take every node that is not a leaf. Multiply (its number of edges − 1) by its distance from the middle of its own side, counted positive towards the gap. The sum is 0.*

![balance](../../figures/slots_balance.png)

*Why.* An arc between places i and j has length n − 1 − i − j. The lengths are 1 to n − 1, so i + j takes the values 0 to n − 2, once each. Their sum is (n − 1)(n − 2)/2. If every node stood in the middle of its side, each of the n − 1 arcs would give (f − 1)/2 + (g − 1)/2 = (n − 2)/2, the same total. So the sum of (edges) × (distance from the middle) is 0. On each side the plain distances also add up to 0, because the places are all used. Subtract them once: a node counts (edges − 1) times, and a leaf not at all. ∎

* It uses only the numbers of edges. Rosa's parity condition is contained in it: if every node has an odd number of edges, all factors are even. Divide by 2; then the sum can only be 0 when the number of odd terms is right, and that depends on the numbers of edges alone. **[Corrected 23 Dec 2026:** the first sentence is false as argued. Modulo 2 the identity is Theorem 1.1 of Brinkmann et al. 2012; Rosa's condition is for graphs in which every number of edges is even.**]**
* It explains the known gap of the bare leg on 5, 9, 13, … nodes. Both ends lie on the root's side and all other nodes have factor 1. The nodes of the root's side other than the two ends must add up to 0, so the ends do too. If the root is in the middle, the other end would have to be there as well.
* In small branches it explains little: 427 of 5,213 missing slots at 12 nodes.

**Lemma 2 (tails).** *Let b have one branch, with root c. Then b can stand on slot 0 exactly when c can. If c cannot, b misses slot 0 and the last slot, and so does every longer tail.*

![tails](../../figures/slots_tail.png)

*Why.* Let b be on 0. The longest arc joins the two outermost nodes, so it is b–c, and c is on the last slot (that is, outermost on its own side: place 0). Take b away: the rest is graceful, keeps its gap, and c is at its outer end. Backwards, put b in front. The last slot follows by turning the line inside out. ∎

**Lemma 3 (a crowd freezes the root).** *Let b have a leaf z and a node w. Let w carry L leaves and a node x with one leaf x′, L ≥ 1. Then b can stand on the first and the last slot of its side and nowhere else, for every L.*

![crowd](../../figures/slots_crowd.png)

*Why.* Here f = L + 2 and g = 3; w has L + 2 edges. Only b, x and w are not leaves. Balance: (L + 1) × (distance of w) = −(distances of b and x), and those two add up to at most L in size. The distance of w is −1, 0 or 1, so it is 0: w has place 1. It is joined to every node on the other side, which uses the sums 1 to L + 2. Left are the sums 0 and L + 3, for b–z and x–x′. Sum 0 means both nodes at the outer ends, sum L + 3 both beside the gap. So b has place 0 or f − 1. Both occur. ∎

For L ≥ 2 balance alone would allow more slots, so the family shows that balance is not enough when nodes may be crowded. Checked by full search for L ≤ 20 ([`crowd.py`](crowd.py)). Other small families freeze in the same way for L ≤ 10 (Observation, [`fam.py`](fam.py)); `((())(())(())` with L leaves on the root has no slot at all for L = 1 to 6, 8, 10.

## 3. The tournament

| candidate, one sentence | verdict |
|---|---|
| S = balance for every branch | **Fails**, 6 nodes: `((((())))())` misses slot 1. For all sizes: Lemma 3 |
| S is full from some size on when the edges at a node are limited | **Fails**: tails on `((())(()))` never get slot 0 (Lemma 2). |
| S = balance from some size on when the edges at a node are limited | **Fails**, same tails: the tail nodes make balance allow slot 0, and it stays missing |
| the joining rule at the root gives S | **Fails**, 4 nodes: `((()()))` has slots 0, 1, 2, the rule gives 0 and 2 |
| a root with two branches is full when all parts are and the sizes fit (Theorem J, with either branch cut off) | true (it is the joining rule), but reaches 202 of 3,111 at 13 nodes: **no use** |
| **H(D): for every D, from some size N(D) on, with at most D edges at a node, S = balance except for the two ends of tails** | **survives**; N(3) = 19 is a guess from the table below. **[Corrected 23 Dec 2026:** with N(3) = 19 it **Fails**; the form "some N(3)" survives, README §41**]** |

**H(3), size by size.** This is where the evidence is; for D of 4 or more it is only a trend. Exhaustive ([table](tables/fill.txt), [split](tables/deg3_settle.txt)):

| nodes | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|
| branches | 98 | 207 | 451 | 983 | 2,179 | 4,850 | 10,905 | 24,631 | 56,011 | 127,912 |
| not = balance | 34 | 51 | 76 | 92 | 134 | 123 | 95 | 75 | 51 | 44 |
| of these: one branch at the root, both ends missing | 4 | 4 | 13 | 17 | 27 | 31 | 36 | 41 | 41 | 41 |
| the rest | 30 | 47 | 63 | 75 | 107 | 92 | 59 | 34 | 10 | 3 |

* **The tails stop at 41 because the stems stop.** Roots with two branches that miss slot 0 although balance allows it: 32 in all, on 7 to 14 nodes ([list](tables/stems.json)), none on 15 to 18. The other 9 tails stand on stems that balance itself forbids slot 0. Such parity stems may turn up again at larger sizes.
* The 3 left at 18 nodes: `(((((()))())(((()))))((())))(()()))` and `((((((((()())))(((()())))))))(()()))` miss the middle; `((((()())(()()))((()())(()())))(()))` misses two others.
* **At most 4 edges:** the same direction, but later, and the end is not in sight yet. S = balance for 96.0 % at 16 nodes and 97.9 % at 17. The exceptions other than tails still grow in number, 4,362 to 5,857, while their share falls from 3.5 % to 1.8 %. Stems not explained by balance on 11 to 17 nodes: 58, 104, 156, 192, 231, 235, 243.
* **By search** ([`one.cpp`](one.cpp), [results](tables/search.txt)): all slots found for 300 of 300 random branches on 24 nodes and 120 of 120 on 30 nodes, with at most 3, 4 or 5 edges; 12 of 12 on 40 nodes with at most 3. At 50 nodes 2 of 5; there the search gets weak, and "not found" is not "missing". These random branches contain hardly any long tails.
* **The builder as a lower bound.** One pass of the slot rules of [`src/e2e`](../e2e/WRITEUP.md) is too weak to test H on 50, 100 or 300 nodes: at 100 nodes it reaches 81 % of the slots with at most 3 edges, but 28 % with 4 and 12 % with 5; at 300 nodes 13 %, 3 % and 0 % (tables for [50](tables/builder_50.txt), [100](tables/builder_100.txt), [300](tables/builder_300.txt)). It contradicts nothing and supports nothing there. Only caterpillars fill (100 % at 300 nodes, 4 trees).

**What the exceptions need.**
* *Tails on a stem* miss only the ends. Hung on v by Corollary V they are a problem only when the needed slot is 0 or the last one. So do not hang them first: any earlier branch of 2 or more nodes makes the needed slot at least 1. The bad case is a v all of whose branches are such tails.
* *Branches with no slot* cannot go in as one block before the last step. README §39 has the way out: another leaf of v goes in between, or [two branches together](../two/).
* *Crowds* need the leaves held back and put in at the end, as the builder does. H says nothing about them.

## 4. Marked sets

![a marked slot set](../../figures/slots_marked.png)

Two marks were computed exactly ([`marks.cpp`](marks.cpp)). **A:** the leaf y comes off alone. **B:** T′ keeps its gap and is ready at p. The last branch at v needs no gap, so for that step these sets are a lower bound.

| share of the slots of S that remain | 8 | 10 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|
| A, at most 3 edges | 84.1 | 80.7 | 86.0 | 90.3 | 93.5 | 96.4 | 98.1 |
| B, p not a leaf, at most 3 edges | 93.5 | 93.2 | 96.3 | 97.7 | 98.8 | 99.4 | |
| B, p a leaf, at most 3 edges | 81.1 | 82.1 | 89.3 | 92.9 | 95.8 | 98.0 | |
| A, all branches | 88.6 | 83.6 | 83.4 | | | | |

* Nothing left although S is not empty: A, 0.03 % at 16 nodes; B with p not a leaf, none at 14 and 15 nodes; before that only at 9, 11 and 13 nodes, 8, 8 and 15 cases (at most 3 edges, [`none.py`](none.py)).
* This is the same filling as in §3, two or three nodes later. It fits README §38: p a leaf is the harder case there too.

**Marked joining rule (argued).** *Let X have its root b on slot f(X) − 1 − d and C its root c on slot d. Join them. A leaf y comes off the joined line alone exactly when it comes off its own part alone and*
* *y in X: y does not stand between b and the gap of X;*
* *y in C: y does not stand on c's side outside c.*

*Why.* Give each arc its sum, place + place; a small sum is a long arc. "y comes off alone" means: an arc has a larger sum than the arc of y exactly when its end on y's side lies further in than y. In the joined line the arcs of X have the smallest sums, then comes b–c, then the arcs of C.
*y in X.* All of C lies further in than y and has larger sums, as it should. The arc b–c has a larger sum too, so its end on y's side must lie further in. If that end is c, it does. If it is b, then y must stand outside b.
*y in C.* All of X lies further out and has smaller sums, as it should. The arc b–c has a smaller sum too, so its end on y's side must lie further out. If that end is b, it does. If it is c, then y must stand between c and the gap. ∎

[`checkjoin.py`](checkjoin.py): 3,562 joined lines, 19,212 leaves tested in both directions, 0 wrong. It is the root form of the [cut rule of `src/skel`](../skel/WRITEUP.md). As a rule for sets one keeps two sets for each y: all slots, and those with y not between root and gap. For a root with two or more branches it gives the whole marked set in 143 of 167 cases at 8 nodes and 350 of 465 at 9; over all roots 164 of 262 and 400 of 727.

## 5. How far an induction gets

**Cuts exist.** For at most 3 edges, count the branches with a slot that *no* glued line reaches, wherever the cut is ([table](tables/glued.txt)):

| nodes | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| such branches | 197 | 355 | 486 | 545 | 572 | 425 | 254 |
| share | 20 % | 16 % | 10 % | 5.0 % | 2.3 % | 0.8 % | 0.2 % |

So for large branches gluing at a gap is enough for nearly every slot (Observation).

**What the outer piece must supply.** Cut the edge p–c. The outer piece A has b on slot t and p at depth d. The inner piece C has c on slot d. Then b keeps slot t. C needs its plain slot set, but A needs a *pair*: b on t and p at depth d.

**Pairs.** For two marked nodes b and q the step goes: cut an edge on the way from b to q. The outer piece holds b and p, the inner one c and q. **Two marks in, two marks out**, so the number of marks does not grow. But it only makes lines with b in the outer piece and q in the inner one (or the reverse). When both must stand in the same stretch, the cut has to be elsewhere and one piece carries three marks. That is where the induction stops.

The exact pairs show the same ([`pairs.cpp`](pairs.cpp), at most 3 edges, 14 nodes, [table](tables/pairs_deg3.txt)):

| steps from b to q | pairs reached, of those balance allows | b on slot 0 and q beside the gap, where balance allows it |
|---|---|---|
| 1 | 65 % | 10.6 % |
| 2 | 74 % | 33.6 % |
| 3 or more | 79 % | 71.0 % |

Pairs fill up as well (3 or more steps: 45 % at 9 nodes, 63 % at 12, 79 % at 14), but much later than one mark. Whether they reach the balance bound is open.

**Argued:** the three lemmas, the marked joining rule, and that a cut between the marks keeps their number. **Observed:** H(3) to 18 nodes, the filling of marked sets and pairs, the share of glued lines. **Missing:** H for all sizes; for that, a way to place two *neighbouring* nodes b and q, one outside and one beside the gap. It is the smallest statement I know that a cut cannot reach.

## 6. No slot at all: why, and what gives one back

**Lemma 4 (wide node; argued, all sizes, not refereed).** *Let c be a node, f the number of nodes on its side, k the number of nodes of the other side that are not joined to c, and h the number of neighbours of c that are not leaves. If the tree has a line with a gap, then h ≤ 2 + k + √(2k(f − 1)).*

![wide node](../../figures/slots_wide.png)

*Why, for k = 0.* Let c have place r. Its arcs use the sums r, r + 1, …, r + g − 1, one for each place on the other side. Left are the r sums below r and the f − 1 − r sums above. All other nodes of c's side are joined only to one neighbour of c, so each has one arc. A small sum can only come from a node with place below r. There are r of those, places 0 to r − 1, one arc each, and their sums must be 0 to r − 1, which already is the total of their own places. So all their arcs end at place 0 of the other side. In the same way all large sums end at the last place. So only two neighbours of c have a second arc. ∎

*For k > 0.* Now k more arcs of other nodes may use the sums that c leaves free in the middle. Say k₁ of them start at places below r and k₂ above, k₁ + k₂ ≤ k. The r arcs with small sums still start below r. A place below r without a small arc needs a middle arc, so the small arcs start at r − k₁ or more different places, and the total of those places is at least 0 + 1 + … + (r − k₁ − 1). The total of the sums is 0 + … + (r − 1). So at most k₁·r is left for the places at the other end. If h₁ different places other than 0 are used there, h₁(h₁ + 1)/2 ≤ k₁·r, so h₁ ≤ √(2k₁r). The same for the large sums, with h₂ ≤ √(2k₂(f − 1 − r)). Both together are at most √(2k(f − 1)). Add the two end places, and k for the middle arcs. ∎

**[Corrected 23 Dec 2026:** refereed since; **Proved**, README §41. The step "k more arcs may use the sums left free" was only asserted here; it is written out, with the case r < k₁, in the [note](../../notes/note_root_positions/note.md), Proposition 3.**]**

* **Diameter 4.** The centre has k = 0. So *a tree of diameter 4 has a line with a gap exactly when it is a caterpillar* (that caterpillars have one is Classical, Rosa 1967). I believe this is known, in the work of Huang, Kotzig and Rosa, but did not find the page. **[Corrected 23 Dec 2026:** **Classical**: stated by Rosa 1967 (Theorems 2, 3), proved in Huang–Kotzig–Rosa 1982, Theorem 4.1.**]** Checked: all 98 such trees on 7 to 13 nodes and 58 on 14 have none ([`diam4.py`](diam4.py)).
* **One leg longer.** A centre with p legs of 2 and one leg of 3 has k = 1. No line with a gap for any p ≥ 3: full search for p = 3 to 6, the same count done exactly for p = 5 and up to 13, the formula from p = 6 on ([`fam1.py`](fam1.py)). For p = 2 there is one.
* **How much it explains.** Trees without a line with a gap: 44 on 12 nodes, 147 on 14, 432 on 16. The rule, counted exactly, forbids 25, 59 and 124 of them, and never a tree that has one (all 32,494 trees on 7 to 16 nodes, [`wide.py`](wide.py)). The rest have diameter 5 or more and are **not explained**.

**What gives a slot back.** Let C be a branch without a slot, and q the node above it. The unit "q with C and some leaves or legs of its own" may have slots, and then C is no obstacle. Branches C for which the unit still has none ([`rescue.py`](rescue.py), exact):

| nodes of C | C without a slot | q alone | q + leaf | q + 3 leaves | q + leg of 2 | q + leaf + leg of 2 |
|---|---|---|---|---|---|---|
| 10 | 58 | 40 | 20 | 15 | 19 | 4 |
| 11 | 128 | 88 | 43 | 32 | 41 | 8 |
| 12 | 285 | 182 | 92 | 65 | 80 | 17 |

So one leaf at q helps two times in three, a leaf and a leg of 2 in 94 of 100. **Leaves at q never help** when C is a tree of diameter 4 hung by its centre with three or more branches: the unit is again of diameter 4 and no caterpillar (Lemma 4, any number of leaves). That is 25 of the 92 at 12 nodes ([`stay.py`](stay.py)).

**In the builder.** The builder reports "q, no slot at all" when its *rules* know no slot. I gave the ten smallest recorded cases ([`no_slot.txt`](../e2e/tables/no_slot.txt), 16 to 46 nodes) to the search: seven have slots, six of them all or all but two. The 16- and 18-node branches have none (known from [`src/e2e`](../e2e/WRITEUP.md)); one of 21 nodes stays open. [`supply.py`](supply.py) asks the search whenever the rules know no slot for a branch, or at most a third of its slots, and keeps the line found. Nothing else changes, and every finished tree is checked from the definition. Same random trees as in `src/two`, trees built in percent:

| kind | 100 nodes, `src/two` | no slot: search | at most a third: search | 200 nodes, `src/two` | no slot: search |
|---|---|---|---|---|---|
| caterpillar-like | 100 | 100 | 100 | 100 | 100 |
| crowded | 96.7 | 96.7 | **100** | 90 | **93.3** |
| no leaf next to a branch | 100 | 100 | 100 | 100 | 100 |
| legs only | 91.7 | 91.7 | 91.7 | 86.7 | 86.7 |
| lobsters | 90 | **93.3** | **93.3** | 70 | **76.7** |
| many of degree 2 | 96.7 | 96.7 | 96.7 | 96.7 | 96.7 |
| uniform | 96.7 | **98.3** | **98.3** | 96.7 | 96.7 |

60 trees per kind at 100 nodes, 30 at 200, so one tree is 1.7 or 3.3 percent. The step is a search and not a rule: it shows where the rules are too weak, it is no argument for all sizes. "q, no slot at all" goes from 6 trees to 2 at 100 nodes and from 9 to 7 at 200. The 200-node cases left are mostly branches of 76 to 183 nodes, above the search limit of 60. With the limit raised to 110 nodes and thin sets searched too, lobsters at 200 nodes reach 80 % and the other kinds stay as in the last column; 63 of 242 searches on branches without a known slot gave one. The builder stops on a clock, so a difference of one tree may be timing.

## 7. Expected and found

[`expected.md`](expected.md) was written run by run. Wrong guesses: that balance explains most small gaps (8 %); that the joining rule is exact for 60 % (24 %); that a mark costs a third of the slots for good (2 % at 16 nodes); that pairs fill only 3 or 4 nodes later than single slots (later than that).

A counterexample row saved to the scratch store with a wrong tree was followed by a corrected one; use the rows with a `note`.

## 8. Literature

Light search only (22 Dec 2026).
* **The main risk, not read:** Brinkmann, Crevals, Mélot, Rylands, Steffen, *α-labelings and the structure of trees with nonzero α-deficit*, [DMTCS 14 (2012)](https://dmtcs.episciences.org/569). By its abstract it covers all trees to 26 nodes and trees with at most 3 edges at a node to 36, and it generalises a criterion for having no line with a gap. That may well contain Lemma 1, the count of trees with no slot, and the "no slot" part of H. The site cannot be reached from here. **[Corrected 23 Dec 2026:** read (ledger row 184). It has Lemma 1 modulo 2 and the same counts of trees with no slot; the exact Lemma 1, the wide-node rule and slot sets are not in it.**]**
* The parity condition is Rosa's (1967). Slot sets are Kotzig's depth sets (1973), the gaps of bare legs Cattell's (2007), both as quoted in [referee B](../../tools/meet/referee/e2e_B.md).
* Slot sets of *all* rooted branches, H and the marked sets: nothing found, which after so light a search means little. Not a claim of novelty.

## 9. Commands

```sh
cd src/slots && mkdir -p out tables
for p in sets marks pairs one; do g++ -O3 -march=native -fopenmp -o out/$p $p.cpp; done
BAL=1 out/sets 1 13 > out/s13.txt; BAL=1 out/sets 14 16 > out/s16.txt; cat out/s13.txt out/s16.txt > out/all.txt      # 2 minutes
DEG=3 BAL=1 out/sets 14 16 > out/d3_16.txt; DEG=3 BAL=1 out/sets 17 17 > out/d3_17.txt; DEG=3 BAL=1 PC=2 out/sets 18 18 > out/d3_18.txt   # 7 minutes
./runs.sh; DEG=3 PC=2 out/sets 4 15 > out/c3_2.txt; PC=2 out/sets 4 13 > out/c99_2.txt
out/marks 3 12 > out/m12.txt; DEG=3 out/marks 3 16 > out/m3_16.txt; DEG=3 out/pairs 4 11 > out/p3_11.txt; DEG=3 out/pairs 12 14 > out/p3_14.txt
python3 table.py; python3 settle.py; python3 ends.py 4 out/s13.txt out/s16.txt; python3 why.py; python3 look.py out/s13.txt; python3 feat.py out/s16.txt 16; python3 rules.py
python3 mk.py out/m3_16.txt 3; python3 none.py; python3 pk.py out/p3_11.txt out/p3_14.txt; python3 cuts.py out/cut3_17.txt out/d3_18.txt
python3 check.py 8; python3 checkjoin.py; python3 onecheck.py; python3 crowd.py; python3 fam.py      # checks; check.py and checkjoin.py work from the definitions
python3 sample.py 24 100 300 40000 deg3 deg4 deg5; python3 big.py 100 8 2                              # big.py needs src/e2e/out/fill.so
python3 diam4.py 14; python3 wide.py 16; python3 fam1.py; python3 rescue.py; python3 stay.py            # section 6
python3 supply.py 100 60; python3 supply.py 200 30; python3 supply.py 100 60 thin=0.34; python3 supply.py 200 30 thin=0.34 max=110 tries=100                # needs the libraries of src/e2e and src/two
cd ../.. && python3 src/figs/slots_figs.py
```

Checks: the counts at 12 nodes agree with both referees of `src/e2e`; 199 plain and 739 marked sets were confirmed by trying all orders (to 8 nodes); `one.cpp` agrees with the tables on 9,483 slots. The full tables are in the scratch store under `slots/`.
