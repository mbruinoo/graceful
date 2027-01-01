# Few nodes with leaves: Theorem R (1 Jan 2027)

**Verdict of reader B, the deciding read (1 Jan 2027): Theorem R holds.** I checked every step of §§1–6 by hand, Lemma 6 first. Words were missing in eight places and are now in the text (list in §9). **No argument is changed,** so no fresh reader is needed for that reason. The proof rests on no computation. I wrote neither this page nor `leafy_ends_B`; all readers are AI models. **Status (helm, 1 Jan 2027, 01:30 UTC): Proved** (referee A, then this read; no argument changed). §10 is unrefereed.

**Result.** A tree in which only few nodes have a leaf as neighbour, and which is large even without its leaves, has an α-labelling. The proof is by hand. **Part 2 below is the result;** Part 1 is a special case, and is contained in a claim of Folz (Credit).

> **Theorem R.** *For every m there is n_m such that every tree with at most m nodes that are neighbours of a leaf, and with at least n_m nodes that are not leaves, has an α-labelling. So it is graceful.*

No condition on the number of leaves at a node, on degrees, or on the lengths of the stretches.
* **Part 1** (Kotzig's Remark 13, one bound for all shapes): a tree with at most ℓ leaves has at most ℓ such nodes. So for every ℓ all but finitely many trees with at most ℓ leaves have an α-labelling.
* **Part 2,** the form of the brief: *if T′ (T without some of its leaves) has at most m special nodes and at least n_m edges, T has an α-labelling.* (§6 shows that this is the same theorem.) It contains Theorem Q of [`leafy_ends_B.md`](leafy_ends_B.md), with a worse bound.
* *"Large without its leaves" is needed:* a tree of diameter 4 that is not a caterpillar has no α-labelling (Rosa 1967, **Classical**); three neighbours of one node, each with any number ≥ 1 of leaves, are an example.

![a node with three neighbours that have five leaves each, and a leg of 7 edges; its linear diagram](../../figures/few_leaves.png)

*A real small example (labelled by a solver, re-checked by [the script](../../src/figs/few_leaves_fig.py)). It was the suspected obstacle: node 22 has three neighbours 0, 3, 5 with leaves of their own. Their leaves lie in three groups, 25–20, 19–15 and 14–9, one after the other. The nodes 0, 3, 5 are not next to each other, so some lengths are left out between two groups; a few other nodes (here 22 and 12) stand among the leaves and take them. This is the new step, §3. With a leg of 1 to 6 edges instead of 7 there is no α-labelling (solver; also for 2, 3 and 8 leaves each).*

**Credit.** *Statement of Part 1:* Kotzig 1973 (Remark 13). *Proofs of Part 1:* Zhang, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026, claims it with the bound N−1 ≥ (2ℓ−3)[2^16(2ℓ−1)]^50000 (not checked by us, and not read for this page); [`WEAVE_SHORT.md`](../../src/blurred/WEAVE_SHORT.md) proves it with a computer-checked lemma. So this is at most a further, independent proof. *Method:* rows and strands, [`weave_B.md`](weave_B.md) (quoted W§) and the exchange of [`leafy_ends_B.md`](leafy_ends_B.md) (quoted Q§), both **Proved**; the scale argument and the clusters are from WEAVE_SHORT §1. *Nearest to Part 2:* Liu, [arXiv:2612.24069](https://arxiv.org/abs/2612.24069) (many leaves against few inner nodes, graceful); Barrientos and Krop, [arXiv:1402.0196](https://arxiv.org/abs/1402.0196) (enough added leaves make any tree graceful; seen in a search result only). Barrientos and Minion, [2017](https://doi.org/10.20429/tag.2017.040103): one tree with four legs of 3 edges (and the paths) keeps an α-labelling when any numbers of leaves are added at any nodes of *one side*; they ask for more such trees. Part 2 gives, for every m, all large trees with at most m special nodes, at any nodes of *both* sides; it says nothing about small trees. Folz, [21 Dec 2026](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf): Corollary 1.2 claims an α-labelling for every tree with at most c√N leaves, at every size. *That contains Part 1.* It does not contain Part 2, where the number of leaves is not bounded; there his Theorem 1.1 gives graceful labellings of large trees in which up to C·(leaves)²/N edges may miss the cut. (Statements read, proofs not checked, except Proposition 17.1, see §10.) No statement like Part 2 was found in our notes or in four web searches.

**Words** (besides those of W§1 and of Q)

| handle | plain meaning | example (picture) |
|---|---|---|
| special node | node of T′ that is an end of T′, or has three or more neighbours in T′, or lost a leaf | 22, 0, 3, 5, 2 |
| stretch | path of T′ between two special nodes, none inside | 22–4–…–2 |
| big node | a node with a large number of lost leaves, counted apart; a *small* number of lost leaves is treated as ordinary nodes of the tree | |
| T″ | T without the lost leaves of the big nodes | |
| cluster | special nodes joined by short stretches, with these stretches and all small lost leaves | 22 with 0, 3, 5 |
| exit | the start of a long stretch at a node of a cluster; out(D) = number of exits of D; ext(v) = number at v | 22 has one |
| e(v) | (number of neighbours in T″) − 2, long stretches included | 22: +2; 0, 3, 5: −1 |
| split point o_i | the place in row i where lost leaves can be slipped in (Q§4) | |
| g(v) | (place of v) − (split point of its row), bounded | |
| zone | the block of numbers in row i+1 that holds the lost leaves of the big nodes of row i | 25–9 |
| border | the change in a zone from the leaves of one big node to those of the next | near 20/19 |
| hole | a sum in a zone that no leaf uses | |
| main part | a row without its zone; "place" always means place in the main part | |

## 1. Scale and clusters

Let T, T′ be as in Part 2, with at most m special nodes, so at most m−1 stretches. The quantities are the lengths of the stretches and, for each node, its number of lost leaves (if > 0): at most 2m numbers. Let Φ be a function with Φ(κ) > 2mκ, fixed in §6, depending on m only. Put κ₀ = 1, κ_(j+1) = Φ(κ_j). The 2m+1 intervals (κ_j, κ_(j+1)], 0 ≤ j ≤ 2m, cannot all contain one of the quantities. So for some κ = κ_j *every quantity is ≤ κ (**short, small**) or > Φ(κ) (**long, big**).* If T′ has more than m·κ_(2m+1) edges, its longest stretch H is long.

Let T″ be T without the lost leaves of the big nodes. The small lost leaves are ordinary ends of T″. Take away the inside of the long stretches: what is left are the **clusters**, trees with at most m+2mκ nodes in all. In a cluster D, Σe(v) over its nodes is **E_D = out(D)−2**.

*Cut* one edge of H. Each of the two halves has k clusters, k−1 long stretches between them, and one more exit, at H: Σout(D) = 2k−1. So for the set F of clusters of a half

> **Σ_(v in F) e(v) = −1.** (1)

For given m and κ there are finitely many sets F (with the sides of the nodes and the marks "big").

## 2. Rows for the nodes of the clusters

**Lemma 1.** *Let F be as in (1), and not all clusters of F be paths whose only nodes with e ≠ 0 are ends of T″. Then every node v of F can be given a row ρ(v) ≥ 1 such that*
* *nodes joined by an edge of a cluster are in neighbouring rows, and ρ(v) ≡ side(v)+a (mod 2) for all v, for one a;*
* *Σ e(v)ρ(v) = 0.*

*Any number of nodes may be in one row.*

*Proof.* ("Neighbours", "branch node" = three or more neighbours, and "end" are meant in T″: exits count.) In each cluster choose first a **shape** f (whole numbers, neighbours differing by 1), then move it as a whole: ρ = f+r_D. This adds E_D·r_D to the sum. By (1) some cluster D* has E = −1, that is one exit.

*(A) Some E_D > 0.* Take shapes with values 0, 1 only. Mod 2, Σeρ ≡ Σe·side − a; choose a so that this is even. Choose the r_D for D ≠ D* with the right parity, ≥ 1, and one with E_D > 0 very large. The sum is 0 for exactly one r_(D*); it is ≥ 1 and has the right parity, since a change by 1 changes the sum by 1.

*(B) No E_D > 0.* Then E = −1 for D* and E = 0 for all others.
*D ≠ D* has two exits,* at p₁ and p₂ (perhaps p₁ = p₂). Shape: 0, 1, 0, 1, … on the path p₁p₂; every other node is one row above (f smaller by 1) its neighbour nearer to the path. In Σe·f = Σ_(edges)(sum of f at both ends)+f(p₁)+f(p₂)−2Σf the path gives 0 (an edge gives 1; each path node is counted twice and subtracted twice), and each node off the path gives (2f+1)−2f = 1. So **Σe·f = number n_D of nodes off the path, ≥ 0;** moving D changes nothing.
*D* with a branch node b,* exit at p. Shape: 0, 1, 2, … on the path from b to p; other nodes as before. Path of ℓ edges: edges Σ(2j−1), nodes −2Σj, exit +ℓ; total −ℓ+ℓ = 0. So again Σe·f = n_(D*), off the path. Put r_(D*) = n_(D*)+Σn_D: then the total sum is 0. *Rows:* at least two edges at b lead off the path. A node off the path that hangs at b is at most n_(D*)−1 steps away from it, so its row is ≥ 1; one that hangs at a later path node is at most n_(D*)−2 steps away from a row > r_(D*).
*D* without a branch node* is a path from an end u₀ to its exit at the other end. Shape: 0, 1, 2, … from u₀; Σe·f = 0, and r_(D*) = Σn_D. This is ≥ 1, unless no D has a node off its path, and that was excluded.
*Parity:* D* fixes a; each other cluster is moved up until all its rows are ≥ 1, and one row more if the parity asks for it. ∎

*Example.* Node b with three leafy neighbours z₁, z₂, z₃ and one exit: b in row 3, all three z in row 2: 2·3−3·2 = 0. All three must then stand near *one* split point. This is the obstacle named in the brief.

## 3. Several big nodes in one row

Stage i joins rows i and i+1. Suppose its sums (place)+(place) are to be o, o+1, … (o = o_i, the split point), and the big nodes of row i stand at

> x₁ = o < x₂ < … < x_k, with h_j := x_(j+1)−x_j ≥ 5.

They have c₁, …, c_k lost leaves, each c_j ≥ w. Put u := Σh_j = x_k−o.

**Lemma 2 (zone).** *A zone of Σc_j+u new numbers at the front of row i+1 can be filled such that*
* *each x_j gets its c_j leaves there;*
* *the other u numbers are nodes with two edges up, and none down, to 2u different ordinary nodes of row i (the set Z_i), all within 0.05w of x₁;*
* *the sums used are o, …, o+Σc_j+2u−1, once each.*

*Proof.* Cut the zone into blocks, in the order x₁, x₂, …: block j belongs to x_j. If all its numbers y were leaves of x_j, its sums y+x_j would be an interval, and **between block j and block j+1 exactly h_j sums would be left out,** as x_(j+1) = x_j+h_j. Nothing collides.
Let b be the first number of block j+1 and h = h_j. Choose different t₁, …, t_h, |t_r| ≤ 0.02w. At the numbers **y_r = b−t_r** (in block j if t_r > 0, in block j+1 otherwise) put no leaf, but the new nodes. Now there are 2h free sums: the h left-out ones b+x_j+r−1 (1 ≤ r ≤ h) and the h holes y_r+x_j or y_r+x_(j+1). Give to y_r the r-th left-out sum and the hole of y_(r+1) (y₁ after y_h). So its two upper neighbours are at the places

> (2) x_j + t_r + r−1 and x_j + t_r − t_(r+1) + [h if t_(r+1) ≤ 0].

Make the blocks longer by the number of new nodes in them, so that x_j still gets c_j leaves. Blocks have at least w numbers, so there is room. For random t's the places (2) are all different, also from the places of the nodes of F. First sum 0+x₁ = o, last (Σc+u−1)+x_k = o+Σc+2u−1. ∎

The sum of the places (2) at one border is 2h_jx_j+½h_j(h_j−1)+h_jν_j+τ_j, with **ν_j** the number of t_r ≤ 0 and **τ_j = Σt_r**. *We choose ν_j and τ_j first* (ν_j = 2, say; τ_j bounded), and for each t_r a short interval, such that the middles add up to about 0; then all t_r but the last are random, and the last is computed. So for given τ_j the sum of Z_i does not depend on the random choice.

**The rest of stage i.** Count places in row i+1 after the zone. The zone uses Σc+2u sums and Σc+u numbers. So the *main part* of stage i, D_i edges, has to have the sums

> **σ_i, …, σ_i+D_i−1, σ_i := o_i+u_i,** once each,

where each node of Z_i has no edge down in the main part. *The numbers c_j have dropped out* (as in Q Lemma 8): in stage i+1 all numbers of row i+1 and the next free sum are higher by what the zone adds (numbers Σc+u; sums Σc+2u, of which u is in σ_i). If k ≤ 1, u_i = 0 and this is Q Lemma 8.

## 4. The window: numbers

Rows 0, …, M; row 0 is the last row of the fan: w numbers, one edge up each but q (none). M = (last row of a node of F)+3. Row i has W_i numbers in its main part. **Edges of a node v of F:** its cluster edges, to rows ρ(v)±1, and *its ext(v) exits all go down.* So a cluster has no edges up but its own. All other nodes have two edges. Let e_i be the sum of e(v) over row i, **ε_i = e₀+…+e_i, v_i = 1+ε_i,** D₋₁ = w−1, ε₋₁ = 0.

**Lemma 3.** *o_i = (D_(i−1)+ε_(i−1))/2, and W_i = (D_(i−1)+D_i−e_i)/2+u_i.*
*Proof.* Row i has D_(i−1)+D_i = 2W_i+e_i−2u_i ends (a node of Z_i lacks one). In main places the first number of row i+2 is that of row i plus W_i; so o_(i+1) = σ_i+D_i−W_i = o_i+(D_i−D_(i−1)+e_i)/2. And o₀ = q = (w−1)/2 (W Lemma F). ∎

**Lemma 4 (balance).** *Write o_i+g(v) for the place of v in F, g(v) = 0 for the first big node of a row; let D_(M−1) = W_M = w and ε_(M−1) = −1. If all stages have the right sums and all nodes in rows < M the right number of edges, then the places of the edges that end in row M add up to 0+1+…+(w−1), as they must if each of its nodes gets one, if and only if*

> (3) ½Σ_(i<M) v_iD_i = G, with **G = Σ_v e(v)g(v) + Σ_i [u_i(u_i−1−ε_i) − Σ_(borders j of row i)(2h_jg_j+½h_j(h_j−1)+h_jν_j+τ_j)],** g_j = x_j−o_i.

*Proof.* Let S_i be Σ(edges down in the main part)·(place) over row i, in row M with (edges down) := 2−(edges up). To be shown: (3) says S_M = ½w(w−1).
Let E_i = Σ_(v in row i) e(v)·(place) − Σ_(Z_i)(place). The sum of stage i in two ways: S_i+[edges up of row i+1] = D_iσ_i+½D_i(D_i−1); and [edges up]+[edges down] of a row is W(W−1)+E. So S_(i+1) = S_i+W_(i+1)(W_(i+1)−1)+E_(i+1)−D_iσ_i−½D_i(D_i−1), and S₀ = W₀(W₀−1)−(½w(w−1)−q). Hence
S_M−½w(w−1) = q+Σ_(i<M)[W_i(W_i−1)+E_i−D_iσ_i−½D_i(D_i−1)].
Put in Lemma 3, W_i = W_i⁰+u_i. The terms without u, g and Z_i are W_i⁰(W_i⁰−1)−(D_i−e_i)o_i−½D_i(D_i−1), and their sum is −½Σv_iD_i−q, by the computation in Q Lemma 9. What is left in row i is Σe(v)g(v)+u_i(2W_i⁰+u_i−1−D_i)−Σ(Z_i), with 2W_i⁰−D_i = D_(i−1)−e_i. By §3, Σ(Z_i) = Σ_j(2h_jo_i+2h_jg_j+½h_j(h_j−1)+h_jν_j+τ_j), and Σ_j2h_jo_i = u_i(D_(i−1)+ε_(i−1)). So D_(i−1) cancels, and −e_i−ε_(i−1) = −ε_i. ∎

*So G depends on the small numbers g, h, ν, τ and the rows only, not on w, the D_i or the random t's.*

**Lemma 5 (choice of the small numbers).** *For F with rows as in Lemma 1 there are g(v), τ_j and D_i = w+δ_i (0 ≤ i < M), all g, τ, δ bounded in terms of F, such that*
1. *in each row the g(v) are different; the first big node has g = 0, the others larger g, two big nodes at least 5 apart;*
2. *in each stage the sums g(x)+g(y) of the cluster edges are different;*
3. *(3) holds; all o_i, W_i are whole; δ₀ = 1, δ_(M−1) = 0, W₀ = W_M = w, o_M = q;*
4. *σ_i ≥ q, W_i−(σ_i−q) ≥ w, W_i ≥ w.*

*Proof.* *1, 2.* Number the nodes of F by s = 0, 1, …. First big nodes of rows: g = 0. Other big nodes: g = 5·4^s. Nodes that are not big: g = ±5·4^s, minus if e(v) > 0, plus otherwise. A number ±4^s±4^r or ±4^s or 0 determines its terms (digits −1, 0, 1 in base 4). So a sum of two determines the edge; the sum 0 belongs to two first big nodes, one in each row, so to at most one edge.
*Parity.* Take δ_i ≡ v_i (mod 2). Then D_(i−1)+D_i ≡ e_i (also for i = 0, e₀ = 0, D₋₁ = w−1, δ₀ = 1) and D_(i−1)+ε_(i−1) is even.
*4.* σ_i−q = (δ_(i−1)+v_(i−1))/2+u_i for i ≥ 1, and 0 for i = 0; W_i−(σ_i−q)−w = (δ_i−v_i)/2. So **δ_i ≥ |v_i|** is enough.
*3.* Σ_(i<M)v_i = M+Σ_v e(v)(M−ρ(v)) = −Σe(v)ρ(v) = 0. So (3) says Σv_iδ_i = 2G. Both sides are even. v₀ = δ₀ = 1, and v_i = 0 from the last row of F on. So Σ_(1≤i<M)v_i = −1. Start with δ_i = |v_i| or 2 more, parities right.
 *If some v_i > 0 with i ≥ 1:* there are positive and negative ones, and their greatest common divisor is 1. So raising the δ_i by even numbers reaches every even value.
 *If not:* exactly one v_i is −1 and all others with i ≥ 1 are 0. Then 1−δ_i = 2G, δ_i = 1−2G; this is ≥ 1 if **G ≤ 0.** If there is a border, take its τ_j large enough. If there is none, all u_i = 0, every big node has g = 0, and G = Σe(v)g(v) ≤ 0 by the choice of signs. ∎

## 5. Filling the window

**Lemma 6.** *Let F, rows, g, δ be as in Lemmas 1 and 5, all big nodes having at least w lost leaves. If w = 3^(3t+2) and t is large enough (in terms of F), the stages can be filled, after the fan, so that: all nodes of F have their edges as in §4, and the lost leaves are in the zones; row M is in balance with w nodes with one edge up each; and the pieces are: one for each cluster D, containing D with every edge and no other node of F, with one strand for each exit, starting at the right node; and arcs. No cycle.*

*Proof.* This is Q Lemma 12 with more kinds of places; I go through it again and name what is new. "Bounded", "generic" as there.

**T and U.** In rows 1, …, M−1 choose ordinary nodes T_i (0 up, 2 down) and U_i (2 up, 0 down), |T_i|−|U_i| and ΣT_i−ΣU_i as the counts and (by the recursion in Lemma 4) the sums of the row ask: ΣT_i−ΣU_i is the sum of (1−edges up)·(place) over the ordinary nodes, a bounded multiple of w at most. A bounded number, at least 5 of each, all places between 0.40w and 0.44w; **all T_i and all but one of the U_i are random** (highest cells and top digit fixed, all lower cells independent and uniform), in intervals so short (in terms of F, not of w) that the last U, which is computed, stays in this range. *(That the T_i are random is needed: a ladder starts at each T_(i+1) and takes out an edge with mark 1−T.)* Row M needs none: the number is right, as W_M = w = D_(M−1), and the sum by (3). The required sum of T_i, U_i does not contain the random t's of the zones, as the sum of each Z_i is fixed (§3). So the T_i, U_i of different rows, the t's and the ladder places are independent of each other.
*Ranges:* nodes of F at q+(bounded); nodes of Z_i within 0.05w of q.

**What stage i needs.** *Names* in row i are place−(σ_i−q), in row i+1 places. The sums are to be q, …, 3q+δ_i. By Lemma 5 both rows contain the names 0, …, w−1. Start with a base stage (Q Lemma 1) whose **default rule is φ everywhere.** (τ and the groups Γ_l of Q§5 are not needed: no node of F has an ordinary edge up.)

**Cluster edges (new).** A cluster edge (x, y) from row i to row i+1 has names with x+y = 2q+(bounded): a sum between q and 3q, with hat q+(bounded). *Put it in, and take out the base edge (x̄, ȳ) of the default rule that has exactly the same sum.* So no sum is changed, whatever it is: nothing has to be brought into range. By Lemma 5.2 these sums are different. In all but boundedly many lowest cells the hat has nine-digit 4 and mark 1, the top digit is 4; so x̄ has nine-digits 4, marks 2, and ȳ has 4 and 0. (φ(4) = 4. A hat q+(bounded) differs from q in boundedly many lowest cells: a carry or borrow stops at a nine-digit 4 with mark 1.)

**Count.** Compared with the base stage so changed:

| | one edge too few | one too many |
|---|---|---|
| row i | T_i; names < 0 or ≥ w; q if i = 0; each x̄; v in F with ext(v) ≥ 2, ext(v)−1 times | U_i; Z_i; v in F with ext(v) = 0 |
| row i+1 | U_(i+1); places ≥ w; each ȳ | T_(i+1); every v in F |

*(v in F has, besides its cluster edges, ext(v) edges down and none up; the base stage gives one each.)* **Direct edges** as in Q: for j = 1, …, δ_i put in (x, 3q+j−x), x random near 0.75w; then both are too many once. Now in each row "too few" and "too many" are equally many (all D_i edges are there), and every place that is too many is so exactly once and has still its base edge.

**Ladders** as in Q: from each place too many to one too few, over 2 to 59 random ordinary places, steps at most 0.02w; the base edges at all places but the last are taken out and put in again one step further. All distances are at most 0.75w, so 60 steps are enough. Edges taken out at random places have top digits with sum 8; at nodes of F this holds by default (4, 4). So all hats of sums taken out are in [4w/9, 5w/9], and each sum put in differs from its partner by at most 0.02w.

**Repair.** Apply Q Lemma 7, with the additions (i)–(iii) of the fresh reader, to a_l (taken out for ladders) and b_l (put in). Σa_l = Σb_l, since ends and wanted sums have the same total (Lemma 4). Let F₀ be the set of edges called F there: all base edges taken out so far, *also the (x̄, ȳ), whose sums are not missing,* and the edges of the ways up below. The cluster edges, the direct edges and the edges put in by ladders are not base edges of the stage and are never exchanged. *Condition 3,* marks of hats, up to known carries:

| edge | mark |
|---|---|
| taken out at an upper place x (ladder) | −x |
| taken out at a lower place y | 1−y |
| b_l | x_l+x_(l+1), or y_l+y_(l+1)+1 |
| at v in F in the upper row | constant 2 (v has marks 1) |
| at v in F in the lower row | constant 0 |
| (x̄, ȳ) | constant 1 |

* *Constant marks (new: more than one of a kind).* Three classes, far from each other. Within a class the marks are near and the rule is the same, φ; the edges are different. That is what condition 3 allows. Two edges of one class may even have the same mark: with the same rule they still are two edges of one base stage. In the first two classes the edges are among the a_l: two *near* a_l are the case added by the fresh reader (i), which is now really used. *What is needed there:* the edge r of the exchange with a_l must have another mark than **every** edge of the class and than the edge r of every other a_l′ of the class. In the cells where r ≠ a_l is forced and which are not among the lowest t/100, all edges of the class have the mark digit of a_l, so the first is clear. For the second, J_l and J_l′ are never neighbours (a spacer stands between), the difference of their B's contains two w's that neither uses, and so J_l′ can be clean (r′ = a_l′) in the cell where J_l has r ≠ a_l. The pairs are treated one by one, so the size of a class does not matter.
* *Random ones.* x, y are in U_i, Z_i, T_(i+1), ladder places or direct edges. Each b_l contains a random ladder place that the other one of the two edges compared lacks or has with another coefficient (a ladder has at least two inner places). Two places of Z_i at the same border: by (2) their marks are t_r+const, t_r−t_(r+1)+const. The only relation is Σt_r = τ, with all h ≥ 5 coefficients 1. A sum or difference of two forms (2) has at most four of the t's and is not 0 mod 3: t_r±t_s, t_r±(t_s−t_(s+1)), (t_r−t_(r+1))±(t_s−t_(s+1)), for r ≠ s where the sign is minus. So it is not a multiple of the relation. Different borders, rows, and T, U: independent. A computed U is ± the other T's and U's of its row, at least nine of them; the few other places in a comparison cannot cancel them all. So it is as good as random.

So every two marks, except those within a class, differ in each cell with probability ≥ ⅔ whatever stands below; generic they are far. Q Lemma 7 gives all sums as wanted, stage by stage.

**Ways up.** From each U in a row up by both edges, and **from each node of Z_i up by its one edge,** to row 0. *Claim:* apart from the first step from a U they consist of base edges in the default rule or in the first step's own; they meet no T, no other U, no node of F, no name < 0 or ≥ w; in row 0 they end at different places ≠ q, no two in the same arc.
In each step marks go down by 1, up to renaming (bounded, carries generic end soon). Marks at a way: U−s; y−s with y the last random place of the ladder ending at this U; and the forms (2) minus s. All are not constant, so far from F, q, the new names and the constant classes. Two of them differ by a form that is not 0 mod 3, as above. Places x, x′ of row 0 are in one arc if P(x)+P(x′) = w−2, which at the marks means x+x′ ≡ 0 above the lowest cells (Q§5); the sum of two of the forms is not constant, as above. ∎(Claim)
These edges are in F₀, so the exchanges do not touch them.

**Pieces.** Take away one of the two edges up of each U and of each new node in a zone; contract each cluster to a point. Then every point has at most one edge up, so each piece is a tree with one top: an arc of the fan, a T, q in row 0, or a cluster. (Lost leaves hang at their node.) Give the edges back. A U, or a zone node, joins the two pieces to which its two ways lead. By the claim these are two different arcs of the fan, and no arc is reached by the ways of a second one. So two arcs become one piece; no cycle; pieces with top a T, q or a cluster are not joined to anything. In particular two clusters are never in one piece. Counting Σ(degree−2) = −2 over a piece: with top a cluster it has E_D+2 = out(D) strands, any other has two and is an arc. Each strand of D goes down from one of its exits. ∎

## 6. Proof of Theorem R

*The two forms.* Let T have at most m neighbours of leaves and at least n nodes that are not leaves. Take away all leaves: T′. Every end of T′ is such a neighbour, so T′ has at most m ends, at most m−2 branch nodes and at most m nodes that lost leaves: at most 2m special nodes, and at least n−1 edges. So the form of Part 2 (for 2m) gives Theorem R. *(Conversely, for T′ as in Part 2 the neighbours of leaves are special nodes of T′ or neighbours of ends of T′: at most 2m.)*

Let now T, T′, κ, T″ be as in §1. If T is a caterpillar: Rosa 1967. N″ is the number of edges of T″; **lost leaves of big nodes are counted in no length, number of edges or number of strands.** We follow W§§6–9 as Q§6 does.

1. **Width.** For given m and κ there are finitely many F. Fix for each the rows and small numbers, and one w = 3^(3t+2) ≥ 40m² for which Lemma 6 holds for all of them.
2. **A half with rows by Lemma 1:** the fan, started on the side that suits a, then the window of Lemma 6.
3. **The other kind of half:** every cluster is a path with e = 0 except at the one end u₀. No small lost leaf hangs at it (that would be another end, or give a node with e > 0), except that u₀ itself may be one. D* begins at u₀: put u₀ at the free place q of the last row of the fan, on its side, and use Q Lemma D (§7 there, with Lemma C; both belong to the part P⁺, also **Proved**) for D*: one stage for each node, whatever its number of lost leaves. For each further cluster first K or K+1 plain stages that bring a strand of an arc to q (W Lemma 2), whichever gives the right side, then Lemma D. The strand of its first node goes up and round the arc, that of the last goes down: one for each of its two exits. Each further cluster uses up one arc; there are fewer than m, and q ≥ 20m²−1 arcs.
4. **Now** each half ends with a row in balance with w strands: for each cluster one piece with one strand for each exit, and arcs. This is "Result" in W§7, with *cluster* in place of *special node*.
5. **Number of edges.** Add to one half s rows W5.3 (2w+2 edges each), with K plain stages before each, 0 ≤ s < w, such that the number U of edges of both halves is ≡ N″ (mod w); possible as w is odd. U ≤ B, where B depends on m and κ only. N″ = U+Rw.
6. **Side of the second half** (turned over by W Lemma T). In T all nodes on this side of the cut, lost leaves included, have together an odd sum of degrees (V nodes, V−1 edges and a half). So an odd number of them has odd degree. If they were all on the wrong side, the number of high nodes of odd degree would not be ≡ N (mod 2), N the number of edges of T.
7. **The long part** is W§§8–9 for T″, its long stretches and their exits. What is used there: at most m long stretches; each has one strand at each of its two ends, on the right sides; all else are arcs; two strands of one stretch S ≠ H belong to different pieces; U ≤ B; N″ ≥ 3K_m, K_m := w(1250mD+50B+300), D = K+2; each long stretch has at least K_m edges; the longest one, H, has at least N″/m; w ≥ 40m². The last but one: N″ ≤ (m−1)λ_H+2mκ edges, and λ_H > Φ(κ) > 2mκ. If H is the only long stretch, all strands are H's, and W§9 alone is needed.
 **Φ(κ) := max(3K_m, 2mκ+1).** It depends on m and κ only, and Φ(κ) ≥ w; so big nodes have at least w lost leaves, as Lemma 6 asks.
8. **The end.** The short stretches and small lost leaves are in the clusters and right from the start. In a window the zones lie in rows ≤ M−2, so row M is in balance. In a half of item 3 the leaves of the last node may stand in front of the last row; they are finished numbers, and Lemma D says that the main part is in balance, which is all that W Lemma T uses. All places 0, …, N−1 are used once, the numbers of both sides without a gap, and the graph is T. As in W§9 this is an α-labelling. ∎

n_m = m·κ_(2m+1)+1 for the form of Part 2: explicit in principle, enormous.

## 7. What comes from where

*Taken over from WEAVE_SHORT and read again as reader B:* §1 (scale, clusters, (1)), the idea that a cluster has only its own edges upwards, and the sides and lengths in §6. They hold. *Not used:* its Lemmas 9, 10, 10′ (the computer check) and the three stages with computed places of its Lemma 11.

*New here, in the order of risk (each now checked by referee A and by me):*
1. **Lemma 6, condition 3.** Constant marks now occur several at a time, so case (i) of the fresh reader in Q Lemma 7 (two near numbers a_l) carries weight. There are no other edges with constant marks, once the T's are random.
2. **Lemma 2 and the forms (2):** two ways up from one border; the relation Σt_r = τ.
3. **Lemma 4:** the formula for G (checked by program with exact numbers).
4. **Lemma 1 (B):** rows ≥ 1, and that row 1 may be used. **Lemma 5.3,** the case G ≤ 0.
5. **§6.3:** the halves that are only paths.

*Machine-only steps: none.*

*Why §7.2 of [`PENDANT.md`](../../src/blurred/PENDANT.md) is no contradiction:* its impossible windows begin with a row in balance, where the excesses add up to 0. Here a window comes directly after the fan, and holds all clusters of its half.

*What is still missing for more:* m growing with the tree, see §10.

## 8. Programs (not needed for the proof)

`sh notes/proofs/check_few_leaves_B/run.sh` (about 20 minutes; parts 1 to 5 singly), [output](check_few_leaves_B/run.out).
* [`window.py`](check_few_leaves_B/window.py) builds §§2–5 for random sets of 1 to 4 clusters with numbers of about 300 digits; big nodes get between w and w² leaves. **14 of 14 windows right,** with up to 28 nodes, 21 big nodes, 8 of them in one row, 105 zone nodes, and 10,000 to 258,000 edges changed. Checked: rows, split points counted from the first number on, zone sums, the balance law, all edges taken out are base edges with different marks (or one class with the default rule), ends and sums exact; then from every cluster, T, U and zone node the *whole* piece is followed up through all rows and the fan: a tree, right degrees, one cluster with all its edges or none, right number of strands. §§2–4 alone (rows, places, zones, balance): 41,000 of 41,000. *Controls:* with one exchange left out, or one neighbour of a zone node moved, it is refused.
  *Not as on the page:* smaller g's found by search; T and U between 0.1w and 0.44w; longer steps in the ladders; free choice among allowed splits, so that t ≈ 100 is enough.
* [`three_ends.py`](check_few_leaves_B/three_ends.py), a solver on small whole trees. One node with three neighbours that have c leaves each, and a leg: for c = 2, 3, 5, 8 *none* with a leg of 1 to 6 edges, and an α-labelling for legs of 7, 8, 10, 12 edges. With two such neighbours, c = 5 and 8: none for legs of 2 and 3 edges, one for 1, 4–8, 10, 12. *So here the needed size does not seem to grow with the number of leaves, as the theorem says.*
* *Not done:* a whole tree built by this proof (w is too large to write out).
* **Reader B's own programs** (no code of the two above): [`window.py`](check_few_leaves_readerB/window.py) with [`exchange.cpp`](check_few_leaves_readerB/exchange.cpp). Results in §9.

## 9. Reader B: changes and checks

**Changes, all of them words; no argument changed**
1. *§5, T and U (referee A):* the T_i are random too. Without it the edges taken out at T_(i+1) would be a fourth kind with constant marks.
2. *§5, condition 3, constant marks:* written out what case (i) of the fresh reader has to give here (r against every edge of the class, and r against r′), why the size of a class does not matter, and that two edges of a class may have the same mark.
3. *§5, Repair:* (x̄, ȳ) belongs to F₀ though its sum is not missing; the edges put in are never exchanged. The computed U is explained, not quoted.
4. *§2 (referee A):* branch node, end and neighbours are meant in T″. And "one or two rows up" was too little for a cluster with long parts off its path: moved up as far as needed.
5. *§4, Lemma 4:* D_(M−1) = w is assumed as well (the proof uses it; Lemma 5 gives it).
6. *§6.3 (referee A):* Lemmas C and D of Q§7 are used. The sentence on small lost leaves in a path cluster was not exact; the number of arcs is counted.
7. *§6.8:* "zones lie in rows ≤ M−2" is true for windows only. In the other kind of half the last node's leaves can stand in front of the last row; this does no harm, and the reason is given.
8. *§3:* the places (2) also differ from those of F. *§6.1:* F depends on m too.

*Not in the proof:* status lines, the order of the parts in the Result, Credit (Barrientos–Minion and Folz), §§7–10.

**By hand:** everything in §§1–6. In particular (1); all sums in Lemma 1; (2), its sum and the last sum of a zone; Lemma 3, the telescoping of Q Lemma 9 and the terms with u in Lemma 4; the parities and the three cases of Lemma 5; hats and marks of (x̄, ȳ); the count "too few = too many"; condition 3 for each pair of kinds; ways, arcs, pieces; §6 against W§§6–9 (excess −1, U ≤ B, N″ ≤ (m−1)λ_H+2mκ, odd degree sum, H the only long stretch). **Machine-only: nothing.**

**By program** (`python3 window.py SEED COUNT [cells] [rows|skip|zone]`, needs g++)
* **24 of 24 windows of Lemma 6 right** (seeds 1–14 and from 40 on; 90 cells, numbers of about 130 digits): 1 to 3 clusters, up to 4 big nodes in one row and 31 zone nodes, 11 of them in the case G ≤ 0, 16,177 to 970,108 edges taken out. Draws with more than 2,500 places T and U were left out from seed 40 on, for time. Built with the page's ranges for T, U (0.40–0.44w), t (≤ 0.02w) and ladder steps (≤ 0.02w). Checked: split points, counted from the first number on; zone sums; balance; every edge taken out is a base edge, no two with the same mark unless both follow the default rule; ends and sums exact; from every cluster, T, U and zone node the whole piece followed through all rows and the fan: a tree, right degrees, at most one cluster, which is complete, out(D) strands.
* *Controls:* one exchange left out, or one edge of a zone node moved by 1: both refused.
* *§§2–4 alone* (rows, small numbers, zones, split points, balance, T and U): 800 of 800, of these 715 with two or more big nodes in a row and 185 in the case G ≤ 0.
  *Not as on the page:* small g's (§10), and in each cell a random allowed choice in place of the rule of Q Lemma 7. The solver's results in §8 on small trees were not repeated.

## 10. Own lead: how many nodes with leaves may a large tree have?

Let n be the number of nodes that are not leaves. *Short answer: this method should reach m of order log log n; beyond about 1.1·√n the statement is false.*

**Above √n it is false (Folz's argument).** *Take m legs of L edges each at one node, L even. If mL > 3/sin²(π/(2L+2)) − 4, there is no α-labelling.* As 1/sin²x is about 1/x², this is m > 1.22·L for large L, so n is about 0.8·m². So n_m ≥ c·m², and "large" in Theorem R has to grow with m. This is Proposition 17.1 of [Folz](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) for equal even legs and no edge missing the cut; I followed its proof, which is short:
* N = mL. Centre and tips are on one side, say the low one, with a = N/2+1 numbers; the other has b = N/2. Let the centre have the number a−1−c.
* *Measure from the gap:* node v gets x_v = its distance to the last number on its side before the gap, and an edge of length k has k = x_u+x_v+1. *Measure from outside:* x_v = distance to 0 or N, k = N+1−(length); now k ≥ x_u+x_v+1. Let t be min(c, b) in the first case and min(a−1−c, b+c) in the second. As c ≤ a−1 = b, these are c and N/2−c, with sum N/2.
* Put p_v = max(0, t−x_v), so p = 0 at the centre and each value 1, …, t occurs twice. Each edge has p_u+p_v ≥ 2t+1−k. As Σ(p_u−p_v)² = Σ2p_u²+2p_v²−(p_u+p_v)², and a tip has one edge, Σ_edges(p_u−p_v)²+2Σ_tips p² ≤ 8Σ_(j≤t)j² − Σ_(j≤2t)j² = t(2t+1).
* On a leg p begins with 0 at the centre; one step back to 0 after the tip is paid by the tip's term. So the left side is at least 4sin²(π/(2L+2))·Σp², with Σp² = t(t+1)(2t+1)/3. Hence t+1 ≤ 3/(4sin²(π/(2L+2))). Add both: N/2+2 ≤ 3/(2sin²(π/(2L+2))). ∎

*So next to diameter 4 there are trees of arbitrarily large diameter without an α-labelling:* enough equal legs.

**From below: log log n instead of a tower (sketch, not checked by anyone else).** As written, Lemma 5 has g = 5·4^s with s up to mκ; so w, and Φ, are exponential in κ, and n_m is a tower of height about 2m. Small g's do as well: choose them one after the other, first the big nodes with g = 0, then each other node with its prescribed sign, avoiding the at most ν² values that would make two sums of a stage equal, and the few too near to another one (ν = number of nodes of F, at most m+2mκ). Then all g, h, u, rows, δ and the number of edges changed are bounded by powers of ν. The failures in Lemma 6 and in Q Lemma 7 have probability at most (1−c)^t each, so t ≥ C·log ν is enough, and w, B, K_m and Φ(κ) are at most (mκ)^C with an absolute C. Applying Φ about 2m times gives log n_m ≤ C′^m, that is *m ≤ c·log log n.* My program uses such g's. To get a power of n, the 2m scales have to go: a cluster may then not be treated as bounded, and stretches of middle length would need their own rows.
