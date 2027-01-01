# Very unequal stretches: a wall for labellings in rows, two theorems, and a way past the wall (reader B, 1 Jan 2027 UTC)

[Brief](../briefs/2027-01-01_unequal_readerB.md) · read: [`UNEQUAL.md`](../../src/blurred/UNEQUAL.md), [referee A](../../tools/meet/referee/unequal_A.md) · given: [`below_root_B.md`](below_root_B.md) (B§), [`spread_B.md`](spread_B.md) (S§), [`weave_B.md`](weave_B.md) (W§) · own programs: [`check_unequal_B/`](check_unequal_B/). **Status (helm, 1 Jan 2027): nothing on this page is Proved yet.** [Referee A](../../tools/meet/referee/past_the_wall_A.md) passed all four (15, 13 (B), 13 (A), 14), with an exponent corrected in the remark after Theorem 15 and three small wordings (items 2 to 4 of that report, not yet worked in). A reader B is still to come. All readers are AI models.

**What came out.**

| claim | verdict |
|---|---|
| **Theorem 14**, the wall (§2) | **holds, and more is true**: D ≥ 8000·a and "degree 3" are not needed. The old proof is right too; the one below is new, shorter and stronger |
| **Theorem 13 (A)** (§3) | **holds as changed** (numbers for the caps) |
| **Theorem 13 (B)** and its general form (§4) | **breaks as written** at the height bound; **holds as changed**: u_j for each part from its own branch nodes |
| corollary (§5) | what is done and what is left |
| **Theorem 15** (§6, my own lead; found independently, contained in an earlier claim by Folz, see there; unrefereed) | **the wall stops α-labellings in rows, not graceful ones.** *Every tree with all degrees at most Δ and all stretches at least C_Δ·(ln N)³ long is graceful.* The trees Y are among them |

A *stretch* is a bare path between two nodes that are leaves or branch nodes; its length is its number of edges. N edges, m stretches, L leaves, B branch nodes, Δ ≥ 3 the largest degree, at least 3 leaves (a path is Classical), ln the natural logarithm.

## 1. Words

Row, position, stage, strand, arc, cap, piece, special node, in balance, exchange row, track, g copies, growing step: W§1 and B.

| word | plain meaning | example |
|---|---|---|
| **labelling in rows** | the low numbers (from 0 up) and the high ones (from N down) are cut into consecutive blocks, the *rows* R₀, R₁, …, by turns low, high, low, … (or high first); every edge joins some R_i to R_(i+1) (*stage* i); every edge of stage i is longer than every edge of stage i+1 | the 15 rows in the picture of UNEQUAL |
| place of an edge | N − its length = x+y, if it joins low x and high y (high numbers counted from N down) | |
| **node that passes** | exactly one edge to the row before and one to the row after | |
| core of Y | its branch nodes and the paths between them | |
| short / lender | stretch with fewer than 200R / at least 200R edges. R is the number of stages of the long part | |
| family | a lender and the short stretches that borrow strands from it | |
| fresh arc | one that began after the wide fan was finished (§3) | |
| short edge | §6: one of the q edges of lengths 1, …, q, both ends in the same row | |

*All constructions of W, S, B and Theorem 13 are labellings in rows:* fan, plain stages, rows 5.1–5.4, growing steps, tracks and the turned-over part keep consecutive blocks, neighbouring rows, and places stage by stage. The nodes that do not pass are special nodes, nodes where an arc or cap turns, and nodes where two strands are joined: O(w) of them, while the R rows of the long part have w nodes each. *So there all but a share O(1/R) of the nodes pass.*

## 2. Theorem 14: the wall

> **Theorem 14.** *Let Y be a tree with D ≥ 3 leaves and N edges. Let each leg (stretch ending at a leaf) have at most a edges, and any two branch nodes distance at most b. In every α-labelling of Y in rows*
> * *(i) at most 3a² nodes lie outside b+3 consecutive rows;*
> * *(ii) at most 3a²+(b+1)·√(2DN+D²/2) nodes pass.*
>
> *If all legs have exactly a ≥ 2 edges, the share of (ii) in N is at most* **3a/D + 1.5·(b+1)/√a.**

*The statement of UNEQUAL* (a ≥ 1000b², D ≥ 8000a, degree 3: fewer than 1/8 pass) follows: there b ≥ 12, so 3/8000+1.5·(13/12)/31.6 < 0.06.

**What it does not say:** it does not say that Y has no α-labelling or is not graceful; it only says that in a labelling with these rows few nodes pass (every α-labelling is "in rows" trivially, with one row of low and one of high numbers, and there no node passes).

**Is D ≥ 8000·a needed? No.** The bound says something as soon as D > 3a and a is large against b². For D ≤ a/C the wall is gone: Theorem 13 (A) builds an α-labelling in rows with nearly all nodes passing, once the stretches have the length asked for there. So D against a is the right border, up to a constant.

### 2.1 The identity

Take a row r. X = how many numbers its side has used up to this row, the row included; Y the same for the other side; S = X+Y, δ = X−Y. F = number of edges above the row; they have the places 0, …, F−1. *Weight* of a node in the rows above: 2−(degree); of a node of row r: 2−(its edges upwards). W = sum of the weights. Depth η(v) = S/2−(number of v, counted from its own end).

> **(I)  Σ weight·η = S/2+W²/8+W/4−δ²/2.**

*Proof.* The ends of the F edges: 2F = 2S−W. Each place is the sum of the numbers of its two ends, so F(F−1)/2 = Σ(2−weight)·(number) = X(X−1)+Y(Y−1)−Σweight·(number). With F = S−W/2 and X²+Y² = (S²+δ²)/2 this gives Σweight·(number) = WS/2−W²/8−W/4−S/2+δ²/2. ∎

### 2.2 The inequality

Let p be the number of nodes of row r with exactly one edge up, p₂ with none, c = p+2p₂. Let ℓ₁, ℓ₂ be the numbers of leaves in the rows above on the two sides, ℓ = ℓ₁+ℓ₂. For a branch node above let b_v = (degree)−2, for a node of row r with three or more edges up b_v = (edges up)−2; β = Σb_v. Every node above has an edge.

> **(II)  p²+ℓ₁²+ℓ₂²+c+ℓ+β(c+1+ℓ) ≤ 2S+½β²+4·Σ b_v·η(v).**

*Proof.* W = c+ℓ−β. Let side 1 be the side of row r.
* *Row r.* Its numbers x have X−x ∈ {1, 2, …}, all different, and η = X−x−δ/2. The sum of weight·(X−x) over the nodes of weight 2 and 1 is smallest when the weights 2 come first: at least p₂(p₂+1)+p₂p+p(p+1)/2 = ¼(c²+p²+2c).
* *Leaves above.* Put δ = c/2+ε. Row r has at least c/2 nodes, so a leaf on side 1 has depth at least (c/2+1)−δ/2 = c/4−ε/2+1, a leaf on side 2 at least δ/2+1 = c/4+ε/2+1. Leaves of one side have different numbers, so the next ones are at least 1, 2, … deeper. So 4Σ_leaves η ≥ cℓ−2ε(ℓ₁−ℓ₂)+2ℓ₁²+2ℓ₂²+2ℓ.

Put this into (I), times 4:

> c²+p²+2c ≤ 2S+½(c+ℓ−β)²+(c+ℓ−β)+2cδ−2δ²−cℓ+2ε(ℓ₁−ℓ₂)−2ℓ₁²−2ℓ₂²−2ℓ+4Σb_vη(v).

Now 2cδ−2δ² = c²/2−2ε², and −2ε²+2ε(ℓ₁−ℓ₂) ≤ ½(ℓ₁−ℓ₂)² = ℓ₁²+ℓ₂²−½ℓ². The terms c² and cℓ cancel, and ½(ℓ−β)²−½ℓ² = ½β²−ℓβ. ∎

*Equality* holds in every row of even size in the fan (ℓ = β = 0, p = c, 2S = p²+p).

### 2.3 Rows with no branch node above are short

> **Lemma 16.** *If row r and the rows above it contain only nodes of legs (each with at most a edges), then p+ℓ ≤ 3(a−1), and the rows up to r, r included, have at most a(p+ℓ)/2 ≤ 1.5·a² nodes, not counting those of row r without an edge up.*

*Proof.* The edges above row r form paths, each inside one leg, so with at most a nodes (the branch node is not among them). Each path with an edge has two ends; an end is a leaf above or a node of row r with one edge up. So there are (p+ℓ)/2 such paths, and S ≤ a(p+ℓ)/2+p₂. By (II) with β = 0, p²+ℓ₁²+ℓ₂²+c+ℓ ≤ 2S ≤ a(p+ℓ)+2p₂, and c = p+2p₂; so

> p²+½ℓ² ≤ p²+ℓ₁²+ℓ₂² ≤ (a−1)(p+ℓ).

And (p+ℓ)² ≤ (1+2)(p²+½ℓ²) (Cauchy–Schwarz). ∎

*In words:* above the core the legs turn round or end, and a part made only of short pieces of path cannot become wide, however many leaves it has.

### 2.4 Proof of Theorem 14

Two nodes joined by an edge are in neighbouring rows, and the longest path in the core has at most b edges. So the core lies in at most b+1 consecutive rows, without a gap.

*Above.* Let r be the last row before these. By Lemma 16 at most 1.5a² nodes of the rows up to r have an edge up or lie above r. The other nodes of row r have no edge up, so they do not pass; for (i) count row r, and the corresponding row below, with the rows of the core: b+3 rows.

*Below:* turn the labelling over (low x → n₀−1−x, high y → n₁−1−y, n₀, n₁ the numbers of low and high nodes; the rows in the opposite order). Places become N−1−(place), so it is again in rows, and nodes that pass still do. Again at most 1.5a².

*The rows of the core.* A node that passes has one edge up, so it is counted in p. S ≤ N+1, η ≤ S/2. Each b_v ≤ (degree)−2, and Σ((degree)−2) over all branch nodes is D−2. So β ≤ D−2 and by (II)

> p² ≤ 2(N+1)+½D²+2(D−2)(N+1) = 2DN+½D²+2(D−1−N) ≤ 2DN+½D²,

as N ≥ D. At most b+1 rows. This is (ii).

*Equal legs:* N ≥ Da, so √(2DN+D²/2)/N ≤ √(2/a+1/(2a²)) ≤ 1.5/√a for a ≥ 2. ∎

*Against UNEQUAL.* (I) is as there. Its (II) keeps only that leaves are deep, not that their numbers are different; with that, the steps "up to r₁, after r₁, both sides of the rows between" are not needed. I read them too: they are right, with referee A's words (in the case r₁ = r₂ add the row r₁; "η even as large as").

*So:* in Y, if D is large against a and a against b², nearly everything lies in b+3 rows, and there most nodes do not pass. Strands running through rows, with any constants, cannot do that.

## 3. Theorem 13 (A)

> **Theorem 13 (A).** *There is an absolute constant C such that every tree with N ≥ C·m², all of whose stretches have length at least C·Δ²·(ln N)³, has an α-labelling.*

So: up to √(N/C) stretches, each of polylogarithmic length at least, in any proportion. C = 10¹⁵ will do.

### 3.1 Constants

1. **w = 3^k**, the smallest power of 3 with w ≥ 2000m; so w < 6000m ≤ N, 8 ≤ k ≤ 0.92·ln N. q = (w−1)/2, K = 40k²+2, V = 4(K+3).
2. **h′ = 160·Δ²k³**, a bound for the height after the fan; **ĥ = w+h′** for a whole part. V ≤ h′.
3. **R**, the number of stages of the long part. A part has at most 1.12wĥ edges (B§4.3), so R ≥ N/w−2.24ĥ. Half of N/w is at least (shortest length)/12000, half is at least C·m²/(2w) ≥ C·w/(7.2·10⁷). So **R ≥ 10⁶·ĥ**. Also Rw ≤ N ≤ 1.001·Rw.

A stretch is **short** if it has fewer than 200R edges, else a **lender**. Stretches with at least N/(10m) ≥ wR/(10m) ≥ 200R edges are lenders. The short ones together have at most 200Rm ≤ N/10 edges. Every stretch has at least 1000(V+h′) edges.

### 3.2 The two parts

Cut a longest stretch H (length ≥ N/m, a lender). T₁, T₂ are the special nodes on the two sides; (leaves) = 1+Σ(d−2) in each (W§6). **Every short stretch has both ends in the same part.** Each part is built so:

1. *The fan of width w with the centre* (Lemma 3, W§7). *A branch node v as centre keeps its strands short:* its leaves are at q±δ, 1 ≤ δ < Δ/2. Let 3^j be the smallest power of 3 with δ ≤ (3^j−1)/2; then 3^j < 3Δ. From digit j on all digits of q±δ are 1, so P(q±δ) ≥ w−3^j, and by W§4 (∗) the other strand of this arc comes from a position y ≤ 3^j−2 of the row before. The arc through y and w−2−y turned 2y+1 rows above that row (going up two rows lowers y by 1). So it has at most 4y+4 ≤ 12Δ edges.
2. *Fresh arcs.* One sorting, then one exchange (W§5.4) in *every* block of 9 at once (the sums are right: B§6.3). That needs 4w/9 strands of different arcs; there are at least q−2Δ > 4w/9 arcs. It leaves **2w/9 new arcs of length 0.**
3. *The other branch nodes and pairs, by kinds,* rows 5.1, 5.2 with g copies, g the powers of 3 with w/g ≥ 81Δ, one sorting before each. The largest such g is above w/(243Δ), so there are at most 243Δm/w+2kΔ² ≤ Δ+2kΔ² rows. *They use fresh arcs only:* at most 2L ≤ w/1000 are needed.
4. In T₁ only: the s rows 5.3 (at most 2k+4 rows with copies), arcs of length at most 8ĥ (B§4.3).

*Height after the fan:* (K+2)+(Δ+2kΔ²+2k+4)(K+3) ≤ h′. *So:*
* the piece from a special node to one of its strands has **at most 2h′ edges**;
* every arc **and every cap has at most 18ĥ edges** (B§4.4; the arcs joined in step 2 have at most 2w ≤ 8ĥ edges each when they are chosen). *Caps too:* the second part has step 2;
* no piece contains two special nodes, no cycle; both parts end in balance with w strands; s, R and the sides as in B§4.5 (the degrees of the special nodes of T₂ add up to 1+Σ(2d−2), an odd number).

### 3.3 A short stretch: its rows

S short, in T₁, λ its length, μ = λ/2; **p = 0 if μ < 5R/4, else p = ⌊μ/R−¼⌋ ≤ 99.** If p ≥ 1, S gets p−1 arcs and p caps beforehand (in T₂: p arcs, p−1 caps). c_S = number of edges outside the long part in what S has got; c_S ≡ λ (mod 2) as in W§8. **M = (λ−c_S)/2.** S has its length exactly if its strands, added up over the R stages, are 2M.
* p = 0: c_S ≤ 4h′, so M ≥ μ−2h′ ≥ 400V.
* p ≥ 1: c_S ≤ 200·18ĥ+4h′ ≤ 0.01R, so 0.24R ≤ M−pR ≤ 1.25R.

An *interval* [a, b]: between rows a and b S has two strands more. E, E′ are the two strands of S at its special nodes.

| | S in T₁, from above | equation |
|---|---|---|
| μ ≤ ¾R | E, E′ run to row r and are joined there; one interval, b < r | r+(b−a) = M |
| ¾R < μ < 5R/4 | the same, two intervals before r | r+Σ(b_i−a_i) = M |
| p ≥ 1 | all 2p strands run through; three intervals | pR+Σ(b_i−a_i) = M |

In T₂ the same upside down, rows counted from row R.

*Where.* Row r is open if r mod V ≥ K+3. All rows are open, between row V and row R−K−2V (for T₂: counted from below, from K+2V on), and the at most 6 rows of one S lie in different periods.
* *First case.* b−a from [M/10, M/5]: at least 40V−1 whole numbers in a row, so r = M−(b−a) can be made open; 0.8M ≤ r ≤ 0.675R. Then a from [2V, ½M]: a closed and b closed each exclude about a quarter of any V consecutive values. b−a and r−b are at least 0.1M ≥ 40V.
* *Second.* r from [0.48R, 0.5R]; two lengths between 0.12R and 0.39R; a_i from at least 0.08R values. *Third.* Lengths between 0.07R and 0.42R; a_i from at least 0.5R values. Each earlier row of S excludes at most 2V values for each end, and V ≤ 10⁻⁶R. ∎

### 3.4 Who lends to whom

Give each short stretch one lender, a lender of length λ′ at most ⌊λ′/(200R)⌋ of them. *There is room:* Σ⌊λ′/(200R)⌋ ≥ 0.9N/(400R) ≥ 0.9w/400 ≥ 4.5m. In the rows of S the other strands are those of its lender ℓ:

| row of S (in T₁) | joined | the two new arcs |
|---|---|---|
| a | two pairs of ℓ | S, ℓ |
| b | a strand of E's piece with a strand of an arc of S; one pair of ℓ | ℓ, ℓ |
| r | E's piece with E′'s: S is finished; one pair of ℓ | ℓ, ℓ |

S in T₂, from above: where an interval begins, and at its row r, two pairs of ℓ are joined and the new arcs go to S and ℓ; where an interval ends, two different arcs of S and one pair of ℓ are joined. *At an end b there is an arc of S:* S has at least 4 strands, two at most are special; in T₂ all are arcs. In every row S and ℓ together keep their number of strands.

A lender with its short stretches is a **family**. *First gifts:* those of 3.3; for the lender itself a cap, nothing or an arc (B§6.1); and for each S with p = 0 one more cap (S in T₁) or one more arc (S in T₂) for the lender. Then every family has as many strands from above as from below.

### 3.5 Shares and passing on

Order the families. Each gets its first gifts, then further gifts (an arc and a cap, to the lender, at most 2R+36ĥ edges) while Λ_i−F_i > R+18ĥ; the last gets the rest.

* *First gifts stay below the length of the family.* S with p ≥ 1: at most λ. With p = 0: at most λ+2.1R, the extra cap or arc included. Lender: at most 2.1R. With n short stretches and n′ = max(n, 1): 2.1R(n+1) < 200Rn′−190Rn′. So **|Λ_i−F_i| ≤ R+18ĥ** and the gifts do not run out, as in B§6.1. (First gifts need at most N/(20R)+2m ≤ 0.06w arcs, or caps; there are at least 0.48w.) Λ_i−F_i is even as there.
* So |e_i| = |Λ_i−F_i|/2 ≤ 0.505R. *Passing on between neighbouring families is done by their lenders,* two pairs of exchange rows for each i, open rows between 0.1R and 0.9R (B§6.2). The rows of S do not change the total of its family, and S has its length exactly. So every lender has its length exactly too.
* *Strands of a lender.* Without loans: at least 195n′R edges, each strand at most R+19ĥ, so at least 190n′ strands. It lends at most 8 to each S at a time and passes on at most 8: at least 174n′ remain, at most two special: **86n′ arcs.** In one period it gives strands of at most 4n+16 ≤ 20n′ arcs, each used once.
* *Tracks:* at most 6m+4m ≤ w/200 exchange rows in all, 40m ≤ w−2 prescribed strands. So even in one period each has its own block of 9, and one sorting brings all strands (B§6.3).
* *No cycle.* Only different pieces are joined. At r: if E's and E′'s pieces were one already, the finished stretches would lead from one end of S to the other without S, which the tree does not.

### 3.6 The end

One sorting before row R. Orders as in B§6.4; an S with p = 0 in T₂ has E, arc, E′; one in T₁ is finished. Every arc and cap is in exactly one order. So the graph is the given tree, and the labelling is an α-labelling, as in B§6.4. ∎ **(Theorem 13 (A))**

## 4. Theorem 13 (B), with a changed argument

*This section changes an argument of UNEQUAL.md; the fresh reader is asked for it.*

> **Theorem 13 (B).** *There is an absolute constant C such that the following holds. Let Q ≥ 2, and let every stretch have length at least C·Δ²·((ln N)³+Q·ln N). If some stretch of length at least N/(10m) has at least m/Q branch nodes on each of its two sides, the tree has an α-labelling.*

**The break.** UNEQUAL takes one u ≥ 4Δ²Q·w/m for both parts. A part with many branch nodes, say m/4, then has about B_j·u/w ~ Δ²Q full rows, each after its own sorting of about 40k² stages. So its height is of order Δ²Qk², not Δ²(k³+kQ). For Q of order k² that is k⁴ against stretches of k³. I added up the heights with both rules ([`heights.py`](check_unequal_B/heights.py)): the old ones leave the bound, the new ones stay below it. Referee A's finding is right, and so is his mend:

**u for each part.** w, k, K, V as in 3.1. B_j = number of branch nodes of part j, B_j ≥ m/Q and B_j ≥ 1.

> **u_j = the smallest power of 3 that is ≥ 81Δ and ≥ 4Δ²w/B_j; if it is larger than w, u_j = w.**

* *(a)* **u_j ≤ 72000·Δ²Q,** as w/B_j < 6000m/B_j ≤ 6000Q.
* *(b)* **B_j·u_j/w ≤ 12Δ².** If u_j is a smallest power: B_j·u_j/w ≤ max(243Δ·B_j/w, 12Δ²), and B_j ≤ m ≤ w/2000. If u_j was cut to w: the power needed was above w, and w ≥ 2000m ≥ 2000Δ, so w < 4Δ²w/B_j and B_j < 4Δ².
* *(c) Supply* (only if u_j < w): **B_j ≥ 4Δ²w/u_j** by definition. Part j needs for its growing steps i = 0, 1, … each time 3^i ≤ w/(3u_j) branch nodes of one degree and side and 3^i(d−2) leaves of one side; all together (w/u_j−1)/2 branch nodes. At least (4Δ²−½)w/u_j branch nodes are there each time, of at most 2(Δ−2) kinds: enough. Part j has 1+Σ(d−2) ≥ B_j leaves, half of them on one side: at least 2Δ²w/u_j, more than the (Δ−2)w/(2u_j) asked for in all. What is left has again (leaves) = 1+Σ(d−2), as Lemma 3 asks.

**What is built.** Each part as the "first part" in B§4.2 with its own u_j: fan of width u_j with the centre, growing steps, the other nodes and pairs by kinds (c rows with w/u_j copies, at most 2 rows for each smaller power), one sorting before each; the s rows 5.3 in T₁ only. The sorting numbers are widths of the row at hand; nothing in B§§4.2, 4.3 compares the two parts. Arcs: B§4.3 word by word for each part (B§4.3 needs m ≤ w/80).

**The heights again.** For part j, as k ≥ 8 and K+3 ≤ 40.1k²:

| | stages |
|---|---|
| fan | u_j |
| growing steps | k(2u_j+K+3) |
| rows by kinds | (12Δ²+2kΔ²)(K+3), by (b) |
| rows 5.3 | (2k+4)(K+3) |
| to spare (B§4.4) | K+3 |

Sum: at most 2.125k·u_j+[40.1+(1.5+2)·40.1·Δ²+2.5·40.1+5.1]·k³ ≤ 153,000·kΔ²Q+157Δ²k³. So

> **h′ = 160Δ²k³+153,000·kΔ²Q** bounds the height of each part, and it is at most a constant times Δ²((ln N)³+Q·ln N).

**The rest** is §3 with ĥ = h′ in place of w+h′:
* R ≥ 10⁶h′: N/w ≥ (shortest length)/6000; N ≥ Cm² is not used.
* Special nodes are placed before the first row 5.3, so they end arcs that were never joined: pieces of at most 2h′ edges, arcs at most 18h′, caps at most 2h′.
* H is a lender, as it has at least N/(10m) edges. Every short stretch has both ends in one part. §§3.3–3.6 use nothing else. ∎

**General form.** *Instead of one stretch, cut several stretches, each with at least N/(10m) edges, and put the resulting parts of the tree into two groups T₁, T₂ such that each cut stretch leads from one group to the other, the two groups have* **equally many parts**, *and each group has at least m/Q branch nodes. Then the same holds.*
*Proof.* If T₂ has t parts and there are 2t parts, 2t−1 stretches were cut, each with one end in T₂; so Σ(2−d) over T₂ is 2t−(2t−1) = 1, that is (leaves) = 1+Σ(d−2). The same for T₁. Lemma 3, the supply and the parity (degrees of T₂ add up to an odd number) use only this. The cut stretches are lenders with one end above and one below, treated like H. ∎ (UNEQUAL asks for (leaves) = 1+Σ(d−2) in T₂; that is the same condition.)

## 5. Which large trees of bounded degree are done

Fix Δ; c > 0 is the number of [Theorem V](vanishing_B.md); n large. Let all stretches have at least (ln n)⁴ edges.

**With Theorems V, 12, 13:** the tree is graceful if one of these holds.
1. At least n^(1−c) leaves (V).
2. There are at most √(n/C) stretches, that is, the average stretch is at least √(C·n) (13 (A)).
3. The shortest stretch is at least C·Δ·√(average·ln n) (12).
4. Some stretch of at least a tenth of the average has on both sides at least a (ln n)^(−2) share of m in branch nodes (13 (B)).

**What is left then:** fewer than n^(1−c) leaves, average between about n^c and √(C·n), a shortest stretch below about the root of the average, and every stretch of at least a tenth of the average has a *thin* side (fewer than m/(ln n)² branch nodes). *So:* one central cluster, whose stretches are all below a tenth of the average, with thin branches hanging on it at long stretches. *Proof:* B ≥ m/Δ, so each long stretch has exactly one thick side; let it point there. Two long stretches cannot point away from each other (the thick side of one would lie in the thin side of the other). So all point to the same cluster. ∎ The long stretches have at least nine tenths of all edges. Y, with bare legs as branches, is the pure case.

**With Theorem 15 (if it stands) this whole list is done,** and nothing is asked but the length (ln n)⁴. *Left for bounded degree are then only large trees with fewer than n^(1−c) leaves and at least one stretch shorter than C_Δ(ln n)³,* apart from the special cases on other pages.

## 6. Own lead: past the wall, with the shortest edges inside one row

*An independent proof; unrefereed; please have it refereed on its own.*

> **Theorem 15.** *Every tree with N edges, all degrees at most Δ, and all stretches of length at least*
>
> *10¹²·Δ²·(ln N)³+2·10¹⁵·Δ³·ln N*
>
> *is graceful.*

No condition on the proportion of the stretches, on their number or on the shape. In particular every tree Y of §2 with inner stretches and legs of at least this length. Degrees may grow: all degrees at most (ln N)^A and all stretches at least (ln N)^(max(2A+3, 3A+1)+1), A ≥ 0, N large. *(Exponent corrected after referee A.)*

**Prior claim (added by the helm, 1 Jan 2027):** Folz, [21 Dec 2026](https://github.com/Altifina-Dev/graceful-tree-lean), Proposition 1.4: a graceful labelling with the edges missing one cut a matching of lengths 1, …, d, as soon as the *average* stretch is above an absolute constant; Lean proof reported, not run by us. If it stands it contains Theorem 15 (without the constants), with the same kind of end. Found here independently.

### 6.1 The idea

The wall has two ends: a labelling in rows must begin *and end*, and a wide end costs many branch nodes or many edges. B's growing steps give one wide end cheaply if *one* part has a fixed share of the branch nodes, and one of the two sides of any stretch has half of them. **The other end can have width w at once, if the lengths 1, …, q are used inside the last row.**

*Count.* Let the last row, w = 2q+1 numbers in balance, contain all numbers that were left: A before it on its side, A′ on the other. Then N+1 = A+w+A′, and the places used are 0, …, A+A′+q−1. So **exactly the lengths 1, …, q are left: q edges, to join 2q of the w strands in pairs.** Wanted: 0, …, 2q without one number, cut into pairs with the differences 1, …, q, each once. That is a *Skolem sequence* (Classical: Th. Skolem 1957, for q ≡ 0, 1 mod 4); and q = (3^k−1)/2 is always ≡ 0 or 1 (mod 4), as 3^k ≡ 1 or 3 (mod 8). With positions 1, …, 2q (2q+1 stays free):

| q = 4s, s ≥ 2 | q = 4s+1, s ≥ 2 |
|---|---|
| (4s+r−1, 8s−r+1), r = 1, …, 2s | (4s+r+1, 8s−r+3), r = 1, …, 2s |
| (r, 4s−r−1), r = 1, …, s−2 | (r, 4s−r+1), r = 1, …, s |
| (s+r+1, 3s−r), r = 1, …, s−2 | (s+r+2, 3s−r+1), r = 1, …, s−2 |
| (s−1, 3s), (s, s+1), (2s, 4s−1), (2s+1, 6s) | (s+1, s+2), (2s+1, 6s+2), (2s+2, 4s+1) |

*Example,* q = 4, a row of 9 numbers 0, …, 8: pairs 0–1, 4–6, 2–5, 3–7; 8 stays free.

These *short edges* join two numbers of the same side. So the result is graceful, not an α-labelling, and Theorem 14 does not speak about it.

**And sides become free there.** Along a stretch the side changes at every edge but the short ones. So for a stretch with ends v, v′

> **(P)  λ ≡ [v and v′ on different sides]+(number of its short edges)  (mod 2).**

If a stretch may have one cap more or less, *its ends in the second part may be put on any side.* So Lemma 3, pairs, centres that are branch nodes, and the parity argument for the side of T₂ are not needed there.

*Picture* ([`one_row_end.png`](../../figures/one_row_end.png), script `src/figs/one_row_end_fig.py`): a tree with four long legs and 26 edges, found by a solver, not by the construction; q = 4, the edges of length 1 to 4 inside the row 5–13, all others from low to high.

![one row end](../../figures/one_row_end.png)

### 6.2 Constants and the two parts

w, k, q, K, V as in 3.1. Cut a longest stretch H. **T₁ is the side with at least B/2 branch nodes.** As m ≤ ΔB, B₁ ≥ m/(2Δ).

**First part (T₁):** exactly a part of §4, with u₁ from B₁, the s rows 5.3 included, and with the sides that the tree prescribes (colour the nodes so that each edge joins two colours). Here w/B₁ ≤ 12000Δ, so u₁ ≤ 144,000·Δ³.

**Second part (T₂),** written from its own end, as a part to be turned over:
1. One row of w numbers, on side 1, in balance in the sense that its *own places* 0, …, q−1 stay open. Its strands are joined in pairs by the q short edges. So there are q caps, of 1 edge each. The free position is the leaf z; a plain stage gives it its edge.
2. All leaves of T₂ on side 1, all branch nodes on side 0. Each branch node of degree d gets d−2 of the leaves other than z (T₂ has 1+Σ(d−2) leaves). Row 5.1 with a = 0, b = d−2. There are at most Δ−2 kinds (degrees); rows with g copies as in 3.2, step 3, one sorting before each, strands of different caps (at most 2m ≤ w/1000 are needed).

*Turning over* (Lemma T, W§4): own place t becomes place N−1−t, that is length t+1. So the open own places 0, …, q−1 are the lengths 1, …, q, which the short edges have; a difference between two numbers of one side does not change when they are turned over or changed from low to high. The other places go on without a gap.

*Height:* both at most **h = 160Δ²k³+306,000·kΔ³**: the table of §4 with u₁ ≤ 144,000Δ³, as 2.125·144,000 = 306,000; the second part has no fan, no growing steps and fewer rows. *s and R:* as in B§4.5 there is exactly one s, 0 ≤ s < w, for which the number of edges left (N minus both parts, the short edges counted) is a multiple Rw of w. R ≥ 10⁶h: N/w ≥ λ_min/6000, and k ≤ 0.92·ln N gives 6000·(10⁶+2.24)·h ≤ 7.6·10¹¹Δ²(ln N)³+1.8·10¹⁵Δ³ln N. *The side of row R:* lay the second part there, with its two sides exchanged if need be. Nothing forbids that.

*Result.* Special pieces have at most 2h edges, arcs at most 18h, caps at most 2h. **Arcs have an even number of edges, caps an odd number** (each has exactly one short edge, as nothing is joined in the second part).

### 6.3 Short stretches

As 3.3–3.4; what changes is how many caps S has, and so how many intervals. *Every S must have the right number of short edges mod 2, by (P).* Let σ ∈ {0, 1} be the number of **caps** S needs, mod 2: the number of (P) minus the short edges in its two special pieces.

**S in T₁:** σ = 0, as the sides are those of the tree and special pieces of T₁ have no short edge.
* *Let p be the largest even number ≥ 2 with p ≤ μ/R−¼, if there is one.* S gets p caps and p−1 arcs. Then 0.24R ≤ M−pR ≤ 2.25R: six intervals, each between 0.04R and 0.38R.
* *If not, μ < 2.25R and p = 0:* E and E′ are joined at r. μ ≤ ¾R: one interval, as in 3.3. Else r ∈ [0.48R, 0.5R] and five intervals before r, each between 0.04R and 0.36R.

**S in T₂:** with κ caps it has κ+1 arcs in the end.
* *Let κ be the largest number ≡ σ (mod 2), κ ≥ 0, with p = κ+1 ≤ μ/R−¼, if there is one.* κ caps and κ+1 arcs beforehand; again 0.24R ≤ M−pR ≤ 2.25R, six intervals.
* *If not,* μ < (σ+1¼)R ≤ 2.25R; S gets σ caps and no arc. *σ = 0:* from below as in T₁, p = 0. *σ = 1:* from below S has the four strands E, E′ and those of the cap. At height r₁ the cap is closed against E: this is an interval [0, r₁] that begins at row R. At height r₂ > r₁ S is closed. **r₂+r₁+(other intervals) = M.** If μ ≤ ¾R: r₁ from [M/10, M/5] with r₁ and r₂ = M−r₁ open, no other interval. Else r₂ ∈ [0.48R, 0.5R] and five intervals of about equal length, the first of them [0, r₁] with r₁ open (move it by at most V, the others take the difference). Seen from above: at the heights r₂ and r₁ an arc of S begins. In the end S is E, arc, cap, arc, E′.

With this, c_S ≡ λ (mod 2) by (P), so M is a whole number. The at most 12 rows of S are open and in different periods, by the counts of 3.3: there are always at least 0.08R values, and each earlier row excludes at most 2V for each end.

*Loans:* as 3.4. First gifts for the lender: for S in T₁ with p = 0 one cap; for S in T₂ without first arcs σ+1 arcs. Then each family has as many strands from above as from below.

### 6.4 Shares

The lender ℓ of a family must have the right number of short edges too.

1. First gifts; then, *if Λ_i−F_i is odd, one arc and one cap more* (an odd number of edges, as caps are odd); then **two arcs and two caps at a time** (at most 4R+40h edges) while Λ_i−F_i > 2R+20h. The last family gets all the rest.
2. First gifts and the one pair of step 1: at most (wanted lengths of the S with p ≥ 1)+4.2R·(n+1), and the lender has 200R·n′ edges. So for i before the last **|Λ_i−F_i| ≤ 2R+20h**, even, and the gifts do not run out: otherwise the later families would have only first gifts and at most one pair, less than their lengths.
3. |e_i| ≤ 1.01R. *Passing on:* cut e_i into two halves, each with its two pairs of exchange rows of B§6.2 (differences between 0.1R and 0.61R). So eight rows for each i, between 0.1R and 0.9R.
4. After that F_i = Λ_i for all i before the last, and so for the last; each S has its length exactly; so each lender has too. *(The even difference in step 1 is what makes e_i whole; for the last family nothing has to be checked, its total is N minus the others.)*
5. *Strands of a lender:* at least 190n′ without loans; it lends at most 14 to each S and passes on at most 16: at least 160n′ remain, so at least 79n′ arcs. In one period it gives strands of at most 4n+32 ≤ 36n′ arcs. *Tracks:* at most 12m+8m = 20m ≤ w/100 exchange rows, 80m ≤ w−2 prescribed strands.

### 6.5 The end

One sorting before row R; the orders are: E, cap, arc, …, cap, E′ (T₁); E, arc, cap, …, arc, E′ (T₂); E above, cap, arc, …, arc, E′ below (H). Every arc and cap is in exactly one order, no cycle (3.5). So the graph is the given tree. The places 0, …, N−q−1 are used once each by edges between low and high: lengths N, …, q+1. The short edges have the lengths q, …, 1. The low numbers are 0, …, n₀−1, the high ones n₀, …, N. ∎ **(Theorem 15)**

### 6.6 By program

[`whole_skolem.py`](check_unequal_B/whole_skolem.py) builds whole trees by 6.2–6.5 in one pass, nothing corrected; [`final_graceful.cpp`](check_unequal_B/final_graceful.cpp) (new) sees only the edges and the given tree. **9 of 9 finished trees right:** four like Y (all leaves at long legs, all inner stretches short; 17 to 35 stretches, w = 243 and 729, N up to 5.9·10⁷), five with two branch nodes in the second part and short stretches in both parts, some of these with one cap (σ = 1), and the second part laid both ways round. Many random choices were given up beforehand for lack of room (numbers in the [output](check_unequal_B/run.out)); two further runs at w = 729 crashed at once on a badly chosen range of lengths, one found no plan in 280 seconds.
* *Narrower than the page:* w about 10m to 24m in place of 2000m, "short" below 6R in place of 200R, R about 4 to 10 heights, u below the page's in places, rows placed by trial, intervals as many as needed. In these trees the shortest stretch is still above √(average); that it may be polylogarithmic rests on the proof.
* *Not my own:* rows, sorting, growing steps, Lemma 3 come from [`check_below_root_B`](check_below_root_B/) and [`unequal.py`](../../src/blurred/unequal.py). The final check is independent of them.

### 6.7 The three ideas of the brief

1. *Blocks of w low and w high numbers, a few edges per leg and stage.* By Theorem 14 (i) an α-labelling of Y in rows must be of this kind. Not needed for graceful.
2. *Legs cut into many short pieces* and joined afterwards: the joints are the cost (one prescribed length each). Not followed.
3. *The core first, all its open legs at one row, then equal paths as one regular object.* This is what works, and the legs need not be equal: what was missing was only the other end.

### 6.8 Where to attack, and what next

*Smallest places:* (P) and the count of short edges in special pieces of T₂ (6.3); the case σ = 1 with r₁; step 1 of 6.4; that §4's first part never uses the second. *Next:* (1) stretches shorter than (ln N)³: pieces of bounded size in place of branch nodes (UNEQUAL §4). In T₂ sides are free, which should help. (2) Unbounded degrees: Δ enters through m ≤ ΔB and the kinds. (3) Is there an α-labelling of Y at all?

*Prior work.* Skolem sequences are used for graceful labellings elsewhere ([README](../../README.md) names some uses). One short web search by the writer found no statement like Theorem 15; **Folz (above) was found afterwards and contains it.** Equal subdivision of a graceful tree: Burzio, Ferrarese 1998. Zhang, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1): few leaves; claims for all large trees (Younso, [hexagon 2612.01789](https://hexagonmath.org/2612.01789)): neither checked by us, nothing taken from them.

## 7. Changes against UNEQUAL.md

1. §2: new (II) and Lemma 16, a new proof, a stronger statement. *Changed argument;* the old one was also right.
2. §3: caps 18ĥ; claim R+18ĥ; further gifts 2R+36ĥ; strands R+19ĥ (referee A). "Between row V and row R−K−2V" for T₂ means from K+2V from below. The height written out. No cycle at r: a reason is given.
3. §4: u_j (referee A's mend), heights counted again; the general form in terms of parts. *Changed argument.*
4. UNEQUAL §3 (the central cluster): right; proof in §5 above. Its lead with pruned trees, and its §4: not read as claims.

## 8. By machine or by hand

Nothing in §§2–6 rests on a computation. `sh notes/proofs/check_unequal_B/run.sh`; [output](check_unequal_B/run.out).
* [`wall.cpp`](check_unequal_B/wall.cpp): random graphs in rows, degrees up to 6: (I) and (II) in 9.7 million rows, 520,397 times equality; p+ℓ ≤ 3(a−1) in 2.35 million rows above which there are only bare paths (largest quotient seen 2.0, not 3). None wrong. (The saved output is a shorter run.)
* [`skolem.py`](check_unequal_B/skolem.py): the table of 6.1 for all q up to 2000. [`heights.py`](check_unequal_B/heights.py): the heights of §§3, 4, 6 stay below the h′, h given, for k up to 400; with one u for both parts they do not.
