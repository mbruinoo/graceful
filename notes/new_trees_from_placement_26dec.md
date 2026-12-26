# New graceful trees from the placement theorems (26 Dec 2026)

**Result: yes, the placement theorems give trees we could not find in print.** Take any caterpillar of the kind below and any graceful tree with up
to about two thirds as many nodes. Join **any** node of the one to **any** node of the other by an edge: the new tree is graceful. This
can be repeated, so whole rows of caterpillars, each hung by any node on any node of the one before, are graceful.
The joining rule is **Classical**; what is ours is that every node of the caterpillar can take the number the rule asks for.

![a tree of 40 nodes built by the rule, and its linear diagram](../figures/new_trees_join.png)

**Status.** Theorems 1 to 4: complete hand arguments from theorems marked **Proved** in README §42 and §43, one writer, not refereed. In this notebook's words they
are **Conjecture** until two readers have passed them. Literature: **not found in the sources of §5**, and the nearest title
(Lapierre and McGuinness 2015) could not be opened. A 2026 preprint claims every tree above some unstated size is graceful (§5); if it is right, what
remains ours is the explicit range from about 20 nodes on, and the α-labelling.

## 1. The statements

**Good caterpillar.** At least 16 nodes, at most 3 edges at every node. On the path of all nodes that are not leaves, mark the nodes with exactly two neighbours, the two ends
of that path aside. No three marked nodes follow each other, and, colouring the tree in two colours, one colour (the same for the whole tree) is never more than 2 marked nodes ahead of the
other in any stretch of the path. *From 14,000 nodes on the colour condition is not needed.*
(README §42: every node takes every place of its side in an α-labelling. One exception: if the tree has only one node with exactly two neighbours, that node takes only the even places. Call it the *odd node*; most good caterpillars have none.)

**Theorem 1 (one edge).** *Let A be a good caterpillar, x a node of A, not the odd node, and s the number of nodes of A with the colour of x. Let B be a tree with a graceful labelling in which the node y has a number
at distance at most s − 1 from the nearer end of 0, …, |B| − 1. Then A and B joined by the edge xy form a graceful tree.*

* *No condition on y:* this always holds if **|B| ≤ 2s**, and so if **|A| ≥ 3|B|/2 + 1**, since s ≥ (|A| − 1)/3.
* *With no hypothesis on B:* all trees with at most 35 nodes are graceful (Fang 2010, by computer). So **any tree with at most 35 nodes, joined by any edge to a good caterpillar with at least 54 nodes (not at its odd node), is graceful.**
* *α:* if B has an α-labelling and y's colour has at most s nodes in B, the new tree has an α-labelling.

**Theorem 2 (rows).** *Let T₀ be a graceful tree and A₁, …, A_k good caterpillars. Join A₁ to T₀ by an edge, then A₂ to A₁, then A₃ to A₂, and so on, each time between any two nodes (at the new caterpillar not the odd node). The tree is graceful if*
* *|T₀| ≤ 2s₁, with s₁ the number of nodes of A₁ with the colour of its joined node, and*
* *for each i ≥ 2, the node used in A_{i−1} has at most as many nodes of its colour in A_{i−1} as the node used in A_i has in A_i.*

*Simplest case:* good caterpillars with equally many nodes of both colours, sizes never decreasing, in a row, joined by any edges whatever. These trees even have α-labellings. The size of the tree built so far does not matter, only the last caterpillar. The rows are not lobsters in general, and have no bound on their
length, their number of leaves or their number of branch nodes.

**Theorem 3 (a caterpillar in the middle).** *Let A be a caterpillar with n ≥ 27 nodes, at most 3 edges per node, no three marked nodes in a row (no colour condition), and a marked node that is not next to an end of the path of non-leaves.
Let a and b be the ends of that path, each with exactly one leaf, and G the number of nodes with the colour of b. Join a to any node of any good caterpillar O. Join b to a node y of a graceful tree B whose number is at distance at most G + 2 − ⌊26n/100⌋ from the nearer end. The tree is graceful.*
Here O and B may both be much smaller than A, which Theorem 2 does not allow.

**Theorem 4 (lobsters, by an end of the spine).** *Theorem 1 holds with A a lobster and x an end of its spine, if: every spine node is bare, or has one leaf, or has one leg of 2 nodes; no three bare ones in a row; at least 25 nodes; and the spine without its first three and last three nodes is
neither all "leaf, leaf, …" nor strictly alternating "leg, bare, leg, …".* It also holds for caterpillars without the colour condition (18 or more nodes) when x is an end of the spine (Statement N), the one word 0 1 1 … 1 aside.

**Consequence.** If the Graceful Tree Conjecture is false, a smallest tree that is not graceful has no edge that cuts off a good caterpillar (at a node other than its odd node) with at least 3/5 of all nodes plus one. This is a small corner of all trees, not a route to all of them.

## 2. Proofs

**Joining rule (Classical: Kotzig 1973, Lemma 5; with B only graceful, Chen, Lu and Yeh 1997, Theorem 1).** Let A have an α-labelling with x among the low numbers 0, …, s − 1 and exactly d low numbers above x's. Let B, with b nodes, have a graceful labelling with b − 1 − d on y.
Raise the high numbers of A by b, raise B by s, add xy. *Numbers:* A keeps 0, …, s − 1, B takes s, …, s + b − 1, the rest of A follows. *Lengths:* B keeps 1, …, b − 1; every edge of A grows by b, to b + 1, …, b + |A| − 1; the new edge has (s + b − 1 − d) − (s − 1 − d) = b. ∎

**Theorem 1.** Let y have the number ℓ. Replacing every number by b − 1 minus it keeps B graceful, so we may take d = b − 1 − ℓ or d = ℓ, whichever is at most s − 1. A good caterpillar puts x on the place s − 1 − d of its side, with that side low (take the complement if it is high). Apply the rule.
If b ≤ 2s, the smaller of ℓ and b − 1 − ℓ is at most (b − 1)/2 < s. Each edge has one end of x's colour and a node has at most 3 edges, so |A| − 1 ≤ 3s. If |A| ≥ 3b/2 + 1 then 2s ≥ b.
*α:* turn B so that y is a high node. Then d is y's place counted from the outside of its own colour, at most s − 1, and the edge xy runs from low to high like all others. ∎

**Theorem 2.** Label step by step, each new caterpillar outside. After step i − 1 the nodes of A_{i−1} have the lowest numbers and the highest numbers, one colour at each end. So the node of A_{i−1} that is joined next, whose colour has s′ nodes there, is at distance at most s′ − 1 from an end, **however large the tree is**. As s′ ≤ s_i, Theorem 1 applies.
In the simplest case start with A₁ alone (T₀ empty); every step keeps the α-labelling. ∎

**Theorem 3.** By README §42 (first spine end on place 0, last spine end on every place q ≥ ⌊26n/100⌋ − 3) A has an α-labelling with a on place 0 of its side and b with d numbers of its side after it, for every d ≤ G − 1 − ⌊26n/100⌋ + 3. Nothing is excluded by parity, because the marked node not next to an end has no forced place.
Join b to B by the rule. Now a has the number 0 or the largest one. Join a to O by the rule with d = 0: every node of O can take the last place of its side (place 0, turned round), the odd node included. ∎

**Theorem 4.** By README §43.1 the last spine end takes place q together with the first on some place p ≤ 4 (p = 1, 2, 3 or 4, different from q, if q ≥ 1; any p ≥ 5 if q = 0). By Lemma 1 of the proof there no pair is excluded for these lobsters. So x takes every place, and the proof of Theorem 1 applies word for word: a spine node has at most 3 edges, so again |A| − 1 ≤ 3s. ∎

## 3. What was already possible, and what is gained

* **Gluing at 0** (Huang, Kotzig and Rosa 1982) needs y to have the number 0. In the picture y is the middle of the 6-node tree, the well-known node that can never have 0.
* **Rosa's zigzag** gives a caterpillar node two places at most, one the mirror of the other. The joining rule then works only when y happens to have a matching number. By [`zigzag_only.py`](../src/newtrees/zigzag_only.py) this luck occurs for 288 of the 576 ways to join the three pieces of the picture at inner spine nodes;
  not for the tree drawn. (My first choice of picture was one of the lucky ones; it was replaced.) So at small sizes many of our trees are within reach of the classical tools, with a search. What is new to us is the word *any*, at every size.
* **Paths instead of caterpillars.** That a long path may be joined by its *end* to any node y with the same kind of bound is Shan and Zhong 2026, Theorem 2. For *any* node of a path it follows at once from Cattell 2007 with the rule. Theorem 1 is the caterpillar form of this.
* **Combs** (one leaf at every spine node) and other good caterpillars with a perfect matching: partly within reach through contracting the matching (Broersma and Hoede 1999; `literature_inner_25dec.md` §2). The caterpillars in the picture have no perfect matching.

## 4. The example, and tests

The picture: a 6-node tree, a caterpillar of 16 nodes, one of 18, joined at inner nodes: **40 nodes**. A third caterpillar of 20 nodes gives **60 nodes** (labelling and edges printed by [`new_trees_join.py`](../src/figs/new_trees_join.py)).

| | 40 nodes | 60 nodes | so not covered by |
|---|---|---|---|
| leaves | 16 | 24 | at most 4 leaves |
| nodes on a longest path | 17 | 22 | diameter at most 5 (or 7) |
| farthest node from a longest path | 5 steps | 5 steps | caterpillars, lobsters |
| nodes with 3 or more edges | 12 | 19 | spiders |
| nodes missed by a largest matching | 6 | 8 | perfect and almost perfect matchings |
| zigzags alone fit the same joining edges | no | no | the classical join with Rosa's labelling, along these edges |

Both have more than 35 nodes, so Fang's computation does not cover them. A single tree of this size is easily labelled by a computer search; only the family is a statement.

**Tests** ([`join.py`](../src/newtrees/join.py), placements from the search [`place.cpp`](../src/newtrees/place.cpp), every result tested from the definition), random trees, seeds 1 to 5: Theorem 1: 1,338 trees of 17 to 56 nodes; Theorem 2: 1,340 trees of 37 to 245 nodes; Theorem 3: 1,340 trees of 45 to 97 nodes. For these three: 0 wrong, no placement missing; 2 draws hit the odd node and were skipped.
Rows with equal colours: 1,000 rows of 2 to 6 caterpillars, up to 164 nodes, all α-labellings. Theorem 4 (lobsters): 1,000 trees of 26 to 60 nodes; one placement (a lobster of 39 nodes) was missed at the standard search limit and found with a longer one. (Last two: function `rows_and_lobsters`, 250 at seeds 1 to 4.)
B was a random tree of at most 22 nodes with whatever graceful labelling the search returned. **Not tested by program:** the α-statement of Theorem 1 for a general B, Theorem 4 for caterpillars, and the case of 14,000 nodes.

```sh
cd src/newtrees && g++ -O2 -o place place.cpp && python3 join.py 300 1 && python3 zigzag_only.py      # about a minute
PLACE=$PWD/place python3 ../figs/new_trees_join.py                                                   # needs matplotlib, networkx
```

## 5. Literature (26 Dec 2026)

**Read for this question.** Gallian's survey, 29th edition: the section on trees (pp. 9–14) and the start of §3.1, from the text layer. Shan and Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295): statements and the proof of Theorem 2. First pages of Zhang, [hexagon 2612.06107](https://hexagonmath.org/2612.06107v1), Younso, [hexagon 2612.01789](https://hexagonmath.org/2612.01789v4), and Dagal and Hugo, [arXiv:2105.01514](https://arxiv.org/abs/2105.01514). The prior-work pages of Liu, [arXiv:2612.24069](https://arxiv.org/abs/2612.24069).
Our own notes on Kotzig 1973, Koh–Rogers–Tan, Chen–Lu–Yeh, Huang–Kotzig–Rosa, Barrientos and Minion 2016 to 2020, Luiz, and the lobster papers. About ten web searches.

| Source | What it gives | Against our statements |
|---|---|---|
| Kotzig 1973; Chen, Lu, Yeh 1997 | the joining rule, for nodes whose places match | our tool; no supply of places |
| Shan, Zhong 2026, Thm 2 | a path joined by its **end** to any node y, same kind of bound | nearest statement read; paths only, end only |
| Sethuraman, Murugan 2016 (survey p. 11) | a caterpillar T₀, then at each step a copy of **one** caterpillar at **every** node with 2 or more edges | different: copies, everywhere at once |
| Koh–Rogers–Tan; Stanton–Zarnke; Burzio–Ferrarese; Barrientos–Minion | copies of trees, or trees joined at nodes with extreme numbers | none lets the node be chosen |
| Survey, trees of diameter at most 5 (7 claimed), at most 4 leaves, spiders with at most 6 legs, lobsters with (almost) perfect matching, banana trees, firecrackers | classes | the example is in none of them |
| Zhang 2026 (preprint) | α-labelling when a tree has very few leaves for its size | our trees have at least about a quarter leaves |
| Younso 2026 (preprint, AI-developed, not checked by us) | every tree with at least n₀ nodes is graceful, n₀ not stated | would contain our large trees as graceful trees, without a bound and without α |

**Not opened, could change the verdict**, most dangerous first: Lapierre and McGuinness, *Constructing trees with graceful labelings using caterpillars*, JCMCC 94 (2015) 313–321 (a search summary only: it attaches trees to the nodes of a tree with a bipartite graceful labeling, extending Hrnčiar and Haviar's transfers);
Sethuraman and Murugan 2016 and Venkatesh and Balasubramanian 2018 (survey only); a Duke manuscript *Constructing graceful graphs by extending paths from graceful graphs* (search summary: a path extended from any node with number x, if long enough); Hossain and others 2014; Edwards and Howard's survey; Mavronicolas and Michael 2009 (abstract); Wu, aiXiv 2612.04431 (cited by Liu: pendant paths on any tree). Their hosts are blocked here.

## 6. For the helm

* Next step if wanted: referee A on §2 (one page), after someone opens Lapierre and McGuinness.
* The gain comes from "every node, every place". "Every node can get 0" alone gives only y on 0 or on the largest number.
* A wider supply theorem (more edges per node, or three bare spine nodes in a row) widens Theorems 1 and 2 with no new argument.
