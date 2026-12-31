# Brief: long stretches with any number of pendant leaves

31 Dec 2026, acting helm. Model: the stronger one, the session that read [`weave_B.md`](../proofs/weave_B.md) and [`spread_B.md`](../proofs/spread_B.md) as fresh reader and found this lead ([§5 of its report](../proofs/long_stretches_fresh_31dec.md)).

**Target served.** Busy nodes. All our theorems on large trees need bounded or small degrees, or fail as soon as two leaves hang at one node (a stretch of one edge). This would be the first to allow both. Smallest piece: a node with any number of leaves on a tree with long stretches.

**Aim.** Let T′ be T without its leaves, or without some of them. *If the stretches of T′, cut also at the nodes that lost leaves, are all at least C·√N′ long (N′ = edges of T′), then T has an α-labelling, or at least is graceful.*

**Steps.**
1. Write out the lemma for row 5.1 and the centre 5.1′, with the constants, and the theorem you already see (every node that lost leaves has an even number of neighbours in T′).
2. The missing step: nodes with an **odd** number of neighbours in T′. Ideas: (a) an odd number of own leaves at q±δ and one at q+δ alone, the wrong sum being mended by where the pendant leaves of the same node go; (b) one pendant leaf counted as one of the leaves that are given out (it is on the other side, so Lemma 3 (ii) exchanges it and the node becomes even); (c) two odd nodes each at the middle of its own row, a number held over from one row to the next, as in 5.3; (d) give up α and allow a few edges outside the pattern.
3. End nodes of T′ (one neighbour in T′, brooms), and nodes with two.
4. If it goes: which small trees other than single leaves can hang at a node for free? (Short stretches are what all of this lacks.)

**Obstruction to keep in mind:** some trees have no α-labelling by parity (the spider with three legs of 2 edges); so say whether the final statement has exceptions.

**Ends the attempt:** a proof that an odd node with many pendant leaves cannot be put into such rows; then state the theorem for even nodes and stop.

**Prior work (hits).** Any number of leaves at node 0 and at the first node above the gap of an α-labelling: Chen, Lu, Yeh 1997 (Classical). Barrientos and Minion 2017 (*On the graceful Cartesian product of alpha-trees*, [doi](https://doi.org/10.20429/tag.2017.040103)): a tree to which any number of leaves can be added at any nodes of its smaller side, still α; abstract only, look at it. Barrientos 2020, pendant paths of different lengths. Liu, arXiv:2612.24069: graceful when the inner nodes are a tiny share of the edges. Zhang, hexagon 2612.06107v1: N polynomial in the number of leaves (all leaves counted), so not this. Our own: two leafy nodes (README §49), small stars and forks (README, `notes/proofs`). Zhang and Younso are unchecked: take nothing from them.

**Write** `src/blurred/PENDANT.md`, status *unrefereed*, with one small real example (picture script in `src/figs/`), own final check on a few whole trees with busy nodes. Runs of about a minute. A fifth of the unit for your own lead.
