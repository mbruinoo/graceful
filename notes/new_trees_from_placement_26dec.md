# New graceful trees from the placement theorems (26 Dec 2026)

**Result: yes, the placement theorems give trees we could not find in print.** Take any caterpillar of the kind below and any graceful tree with up
to about two thirds as many nodes. Join **any** node of the one to **any** node of the other by an edge: the new tree is graceful. This
can be repeated, so whole rows of caterpillars, each hung by any node on any node of the one before, are graceful.
The joining rule is **Classical**; what is ours is that every node of the caterpillar can take the number the rule asks for.

![a tree of 40 nodes built by the rule, and its linear diagram](../figures/new_trees_join.png)

**Status.** Theorems 1 to 4: complete hand arguments from theorems marked **Proved** in README §42 and §43, one writer, not refereed. In this notebook's words they
are **Conjecture** until two readers have passed them. Literature: **not found in the sources of §5**. The nearest title,
Lapierre and McGuinness 2015, has now been read in full (§7): it contains none of the four theorems, and none of the trees it labels outright is one of ours. Barrientos and Minion 2019 (§8) and Broersma and Hoede 1999 (§9)
contain none of the theorems either, but some single trees are in common; and the second paper widens Theorem 1 (**Theorem 5**, §9). A 2026 preprint claims every tree above some unstated size is graceful (§5); if it is right, what
remains ours is the explicit range from about 20 nodes on, and the α-labelling.

**Clean version:** [`proofs/new_trees_B_26dec.md`](proofs/new_trees_B_26dec.md) (reader B) replaces §§1, 2 and the hand part of §7, with stronger Theorems 2, 3 and 4.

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

*Simplest case:* good caterpillars with equally many nodes of both colours, sizes never decreasing, in a row, joined by any edges whatever (no odd node can occur here: a caterpillar of this kind with only one node with exactly two neighbours has an odd number of nodes). These trees even have α-labellings. The size of the tree built so far does not matter, only the last caterpillar. The rows are not lobsters in general, and have no bound on their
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
* **Rosa's zigzag** gives a caterpillar node two places at most, one the mirror of the other. The joining rule then works only when y happens to have a matching number. By [`zigzag_only.py`](../src/newtrees/zigzag_only.py) with this cut into three pieces, this luck occurs for 288 of the 576 ways to join the three pieces of the picture at inner spine nodes;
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
| Lapierre, McGuinness 2015, all 9 pages | trees glued on at **every** node of an α-labelled tree (Thm 1.2), or at every inner node of a caterpillar (Thm 3.1), an even number of edges at each node but one | contains none of Theorems 1 to 4; no tree in common where their paper gives a labelling outright (§7) |
| Barrientos, Minion 2019, all pages (AI transcription) | chains of α-trees glued where a labelling happens to have its 0 and its gap (Thm 3.1); two copies joined by a path; four trees at a new node | overlaps Theorem 2 in single trees, never "any node" (§8) |
| Broersma, Hoede 1999, all 10 pages | trees with a perfect matching, by contracting the matching | covers part of Theorem 1 when both trees have a perfect matching (§9) |
| Sethuraman, Murugan 2016 (survey p. 11) | a caterpillar T₀, then at each step a copy of **one** caterpillar at **every** node with 2 or more edges | different: copies, everywhere at once |
| Koh–Rogers–Tan; Stanton–Zarnke; Burzio–Ferrarese; Barrientos–Minion | copies of trees, or trees joined at nodes with extreme numbers | none lets the node be chosen |
| Survey, trees of diameter at most 5 (7 claimed), at most 4 leaves, spiders with at most 6 legs, lobsters with (almost) perfect matching, banana trees, firecrackers | classes | the example is in none of them |
| Zhang 2026 (preprint) | α-labelling when a tree has very few leaves for its size | our trees have at least about a quarter leaves |
| Younso 2026 (preprint, AI-developed, not checked by us) | every tree with at least n₀ nodes is graceful, n₀ not stated | would contain our large trees as graceful trees, without a bound and without α |

**Not opened, could change the verdict**, most dangerous first: Sethuraman and Murugan 2016 and Venkatesh and Balasubramanian 2018 (survey only); a Duke manuscript *Constructing graceful graphs by extending paths from graceful graphs* (search summary: a path extended from any node with number x, if long enough); Hossain and others 2014; Edwards and Howard's survey; Mavronicolas and Michael 2009 (abstract); Wu, aiXiv 2612.04431 (cited by Liu: pendant paths on any tree). Their hosts are blocked here.

## 6. For the helm

* Next step if wanted: referee A on §2 (one page); brief in [`notes/briefs/`](briefs/2026-12-26_new_trees_referee_A.md). Lapierre and McGuinness no longer stands in the way (§7).
* The gain comes from "every node, every place". "Every node can get 0" alone gives only y on 0 or on the largest number.
* A wider supply theorem (more edges per node, or three bare spine nodes in a row) widens Theorems 1 and 2 with no new argument. A first one is Theorem 5 (§9).

## 7. Lapierre and McGuinness 2015, read in full (26 Dec 2026)

L. Lapierre, S. McGuinness, *Constructing Trees with Graceful Labelings Using Caterpillars*, JCMCC 94 (2015) 313–321. All nine pages read as page images (the copy supplied by the author has no text layer).

**Result: it contains none of Theorems 1 to 4, and it leaves the trees of all four untouched.** The two papers go opposite ways. Theirs needs *many* edges at the nodes of the inner tree and never lets one tree hang by one edge at a chosen node; ours is
about exactly that one edge. What is shared is one Classical step, the joining rule at a single place.

**What the paper states.**

| Page | Statement |
|---|---|
| 313 | Aim: attach rooted trees "to the vertices of a tree admitting a bipartite graceful labeling" (= α-labelling), by the transfers of Hrnčiar and Haviar; generalises Balbuena and others 2007 |
| 314 | A rooted tree whose root t has μ neighbours and which has m edges is *strongly graceful* if the neighbours of t can be given the numbers 1, …, ⌊μ/2⌋, m − ⌈μ/2⌉ + 1, …, m **in any order**, and the rest completed with t on 0. Named examples: fans, and by Theorem 1.1 (Balbuena and others) trees of even or quasi-even degree sequence |
| 314 | **Theorem 1.2** (main). H has an α-labelling f_H with sides X (low) and Y, \|X\| ≤ \|Y\|. A rooted tree is glued by its root to **every** node of H: at the highest low node an amount μ₀ > 0 of edges, at every other node a **positive even** number; the total over X is at least 2\|Y\|. If all these trees glued at one root form a strongly graceful tree T, the whole is graceful; X keeps its numbers, Y moves up by \|E(T)\| |
| 315 | **Corollary 1.3**: the same with leaves only (a fan at every node), then no further hypothesis |
| 315 | §2: the transfer of pairs of neighbours from u to v (Hrnčiar and Haviar) |
| 316–317 | **Theorem 3.1**: H a caterpillar. The numbers of added edges are even except perhaps at the first spine node, may be 0, and are **at least 2(h − 1)** at a spine node with h edges in H; T strongly graceful. Proof pp. 317–320, figure p. 318 |
| 320 | Proof of Theorem 1.2: replace H by a caterpillar with the same numbers, then use Theorem 3.1 |

The results are graceful labellings; no α-labelling is claimed for the new trees.

**Statement by statement.**

| Ours | Verdict | Why |
|---|---|---|
| Theorem 1 (one edge) | **untouched** | no statement about a single joining edge; no choice of the joined node; no bound comparing two sizes. For the trees, see below |
| Theorem 1, α form | **untouched** | the paper makes no α-labellings |
| Theorem 2 (rows) | **untouched** | the last caterpillar of a row hangs by one edge, so the check below applies |
| Theorem 3 (caterpillar in the middle) | **untouched** | the caterpillar O hangs by one edge, same check |
| Theorem 4 (lobsters; caterpillars without the colour condition) | **untouched** | same check, for lobsters by a spine end |
| Joining rule (Classical, not ours) | **overlap at one place** | p. 317, the tree G₁: any graceful tree with its root on 0 is glued to the highest low node of H. This is gluing at 0 (Huang, Kotzig and Rosa 1982), the case d = 0 of the rule, glued at a node and not joined by an edge |

**No tree in common.** *Claim: a tree in which a good caterpillar A (even without the colour condition) hangs by one edge at any node x, or a lobster of Theorem 4 hangs by a spine end, is never one of theirs, as long as T is one of the strongly graceful trees the paper names.*
In all of these every leaf is equally far from the root. So in their tree all leaves outside H are equally far from H. Let S be the part of H inside A.

* *S is small.* A node with h ≥ 2 edges in H has at least 2(h − 1) edges outside H (3.1), or at least 2, one node v₀ excepted, which has at least 1 (1.2). So it has at least 4 edges in all, v₀ at least 3. But A's nodes have at most 3 edges, and x at most 4. So only x and v₀ can have two or more edges in H, and S has at most 4 nodes.
* *The rest is short.* Beyond S the spine of A runs on, with a leaf hanging at least at every third node and leaves at its end. If they are all equally far from S, at most three spine nodes fit on a side (six if x itself is a leaf on the way). That gives at most 18 nodes, and for the lobsters at most 23.
* *But A has at least 16 nodes, a lobster at least 25.* For 16 to 20 nodes [`lm_check.py`](../src/newtrees/lm_check.py) goes through every caterpillar, every x and every possible S: none is left. (At 15 nodes two cases are left, so 16 is sharp for this argument.) ∎

(One writer, one program, like the rest of this note. The argument uses nothing about the other tree B, so it covers the rows and Theorem 3 too, and the 40- and 60-node examples.)

**What this does not say.** Theorem 1.2 is conditional: for any other T someone proves strongly graceful, it gives more trees. The paper offers no such T beyond the named ones, and we have not looked for one.

**What we can use.** Their trees may serve as our B. In them the nodes of H keep the lowest \|X\| and the highest \|Y\| numbers, however much is glued on. So by Theorem 1 **a good caterpillar with s ≥ \|Y\| may be joined to any node of H**, with no condition on the size of the whole tree. (Conjecture, like Theorem 1.)

**Checks.** Their proofs were read, not refereed; we saw no gap. Corollary 1.3 was tried on 20 random small cases (at most 26 nodes): each time a graceful labelling with their numbers on H exists (`python3 lm_check.py labels`).
The 36-node tree of README §36 (three unlike limbs at one root) is not one of their trees either, by the same test.

## 8. Barrientos and Minion 2019, read against Theorems 1 to 4 (26 Dec 2026)

C. Barrientos, S. Minion, *New α-Trees and Graceful Unions of α-Graphs and Linear Forests*, JCMCC 108 (2019) 205–220. Read whole, in the AI transcription made from page screenshots (no person has compared it with the paper; I did not see the pages).
Its results on the number of one node are listed in [`literature_inner_25dec.md`](literature_inner_25dec.md) §12.

**Result: none of Theorems 1 to 4 is contained. Theorem 2 overlaps in single trees.** The paper always joins at the nodes where a given labelling happens to have its outermost or innermost numbers. It never lets the node be chosen.

| Ours | Verdict | Why, with pages |
|---|---|---|
| Theorem 1 | **overlap at one place only** | Lemma 1, p. 207, and the sentence after its proof, p. 208 (the second piece may be only graceful): gluing at 0, the case d = 0 of our Classical rule. With an edge as a middle piece it gives a joining edge, but only to a node of B with the number 0 or the largest |
| Theorem 2 | **overlap in single trees; statement not contained** | Theorem 3.1, pp. 208–209: *some* chain can be made from any α-trees, any sizes. With single edges as extra pieces, a row of caterpillars joined at nodes that zigzags put at the right places is such a chain. The paper has no size condition, we need one; we have any node, the paper has not |
| Theorem 2, two equal pieces | **ours covers a case the paper leaves open** | T_v^{+1}, two copies joined by an edge at the same node v. Theorem 3.2, p. 209, treats a path of 2 edges, for v next to the gap; p. 219 asks for other lengths. For good caterpillars every v works except the odd node (already by place 0: §12 of the other note) |
| Theorem 3 | **untouched** | no statement with one piece in the middle and two chosen nodes; a chain needs its middle piece on 0 and λ in one labelling |
| Theorem 4 | **untouched** | no lobsters as a class |
| — | not ours | Theorem 3.3, p. 213: four α-trees of equal even size joined to a new node. Our theorems do not give this |

## 9. Broersma and Hoede 1999, and what it adds (26 Dec 2026)

H. J. Broersma, C. Hoede, *Another equivalent of the graceful tree conjecture*, Ars Combin. 51 (1999) 183–192. All ten pages read as page images.

**Result: none of Theorems 1 to 4 is contained, but together with our placement theorems the paper gives a new one.** Every tree obtained from a good caterpillar with equal colours by *doubling*, as often as we like, can stand in for the caterpillar in Theorem 1 (Theorem 5 below).

*Doubling:* replace every node of a tree L by two nodes joined by an edge (a pair), and hang each old edge on either node of its pairs. The new tree T has a perfect matching, the pairs; contracting them gives L back (the *contree*, p. 184). All trees with a perfect matching arise so.

![a path of 4 nodes, a tree of 8 nodes over it, and its linear diagram](../figures/doubling.png)

**What the paper states.** Theorem 3, p. 185: all trees are graceful if and only if every tree with a perfect matching is *strongly graceful* (the two numbers of a pair always add up to n − 1). The proof works tree by tree: a node with number f gives its pair the numbers 2f and n − 1 − 2f.
Lemma 4, p. 186: two ways to move an edge. Lemma 5, p. 187: only the contree matters. Lemmas 6 and 7, p. 188: adding a pair. Theorem 8 to Corollary 11, pp. 189–190: caterpillars, and trees whose contree is a caterpillar.
P. 190: one star with p leaves put at every node. P. 187: induction fails "essentially by the fact that the vertex label 0 cannot be assumed to occur at an arbitrary vertex".

| Ours | Verdict | Why |
|---|---|---|
| Theorem 1 | **part of it is within reach** | if A and B both have a perfect matching, the contree of the joined tree is a path (that of A) joined by an edge to the contree of B. If the contree of B is graceful and small enough, Cattell 2007 (any node of a path, any number) with the joining rule and Theorem 3 gives a graceful labelling. The paper does not say this. Nothing for A without a perfect matching, and no α |
| Theorem 2 | the same, for rows in which all pieces have a perfect matching | same argument, step by step; single rows with a caterpillar as contree are in Corollary 11, p. 190 |
| Theorem 3 | the same, only if all three pieces have a perfect matching | not stated in the paper |
| Theorem 4 | only lobsters with a perfect matching | not stated in the paper |
| the 40- and 60-node trees | **not covered** | a largest matching misses 6 and 8 nodes |

**What the equivalence gives with our theorems.** By itself, nothing towards the conjecture: a tree and its contree are graceful together, so Theorem 1 for the big tree is a statement about a tree of half the size, and the authors say themselves (p. 187) that this "hardly improves the situation". But the doubling step carries more than gracefulness.
It carries "every node can be given every number its side allows", as long as both colours have equally many nodes. We proved that for good caterpillars only; doubling takes it to trees that are neither caterpillars nor lobsters and have nodes with more than 3 edges, and it can be repeated. That is a wider supply for Theorem 1, which §6 asked for.

**Theorem 5 (doubling).** *Say that a tree has property P if both colours have equally many nodes and every node can be given every number its side allows in an α-labelling. (a) If the contree of T has P, so has T. (b) So every tree obtained by repeated doubling from a good caterpillar with equal colours, or from a path with an even number of nodes other than 6 (Cattell 2007), has P.
(c) If A has P and B is any graceful tree with |B| ≤ |A|, then A and B joined by any edge form a graceful tree; if B has an α-labelling and the joined node's colour has at most |A|/2 nodes in B, an α-labelling.*

*Proof.* (a) Let L be the contree, with k nodes, k/2 of each colour, and T have 2k. Fix a colour of T, to be low, and a node v in it, in the pair x. Each pair has one node of the low colour. Take an α-labelling f of L with x's colour low, and c = 0 or 1. Give the low node of a pair y the number 2f(y) + c if f(y) < k/2, and 2k − 1 − c − 2f(y) if not; give its partner 2k − 1 minus that.
*Numbers:* the pairs get all pairs of numbers with sum 2k − 1, one each, and the low nodes get at most k − 1. *Lengths:* an old edge between y and z joins the low node of one pair to the high node of the other, since the colours in L alternate; its length is 2|f(y) − f(z)|, so these edges have the lengths 2, 4, …, 2k − 2.
The edge inside the pair y has the length |2k − 1 − 2c − 4f(y)|; over all y these are 1, 3, …, 2k − 1, once each. So this is an α-labelling. Now v has 2f(x) + c, and f(x) can be any of 0, …, k/2 − 1: every number from 0 to k − 1 occurs. T has k nodes of each colour. (b) Repeat; a good caterpillar with equal colours has no odd node.
(c) The proof of Theorem 1 with s = |A|/2: only the places of x were used. ∎

*Example of a gain.* A may have as many nodes as B, not 3/2 as many. And a smallest tree that is not graceful has no edge cutting off a tree with P that has at least half of all nodes.

**Status: Conjecture** (one writer, not refereed). **Tests** ([`doubling.py`](../src/newtrees/doubling.py) 4, seeds 1 to 4): 12 trees doubled once, all nodes on all numbers, and doubled twice, a sample: 9,672 placements; 160 joins with |B| = |A| exactly, up to 176 nodes, B itself made by doubling. All correct from the definition; up to 5 edges at a node.
**Credit: the every-number form is not stated in the sources below, but part (a) follows from Luiz's thesis in a few lines.** So (a) is a short corollary, not a new idea; what is ours is the use: (b) with the placement theorems as seeds, and (c).

| Source | Page | What it says | For Theorem 5 (a) |
|---|---|---|---|
| Broersma, Hoede 1999 | 185 | the doubling | the tool |
| Luiz, thesis 2018 (AI transcription, second-read) | 67–68 | the doubling starts from **any** graceful labelling f′ of the contree, and either parity may be chosen for one node: the pair of x gets 2f′(x) and n − 1 − 2f′(x), either way round. Lemma 2.50 then states this only for f′(x) = 0 | every number, graceful form: one line away, not said |
| the same | 73, Theorem 3.6 | contree 0-rotatable, then the tree 0-rotatable | the number 0 only |
| the same | 106–108, Theorem 4.13 | the doubled labelling is an α-labelling if the contree has balanced colours and f′ is α. About existence | with pp. 67–68 and equal colours it gives (a): run f′(x) through all its numbers, take both parities, turn over |
| Luiz, Campos, Richter 2020, *On 0-Rotatable Graceful Caterpillars*, Graphs Combin. 36 | 1669–1670, Lemma 15, Theorem 16, Lemma 17 | the doubling for the number 0; caterpillars with a perfect matching are 0-rotatable; Cattell's "any label" for paths stands on the same page | not combined; nothing in α form for the doubling |

**Not reached:** Luiz, Campos, Richter 2019, *On α-labellings of lobsters and trees with a perfect matching*. The file supplied under that name is the 2020 paper above, and two searches of the author's Drive did not find the 2019 one. By its abstract (search results) it is the article form of the thesis's Chapter 4, so Theorem 4.13 is probably its main statement; whether it adds a remark on every number is open.
The formula for paths: `literature_inner_25dec.md` §2. Two web searches found no statement of the every-number form either; that is a thin search.
