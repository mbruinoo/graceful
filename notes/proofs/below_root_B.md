# Bounded degree and no very unequal stretches: stretches of length (ln N)³ are enough (reader B, 31 Dec 2026)

> **Theorem 12.** *Let a tree have N edges, m stretches and all degrees at most Δ, Δ ≥ 3. If every stretch has length at least*
>
> *10⁸·Δ²·(ln N)³ and at least 10⁵·Δ·√((N/m)·ln N),*
>
> *then the tree has an α-labelling. So it is graceful.*

> **Corollary (with [Theorem V](vanishing_B.md)).** *For each Δ there are c′ > 0 and n₁ such that every tree with n ≥ n₁ nodes, all degrees at most Δ, whose longest stretch is at most n^(c′) times its shortest, is graceful.*

**Reader B's verdict: both hold, no argument is changed.** Five sentences of [`BELOW_ROOT.md`](../../src/blurred/BELOW_ROOT.md) needed other words or numbers (§10); one of them (the number of edges in a stage) was false as written, without harm. **Status of Theorem 12 and the Corollary: Proved** (31 Dec 2026, set by the acting helm: referee A and reader B passed them, no argument changed; no mathematician has read it yet). §9 is new and unrefereed. The proof is by hand and rests on no computation. All readers are AI models. [Brief](../briefs/2026-12-31_below_root_readerB.md) · [referee A](../../tools/meet/referee/below_root_A.md) · [own check](check_below_root_B/).

A *stretch* is a bare path between two nodes that are leaves or branch nodes; its length is its number of edges; ln is the natural logarithm. N/m is the average length of a stretch, so the second condition says that the shortest is not much below the square root of the average one. *Example:* a balanced binary tree with every edge replaced by a path of ℓ edges, ℓ ≥ C(ln N)³. [Theorem 11](spread_B.md) needs ℓ of the order of the number of leaves there. *Also:* take any tree of degree at most Δ in which no node has exactly two neighbours, and replace each edge by a path of ℓ edges, any ℓ ≥ 1; for each Δ all but finitely many of these trees are graceful.

![a spider with three legs in rows of 1, 2, 3, 3, 3, 4, …, 9 numbers; the same tree; its linear diagram](../../figures/below_root.png)

*The new idea on a small tree: the rows can begin to grow again at any place, and that costs one branch node (node 5). With g copies side by side every row is longer by g than the one before.*

*Method and prior work.* The rows of [`weave_B.md`](weave_B.md) (W§) and the shares of [`spread_B.md`](spread_B.md) (S§), both **Proved** and taken as given; what they credit applies here. Equal subdivision of a tree already known to be graceful: Burzio, Ferrarese 1998. One long stretch: Kotzig 1973. Some lower bound on the lengths is needed for α: subdividing each edge once can destroy α-labellings (Huang, Kotzig, Rosa 1982).

**What is quoted:** rows in balance and plain stages (W§3), the fan, (∗) and turning over (W§4), the special rows 5.1, 5.1′, 5.2, 5.3, 5.4 (W§5), Lemma 3 (W§6), the parity of the sides (W§7), Lemma S and S′ (S§2). All else is written out.

**Words.** Row, position, stage, strand, arc, cap, piece, special node, exchange row, in balance: W§1. "Up" is towards the first row; q = (w−1)/2 for a row of w numbers. For a row on one side, starting at A, with A′ the first free number of the other side and F places used, put **D = F−A−A′**: the next stage must have the small sums D, D+1, …; in balance means D = q.

| word | plain meaning | example |
|---|---|---|
| g copies side by side | position x of a small row becomes the g positions xg, …, xg+g−1 | g = 3: position 1 becomes 3, 4, 5 |
| growing step | rows of ug numbers become rows of 3ug, by g branch nodes | picture: u = 3, g = 1 |
| last leaf | a leaf counted to a branch node of a growing step, placed when the growing ends | the leaf in the last row of 9 |
| case O, case X | the d−2 leaves counted to the node are all on its side (own) / all on the other side | |
| track | a block of 9 positions (same digits from 3² on), followed from row to row by P | |

"Counted to" is only a count by sides, as in W§6; which leaf is whose neighbour plays no part.

## 1. Copies side by side

**Lemma 14.** *Take a sequence of rows of u₀, u₁, … numbers with stages between them, whose places go on without a gap. Let u₀ be odd and the first row in balance. Let g be a power of 3. Replace each row of u_i numbers by one of g·u_i, and each edge x → y by the g edges*

> *xg+α → yg+P(α), α = 0, …, g−1 (P for g positions).*

*Start at any row of g·u₀ numbers in balance. Then the places again go on without a gap; the new graph is g disjoint copies of the small one; and where the small sequence has a row of u numbers in balance, u odd, the large one is in balance too.*

*Proof.* Put q_n = (n−1)/2. The sum of a new edge is g(x+y)+(α+P(α)), and α+P(α) takes the g values q_g, …, q_g+g−1 once each (W§3). If the small sums are D, …, D+e−1, once each, the large ones are gD+q_g, …, gD+q_g+ge−1, once each. So "no gap" asks for D_large = g·D_small+q_g before every stage. At the beginning D_large = q_(gu₀) = g·q_(u₀)+q_g. ✓ In a stage F, A, A′ grow in the large sequence by g times what they grow in the small one, so the equation stays true. It also gives the balance at the end. *Copies:* α is moved by P in every stage, whatever the edge. So all edges that meet in a small node meet in its copies, and copy α of the first row only ever meets copies P(α), P²(α), …. ∎

*If g nodes or leaves are to be attached to old pieces, the strands at all needed positions of all copies must belong to different arcs.* Then no two copies are joined through an old arc. In what follows this is always asked for.

So the rows of W§5 may be used g at a time: rows 5.1, 5.2 of width w/g for g branch nodes or pairs of one kind, a row 5.3 of width w/g for 2g edges more than two plain stages.

## 2. The growing step

**Lemma 15.** *Let a row of u = 3^(k′) numbers be in balance, u ≥ 81Δ. Let v be a branch node of degree d, 3 ≤ d ≤ Δ, on the side of this row, in case O or X. If the strands at certain d−1 positions (case O: d−2) belong to different arcs, there are at most 2u+2 stages after which*
* *the row is in balance and has 3u numbers, each with one edge up;*
* *v has one edge up and d−1 down, the d−2 leaves are placed on their side, every other new node has two edges;*
* *there is no cycle, no two old pieces have been joined, and every new piece without v or its leaves is an arc.*

*Proof.* q = (u−1)/2; all its digits are 1. Put a = d−3, b = 0 in case O and a = 0, b = d−3 in case X.

**The first stage.** The next row gets u+1+b numbers.
* *a even.* v is at q; own leaves at q±δ, 1 ≤ δ ≤ a/2. Take p → P(p), but give the edges of q±δ to v; by the digit identity (W§5) this only exchanges their sums. Add q → u, u+1, …, u+b, with sums 3q+1, …, 3q+1+b. Edges of v downwards: 1+a+(b+1) = d−1.
* *a odd* (so case O, b = 0). v is at r = q+1, one own leaf at q+2, the others at r±9δ, 1 ≤ δ ≤ (a−1)/2. The map θ adds 1 to every digit, only on the lines in direction 1 with digit 0 equal to 1 it subtracts 1 from digit 1; it is plain (W§3). The last two digits of q, q+1, q+2 are 11, 12, 20; those of their images 02, 20, 01, and the higher digits of the three images are equal. So θ(q) = θ(q+2)+1. Give the edges of q and q+2 to v: q+1+θ(q) = (q+2)+θ(q+2) and q+1+θ(q+2) = q+θ(q), the same two sums. The leaves r±9δ have last digits 12, so θ is P there, and the digit identity for the digits from 2 on (all 1 in r) lets v take their edges; 9δ ≤ (u−9)/2 since a < u/81. Now q has no edge down; give it q → u, sum 3q+1. Edges of v downwards: 3+(a−1) = d−1.

In both cases the sums are q, …, 3q+1+b, once each, and each number of the next row has one edge up. In case X its positions 0, …, b−1 are leaves; they end the strands that stood at P⁻¹(0), …, P⁻¹(b−1).

**The rows grow.** Not counting these b leaves the row has u+1 = 2h numbers with h = q+1. For h = q+1, …, q₃ := (3u−1)/2 take the stages of the fan:

| from, to | edges | sums |
|---|---|---|
| 2h → 2h+1 numbers | i → h+1+i and h+i → i, 0 ≤ i < h | h, …, 3h−1 |
| 2h+1 → 2h+2 numbers (not after the last h) | h+i → i and i → h+1+i, 0 ≤ i ≤ h | h, …, 3h+1 |

In the very first of these, positions of the upper row and sums are larger by b, as the b leaves stand in front.

*No gap.* A stage with e edges out of a row of n numbers changes D by e−n. After the first stage D = q+(u+1+b)−u = h+b ✓ (h = q+1). After the first table D becomes h+b+2h−(2h+b) = h ✓. After the second it is h+(2h+2)−(2h+1) = h+1, right for the next h ✓. At the end the row has 2q₃+1 = 3u numbers and D = q₃: in balance.
*Edges at a node.* A row of 2h numbers: one up, one down each. A row of 2h+1: one up, one down, but the middle h has none up and two down (an arc begins). In the last row the middle q₃ has none up.

**The last leaf.** All rows of odd size are on v's side. *Case O:* the last leaf is q₃; one stage P gives it its edge. *Case X:* q₃ begins an arc: take the stage P and the edge q₃ → 3u, sum 3q₃+1. The next row has 3u+1 numbers and is on the other side; position 0 is the last leaf, position p ≥ 1 goes to P(p−1). That is the end of a row 5.1 with b = 1: in balance again.

*Whose strand ends at the last leaf in case X?* That of position 3u−1, as P(3u−1) = 0. The top position 2h of a row of 2h+1 numbers goes to h (second table, i = h), and h goes to 2h+2, the top of the next row of odd size (first table for h+1, i = h). So this strand is at the top in every row of odd size. In the first of them it comes from i = h−1 = q, that is position q+b of the row after v, and there from **P⁻¹(q+b)** in the row of v.

**The strands needed** stand at v and its own leaves; in case X at v, at P⁻¹(i), i < b, and at P⁻¹(q+b). That is d−2, and 1+(d−3)+1 = d−1. *They are different:* b < u/81, so the two highest digits are 1, 1 at q; 2, 2 at P⁻¹(i); 0, 0 at P⁻¹(q+b).

*Pieces.* Every new node has at most one edge up, so there is no cycle and no two old pieces are joined. Each new piece contains exactly one new node without an edge up: a middle node (then it is an arc), or q₃ in case O (the last leaf). An arc one of whose strands ends in v or in a leaf becomes the piece of that special node. *Stages:* 1 from u to 2h = u+1; then 2u−1 to 3u; then 1 or 2. ∎

**With g copies:** g branch nodes of one degree, on one side, all leaves counted to them on one side, take the width from ug to 3ug in at most 2u+2 stages, of at most (3u+1)g edges each.

## 3. Constants, in this order

A path has an α-labelling, so let the tree have at least 3 leaves; m ≥ 3. λ is the shortest length; N ≥ mλ.

1. **w = 3^k**, the smallest power of 3 with w ≥ 80N/λ. So m ≤ w/80, w < 240N/λ ≤ N, k ≥ 5, k ≤ ln N/ln 3 ≤ 0.92·ln N.
2. **u = 3^(k′)**, the smallest power of 3 that is ≥ 81Δ and ≥ 4Δ²w/m; if it is larger than w, put u = w. So u < 243Δ+12Δ²w/m in both cases.
3. **K = 40k²+2.** By Lemma S any even permutation of at most 3^k strands is done in every number ≥ K of plain stages. K+3 ≤ 40.2k².
4. **h = 230Δ²k³+27kΔ²w/m**, a bound for the height of an upper part (§4).
5. **V = 4(K+3)**, the period in §6; V ≤ 161k² ≤ h/60.
6. **R**, the number of stages of the long part; R ≥ 1000h (§5).

If u = w there are no growing steps, and u ≥ 81Δ may fail. Then the rows of W§5 are used at width w only, and need d ≤ L ≤ m ≤ w/80, as in S§3.

## 4. The two upper parts

### 4.1 The supply

B is the number of branch nodes, L of leaves; L = 2+Σ(d−2) and m = L+B−1. So m ≤ (Δ−1)B+1 ≤ ΔB and L ≥ B+2.

*Let u < w.* Then w/u ≤ m/(4Δ²), so **B ≥ 4Δ·w/u.** Let τ be the side with more leaves: at least L/2 ≥ 2Δw/u+1. Take any leaf z₂ away. For each of the two parts, and in it for i = 0, 1, …, k−k′−1, choose g = 3^i branch nodes of one degree and one side, and g(d−2) leaves of side τ, all from what is still there.

*It is possible.* All choices together use 2·Σ3^i = w/u−1 branch nodes. So at least (4Δ−1)w/u branch nodes are there each time. They are of at most 2(Δ−2) kinds (degree, side), so some kind has more than 2w/u of them, and g ≤ w/(3u). *Leaves:* z₂ and all earlier choices together take at most 1+(w/u−2)(Δ−2) leaves; so at least 2Δw/u−(Δ−2)w/u = (Δ+2)w/u of side τ are there, and at most (Δ−2)w/(3u) are asked for. ∎

*What is left for the first part:* (leaves left) = L−1−Σ_chosen(d−2) = 1+Σ_left(d−2), the equation Lemma 3 needs (its proof uses nothing else); more than 3Δw/u branch nodes are left. The first part's own steps are placed besides these.

*Let u = w.* Nothing is chosen, the second part has only z₂, and L−1 = 1+Σ(d−2) over all branch nodes.

The side of the chosen nodes against τ decides between case O and case X.

### 4.2 What is built

**Second part:** the fan of width u whose last row is on the side of z₂, z₂ at its middle, a plain stage, then its growing steps i = 0, 1, …. *Its sides are chosen relative to z₂.*

**First part:** apply Lemma 3 to what is left: a centre; single branch nodes with an even number of own leaves; pairs on one side, with odd numbers of own leaves and no others. Build
1. the fan of width u with the centre (W§7; for a branch node as centre the leaves at q±δ, δ < Δ/2, end different arcs, as in 5.1′);
2. the growing steps i = 0, 1, …, k−k′−1; the width is then w;
3. the other single nodes and the pairs, *sorted by kind:* side, degree, number of own leaves; for a pair the side and the two degrees. If a kind has n members, write n = c·(w/u)+(digits in base 3): c rows with w/u copies, and at most 2 rows with g copies for each smaller power g of 3. All these rows are g copies of a row of width w/g ≥ u;
4. rows 5.3 with g copies for s = Σg, 0 ≤ s < w, g = 3^j ≤ w/9: at most 8 rows with g = w/9 and 2 with each smaller g, so at most 2k+4 rows.

Before each growing step and each row of 3 and 4 there is one sorting: K or K+1 stages, whichever puts the row on the right side.

*There are at most Δ² kinds.* Singles: 2·Σ⌊d/2⌋ over 3 ≤ d ≤ Δ, at most Δ²/2−2. Pairs: with t ≤ (Δ−1)/2 odd degrees and two sides t(t+1) ≤ Δ²/4. ∎

*The rows have room.* Width at least 81Δ: δ < d/2 and b < d stay below the bounds of 5.1 (δ ≤ (u/9−1)/2, b < u/9), and 9δ < 9d/2 < q−8 in 5.2.

### 4.3 There are enough arcs

A strand is *special* if its piece contains a special node. A branch node and the leaves counted to it have together d+(d−2) = 2d−2 special strands, a centre at most 2d−1.

*Before growing step i* the width is ug, g = 3^i, and the special strands are at most 2Δ−1+(g−1)(Δ−1) ≤ 3Δg ≤ ug/27. So at least 0.48ug arcs, and at most Δg ≤ ug/81 different ones are needed.
*Afterwards* there are never more than 2m−1 < w/40 special strands, so **more than 0.487w arcs.** Rows of 3 need at most 2Δ·w/u ≤ 2w/81 (if u = w: at most 2L ≤ w/40).

*Rows 5.3: 2g ≤ 2w/9 different arcs are needed, and we take arcs of length at most 8h.*
> *Number of edges.* A row 5.3 with g copies has 2w+2g ≤ 2.23w edges in its two stages (the first alone has w+2g, up to 1.23w). Every other stage at width w has at most 1.02w; a growing stage has at most (3u+1)g ≤ 1.02w. **So a part of height at most h has at most 1.12wh edges.**

Arcs have no edge in common, so fewer than 0.14w of them are longer than 8h; more than 0.34w are left. A row 5.3 uses 2g arcs and leaves 2g (g joined, g new). ∎

### 4.4 The height, and the length of the pieces

*Fan and centre:* u stages. *Growing steps:* at most k(2u+K+3). *Rows of 3:* at most Bu/w+2kΔ² of them. Here Bu/w ≤ mu/w < 243Δ/80+12Δ² ≤ 13.1Δ², so as k ≥ 5 at most 4.7kΔ² rows, each with at most K+3 stages. *Rows 5.3:* at most (2k+4)(K+3) ≤ 2.8k(K+3). Sum: at most

> 2.2ku+(K+3)k(1+4.7Δ²+2.8) ≤ 2.2ku+5.2kΔ²·40.2k² ≤ 217Δ²k³+26.4kΔ²w/m,

as 2.2·243Δk ≤ 7.2Δ²k³. The difference to h is at least 13Δ²k³ ≥ 585k² > K+3. **So the height is at most h−(K+3).** The second part is lower still.

**Every arc has at most 18h edges at the end.** Each strand gets one edge per stage. An arc that was never joined has at most 2h. A joined arc comes from two arcs that had at most 8h each when they were chosen, before the sorting. If j ≤ K+3 stages later they are joined and n stages remain from the choice to the end, they gain at most 4j+2(n−j) = 2n+2j ≤ 2(n+K+3) ≤ 2h edges in all. If the new arc is chosen again it is at most 8h long then.
**A piece from a special node to one of its strands has at most 2h edges:** special nodes are placed before the first row 5.3, so they only end arcs that were never joined. In the second part nothing is joined: **each cap has at most 2h edges,** and so has each of its special pieces.

### 4.5 s, R, and the side of the second part

Order of the choices: (i) z₂, the supply, all rows and all sortings up to step 3, in both parts. They depend only on the tree and on sides: in the first part of the given nodes, in the second relative to z₂. Not on s, R, or on where the second part will come to lie. So the number of edges built so far is a fixed number U₀. *It need not be a multiple of w: fans, growing steps and their sortings have smaller widths.* (ii) Step 4: its sortings are plain stages of width w, and a row with g copies has 2w+2g edges. So the total U is ≡ U₀+2s (mod w). As w is odd there is exactly one s, 0 ≤ s < w, with U ≡ N. (iii) **N = U+Rw** defines R, a whole number. U ≤ 2.24wh.

Both parts end in balance with w numbers. The second is turned over (Lemma T); its last row becomes **row R**, the last row of the first part is **row 0**, R stages of w edges apart. *Row R has a side, given by row 0 and R. The turned-over part is laid there, and its nodes are then all on their right sides or all on the wrong ones.* **They are on the right ones** (W§7): each edge has one high end, so N ≡ the number of high nodes of odd degree (mod 2), in the given tree and in what is built. The nodes of the first part are right. The degrees of the special nodes of the second part add up to 1+Σ(d+(d−2)), an odd number, so an odd number of them have odd degree, and turning all sides would change the parity. This uses degrees only, not that the part came from cutting an edge. ∎

*Result.* In row 0 and in row R there are w strands each. Each special node has one piece, containing no other special node, with as many strands as it has neighbours; all other pieces are arcs above, caps below.

## 5. R is large

N/w > λ/240, so R > λ/240−2.24h, and R ≥ 1000h follows from **λ ≥ 240,600h.** With k ≤ 0.92·ln N and w/m < 240N/(λm)

> h ≤ 180Δ²(ln N)³+5970·Δ²·ln N·(N/m)/λ.

240,600 times the first summand is below 4.4·10⁷Δ²(ln N)³ ≤ λ/2. For the second: 2·240,600·5970 < 2.9·10⁹, and λ² ≥ 10¹⁰Δ²(N/m)·ln N; so it is at most λ/2 too. ∎ **Also λ ≥ 80N/w ≥ 80R.**

## 6. Shares and passing on

### 6.1 The shares

Give the strands of each special node, one each, to the stretches that start there. Let E_i, E_i′ be the two strands of S_i, and x_i ∈ {0, 1, 2} the number of them that come from above. A strand crossing the long part has R edges there; *it is counted with the piece above.*

| x_i | first gift | crossing strands above = below | edges with the first gift |
|---|---|---|---|
| 2 | one cap | 2 | 2R to 2R+6h |
| 1 | nothing | 1 | R to R+4h |
| 0 | one arc | 2 | 2R to 2R+22h |

A *further gift* is an arc and a cap: 2R to 2R+20h edges. Set all first gifts aside; at most m ≤ w/80 arcs and caps are needed, and there are more than 0.48w of each. Then every stretch has as many strands from above as from below. Both rows have w strands. So as many arcs as caps are left.

Order the stretches S₁, …, S_m in any way. Λ_i is the wanted, F_i the given total length of S₁, …, S_i. For i = 1, …, m−1: S_i gets its first gift, then further gifts, any that are left, as long as Λ_i−F_i > R+10h. S_m gets all the rest.

**Claim.** *|Λ_i−F_i| ≤ R+10h for i < m, and Λ_i−F_i is even.*
*Proof.* Let it hold for i−1. After the first gift F_i ≤ Λ_(i−1)+3R+32h < Λ_(i−1)+80R ≤ Λ_i. A further gift is made only while the difference is above R+10h and adds at most 2R+20h; so the difference never falls below −(R+10h), and in the end it is at most R+10h.
*The gifts do not run out.* Arcs and caps run out together. If they had, with Λ_i−F_i > R+10h, only the strands and first gifts of the m−i later stretches would be left, so N−F_i ≤ (m−i)(2R+22h) < (m−i)·80R ≤ N−Λ_i, and F_i > Λ_i: a contradiction.
*Even.* An arc and a cap have an even number of edges, both ends being in one row. With x_i = 2 or 0 the pieces of E_i and E_i′ lead from one row to the two ends of S_i, and the crossing strands add 2R; with x_i = 1 there is one path from end to end, alternating between the sides, without the gifts. All special nodes are on their right sides, so in each case the number is ≡ λ_i (mod 2). ∎

S_m gets the length N−F_(m−1), all edges being given out.
**Each share is at least 77.** Let c_i be the number of strands of S_i in a row. S_i has at most c_i(R+11h) edges and at least λ_i−2(R+10h) ≥ 78R−20h. So c_i ≥ (78R−20h)/(R+11h) > 77.1 as R ≥ 1000h. The same for S_m, which has at least 79R−10h. Σc_i = w.

### 6.2 The exchange rows

Let e_i = (Λ_i−F_i)/2, a whole number, |e_i| ≤ 0.505R. *An exchange row from S to S′ in row r* (W§5.4): four strands of S, of four different arcs, are joined in two pairs in row r; two arcs begin there; one goes to S′, one to S. From then on S has two strands fewer and S′ two more. The edges above row r stay with S.

One such row in row r from S_i to S_(i+1) and one in row r′ back: F_i grows by 2(r−r′), whichever comes first, and no other F_j changes. For each i < m take two such pairs, with r−r′ = e_i+x and r−r′ = −x, |x| = ⌈R/10⌉, x with the sign of e_i. Together they change F_i by 2e_i. So **if all rows can be placed, F_i = Λ_i for all i < m, and all lengths are exact.** The differences are between 0.1R and 0.606R in size.

**The places.** All exchange rows stand between 0.1R and 0.9R. Divide the rows into periods of V, beginning at row 0; row r is *open* if r mod V ≥ K+3. Only open rows are used. **Nothing else is asked: rows of different pairs may stand at the same height or next to each other.** A pair of difference δ can be moved along at least Z = ⌊0.19R⌋ places. In Z consecutive rows at most Z/4+V/4 are closed. So at least Z/2−V/2 > 0 places are left, as V ≤ h/60.

### 6.3 Many exchanges in one period: tracks

Let g exchange rows stand in the period that begins at row t. g ≤ 4(m−1) < w/20 < w/9. Rows t to t+K are one sorting. From row t+K to row t+V all stages are P, except inside the exchanges.

*Exchanges may use any block.* P carries blocks of 9 (same digits from 3² on) to blocks. Let block T of row r−1 go to block T′ of row r and that to T″ of row r+1. Use the table of W§5.4 from T to T′ and from T′ to T″ in place of P. All small sums inside are 9(T+T′), or 9(T′+T″), plus the sums of the table, and these are 4, …, 12, once each, the same as for P (digit sums 1, 2, 3 in the last two digits). Each position is used as often as the table says. So the stage stays without a gap, whatever is done in other blocks.
*Tracks.* A track is a block of row t+K together with its images under P. Give each exchange of this period its own track. In every stage, different tracks are different blocks above and below. So exchanges at the same height, or at heights that differ by 1, do not touch each other.

*The strands.* The exchange in row r needs its four strands at places 4, 5 and 3, 7 of its track in row r−1 ≥ t+K+2. On its track nothing but P happens before that, so they are traced back by P to four positions of the same track in row t+K. All 4g ≤ w/5 positions are different. *Which strands?* S_i gives in at most 4 exchange rows in all: one in each of its two pairs with S_(i+1), and with S_(i−1). Each of these at most four pairs lowers its number of strands by at most 2 at any time. So S_i has at every moment at least 77−8 = 69 strands, at most 2 of them special, so at least 33 arcs. Choose in row t for each stretch one strand from each of up to 16 different arcs. The one sorting brings all of them to their places (Lemma S′: 4g ≤ w−2).
*No cycle.* In this period each chosen arc is used once. Arcs that begin in it, and arcs that result from joining, are not used again before the next period. So in each exchange four different arcs meet. The strands E_i, E_i′ are never joined. After each exchange row the pieces of S_i are again its special ones from above, and arcs. *(For x_i = 0 all its pieces from above are arcs; the pieces of E_i and E_i′ wait below row R and are not touched.)*

Each exchange uses the stages r−1 → r → r+1, and r+1 ≤ t+V, the first row of the next period.

### 6.4 The end

The last exchange row is at most at 0.9R, its period ends before 0.9R+V, and 0.1R−V > K. So one sorting fits before row R. Each stretch has again c_i strands. Let a be its number of arcs, c of caps; the caps are **those given to it in 6.1.** A cap joins two strands from above; a special strand from below continues one strand from above.

| x_i | c_i | caps | order along the stretch |
|---|---|---|---|
| 2 | 2+2a | c = a+1 | E, cap, arc, cap, …, arc, cap, E′ |
| 1 | 1+2a | c = a | E (above), cap, arc, cap, arc, …, cap, arc, E′ (below) |
| 0 | 2a | c = a−1 | E (below), arc, cap, arc, …, cap, arc, E′ (below) |

This says for each strand from above at which position of row R it must arrive. If the permutation is odd, exchange the two strands of one arc, which is then run through backwards. Lemma S does it.

**No closed path and no separate piece at row R.** Every arc and every cap belongs to exactly one stretch and stands exactly once in its order; so what S_i has becomes one path from one of its special nodes to the other, and nothing is left over. Each special node is joined to the right stretches. So the graph is connected and without cycle, it is the given tree, and each S_i has length exactly λ_i.

**It is an α-labelling.** Every stage uses the next places once each (W§§3–5, Lemmas 14, 15, 6.3), and the turned-over part goes on without a gap (Lemma T). So the places are 0, …, N−1 and the lengths N, …, 1. The low numbers are 0, …, n₀−1, the high ones, counted from the upper end, 0, …, n₁−1, and n₀+n₁ = N+1, the number of nodes. So every number 0, …, N is used once and each edge joins a number below n₀ to one from n₀ on. ∎ **(Theorem 12)**

## 7. The Corollary

Let Δ ≥ 3 (else the tree is a path). *Order of the constants:* Theorem V gives for Δ numbers c > 0 and n₀; its statement for c implies it for every smaller c, so let c ≤ 1. **c′ = c/4.** Then n₁ ≥ n₀, so large that the finitely many inequalities below hold; they contain only Δ and c. Let n ≥ n₁, N = n−1, at least 3 leaves, λ the shortest and λ′ ≤ n^(c/4)·λ the longest length.

* **λ ≥ n^(c/3).** First condition: n^(c/3) ≥ 10⁸Δ²(ln N)³ for large n. Second: N/m ≤ λ′ ≤ n^(c/4)λ, so it is enough that λ² ≥ 10¹⁰Δ²·n^(c/4)·λ·ln N, that is λ ≥ 10¹⁰Δ²·n^(c/4)·ln N; true for large n as c/3 > c/4. Theorem 12 applies.
* **λ < n^(c/3).** Then λ′ < n^(7c/12), and m ≥ N/λ′ > N·n^(−7c/12). There are at most L−2 branch nodes, so m ≤ 2L−3 and L > m/2 > ½(n−1)·n^(−7c/12) ≥ n^(1−c) for large n. Theorem V applies. ∎

"Graceful" cannot be replaced by "has an α-labelling" here: Theorem V does not give one.

*The case of equal lengths:* if no node of the base tree has exactly two neighbours, the stretches of the subdivided tree are its base edges, all of length ℓ; so longest/shortest = 1, for every ℓ ≥ 1.

## 8. The five points of the brief

1. *Supply:* 4.1, with z₂ away; the equation (leaves) = 1+Σ(d−2) for what is left; u = w separately. Holds.
2. *Ends in the second part:* the table in 6.1, "even", 6.3 (last bracket) and 6.4 say S§§4–6 again for all three kinds. Holds.
3. *No circle:* 4.5, in the order (i), (ii), (iii). Holds.
4. *Tracks:* 6.3. One common row t+K for all tracks of a period is needed, and is there. Holds.
5. *Corollary:* §7. Holds.

## 9. Own lead: very unequal stretches

*This section is new and unrefereed; Theorem 12 does not use it.*

**(a) One pendant stretch may be left out of all conditions.**

> **Claim L.** *Let H be a stretch from a leaf z to a branch node v of degree 3. Let the other stretches satisfy the two conditions of Theorem 12, with N° = N−λ_H for N and m° = m−1 for m. Then the tree has an α-labelling, whatever the length λ_H ≥ 1, very long or very short.*

*Proof (outline; each step is one of the above).* A row with one number is in balance (w = 1, q = 0), and one edge leads to the next. So begin the **second part** with rows of width 1: the path H, starting with z at number 0 of its part. Its end v is the top node of the fan: the top node of the fan has two edges down, and v has one more, up. From there on the fan is unchanged, up to width u. *Its middle takes the leaf z₂ if z₂ is on v's side.* If it is on the other side, let the middle begin an arc and add one number in front of the next row, as at the end of Lemma 15, case X, with u in place of 3u; this number is z₂. The strand that ends there stood at position 0 of the last row but one of the fan (width u−1), and the two strands of v stand at its positions q−1 and q (W§4, the pairs y, 2h−1−y: the pair of the top node is the middle one). So it is the strand of an arc. All else is as before, with the two other stretches at v as separate stretches. The degrees in the second part add up to 1+3+1+Σ(2d−2), still odd. Supply: the m° = B°+L° other stretches, B° = B−1, L° = L−1 = 2+Σ(d−2), give m° ≤ (Δ−1)B°+2 ≤ ΔB°, as B° ≥ 2 if u < w. Heights and numbers of edges are counted from v on, and w, u, h come from N°, m°. ∎

*In the same way* Theorem 11: only the other stretches need length C·√N°. *Example:* a binary tree with edges replaced by paths of (ln n)⁴ edges and one leg of n/2 edges: Theorem 12 does not reach it, Claim L does. *By program:* four trees right, longest/shortest stretch 16 to 59; there H is on top of the first part, once with the centre on the other side.

*Next steps.* The same on top of the first part, if its centre is a leaf or a branch node on v's side: so two such stretches. Rows of width 1 also join one finished tree to the next, so a very long stretch *between* two parts can be laid the same way, if each part has at most two of them. Three very long stretches at one cluster of short ones are not reached.

**(b) Why few leaves cost √N.** *Let a beginning end in a row in balance of w = 2q+1 numbers, each with exactly one edge, up, and let its special nodes have degrees d_i and numbers x_i (low or high, counted from its own end). Then with D₀ = A−A′*

> *T := Σ(2−d_i)·x_i = ½(D₀²+w·D₀+3q²+3q) ≥ q(q+1).*

*Proof.* Add up the places: F(F−1)/2 = Σ over the nodes of (edges used)·(number) = A(A−1)+A′(A′−1)+wA+w(w−1)/2−T. Put F = A+A′+q; the terms with A+A′ cancel. For the bound put D₀ = −w/2: T ≥ q(q+1)−1/8, and T is whole. ∎
Only leaves count positive, and each number is at most F. **So a beginning with ℓ leaves has at least (w²−1)/(4ℓ) edges, however it is built.** With z₂ alone that is w²/4: the fan is best possible up to a factor 2. If w ≥ m is wanted, both parts need about m leaves or m² edges. (Tested in all trees of §11, both parts.)

**(c) Unequal stretches inside the rows.** w ≥ 80N/λ is needed only because every stretch gets 77 strands. In W§8 a stretch shorter than 2R lives with 2 to 6 strands and borrows from a long one. With w = C·m the stretches longer than a constant times R carry more than half of all edges, so there are enough lenders, and tracks allow all borrowings at one height. Then the second condition of Theorem 12 would not be needed for stretches with both ends in the same part. *What is missing:* a stretch with one end in each part must be longer than R, so the second part must be separated from the first by long stretches only, and by (b) both must have many leaves. That is a question about the tree, not about rows. Not worked out.

## 10. Changes against `BELOW_ROOT.md`

No argument is changed.
1. **"A stage has at most 1.12w edges" is false** for the first stage of a row 5.3 with g = w/9 copies: w+2g = 1.22w. The two stages together have 2w+2g, so the bound 1.12wh for the whole part, the only thing used, is right (4.3).
2. "An arc gains at most 2h after it was chosen" counts four strands until the joining, so it needs K+3 stages to spare below h. They are there (4.4).
3. The first gift for x = 0 is up to 2R+22h (referee A's word 1); the numbers in 6.1 are done with it.
4. Why the number of edges is "fixed plus 2s": 4.5 (referee A's word 2).
5. The sides in the second part are relative to z₂ (referee A's word 3): 4.2, 4.5.
6. Written out: that needed strands of different copies must be of different arcs (§1); at most Δ² kinds; the special strands before each growing step; d−1 needed strands counted; the counting of a crossing strand with the piece above.

*Not needed:* §0 (coarse counts) and the savings table of §9 of that page.

## 11. What was checked by program

None of this is needed for the proof. `sh notes/proofs/check_below_root_B/run.sh`, about three minutes; [output](check_below_root_B/run.out). All programs were written for this page.
* [`sorting.py`](check_below_root_B/sorting.py): Lemma S from its proof, k = 2 to 6, every stage tested. [`rows.py`](check_below_root_B/rows.py): rows, copies, growing steps; a machine that reads degrees, joins, new arcs, leaves and branch nodes off the edges only. Growing steps for u = 9, 27, 81, degrees up to u/9+3, both cases, up to 9 copies: 76 right.
* [`whole.py`](check_below_root_B/whole.py): **whole trees, built in one pass, nothing corrected,** with branch nodes in both parts and tracks; half of the exchange rows are put on purpose at the height of another one or next to it. [`final.cpp`](check_below_root_B/final.cpp) sees only the edges and the given tree. **12 of 12 right:** 8 for Theorem 12 (w = 243 and 729, 16 to 33 stretches, degrees up to 6, N from 1.2·10⁷ to 5.1·10⁷; 7 of them with stretches of all three kinds x = 2, 1, 0, one with x = 2, 1 only; 1 to 4 branch nodes in the second part; up to 23 exchange rows in a period), 4 for Claim L.
* *Narrower than the page:* w about 11m to 30m in place of 80m; R about 4 to 10 heights in place of 1000h; u = 27 below 81Δ in some; rows placed by trial. K and V are those of the page. At these widths many random trees are given up beforehand for lack of supply, room or arcs; the numbers are in the output. No wrong tree. *Not shown:* a whole tree with 9 copies in a growing step (my two attempts found no plan in 110 seconds), and a tree with stretches below √N; that rests on the proof.
