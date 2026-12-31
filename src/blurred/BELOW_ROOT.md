# Stretches of length (ln N)³ are enough: bounded degree, no large differences

31 Dec 2026 · answers [the brief](../../notes/briefs/2026-12-31_below_root.md) · continues [`weave_B.md`](../../notes/proofs/weave_B.md) (W§) and [`spread_B.md`](../../notes/proofs/spread_B.md) (S§) · **status: Proved; read [`below_root_B.md`](../../notes/proofs/below_root_B.md)**, reader B's clean proof, with five wordings corrected ([referee A](../../tools/meet/referee/below_root_A.md): stands with three clarifications: in §6 the first gift for x = 0 is at most 2R+22h, which changes nothing; in §4 the number of edges is "a fixed number plus 2s" because all sortings at widths below w are chosen before the s rows; the sides of the second part are chosen relative to z₂)

A *stretch* is a bare path between two nodes that are leaves or branch nodes; its length is its number of edges. ln is the natural logarithm.

> **Theorem 12 (unrefereed).** *Let a tree have N edges, m stretches and all degrees at most Δ. If every stretch has length at least*
>
> *10⁸·Δ²·(ln N)³ and at least 10⁵·Δ·√((N/m)·ln N),*
>
> *then the tree has an α-labelling. So it is graceful.*

N/m is the average length of a stretch. So the second condition only says that the shortest stretch is not much below the *square root of the average* one. [Theorem 11](../../notes/proofs/spread_B.md) asks for √N itself. *Example:* a balanced binary tree with each edge replaced by a path of ℓ edges: ℓ ≥ C·(ln N)³ will do, where Theorem 11 needs ℓ of the order of the number of leaves.

> **Corollary (unrefereed; rests on Theorem 12 and [Theorem V](../../notes/proofs/vanishing_B.md)).** *For each Δ there are c′ > 0 and n₁ such that every tree with n ≥ n₁ nodes, all degrees at most Δ, whose longest stretch is at most n^(c′) times its shortest, is graceful.*

*In particular:* take any tree of degree at most Δ **in which no node has exactly two neighbours**, and replace every edge by a path of the same length ℓ, any ℓ ≥ 1. All but finitely many of the trees made in this way are graceful. *(Corrected by the helm, 31 Dec: without the words in bold the case ℓ = 1 would be every large tree of bounded degree, which does not follow: a node with two neighbours makes the stretches unequal.)* The gap named in the brief, n^c < ℓ < √N, is closed for trees whose stretches are not too unequal. **What stays open** for bounded degree: few leaves, and short stretches next to very long ones (§8).

![a spider with three legs in rows of 1, 2, 3, 3, 3, 4, …, 9 numbers; the same tree; its linear diagram](../../figures/below_root.png)

**The idea, on a real tree** ([script](../figs/below_root_fig.py), re-checked there: numbers 0–113, lengths 1–113). In the fan every row has one number more than the row before, because its middle node has no edge up and two edges down. After row 3 the rows stay at 3 numbers. Node 5 is the branch node: it is the middle of its row, but it has an edge up as well. So **the rows can start to grow again at any place, and this costs one branch node.** Now do it with many copies side by side: with g branch nodes in one row, every row is longer by g than the one before.

*Prior work.* The method is that of W and S; what they credit applies here. Equal subdivision of a tree *already known to be graceful*: Burzio, Ferrarese 1998. One long stretch: Kotzig 1973. *Subdividing each edge once* can destroy α-labellings (Huang, Kotzig, Rosa 1982), so some lower bound on ℓ is needed for α. Theorem V: many leaves. The sister result, all large trees of bounded degree are harmonious: [Müyesser, Pokrovskiy](https://arxiv.org/abs/2509.05280). Claims for all large trees (Younso) are unchecked and not used. Two short web searches found no statement like the Corollary.

**Words** (others as in W§1, S)

| word | plain meaning | example |
|---|---|---|
| g copies side by side | position x of a small row becomes the g positions xg, …, xg+g−1 | g = 3: position 1 becomes 3, 4, 5 |
| growing step | rows of ug numbers become rows of 3ug, by g branch nodes | picture: u = 3, g = 1 |
| last leaf | one of the leaves given to a branch node of a growing step; it is placed when the growing ends | the leaf in the last row of 9 |
| track | a block of 9 positions (equal digits from 3² on), followed from row to row by P | |

## 0. The coarse count (idea by idea)

Balanced binary tree, m stretches of length ℓ, N = mℓ, w of order m. On paper:

| idea of the brief | count | verdict |
|---|---|---|
| 1. branch nodes in the fan | one copy: +1 per row, still w²/2 edges. **g copies: from u to w in log₃(w/u) steps of 2u rows, about u·w edges** | survives; done here |
| 2. a wider first row | g copies of a fan side by side cannot stand at the very beginning: their smallest sum is (g−1)/2, so the first (g−1)/2 places would stay empty; they need a row in balance before them, and that is the growing step | absorbed in 1 |
| 3. no second fan | not needed: the second fan is the first one turned over | dropped |
| 4. recursion over widths 3^i | this is what the growing steps do; no stretch is joined while the rows are narrow, and none needs to be | absorbed in 1 |
| 5. the wall: w ≥ (N+1)/(diameter+1) | w ≥ about m/ln m; we use w ≥ 80m | no obstacle |

So there is **no √N barrier for constructions in rows**; S§9 was the barrier of a fan that grows by one.

## 1. Copies side by side

**Lemma 14.** *Take rows with sizes u₀, u₁, … and stages with edges x → y between them, such that for every stage the sums x+y are s, s+1, …, each once, and the places go on without a gap. Let the first row be in balance as a row of u₀ numbers, u₀ odd. Let g be a power of 3. Replace every row of u_i numbers by one of g·u_i numbers, and each edge x → y by the g edges*

> *xg+α → yg+P(α), α = 0, …, g−1 (P for g positions).*

*Start at any row of g·u₀ numbers in balance. Then again the places go on without a gap. The graph consists of g disjoint copies of the small one. If the small sequence ends in balance with a row of u numbers, u odd, the large one ends in balance with gu.*

*Proof.* The sum is g(x+y)+(α+P(α)), and α+P(α) runs over q_g, …, 3q_g, that is g consecutive numbers, q_g = (g−1)/2. So a stage with sums s, …, t has the sums gs+q_g, …, gt+3q_g, each once. In the small sequence put D = F−A−A′ before a stage (F the next place, A and A′ the starts of the two rows); "no gap" says D = s. In the large one D must be gs+q_g. This is right at the beginning: q_(gu₀) = (gu₀−1)/2 = g·q_(u₀)+q_g. Afterwards F, A, A′ all grow by g times what they grow in the small sequence; so D−q_g is always g times the small D. The same equation gives the balance at the end. Copies: following the edges, α is moved by P in each stage, so copy α of the first row is joined only to P(α), P²(α), …; two edges that meet in a node of the small graph meet in the copies. ∎

So all rows of W§5 can be used **g at a time**: a row 5.1 or 5.2 of width w/g for g branch nodes (g pairs) with equal numbers of own and other leaves; a row 5.3 of width w/g for **2g** more edges.

## 2. The growing step

**Lemma 15.** *Let a row of u = 3^k′ numbers be in balance, u ≥ 81Δ. Let v be a branch node of degree d ≤ Δ on the side of this row, and let its d−2 leaves be all on v's side (case O), or all on the other side (case X). If strands of different arcs stand at d−1 (in case O: d−2) certain positions, there are at most 2u+2 stages after which*
* *the row is in balance and has 3u numbers;*
* *v has one edge up and d−1 down, the d−2 leaves are placed, and every other new node has two edges;*
* *no cycle has been made, no two old pieces have been joined, and all new pieces without v or its leaves are arcs.*

*Proof.* q = (u−1)/2; all its digits are 1.

**First stage: v begins the growing.** Case X: a = 0, b = d−3. Case O: a = d−3, b = 0. The next row has b+u+1 numbers. Below, "x → θ(x)" is a plain stage.

* *a even:* v at q, own leaves at q±δ, δ = 1, …, a/2. Edges p → P(p), with the edges of q±δ given to q (W§5: only exchanges sums). Also q → u, u+1, …, u+b, sums 3q+1, …, 3q+1+b. v has 1+a+(b+1) = d−1 edges down.
* *a odd (so b = 0):* v at r = q+1, one own leaf at q+2, the others at r±9δ, δ = 1, …, (a−1)/2. The map θ adds 1 to every digit, but on the lines of direction 1 with last digit 1 it subtracts 1 from digit 1; it is plain (W§3: lines reversed). The last two digits of q, q+1, q+2 are 11, 12, 20, those of the images 02, 20, 01, with all higher digits equal. So θ(q) = θ(q+2)+1. Give the edges of q and of q+2 to v: the sums q+θ(q), q+2+θ(q+2) become q+1+θ(q) = q+2+θ(q+2) and q+1+θ(q+2) = q+θ(q): the same two. The edges of r±9δ go to v by the digit identity for the digits from 2 on (as in 5.2). Now q has no edge down; give it q → u, sum 3q+1. v has 3+(a−1) = d−1 edges down.

So the sums are q, …, 3q+1+b, each once. In the next row the positions 0, …, b−1 are leaves (case X), with one edge, up; they have the strands of P⁻¹(0), …, P⁻¹(b−1).

**The rows grow, as in the fan.** Let h = q+1, so 2h = u+1. Not counting the b leaves, the row has 2h numbers, each with one edge up. For h = q+1, …, q₃ := (3u−1)/2 take the stages of W§4:

| | edges | sums |
|---|---|---|
| from 2h to 2h+1 numbers | i → h+1+i and h+i → i, 0 ≤ i < h | h, …, 3h−1 |
| from 2h+1 to 2h+2 numbers (not after the last h) | h+i → i and i → h+1+i, 0 ≤ i ≤ h | h, …, 3h+1 |

In the first table for h = q+1 the b leaves stand before the others, so all positions of the upper row and all sums are larger by b. *No gap:* after the first stage D = F−A−A′ is (q+u+1+b)−u = q+1+b = h+b. ✓ After a stage from a row of size n₁ with n₂ edges D becomes D+n₂−n₁. The first table has 2h edges, from a row of 2h+b (b only the first time): D = h. The second has 2h+2, from a row of 2h+1: D = h+1. ✓ At the end D = q₃ with 3u = 2q₃+1 numbers: **in balance.** *Degrees:* as in W§4: each node has one edge up and one down, except the middle node h of each row of 2h+1 numbers: none up, two down (an arc begins). In the last row the middle q₃ has no edge up, and nothing yet below.

**The last leaf.** All rows of odd size are on v's side. *Case O:* the last leaf is the node q₃ itself; then a plain stage P gives it its edge. *Case X:* q₃ begins an arc: the stage P and one more edge q₃ → 3u, sum 3q₃+1; the next row has 3u+1 numbers and is on the other side; its position 0 is the last leaf; position p ≥ 1 goes to P(p−1), as in 5.1 with b = 1. In balance again. *Whose strand ends at this leaf?* That of position 3u−1 of the row before, as P(3u−1) = 0. The top position of a row of 2h+1 numbers, 2h, goes to h (second table, i = h), and h goes to (h+1)+1+h = 2h+2, the top of the next row of odd size (first table for h+1, i = h). So the strand is at the top in all rows of odd size. In the first such row it comes from i = h−1 = q of the row after v, which is position q+b there; so from the strand at **P⁻¹(q+b)** beside v.

**The strands needed** are those at v, at its own leaves, at P⁻¹(i), i < b, and at P⁻¹(q+b) (case X only). *They are different:* as b, d ≤ u/81, the two highest digits are 1, 1 at the first two kinds, 2, 2 at the third, and 0, 0 at the last. Each of these strands ends in v or in a leaf. Every new node has at most one edge up, so no cycle appears and no two old pieces are joined. A new piece contains exactly one new node without an edge up: a middle node (an arc) or q₃ in case O (the last leaf). *Stages:* 1 up to 2h = u+1, then 2u−1 up to 3u, then 1 or 2. ∎

**With g copies** (Lemma 14): g branch nodes of the same degree, on the same side, all their leaves on one side, make the width grow **from ug to 3ug in at most 2u+2 stages**. Each stage has at most (3u+1)g edges.

## 3. Constants

Let λ be the shortest length and Δ ≥ 3 (a path is Classical). N ≥ mλ, m ≥ 3.
1. **w = 3^k,** the smallest power of 3 with w ≥ 80N/λ; so m ≤ w/80, w < 240N/λ, k ≥ 5, and k ≤ log₃N ≤ 0.92 ln N.
2. **u:** the smallest power of 3 that is ≥ 81Δ and ≥ 4Δ²w/m; if this is larger than w, put u = w. So u < 243Δ+12Δ²w/m.
3. **K = 40k²+2** (Lemma S of S§2: any even permutation of at most 3^k strands in any number ≥ K of plain stages).
4. **h = 230Δ²k³+27kΔ²w/m,** the bound for the height of an upper part. **V = 4(K+3)** ≤ 161k² ≤ h/60.
5. **R ≥ 1000h** (shown in §5).

*(If u = w, Δ may be larger than w/81. Then there are no growing steps, and W§5 needs only Δ ≤ L ≤ m ≤ w/80.)*

## 4. The two upper parts

**Supply.** B is the number of branch nodes, L of leaves; L = 2+Σ(d−2), m = L+B−1. So m ≤ (Δ−1)B+1 ≤ ΔB, and L ≥ B+2. Let u < w. Then w/u ≤ m/(4Δ²), so **B ≥ 4Δ·w/u.** Let τ be the side with more leaves, at least L/2 ≥ 2Δw/u+1.
Take a leaf z₂ away. For each of the two parts, and for i = 0, 1, …, k−k′−1 (u = 3^k′), choose g = 3^i branch nodes of the same degree d and the same side, and g(d−2) leaves of side τ. *Possible:* all steps together use 2Σ3^i = w/u−1 branch nodes. So at least (4Δ−1)w/u are there each time; they are of at most 2(Δ−2) kinds, so some kind has more than 2w/u > g. Before the last choice fewer than (w/u)(Δ−2)+1 leaves are used up, so more than (Δ+2)w/u−1 of side τ are left (z₂ included in the count), and g(d−2) ≤ (Δ−2)w/(3u). ∎
The side of the chosen nodes decides between case O and case X. "Gives" is only a count by sides, as in W§6.

**Second part:** the fan of width u with z₂ at its middle, a plain stage, then the k−k′ growing steps. **First part:** the leaves left are 1+Σ(d−2) over the branch nodes left, so Lemma 3 (W§6) applies to them: a centre, single branch nodes with an even number of own leaves, pairs. Build:
1. the fan of width u with the centre (W§7);
2. the k−k′ growing steps, i = 0, 1, …; now the width is w;
3. the other single nodes and the pairs, **sorted by kind** (side; degree; number of own leaves; for a pair the two degrees). There are at most Δ² kinds. n nodes or pairs of one kind take ⌊nu/w⌋ rows with w/u copies and at most 2 rows for each smaller power of 3;
4. s more pairs of edges, 0 ≤ s < w, by rows 5.3 with g copies: s = Σ of powers 3^j ≤ w/9, at most 8 times the largest and 2 times each other: at most 2k+4 rows.

Before each growing step, and each row of 3 and 4, one sorting: K or K+1 stages, whichever gives the right side.

**Are there enough arcs?** A strand is *special* if its piece contains a special node. In step 2 with g = 3^i the width is ug ≥ 81Δg, and the nodes placed so far have at most 3Δg special strands (a node of degree d and its d−2 leaves have 2d−2). So at least 0.48ug arcs, and at most Δg ≤ ug/81 strands are needed. From then on there are at most 2m−1 < w/40 special strands, so more than 0.487w arcs; rows of 3 need at most 2Δw/u ≤ 2w/81 (if u = w: at most 2L ≤ w/40).
*Rows 5.3 need 2g ≤ 2w/9 different arcs, and we take arcs of length at most 8h.* A stage has at most 1.12w edges, so at most 1.12wh edges are made; fewer than 0.14w arcs are longer than 8h. So more than 0.34w are left. ∎ As in S§3: **every arc has at most 18h edges at the end;** a piece from a special node to one of its strands at most 2h; the caps, arcs of the second part, at most 2h, as nothing is joined there; there also a special piece has at most 2h.

**Height ≤ h.** Fan and centre: u. Growing steps: k(2u+K+3). Rows of 3: at most Bu/w+2kΔ², and Bu/w ≤ mu/w < 243Δ/80+12Δ² ≤ 13.1Δ² (if u = w, this bound for u holds too); with k ≥ 5 at most 4.7kΔ² rows, each with at most K+3 stages. Rows 5.3: (2k+4)(K+3) ≤ 2.8k(K+3). Sum: at most 2.2ku+(K+3)·k·(1+4.7Δ²+2.8) ≤ 2.2ku+5.2kΔ²·40.2k². With u from §3 and 2.2·243Δk ≤ 7.2Δ²k³ this is at most 217Δ²k³+26.4kΔ²w/m ≤ h. ∎

**s and R.** Both parts end in balance with w numbers. The second is turned over (Lemma T). Modulo w the number of edges outside the long part is a fixed number plus 2s, so there is one s < w for which it is ≡ N; then N = U+Rw with U ≤ 2.24wh. *The side of the second part is right,* by W§7: the degrees in it (z₂, branch nodes, d−2 leaves for each) add up to 1+Σ(2d−2), an odd number, so it has an odd number of nodes of odd degree. That argument counts degrees only; it does not need that the second part comes from cutting an edge.

## 5. R is large

N/w > λ/240, so R > λ/240−2.24h, and R ≥ 1000h follows from **λ ≥ 240,600h.** With k ≤ 0.92 ln N and w/m < 240N/(λm):

h ≤ 180Δ²(ln N)³ + 5970·Δ²·ln N·(N/m)/λ.

The first summand times 240,600 is at most λ/2 as λ ≥ 10⁸Δ²(ln N)³. The second is at most λ/2 as λ² ≥ 10¹⁰Δ²(N/m)ln N, while 2·240,600·5970 < 2.9·10⁹. ∎ Also λ ≥ 80N/w ≥ 80R.

## 6. Shares and passing on

As S§§4–5, with two differences: a stretch may have its ends in different parts, or both in the second; and many exchange rows may stand at the same height.

**Shares.** Give each strand of a special node to one of its stretches. S_i has x_i ∈ {0, 1, 2} strands from above, 2−x_i from below. *First gift:* for x_i = 2 one cap, for x_i = 1 nothing, for x_i = 0 one arc. Then S_i has as many strands from above as from below, and between R and 2R+20h edges. *A further gift* is an arc and a cap: 2R to 2R+20h edges. The strands of all pieces above and of all below are w each, so once the first gifts are set aside for all stretches, as many arcs as caps are left. (There are more than w/80 of both.)
Order the stretches in any way. For i < m go on giving to S_i as long as Λ_i−F_i > R+10h (Λ_i, F_i: wanted and given lengths of S₁, …, S_i added up). S_m gets all the rest.
*Claim: |Λ_i−F_i| ≤ R+10h for i < m.* The first gift leaves F_i ≤ Λ_(i−1)+R+10h+2R+20h < Λ_i, as λ_i ≥ 80R. Each further gift is made only while the difference is above R+10h and adds at most 2R+20h. *The gifts do not run out:* if they did, only first gifts and special strands of the m−i later stretches would be left, so N−F_i ≤ (m−i)(2R+20h) < (m−i)80R ≤ N−Λ_i, so F_i > Λ_i, and nothing more would be wanted. *Even:* as in S§4, since all special nodes are on the right sides. ∎
The share c_i (strands of S_i in a row) satisfies c_i(R+10h) ≥ λ_i−2(R+10h) ≥ 78R−20h, so **c_i ≥ 77**; also for S_m.

**Passing on.** e_i = (Λ_i−F_i)/2, |e_i| ≤ 0.505R. For each i < m two pairs of exchange rows between S_i and S_(i+1), with r−r′ = e_i+x and −x, |x| = ⌈R/10⌉, x with the sign of e_i, exactly as in S§5. They stand between 0.1R and 0.9R in open rows (r mod V ≥ K+3). *Nothing else is asked,* also not that they have different heights: a pair can be moved along at least Z = ⌊0.19R⌋ positions; each of its two rows excludes at most Z/4+V/4 of them; Z/2−V/2 > 0.

**Tracks.** Let g exchange rows stand in one period, which begins at row t; g ≤ 4m ≤ w/20 < w/9. Rows t to t+K: one sorting. From then on to the end of the period every stage is P, except inside exchanges. A track is a block of 9 positions with equal digits from 3² on; P carries blocks to blocks. Give each exchange row its own track. W§5.4 changes P only inside one block in each of its two stages. It is written there for the block q−4, …, q+4, but it is right in every block: if the block above is number T and the one here T′, all sums are 9(T+T′) plus those of the table, the numbers 4, …, 12, the same as with P. So exchanges on different tracks do not disturb each other, at the same height or not.
The four strands of an exchange must be in row r−1 ≥ t+K at the places 4, 5, 3, 7 of its track; trace these back to row t+K by P. All 4g positions are different. S gives in at most 4 exchanges in all. As in S§5 it has at every moment at least 69 strands, at most 2 of them special, so at least 33 arcs: choose 16 strands of 16 arcs in row t. The sorting brings them there (Lemma S′). An arc that begins in this period is not used again in it. So only different arcs are joined, and no cycle appears. ∎

**The end.** More than K stages before row R; there one sorting. The sequences:

| from above | sequence |
|---|---|
| x = 2 | E, cap, arc, cap, …, arc, cap, E′ |
| x = 1 | E (above), cap, arc, cap, arc, …, cap, arc, E′ (below) |
| x = 0 | E (below), arc, cap, arc, …, cap, arc, E′ (below) |

The caps are those of the share. If the permutation is odd, exchange the two strands of one arc. Then every stretch is one path of the right length between the right nodes, and the result is the given tree with an α-labelling, word for word as in S§6. ∎ **(Theorem 12)**

## 7. The Corollary

Let c be the number of Theorem V for Δ (we may take c ≤ 1), and c′ = c/4. Let n be large, λ the shortest and λ′ ≤ n^(c′)λ the longest length; let the tree have at least 3 leaves.
* **λ ≥ n^(c/3).** The first condition of Theorem 12 holds. N/m ≤ λ′ ≤ n^(c/4)λ, so the second follows from λ ≥ 10¹⁰Δ²·n^(c/4)·ln N, which holds.
* **λ < n^(c/3).** Then λ′ < n^(7c/12), so m ≥ N/n^(7c/12). As m ≤ 2L−3, there are more than ½·N·n^(−7c/12) ≥ n^(1−c) leaves, and Theorem V applies. ∎

Here "graceful" cannot be replaced by "has an α-labelling": Theorem V does not give one.

## 8. What stays open, and own leads

1. **Unequal stretches.** The second condition is the price for w ≥ 80N/λ: *every* stretch gets at least 77 strands, so one very long stretch makes the rows wide while there are few branch nodes to make them grow. For few leaves this is S again (√N). *Lead:* let long stretches take part in the growing in some other way, or lay a very long stretch partly outside the rows.
2. **Short stretches among long ones,** pendant ones above all. For bounded degree this is now the whole question between Theorem V and Theorem 12.
3. **The degrees.** Δ² is from the sorting by kinds. Copies in one row may have different numbers of own leaves (the digit identity works in each copy by itself), only b must be equal; this would save a factor Δ. Without any bound on the degrees one needs growing steps with different degrees in one row.
4. **(ln N)³** is k rows with one sorting of 40k² stages each. Translations as in S§3 could make it (ln N)². Not worked out.

## 9. What was checked by program

None of this is needed for the proof. `sh src/blurred/below_root.sh`; [program](below_root.py), [output](below_root.out). Rows, sorting and the final check (which sees only the edges and the given tree) are those of W and S.

* **The upper parts alone** (Lemmas 14, 15; rows 5.1, 5.2, 5.3 for many nodes at once): degrees 3, 4, 5, 6, leaves on either side. Places without a gap, degrees, no cycle and the pieces are tested from the edges only. All right. *How much is saved:*

| width w | first width u | edges of the wide start | edges of a fan of width w |
|---|---|---|---|
| 729 | 27 | 104,503 | 265,720 |
| 6,561 | 27 | 3,189,631 | 21,523,360 |
| 19,683 | 27 | 13,332,194 | 193,710,244 |

* **Whole trees, built in one pass, nothing corrected:** random trees with 25 to 81 stretches, degrees 3 to 6, all sides mixed or all special nodes on one side. **16 of 16 right** in the listed run (12 with w = 729, N about 7.3·10⁷; 4 with w = 2,187, N about 2·10⁸; up to 36 exchange rows in one period). While parameters were being tried there were also stops, because at these small widths too few nodes of one kind, too few arcs, or too uneven shares were there; and two failed assertions, both from slips in the program that were then mended (the last leaf's strand, §10; a gap of a single stage between two periods). No wrong tree.
* *What the runs do not show:* a tree with stretches below √N. In these trees the average stretch is 170 to 400 times √N; the constants of the page are far out of reach. They have w between 22m and 63m in place of 80m, R between 5 and 52 heights in place of 1000, and few strands are moved by 3-cycles in place of a sorting. That the count goes below √N rests on the proof.

## 10. For the referee

The new steps are few: Lemma 14 (D = gs+q_g), Lemma 15 (the first stage with a odd; where the last leaf's strand comes from), the supply in §4, tracks in §6. *Two mistakes were found by hand and mended before any whole tree came out:* the last leaf's strand was taken at P⁻¹(q) in place of P⁻¹(q+b), and tracks were counted in row r−1 in place of one common row, so that two could have met. The smallest place to attack: Lemma 15 in case X with d = 4.
