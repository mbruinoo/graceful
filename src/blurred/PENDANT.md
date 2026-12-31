# Long stretches, and any number of leaves at almost every node

31 Dec 2026 · follows the brief [`2026-12-31_pendant_leaves.md`](../../notes/briefs/2026-12-31_pendant_leaves.md) · programs in [`pendant/`](pendant/) ([output](pendant/run.out)) · picture [`pendant_fig.py`](../figs/pendant_fig.py) · one writer; [referee A](../../tools/meet/referee/pendant_A.md): Theorems P and P2 stand, wording only; **unrefereed** until a reader B has checked it · no computation is needed for the proof

## 0. The result

Let T be a tree and let T′ be what is left when some of its leaves are taken away (T′ keeps at least one edge). N′ is the number of edges of T′. Call these nodes of T′ **special**: its leaves, its branch nodes, and every node that lost a leaf. A *stretch* is a path of T′ between two special nodes with no special node inside.

> **Theorem P (unrefereed).** *If every stretch of T′ has at least 90,000·√N′ edges, and **at most one end node of T′** lost leaves, then T has an α-labelling. So it is graceful.*

**Any number of leaves may have been taken away, at one end node and at any inner nodes that are far enough apart** (a node that lost a leaf ends a stretch, so two of them are at least 90,000·√N′ apart). They may outnumber T′ by any factor; only N′ counts. There is no bound on the degrees, and no exception.

*Example.* Take any tree with m edges, replace each edge by a path of ℓ ≥ 8.1·10⁹·m edges, then hang any number of leaves at any of the old nodes other than its ends, and at one end. The result is graceful.

> **Theorem P2 (unrefereed).** *With the same condition on the stretches, two end nodes of T′ may have lost leaves, if every branch node of T′ has exactly three neighbours in T′ and lost at least one leaf.*

Theorem P with no leaf lost is [Theorem 11](../../notes/proofs/spread_B.md) with a larger constant. What is new against the lead in [my report](../../notes/proofs/long_stretches_fresh_31dec.md) §5: **nodes with an odd number of neighbours in T′ are done** (Lemma 2, by hand), and one end node.

![a spider with leaves added at three nodes, with numbers; the same tree on the number line; the new row](../../figures/pendant.png)

*Top: a small real tree of 23 nodes. The centre has three neighbours in the blue tree (an odd number) and five added leaves; a node inside a leg has two, an end has three. This labelling was found by a solver and shows the statement, not the construction. Bottom: the odd row of Lemma 2 for width 27, with three added leaves.*

*Prior work.* The method is that of [`weave_B.md`](../../notes/proofs/weave_B.md) and [`spread_B.md`](../../notes/proofs/spread_B.md), quoted as W§ and S§. Leaves at node 0 and at the first node above the gap of an α-labelling: Chen, Lu, Yeh 1997. A particular tree that takes any number of leaves at any nodes of its smaller side and keeps an α-labelling: Barrientos, Minion 2017 ([doi](https://doi.org/10.20429/tag.2017.040103)); looked at in the abstract only for this page. Graceful when the inner nodes are a small share of all edges: Liu, [arXiv:2612.24069](https://arxiv.org/abs/2612.24069); there the leaves must be many, here their number does not matter. Trees that are paths after removing leaves are caterpillars (Rosa 1967). Nothing is taken from Zhang or Younso.

**Words** (those of W§1 and S§0 stay in use)

| handle | plain meaning | example |
|---|---|---|
| lost leaf | a leaf of T that is not in T′ | the orange nodes in the picture |
| given leaf | a leaf of T′ that ends a strand in the row of some branch node (W§6; which leaf belongs to which node in the tree plays no part) | the violet node in the picture |
| own / other | a given leaf on the same side as the branch node / on the other side | |
| odd row, even row | a row for one node with an odd / even number of own given leaves | |
| broom | an end node of T′ that lost leaves | node 6 in the picture |

## 1. The even row: lost leaves cost nothing

**Lemma 1.** *In row 5.1 of W§5 (branch node v at position q, own leaves at q±δ, b other leaves) v can get any number c ≥ 0 of lost leaves. It is again a passage from a row in balance to a row in balance, and every strand goes where it goes without them. The same holds for a centre v (W 5.1′), for a centre z that is a leaf, and for a node v with two neighbours in T′ (no given leaf at all).*

*Proof.* First stage: q → i for 0 ≤ i < c (the lost leaves); the edges p → P(p) of row 5.1 become p → c+P(p), those of q±δ being given to q as before; q → c+w+i for 0 ≤ i < b. The small sums are q, …, q+c−1, then q+c, …, 3q+c, then 3q+c+1, …, 3q+c+b: each once. The next row has w+b+c numbers. Its positions 0, …, b+c−1 are leaves, the first c of them at v. Position p ≥ b+c goes to P(p−b−c), with sums q+b+c, …, 3q+b+c. This is the second stage of row 5.1 with b+c in place of b, so the balance is the one computed there. If b+c = 0 there is only one stage. For the centres q has no edge upwards, and nothing else changes. ∎

## 2. The odd row

With an odd number of own leaves this cannot work in one stage: the own leaves would have to lie evenly about q. The way out is to push **one lost leaf** out of the block at the front, and to pay for it in the second stage.

**From here on k is odd.** Let O be the sum of the 3^i with i odd, i < k, and E the sum of those with i even. In base 3: O = 0101…010 and E = 1010…101. Then

> **E = 3O+1, O+E = q, w = 2E+2O+1.**

(3O shifts the digits of O by one place: that is E without its last 1. For w = 27: O = 3, E = 10.)

**Lemma 2 (the odd row).** *Let k ≥ 3 be odd. Let v have a own given leaves, a odd, (a−1)/2 < 3^(k−2)/2, no other given leaf, and c ≥ 1 lost leaves. Then v can be put at position q of a row in balance; after two stages there is again a row in balance with w strands. The strands used are those at a+1 fixed positions, and all others go to fixed positions.*

*Proof.* First let a = 1 and c = 1. Compare with row 5.1 with one lost leaf, where p → 1+P(p) and q → 0 in the first stage, and 1+u → P(u) in the second. **The own leaf is at position 2O. The lost leaf is at position 1+2O of the next row,** not at 0; position 0 becomes a strand of v.

*Edges taken out.* A sum in the second stage is counted from the first row, so it is w + (position) + (position).

| stage | edge | sum | why P gives it |
|---|---|---|---|
| 1 | 2O → 1+E | q+O+1 | P(0202…020) = 1010…101 |
| 1 | O → 1+E+2O | q+2O+1 | P(0101…010) = 1212…121 |
| 1 | 0 → 1+q | q+1 | P(0) = 11…1 |
| 1 | 2E+O → 1+2O | 2q+O+1 | P(2121…212) = 0202…020 |
| 1 | E+2O → 1+2E | 3E+2O+1 | P(1212…121) = 2020…202 |
| 2 | 1+2O → E | w+1+2O+E = 3E+4O+2 | P(2O) = E again |

*Edges put in.*

| stage | edge | sum |
|---|---|---|
| 1 | O → 1+E | q+1 |
| 1 | 0 → 1+E+2O | q+O+1 |
| 1 | 2E+O → 1+2E | 4E+O+1 = 3E+4O+2, **as E = 3O+1** |
| 1 | E+2O → 1+q | 2q+O+1 |
| 1 | **q → 1+2O** (the lost leaf) | q+2O+1 |
| 2 | 0 → E | w+E = 3E+2O+1, **as w = 2E+2O+1** |

The six sums are the same six. In the first stage the ends 1+E, 1+E+2O, 1+q, 1+2O, 1+2E in the next row are the same five. The beginnings 2O, O, 0, 2E+O, E+2O became O, 0, 2E+O, E+2O and q: so 2O has no edge down (it is the own leaf) and q has one more. In the second stage 1+2O has no edge down (it is the lost leaf), and 0 has the edge to E instead. So in the two stages together each sum is used once, every position of the next two rows once; v has three edges down: to 0, to 1+2O (lost leaf) and to w. Two strands leave v, one comes from above. The number of edges and of new numbers is that of Lemma 1 with a = b = 0, c = 1, so the last row is in balance.

*More own leaves.* Put the other a−1 at q±δ, δ = 1, …, (a−1)/2, and give their edges to q (digit identity, W§5: this only exchanges sums, also when all ends are moved by the same amount). These positions have the two highest digits 1,1; the positions 2O, O, 0, 2E+O, E+2O have 02, 01, 00, 21, 12. So all are different.

*More lost leaves.* For c > 1 put c−1 leaves q → 0, …, c−2 in front and move all other positions of the next row up by c−1. The sums in front are q, …, q+c−2 and all others grow by c−1.

*Strands.* Those at q, 2O and q±δ are used: a+1 of them. ∎

*A row of width 9* has another such pattern (k = 2), and there are single patterns for k = 4; I found no rule for even k and none is needed.

## 3. Which leaf is given to which node

Let z₂ be a leaf of T′: the broom if there is one, otherwise any leaf. Cut its stretch (S§3). The other part contains all other special nodes; its non-leaf special nodes are the **plain** ones, which lost nothing (all branch nodes), and the **leafy** ones. A node of degree d in T′ gets d−2 given leaves; a node with two neighbours gets none.

**Lemma 3.** *In Theorem P the given leaves can be handed out so that there is a centre as in W§6 Lemma 3, and*
* *every plain node has an even number of own leaves, or is in a pair (W 5.2), or is the centre;*
* *every leafy node has an even number of own leaves, or has own leaves only.*

*Proof.* Take a leaf z and hand out the others in any way. *Among the leafy nodes* hand out their leaves again, first all of one side, then all of the other. Then at most one leafy node y has leaves of both sides.
*Among the plain nodes* do steps (i) and (ii) of W§6 Lemma 3. This leaves pairs and at most one plain odd node v. If there is none, z is the centre. If there is one, go on as in W§6: if z is not on v's side, exchange z for an own leaf of v; if it is, and v has a leaf of the other side, exchange z for that one. Then the centre is a leaf. If v, all its leaves and z are on one side, there are two cases. *(α)* y has an odd number of own leaves and also others: y has a leaf not on v's side; exchange it for an own leaf of v. Both v and y become even, and z is the centre. *(β)* Otherwise v is the centre and gets z too.
*Last,* if y still has an odd number of own leaves and also others, the centre is a leaf (else (β) was reached with such a y). Exchange this leaf for a leaf of y on the other side than it. The number of own leaves of y changes by 1 and is even. ∎

In **Theorem P2** let z₂ and z be the two brooms. Every branch node is leafy and gets one given leaf, so it is an even row or an odd row with a = 1. Nothing has to be exchanged and z stays the centre.

## 4. Proof of the theorems

If T′ has only two leaves, T is a caterpillar and has an α-labelling (Rosa). Let T′ have L ≥ 3 leaves, m stretches of length at least λ ≥ 90,000·√N′. The construction is that of S§§3–6 for T′, with these changes. **The lost leaves are not counted in any length, share or number of rows; they lie in no stretch and in no strand.**

1. **k is odd:** w = 3^k is the smallest odd power with w ≥ 80N′/λ, so w < 720N′/λ. As N′/λ ≥ m ≥ 3: w ≥ 243, k ≥ 5, m ≤ w/80. K, h = 13w, V as in S§1.
2. **Counts.** Let n be the number of special nodes that are not leaves. Then m = L+n−1, and Σ(d−1) over these nodes is (L−2)+n = m−1. This replaces the bound 2L of S§3. *Strands used by all their rows, and strands that begin in them:* m−1 < w/80 (S§3 allows 2L ≤ w/40). *Special strands:* 2m−1, as before. *Rows:* at most n ≤ w/80 with at most five stages each, as before. So S§3 (batches, at least 0.47w arcs, rows 5.3, arcs of at most 18h edges) holds as it stands. An odd row is, like the others, a fixed map of the strands that go through, with d−1 used and d−1 begun; that is all the batches ask. In a stage at most 1.02w edges are not edges to lost leaves.
3. **Rows.** Even: Lemma 1. Odd: Lemma 2 (a ≤ L < 3^(k−2)). Pairs and centre: W§5; a pair or a centre v is always plain. In P2 the centre z has lost leaves: Lemma 1.
4. **The second part** is the fan with z₂ at its position q; then z₂ gets its lost leaves by Lemma 1, or one plain stage if it has none. Without the lost leaves it has at most 2q(q+1)+2w ≤ w² edges; a cap has at most 2(w+1) ≤ h, the strand of z₂ at most 2. All bounds of S§4 have room for that. The first part has at most w+1 stages for fan and centre; the height stays below 12.5w ≤ h.
5. **s and R.** Without the lost leaves the edges of the two parts are ≡ 4q(q+1)+Σb+2s mod w, b counting the other given leaves in even rows. Choose s so that this is ≡ N′. Then N′ = U+Rw as in S§3.
6. **R ≥ 1000h.** N′ ≥ 8.1·10⁹·(N′/λ)² > (8.1·10⁹/720²)·w² = 15,625·w², the number used in S§3 (15,600). So R > 15,585w > 1000h, and λ ≥ 80R.
7. **Side of z₂.** W§7 applied to T: the second part is z₂ with its lost leaves; the degrees (in T) of these nodes add up to an odd number, 2c+1, so they cannot all be on the wrong side.
8. Shares, passing on, zones, last row: S§§4–6 for T′, word for word.

All places 0, …, N−1 (N edges of T) are used once, the numbers on both sides without a gap, so it is an α-labelling of T. ∎

## 5. What is left: brooms

**Three or more end nodes with lost leaves** are not covered. This matters: if one takes away *all* leaves of a tree, every end of T′ is a broom. A broom needs the position q (below), and only the two ends of the whole construction offer it for nothing.

Try to put one branch node u (one strand more) and one broom x (one strand less) into one *window*: from a row in balance to a row in balance, all other nodes having two edges. If x is to have arbitrarily many lost leaves, they form a block of numbers, and all later numbers and edges are moved up by it.
* **u and x on the same side: impossible.** *Proof.* Leave out the lost leaves. Each edge has one end on each side, and u and x together have the same number of edges as two ordinary nodes, so both sides get equally many new numbers, h. The 2h edges have small sums q, …, q+2h−1. Adding up all numbers with their degrees gives the same total as for h/w plain stages would, only if (number of u) = (number of x). They are different nodes. ∎ *(In full: with w+h numbers 0, … on the side of the row and h on the other, the row and the last w numbers counted once and the rest twice, the total without u, x is h(h+w−1)+h(h−1) = 2hq+h(2h−1), the sum of the 2h places. So u−x must be 0.)*
* **On opposite sides** a similar count gives one number more on one side, and fixes the distance: u = q+x if u is on the side of the row, x = q+1+u if x is. A solver finds no window at all for w = 3, 5, 7 with 3 to 10 new numbers on a side ([`broom.py`](pendant/broom.py), 24 cases, each decided). *Observation,* small sizes only. A rough count suggests that room for it begins at about w = 13, with windows of several rows. Not worked out.
* Two brooms and two strands at once, or a broom paired with an odd node, were not tried.

**Other small trees at a node (step 4 of the brief).** Lost leaves are free for one reason: at the moment v is reached, all edges so far end among the finished numbers of the *other* side, so that side can be opened at that point and filled. Numbers on v's own side cannot be opened there, because later positions of v's row already have their edges upwards. So a tree with two or more edges from v downwards does not go in this way. Such pieces need several rows, as in [`WEAVE_SHORT.md`](WEAVE_SHORT.md).

## 6. Checked by program

None of this is needed for the proof. `sh src/blurred/pendant/run.sh`, about four minutes.
* [`oddrow.py`](pendant/oddrow.py): Lemmas 1 and 2 for w = 27, 243, 2187, up to 5w lost leaves: 240 rows, every sum and every position once.
* [`tree.py`](pendant/tree.py): **whole trees** with w = 243, 12 to 15 million edges, lost leaves at nodes with 1, 2, 3, 4 and 5 neighbours in T′, up to 1,215 at a node. **16 of 16 right** in the final check of my report ([`final.cpp`](../../notes/proofs/check_long_stretches_fresh/final.cpp)), which sees only the edges and the wanted tree; 6 of them are of the kind of Theorem P2. The builder is that of my report with the new rows. A first run of a P2 tree was marked wrong: an end node had lost just one leaf, so it has two neighbours in T and the check walks through it. One lost leaf at an end only lengthens the stretch; such ends now lose two or more.
* Lemma 3 alone: 300 shapes with 3 to 12 leaves: right each time; (α), (β) and the last step all occur.
* *Narrower than the page:* R is far below 1000h, and rows are placed by trial, as in the report.

**For a referee:** the two tables of Lemma 2; Lemma 3, cases (α), (β) and the last step; §4 items 2 and 7; the constant 720 = 9·80.
