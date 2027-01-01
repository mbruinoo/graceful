# Long stretches, and any number of leaves at almost every node

31 Dec 2026 · follows the brief [`2026-12-31_pendant_leaves.md`](../../notes/briefs/2026-12-31_pendant_leaves.md) · programs in [`pendant/`](pendant/) ([output](pendant/run.out)) · picture [`pendant_fig.py`](../figs/pendant_fig.py) · one writer; [referee A](../../tools/meet/referee/pendant_A.md): Theorems P and P2 stand, wording only; **Theorems P and P2 are Proved: read [`pendant_B.md`](../../notes/proofs/pendant_B.md)** (reader B). Theorem Q (§7) is **Proved**, by the other proof in [`leafy_ends_B.md`](../../notes/proofs/leafy_ends_B.md); the proof in §7 here has passed a referee only · no computation is needed for the proof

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

## 7. Leaves at every end (31 Dec 2026, unrefereed)

*Follows Unit 2 of [`2026-12-31_pendant_referee.md`](../../notes/briefs/2026-12-31_pendant_referee.md). One writer, not read by anybody else. Unlike §§1–4 this part rests on a finite computation: Lemma 10 of [`WEAVE_SHORT.md`](WEAVE_SHORT.md), quoted as WS§. Programs: [`ends.py`](pendant/ends.py), [`tree_ends.py`](pendant/tree_ends.py), [`window_small.py`](pendant/window_small.py) ([output](pendant/ends.out)); picture [`leafy_ends_fig.py`](../figs/leafy_ends_fig.py).*

### 7.0 The result

**What was wrong, and is mended** ([referee](../../tools/meet/referee/leafy_ends_A.md), 31 Dec 2026): the first version of 7.5 cut a stretch at a leaf, while the step it quotes (W§8) needs the **longest** stretch cut. It broke for two branch nodes with three neighbours, four short legs and a huge middle stretch. Now the longest stretch is cut and each part gets its own fan and window. The same referee has read the mend: it stands, with two clarifications that are put in. **[Reader B](../../notes/proofs/leafy_ends_B.md) has since replaced the repair of sums by one that needs no computer: read that page instead;** a fresh reader passed it, and Theorem Q is **Proved**.

> **Theorem Q (Proved; proof in [`leafy_ends_B.md`](../../notes/proofs/leafy_ends_B.md)).** *For every m there is a number K_m such that: if T′ has at most m stretches, each with at least K_m edges, then T has an α-labelling. So it is graceful. Leaves may have been taken away anywhere, any number of them, **at all end nodes too**.*

T′ may be what is left when **all** leaves of T are taken away. So: *a tree is graceful if, after all its leaves are deleted, at most m stretches are left and each has at least K_m edges.* (A node of T′ that lost a leaf ends a stretch, as in §0.)

*What it does not give.* K_m is not worked out and is enormous (the width w is exponential in the number of digits WS Lemma 10′ asks for). Theorem P has the explicit bound 90,000·√N′ and any number of stretches, but only one end with leaves. An explicit bound for all ends is open.

![a tree with four legs and leaves at the centre and all four ends; the same tree on the number line; three rows of numbers with the three nodes](../../figures/leafy_ends.png)

*Top: a small real tree of 23 nodes, labelled by a solver; it shows the statement. Bottom: the idea of the proof at width 27, also found by a solver: two ends and the centre stand in three different rows, each at the place where its leaves can be slipped in.*

**What was wrong in §5.** §5 looks for one branch node with three neighbours and one end in one window, and guesses that room begins at about w = 13. **It never begins:** 7.2 shows that this pair is impossible for every width and any number of rows. The way out is to put *several* nodes into one window, in different rows, so that a balance holds.

| handle | plain meaning | example |
|---|---|---|
| excess e of a node | (number of neighbours in T′) − 2 | end −1, node with 4 neighbours +2 |
| split point o_i of a row | the place where a node of row i must stand to take any number of lost leaves | place q in a row in balance |
| window | rows 0, 1, …, M, edges only between neighbouring rows, first and last row in balance | the bottom of the picture, M = 3 |
| ε_i | −1 (start in balance) or 0 (start after the fan), plus the excess of the nodes in rows 0, …, i | picture: −2, 0, −1 |
| T, U | ordinary nodes with 0 edges up and 2 down; with 2 up and 0 down | green squares |

### 7.1 The split point

Leave the lost leaves out. Row i has W_i numbers, stage i (between rows i and i+1) has D_i edges. Places are counted from 0 in each row; the *sum* of an edge is (place)+(place), and stage i must have the sums o_i, …, o_i+D_i−1, once each. Let D₋₁ be the number of edges arriving at row 0 from above: w if row 0 is in balance; w−1 if it is the last row of the fan, where place q has no edge up.

**Lemma 4.** *Let each row have at most one special node, of excess r_i (r_i = 0 if there is none), all other nodes having two edges. Then W_i = (D_(i−1)+D_i−r_i)/2 and o_i = (D_(i−1)+ε_(i−1))/2, where ε₋₁ = −1 or 0. A node at place o_i of row i, with all its edges downwards going to row i+1, can be given any number c of lost leaves, and nothing else in the window changes.*

*Proof.* The ends in row i are D_(i−1)+D_i = 2W_i+r_i. Going from stage i to stage i+1, the number of edges used grows by D_i, and the first number of the side of row i by W_i; so o_(i+1) = o_i+D_i−W_i = o_i+(D_i−D_(i−1)+r_i)/2, and o₀ = q. That gives the formula. *Lost leaves:* put them at places 0, …, c−1 of row i+1 and move all other nodes of row i+1 up by c. The new edges have the sums o_i, …, o_i+c−1; all others of stage i go up by c. In stage i+1 all sums go up by c, and so does o_(i+1): c more edges, no more numbers in row i. A node of row i+1 at its split point stays at it, for its place goes up by c as well. In stage i+2 nothing changes: c more edges, c more numbers in row i+1. ∎

### 7.2 The balance law

For the places x of row i let X_i = Σ(1−(edges up of x))·x, over the ordinary nodes, that is (sum of the T) − (sum of the U); in row 0 of the fan X₀ = q, from the place q.

**Lemma 5.** *If every special node is at its split point (one edge up), then* X_M = −½·Σ_(i<M) (1+ε_i)·D_i. *The last row is in balance only if this is 0.*

*Proof.* Add up the sums of stage i in two ways: X_(i+1) = X_i + ½W_i(W_i−1) + ½W_(i+1)(W_(i+1)−1) + r_i·o_i − D_i·o_i − ½D_i(D_i−1). Put in Lemma 4, with D = D_i, D′ = D_(i−1), ε = ε_i, ε′ = ε_(i−1). What row i contributes is

W_i(W_i−1) − (D−r_i)·o_i − ½D(D−1) = −½(1+ε)D + [G(D′)−G(D)] + [H(ε)−H(ε′)], with G(x) = x²/4−x/2, H(x) = x²/4+x/2.

Rows 0 and M have w numbers each, so counting row 0 fully and row M not at all is right. The brackets telescope to G(D₋₁)−G(w)+H(−1)−H(ε₋₁): this is 0 for a start in balance, and −(2w−3)/4−¼ = −q after the fan, which cancels X₀ = q. ∎

If all D_i are about w, the law says roughly **Σ (excess)·(number of the row) = 0**, like weights on a beam: for the sum of the 1+ε_i is −Σ r_i·i, both for a start in balance (Σr = 0) and after the fan (Σr = −1).

**Corollary (impossible).** *A window from balance to balance cannot contain exactly one branch node u with three neighbours in T′ and one end x that can take any number of lost leaves, all else being ordinary; for no w and no number of rows.* *Proof.* x is at its split point, in row j. Let u be at place o_i+d of row i. This adds d to X_M, so d = ½Σ(1+ε_l)D_l.
* i < j: 1+ε_l = 1 for i ≤ l < j, so d ≥ D_i/2, and o_i+d ≥ (D_(i−1)−1+D_i)/2 = W_i. There is no such place in the row.
* j < i: 1+ε_l = −1 for j ≤ l < i, so d ≤ −D_(i−1)/2, and o_i+d ≤ ε_(i−1)/2 = −1. No such place.
* i = j: the excesses cancel within the row, d = 0, and u = x. ∎

*(This assumes that u has one edge up and two down; by the referee's count it holds for any number of edges up. It also assumes that x stands at its split point. Lemma 4 shows that this is enough for any number of lost leaves; that it is necessary is not proved here.)* So §5's failing solver runs had to fail.

### 7.3 Rows for all nodes

**Parts.** Cut one edge of a stretch of T′. Each of the two parts has its own special nodes, with their neighbours counted in T′. With V nodes a part has V−1 edges and half of the cut one, so the total of its excesses is 2(V−1)+1−2V = −1.

**Lemma 6.** *Let a part have at least one branch node. Its special nodes can be put after the fan, each into a row of its own, all rows ≥ 2, so that nodes on the same side of the tree are in rows of the same parity, and Σ e·(row) = 0.*

*Proof.* *Parity:* with "row ≡ side + a" for all nodes, Σe·row ≡ Σe·side + a·Σe ≡ Σe·side + a (mod 2). Choose a so that it is even. *Rows:* let n = Σ(d−2) over the branch nodes, n ≥ 1; there are n+1 ends. Give the branch nodes different, very large rows of the right parity, all but one end different small ones, and let the last end have the row that makes the total 0. It has the right parity, by the choice of a; and it is large and positive, since a large total Σ(d−2)·row is to be matched. Should it coincide with a row already used, move one of the small ends by 2, a few times: the last end moves along. Nodes with two neighbours (e = 0) take any free rows of their parity. ∎

**Lemma 7.** *With these rows there are whole numbers D₀, …, D_(M−1) = w, that obey Lemma 4 and make X_M = 0. The D_i−w are ≥ 0, bounded by a number that depends on the rows only, not on w, and row by row there is room: o_i ≥ q, W_i−(o_i−q) ≥ w, W_(i+1) ≥ w.*

*Proof.* Let v_i = 1+ε_i and M = (last used row)+3. Then v₀ = v₁ = 1, Σv_i = 0, v_(M−1) = 0. Put D_i = w+δ_i. As W_i is to be whole, δ_i ≡ v_i (mod 2) for all i. W₀ = w gives δ₀ = 1; δ_(M−1) = 0. For the others take δ_i ≥ C := max|ε|+max|e|+2. The law asks for Σv_iδ_i = 0. This sum is even, as Σv_iδ_i ≡ Σv_i² ≡ Σv_i = 0. There is a row with v = 1 (row 1) and one with v < 0: raise δ of the second by a suitable even number until the sum is ≤ 0, then δ₁ by an even number until it is 0. *Room:* o_i−q = (δ_(i−1)+v_(i−1))/2 ≥ 0, W_i−(o_i−q)−w = (δ_i−v_i)/2 ≥ 0, and W_(i+1) ≥ w in the same way. ∎

### 7.4 Filling the stages

**What is used from WEAVE_SHORT,** in the form needed here. w = 3^k, k = 3t+5; the digits 2, 5, …, 3t−1 are *marked*; the *mark* of a number is its marked digits; the mark of a base edge (x, y) is that of x.

**Lemma 9′.** *Give every mark a direction +1 or −1 at each unmarked digit, in any way. Let θ add 1 at the marked digits and the direction at the others (mod 3). Then θ is one to one from {0, …, w−1} to itself, and the sums x+θ(x) are q, …, 3q, once each.* So edges with different marks can be prescribed, and all other marks can still follow any rule. Two prescribed edges may have the same mark if they want the same directions.

*Proof.* The marks of x and y determine each other, and with them the directions: θ is one to one. A digit sum x_j+y_j is 1, 2 or 3 (direction +1: digits 0, 1, 2 give 1, 3, 2; direction −1: they give 2, 1, 3). So the sum is q+Σt_j·3^j with t_j = x_j+y_j−1 in {0, 1, 2}. The marked t_j give the mark, that gives the directions, and these with the other t_j give x. So different x have different sums, w of them between q and 3q. ∎ Hence also a *sum* s in [q, 3q] has a mark: that of its base edge. It is minus the marked digits of s−q, and does not depend on the directions.

**Lemma 10″.** *In a base stage let a set O of base edges be taken out and other edges put in, so that the ends are as wanted. Let a₁, …, a_r be the missing sums and b₁, …, b_r those there once too often, Σa_i = Σb_i, all a_i in [q, 3q+w/18), all b_i in [5w/9, 13w/9). Let Z be a set of base edges to be protected. Suppose:*
1. *the marks of the b_i are different from each other and from all marks of O and Z;*
2. *each b_i, and each a_i that is not within a bounded distance of 3q, is uniform in all but the c highest digits.*

*If |O|, |Z|, r, c are bounded and t is large, then with probability near 1 further exchanges give all sums as wanted, with the ends unchanged, and they take out no edge of O or Z.*

*Proof.* That of WS Lemma 10′; only the list of marks and the use of condition 2 have to be said. The intermediate numbers z and the first g are chosen at random, independent of everything given. *The list* contains from the start the marks of O and Z, of all b_i, all intermediate numbers and all g's, and grows by the edges chosen in each exchange (WS Lemma 10). An exchange (a, g; b, h) goes from f = a to f′ = b, with h one of the g's. *The three numbers a, b, h:* h is random; of a and b one at least is an intermediate number, since every way has at least two steps; the other is an intermediate number, or a b_i, or an a_i. By condition 2 it is then uniform, and independent of the two random ones, or it is an a_i near 3q, whose digits are 1 but for the lowest and the highest ones. In both cases a fixed share of the windows is good (WS§2, item 3, for the digits 1, 1, 1), so for large t there are more than the 4·(length of the list)+12 that are needed. In the same way h−a and b−a have a digit 1 at a marked place. The marks of b and h are new: by condition 1, and because they are random. So the six edges can be chosen with marks that are not on the list. Their directions are then prescribed for these marks (Lemma 9′); this changes no edge on the list; in the classes of the new marks only the partners change, not the numbers used nor the sums. The order of the steps, the ranges of g and h and the overlapping small pairs are as in WS. ∎

**Lemma 8 (the window).** *For the rows of Lemma 6, and w = 3^(3t+5) with t large enough, there are stages as in Lemma 7 such that every special node has one edge up and (neighbours in T′)−1 edges down; the last row is in balance with w numbers; and the pieces are: one for each special node, with as many strands as the node has neighbours in T′, and no other special node; and arcs. No cycle.*

*Proof.* **T and U.** In each of the rows 1, …, M−1 choose T_i, U_i with |T_i|−|U_i| = W_i−D_(i−1) (this many edges too few arrive) and ΣT_i−ΣU_i = X_i. This is possible with a bounded number of them, all of share between 0.40 and 0.44 of w, since |X_i| is at most a bounded multiple of w. The places are random in intervals of length w/3^c around their values, one in each row computed; c depends on the rows only, as in WS§4. At least five of each kind, and enough for the direct edges below: |T_i| ≥ D_i−w, one more if row i holds an end, and |U_(i+1)| ≥ D_i−w. So any linear form in at most four of the places, with some coefficient not divisible by 3, is uniform in the lower digits. *Different rows have independent places.*

**Stage i.** Call place p of row i now p−(o_i−q); *row i+1 keeps its places in this stage*, and gets new names only when it is the upper row. So the split point is called q, the new places are −1, −2, … and w, w+1, …, and the sums wanted are q, …, 3q+(D_i−w). Start with a base stage (Lemma 9′). In it every place 0, …, w−1 of both rows has one edge.
* *Row i:* one edge more is wanted at the T_i, the new places, r_i times at q if r_i > 0, and once more at q if i = 0 (the fan). One fewer at the U_i, and at q if r_i = −1.
* *Row i+1:* one more at the U_(i+1) and the new places w, …; one fewer at the T_(i+1).
* In both rows "more" minus "fewer" is D_i−w. Put in D_i−w edges directly, from T_i (if i = 0: from q) to U_(i+1). For the rest, move base edges, from a place with one too many to a place with one too few, as in WS§4.

*Sums of the new edges lie in [5w/9, 13w/9):* direct ones, 0.8w to 0.94w. *Moved ones:* the old place has share in [0.40, 0.44], which begins 0.10… in base 3; the directions of the five highest digits are free, so the other end y can be chosen with share in [1/9, 2/9) (it begins 0.01) or in [7/9, 8/9) (0.21). To a new place of share < ½ take the upper choice, sum between 0.77w and 1.39w; to one of share ≥ ½ the lower, sum between 0.61w and 1.23w. *For an end,* r_i = −1: take out (q, w−1), sum 3q, and put (t, w−1) in, t in T_i: between 1.39w and 1.44w.

*Missing sums:* those of the edges taken out, and 3q+1, …, 3q+D_i−w. Totals agree by the formula for X_(i+1). *Marks:* every sum put in, and every edge taken out but (q, w−1), has a T or U in it, and no two have the same form; so Lemma 10″ applies and repairs the sums without changing an end. *(Condition 2 holds: a sum put in contains a random place; a missing sum is x+θ(x) with x random, or it is one of 3q, …, 3q+(D_i−w), near 3q.)* Its set Z is the set of base edges on the paths upwards of the next paragraph. *Condition 1 for Z:* the path of a special node has fixed marks, that of a U has marks of the form (one random place)+(constant). A sum put in has minus the sum of two places as its mark: a T and a U, or one of these and a new place or q. Setting the two equal leaves a form in one or two random places with a coefficient 1 or 2, never 0; so for large t they differ. The mark 1 1 … 1 of (q, w−1) may also occur on the path of a special node; both then use the directions +1, which Lemma 9′ allows.

**One more freedom.** Marks that are not used for anything get, in each stage, *directions at the unmarked digits that are random, the same for the whole stage, independent from stage to stage.* (Lemma 9′ allows any. With +1 everywhere the lemma **Fails**: three plain stages bring q back to q, and two special nodes whose rows differ by 3 came into one piece. The program found this.)

**Paths upwards.** Follow each special node, and both edges upwards of each U, up to row 0 through base edges.
* *From a U in row i.* One edge is its own base edge; the other is a moved base edge or comes directly from a T of the row above. The path goes through places that are, at the marked digits, (its random place) − (number of stages). So in no row above does it meet a T, a U, a special node, a new place or a moved edge, and in row 0 all these places are different and no two belong to the same arc: these are forms in at most two random places. *All for large t, with probability near 1.*
* *From a special node in row i,* at a place q+(bounded). In stage i−1 its edge has the marked digits 0 0 … 0 above (up to the lowest ones), which no edge taken out and no path of a U has. So going up it gets the random directions of stage i−1 at all unmarked digits. In the stages above it gets random directions too, or +1 if its mark there is that of (q, w−1); in any case, given the other stages, each of its unmarked digits is changed by ±1 independently in stage i−1. So the path is not, in a row above, within a bounded distance of q, 0 or w: it meets no other special node and no new place. Nor a T or U (their marked digits are random). *In row 0:* the partner of y in the fan has digits minus those of y (all but the lowest ones). For two special nodes in rows i > i′ the random directions of stage i−1 enter only one of the two paths; so they do not end in the same arc. Nor does one of them share an arc with the path of a U.

These paths are bounded in number and are not touched by the exchanges.

**Pieces.** Every node except the U has at most one edge up. *No cycle:* the lowest node of a cycle would have two edges up, so it is a U. One of its two paths leads up to an arc of the fan, or its second edge to a T; from there the cycle must go down, and come up again to a U from the same arc or the same T. But every such arc and every such T belongs to one path of one U only. *No two special nodes in one piece:* the way between them could only go up from one of them and come down to the other, which the last paragraph excludes, or through a U, whose arcs and T contain no special node. So the pieces are trees, and all their ends are in row M: a piece with a special node has as many as the node has neighbours, any other has two and is an arc. ∎

### 7.5 Proof of Theorem Q

If T′ has two leaves, T is a caterpillar (Rosa). Let it have L ≥ 3. **Cut one edge of a longest stretch H** (W§6), λ_H ≥ N′/m. This gives two parts; every other stretch lies in one of them. At least one part has a branch node; name the parts so that the first one has.

There are finitely many shapes of T′ with at most m stretches, finitely many ways to cut and to give sides; choose the rows of Lemma 6 for each part that has a branch node, and one w for all of them, w ≥ 40m² (Lemma 8). Then follow the proof of Theorem 8, W§§7–9, for T′. Lost leaves are not counted in any length, number of rows or number of strands; N is replaced by N′.
1. **A part with a branch node** gets a fan of its own, started on the side that suits its number a of Lemma 6, and then the window of Lemma 8 with *all* its special nodes.
2. *What the window leaves:* for each special node one piece with one strand for each of its stretches (for H: the half of it that lies in this part), and arcs. That is what W§7 has under "Result".
3. **A part without a branch node** is a path: one end z, and perhaps nodes with two neighbours that lost leaves; its excesses are −1 and 0. Lemma 6 does not cover it. It gets a fan, with z at the free place q, and z gets its lost leaves by Lemma 1. Then each other node v has a row 5.1 with no given leaf (Lemma 1): v stands at q on a strand of an arc, and has the two strands it needs. Before each such row there are K or K+1 plain stages, whichever puts the row on the side of v (W§7, step 3). No computation is used here.
4. **The first part** then gets s rows 5.3, with K plain stages before each.
5. **The number of edges.** Without the s rows the two parts have a number U₀ of edges that depends only on w, the shape, the cut and the sides: the fans, the ΣD_i of the windows, plain stages. A row 5.3 adds 2 mod w, its plain stages 0. As w is odd, exactly one s with 0 ≤ s < w gives U₀+2s ≡ N′ (mod w). So N′ = U+Rw with a whole number R, and U ≤ B, a bound that depends on m only.
6. **The side of the second part** (it is turned over by W Lemma T, whatever it consists of). Inside each part the sides are right relative to each other. The nodes of the second part with their lost leaves have degrees in T that add up to an odd number: with V nodes (all nodes of T on that side of the cut, lost leaves included) 2(V−1)+1. So it has an odd number of nodes of odd degree. N ≡ (number of high nodes of odd degree) mod 2, in T and in what is built (W§7). If all of the second part were on the wrong side, this number would have the wrong parity. So its last row is on the side of row R.
7. **The long part and the end,** W§§8–9, use of the upper parts only: the pieces of item 2; that the two parts have at most B edges; that H, the stretch that gets all that is left over, is a longest one; w ≥ 40m². All of this holds now. *Strands of H:* at least w/m−6m+5 ≥ 34m+5 in every stage, as there. K_m is the bound that comes out.
8. **Lost leaves:** put them in at the split points of the windows (Lemma 4) and in the rows of Lemma 1. If the last special node of a window stands in row i, row i+1 is moved up; the window has at least one more stage after that (M ≥ i+3).

All places are used once, so it is an α-labelling of T. ∎

### 7.6 What was checked

From the repository root: `sh src/blurred/pendant/run_ends.sh`, about 25 minutes; [output](pendant/ends.out).
* **Whole trees with leaves at every end** ([`tree_ends.py`](pendant/tree_ends.py)): four long legs, leaves at the centre and at all four ends (1 to 406 at a node), about 3.2 million edges, w = 81. **6 of 6 right** in the final check that sees only the edges and the wanted tree. The window is not that of 7.4: rows 0, 1, 2 hold an end, the centre, an end, and a solver filled the stages ([`window81.json`](pendant/window81.json)). So these trees test 7.1, 7.2 and the frame of the proof, not Lemma 8. All six have the same shape.
* **Whole trees with the longest stretch cut** (the mend; [`tree_cut.py`](pendant/tree_cut.py), windows by [`window_rows.py`](pendant/window_rows.py)), leaves at every special node (2 to 300), w = 27, 3.7 to 4.4 million edges. *The referee's shape:* two branch nodes with three neighbours, four legs of 6,000 to 10,000 edges, a middle stretch of 3.6 to 4.4 million; each part has its own fan and window, right after the fan. Two choices of sides. Also a second part that is one end, and one that is a node with two neighbours and an end. The long part is the builder of Theorem 8 ([`build.py`](../../notes/proofs/check_weave_B/build.py)), changed only in its upper parts and in counting lost leaves. **12 of 12 right**, and each time a tree with one leg shorter by 2 was refused. The windows were filled by a solver, as above: this tests 7.1 to 7.3 and 7.5, not Lemma 8.
* **Lemma 8 with numbers of 95 digits** ([`ends.py`](pendant/ends.py), on the engine of `weave_short.py`): random sets of 3 to 12 special nodes with up to 6 neighbours, given sides, up to 21 rows. **26 of 26 right,** 13 after the fan and 13 from a row in balance, each at the first attempt. Checked: ends and sums of each stage, the law of Lemma 5, and, followed through all rows from every special node, every T and every U: degrees, no cycle, at most one special node in a piece, the right number of strands. Lost leaves are not put in there.
* *Before the random directions* (7.4, "One more freedom") one set failed three times out of three, with two special nodes in one piece.
* *Narrower than the page:* the program does not contain the small pairs in the proof of WS Lemma 10′. No whole tree was built with Lemma 8: w = 3^95 is too large to write out. The solver's window of the picture has w = 27.

### 7.7 Any number of stretches: a plan, not a proof

Let the degrees of T′ be at most Δ. *Wanted:* a constant C(Δ) such that stretches of at least C(Δ)·√N′ edges are enough, any number of them, with leaves at all ends. That is the kind of bound of Theorem P. Nothing below is claimed as proved.

1. **Blocks.** Put each branch node of excess e together with e ends (which ends is free: only sides count, W§6). Such a block has Σe = 0 and fits after a row in balance if Σe·side is even and it is not the forbidden pair of 7.2. Two blocks with odd Σe·side go together, and two forbidden pairs go together. A bounded number of blocks is left over; they join the last free end in the window after the fan, where the parity a can be chosen. So there are blocks of at most about 4Δ nodes, and **finitely many types** for given Δ. Nodes of excess 0 have the row of Lemma 1.
2. **One window per type.** Lemmas 6 to 8 for a start in balance: Σe = 0, so the rows can be moved together and an end can be put first (this gives v = −1 there, which Lemma 7 needs). The 13 windows from balance in 7.6 are of this kind. For w ≥ w₀(Δ) each type has a window with at most M₀ rows and with strands of different arcs wanted at no more than s₀ fixed places.
3. **Windows one below the other** in the batches of S§3: a window is a fixed map of the strands that go through, as the batches ask. *Counts:* there are at most m windows, so at most s₀·m strands are wanted. Take w = 3^(3t+5) as the smallest such power that is ≥ w₀ and ≥ 40·s₀·N′/λ; so w < 27 times the larger one, and s₀·m ≤ w/40. That is the bound S§3 works with, and the windows have at most M₀·m ≤ w·M₀/(40·s₀) stages.
4. **R ≥ 1000h** wants about N′ ≥ 15,600·w². If w < 27w₀: N′ ≥ λ ≥ C√N′ gives N′ ≥ C², so C ≥ 125·27·w₀ will do. Otherwise N′ ≥ C²·(N′/λ)² does it with C ≥ 125·27·40·s₀.

**What stops an explicit constant:** w₀. Lemma 10″ uses one good group of three digits for each demand, and there are at least four demands for each edge that is changed; with thousands of changed edges (7.6: up to 81,041) t is in the thousands or more, and w₀ = 3^(3t+5). Hand patterns, as in Lemma 2, for a few types would remove this. For nodes with four neighbours in T′ the natural one is: end, node, end in rows j−1, j, j+1. No rule in the digits was looked for. Nodes with three neighbours need two of them in one window, or the fan (7.2).

**What stops large degrees:** a row has one split point, so a node of excess e needs its e ends in e different rows. By Lemma 5 the X_i in these rows then grow to order e²·w, so of order e² nodes T and U are wanted in a row and of order e³ in the window. The sum of the e³ over all nodes would have to stay below a fixed share of w, and this fails for one node with, say, m/2 neighbours. This is a limit of *these* windows, not a proof that none exist.

### 7.8 What is left

* The plan of 7.7, written out; then hand patterns.
* **Short stretches as well,** as in [Theorem 9](WEAVE_SHORT.md): a cluster of short pieces whose nodes also lost leaves. Two nodes of one cluster cannot be placed independently, so 7.3 does not cover it.

**For a referee of the mend:** 7.5, items 3, 5, 6, 7; Lemma 10″, condition 1 for the set Z; 7.4 "Paths upwards", the special nodes.
