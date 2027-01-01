# Very unequal stretches: what rows can do, and a wall they cannot pass

31 Dec 2026 · answers [the brief](../../notes/briefs/2026-12-31_unequal_stretches.md) · continues [`below_root_B.md`](../../notes/proofs/below_root_B.md) (B§), [`weave_B.md`](../../notes/proofs/weave_B.md) (W§), [`spread_B.md`](../../notes/proofs/spread_B.md) (S§) · one writer · status: **one [referee](../../tools/meet/referee/unequal_A.md) has read it** (1 Jan 2027): Theorem 14 stands; 13 (A) stands with other numbers for the caps; **13 (B) and the general form of §1.6 break at the height bound** (right only for Q ≤ C·ln N; likely mend: choose u for each part from its own number of branch nodes). A reader B is to follow

A *stretch* is a bare path between two nodes that are leaves or branch nodes; its length is its number of edges. N edges, m stretches, so N/m is the average length.

> **Theorem 13 (unrefereed).** *There is an absolute constant C such that the following holds. Let all degrees be at most Δ, Q ≥ 1, and let every stretch have length at least C·Δ²·((ln N)³+Q·ln N). The tree has an α-labelling, so it is graceful, if*
> * ***(A)** N ≥ C·m²; or*
> * ***(B)** some stretch of length at least N/(10m) has at least m/Q branch nodes on each of its two sides.*
>
> *Nothing is asked about how unequal the stretches are.*

(A) with Q = 1: *up to √(N/C) stretches, each at least C′Δ²(ln N)³ long, in any proportion.* [Theorem 11](../../notes/proofs/spread_B.md) needs √N for the shortest. (B) *example:* a path of M stretches of N^(1/10) edges with a leg of C(ln N)³ edges at each inner node; cut in the middle. [Theorem 12](../../notes/proofs/below_root_B.md) does not reach it, as the shortest is far below the root of the average.

> **Theorem 14, the wall (unrefereed).** *Let Y be a tree with D leaves and all other branch nodes of degree 3; each of the D legs has a edges, and any two branch nodes are at distance at most b. If a ≥ 1000·b² and D ≥ 8000·a, then in every α-labelling of Y **in rows** fewer than one eighth of the nodes have one edge up and one edge down.*

In all our constructions (W, S, B, Theorem 13) nearly all nodes have one edge up and one down: that is what "a strand runs through the rows" means. **So the wished-for theorem "bounded degree and every stretch at least (ln N)^C" cannot be proved by strands running through rows.** The tree that stops it is simple: *a balanced tree with all branch nodes of degree 3, neighbours joined by ℓ edges, and a leg of a edges at each of its D ends,* ℓ of size (ln N)^C and a ≥ 4000·(ℓ·log₂D)² (and a ≤ D/8000). Up to a power of ln N this is where the second condition of Theorem 12 ends (there ℓ ≥ C√(a·ln N)). So that condition is a property of the method, not a weakness of the proof. *It says nothing against Y being graceful:* if a ≤ n^c, Theorem V makes Y graceful.

![a tree with a short stretch between two branch nodes and four long legs, in rows; the tree; its linear diagram](../../figures/unequal.png)

*A small real tree of the kind that stops us ([script](../figs/unequal_fig.py), re-checked there: numbers 0–48, lengths 1–48). The branch nodes are near each other, so they lie in few rows; the legs must wind above, beside and below. Here there are four legs and enough room. With very many legs there is not: rows above that contain only legs cannot be wide.*

**Prior work.** Methods: those of W, S, B and what they credit. Theorem 10 of [`SORTING.md`](SORTING.md) (one referee) allows one very long stretch beside short ones. Zhang, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1): any lengths, but the number of leaves at most about the 50,001st root of N; not checked by us. Younso's claims: unchecked, not used.

**Words** (others as in W§1, B)

| word | plain meaning | example (picture) |
|---|---|---|
| labelling in rows | the low and the high numbers are cut into consecutive blocks, by turns low, high, low, …; every edge joins neighbouring blocks (rows); the edges of each stage are longer than those of the next | the 15 rows on the left |
| node that passes | exactly one edge up and one edge down | 5, 11, 37 |
| depth of a number at a row | S/2 − number, S = how many numbers are used up to this row (low or high, each counted from its own end) | |
| short / lender | stretch with fewer than 200R edges / with at least 200R edges; a lender gives strands to short ones for a while | |
| fresh arc | an arc that began after the wide fan was finished | |

## 0. The ideas and their verdicts, on paper first

| idea | count | verdict |
|---|---|---|
| (i) N ≥ C·m²: a wide fan on both sides | fan w²/2 edges, w = Cm; but arcs of the fan are up to 2w long, longer than a short stretch | works after one exchange in every block at once: enough fresh arcs. **Theorem 13 (A)** |
| (ii) cut at one long stretch, grow on both sides | each side needs about w/u branch nodes | **Theorem 13 (B)** |
| (iii) finish short stretches inside their own part | both ends in one part: join the two strands early, W§8; many at one height by tracks | works; used in both cases |
| short stretch with one end in each part | it must be longer than R | cannot be; so only long stretches are cut |
| several beginnings joined through rows of width 1 (B§9(a)) | a cluster can have at most two very long stretches that way | not enough for Y |
| a tree whose short stretches form one big cluster with many long legs | rows with only legs above: width² ≤ about 4N | **the wall, Theorem 14** |

## 1. Proof of Theorem 13

C is large and absolute; C₁, C₂, … are absolute constants chosen before it. Δ may be taken as the largest degree. A path is Classical.

### 1.1 Constants

1. **w = 3^k**, the smallest power of 3 with w ≥ 2000m. So w < 6000m, and k ≤ ln N. K = 40k²+2, V = 4(K+3) as in B§3.
2. *Case (B):* u = the smallest power of 3 that is ≥ 81Δ and ≥ 4Δ²Q·w/m, or w if that is smaller; so u ≤ C₂Δ²Q.
3. **h′ = C₃Δ²(k³+kQ)** (Q = 1 in case (A)): bound for the height of what follows the fan in (A), of the whole part in (B). V ≤ h′.
4. **ĥ = w+h′** in case (A), **ĥ = h′** in case (B): bound for the height of a part.
5. **R ≥ 10⁶·ĥ**: number of stages of the long part. *Why:* a part has at most 1.12wĥ edges (B§4.3), so R ≥ N/w−2.24ĥ. As N/m is at least the shortest length, N/w ≥ N/(6000m) ≥ C₄h′ with C₄ as large as we like. In case (A) also N/w ≥ C·m²/w ≥ C₄w. ∎ Also R ≤ N/w, and N ≤ 1.001·wR.

*Lengths.* A stretch is **short** if it has fewer than 200R edges, else a **lender**. A stretch of length at least N/(10m) is a lender, as N/(10m) ≥ wR/(10m) ≥ 200R. All short ones together have at most 200Rm ≤ N/10 edges. Every stretch has at least **1000(V+h′)** edges.

### 1.2 Cutting, and the two parts

*(A)* Cut a longest stretch H; it has at least N/m edges. *(B)* Cut the given stretch H. T₁, T₂ are the special nodes (leaves, branch nodes) on the two sides. In each (leaves) = 1+Σ(d−2) (W§6). **Every short stretch has both ends in the same part.**

*(B): each part as "first part" in B§4.2,* with its own supply: B_j ≥ m/Q ≥ 4Δ²w/u branch nodes, more than B§4.1 asks for. Growing steps, rows by kinds, sortings as there. Rows 5.3 (s of them, B§4.5) in T₁ only. The height is at most h′ by the count of B§4.4, with u ≤ C₂Δ²Q.

*(A): each part begins with the fan of width w and the centre (Lemma 3).* The centre is good for short stretches as well:
* a leaf as centre is the last middle node; its strand has 1 edge;
* a branch node v as centre is the last middle node, so its own strands are short. Its leaves are at q±δ, δ < Δ/2 (5.1′). Let 3^j be the smallest power with δ ≤ (3^j−1)/2, so 3^j ≤ 3Δ. The digits of q±δ from j on are 1, so P(q±δ) ≥ w−3^j, and by (∗) the other strand of the arc comes from a position y < 3Δ of the row before. The arc at the positions y, w−2−y of that row turned 2y+1 rows higher (each two rows move y by 1; proof of Lemma F). So it has at most 12Δ+4 edges.

*Fresh arcs.* One sorting; then **one exchange (5.4) in every block of 9 at once.** It needs 4w/9 strands of different arcs; there are at least q−2Δ > 4w/9 arcs. All sums are right by B§6.3. It leaves **2w/9 fresh arcs,** of length 0. The special nodes of the part need at most 2L ≤ 2m ≤ w/1000 arcs in all. *They get fresh ones only.* Now the other nodes by kinds, by rows 5.1, 5.2 with g copies, g the powers of 3 with w/g ≥ 81Δ: at most (m/g₀)+2kΔ² rows, g₀ ≥ w/(243Δ) the largest, so at most Δ+2kΔ² rows. Then in T₁ the s rows 5.3 as in B§4.2. Height after the fan at most h′.

*In both cases:*
* the piece from a special node to each of its strands has **at most 2h′ edges** (its arc was fresh, or part of a beginning of height h′);
* every arc has at most 18ĥ edges, every cap too (B§4.4: the two joined ones have at most 8ĥ each when chosen; in (A) the one round before joins arcs of at most 2w each);
* no piece contains two special nodes; the last rows are in balance with w strands; s, R and the sides as in B§4.5. The special degrees of T₂ add up to an odd number, and that is all that is needed for its side.

### 1.3 Short stretches: which rows

*This is W§8, with lenders in place of the one stretch H and with tracks in place of distances.* Let S be short, in T₁; λ its length, μ = λ/2, p = 0 if μ < 5R/4, else p = ⌊μ/R−¼⌋ ≤ 100. If p ≥ 1, S gets p−1 arcs and p caps beforehand (in T₂: p arcs, p−1 caps). c_S = number of edges in its pieces, arcs and caps outside the long part; c_S ≡ λ (mod 2); **M = (λ−c_S)/2.**
* p = 0: c_S ≤ 4h′, so M ≥ μ−2h′ ≥ 400V. *Here short pieces are needed.*
* p ≥ 1: c_S ≤ 200·18ĥ+4h′ ≤ 0.01R, so ¼R−0.01R ≤ M−pR ≤ 5R/4.

S has its length exactly if its strands, added up over the R stages, are 2M.

| | what S does (T₁, from above) | equation |
|---|---|---|
| μ ≤ ¾R | E and E′ run to row r and are joined there; one interval [a, b], b < r, with two strands more | r+(b−a) = M |
| ¾R < μ < 5R/4 | the same with two intervals before r | r+Σ(b_i−a_i) = M |
| p ≥ 1 | E, E′ and p−1 arcs run through; three intervals | pR+Σ(b_i−a_i) = M |

In T₂ the same upside down, rows counted from row R (W§8, W§5.4 "seen from below").

*The rows:* open ones (r mod V ≥ K+3), between row V and row R−K−2V, **the at most 6 rows of one S in pairwise different periods.** Nothing is asked about rows of different stretches.
* First case: b−a from [M/10, M/5], more than 40V whole numbers, so that r = M−(b−a) is open; then a from [V, 0.5M] with a and b open: "a closed" and "b closed" each exclude a quarter of any V consecutive a. The three rows lie in different periods, as b−a ≥ 0.1M ≥ 40V and r−b ≥ 0.6M−0.5M ≥ 40V.
* Second: r from [0.48R, 0.5R] open, the rest M−r halved: lengths between 0.1R and 0.39R; a_i from a range of at least 0.08R.
* Third: three thirds, between 0.07R and 0.42R; a_i from at least 0.5R places.
In the last two cases each earlier row of S excludes at most 2V places for each of the two ends; at least half of the places are open for both. So there are always places left.

### 1.4 Who lends to whom

Give each short stretch one lender, a lender of length λ′ at most ⌊λ′/(200R)⌋ of them. *There is room:* Σ⌊λ′/(200R)⌋ ≥ Σλ′/(400R) ≥ 0.9N/(400R) ≥ 0.9w/400 ≥ 4.5m.

In the rows of S the other strands are those of its lender ℓ:

| row (S in T₁) | joined | the two new arcs go to |
|---|---|---|
| a | two pairs of ℓ | S, ℓ |
| b | a strand of E's piece with a strand of an arc of S; one pair of ℓ | ℓ, ℓ |
| r | E's piece with E′'s piece: **S is finished**; one pair of ℓ | ℓ, ℓ |

S in T₂, from above: at the upper end of an interval, and at its row r, an arc of S begins (two pairs of ℓ, new arcs to S and ℓ); at the lower end two different arcs of S are joined, and one pair of ℓ.
At b, S has at least 4 strands, only two of them special, so it has an arc. E's piece is never joined to E′'s before r. *Each row keeps the number of strands of S and ℓ together.*

**A family** is a lender with its short stretches. Its wanted length is the sum of theirs. *For p = 0:* S in T₁ has two strands in row 0 and none in row R; so give its lender one cap more. S in T₂: give its lender one arc more. Then **every family has as many strands from above as from below** once all first gifts are made (those of 1.3 for p ≥ 1; those of B§6.1 for the lender itself).

### 1.5 Shares of the families, and passing on

Order the families; do B§6.1 with families in place of stretches; all further gifts (an arc and a cap) go to the lender. *What must be checked again:*
* *The first gifts of a family are below its length by at least 2R+20ĥ:* they are at most 2pR+0.01R ≤ λ−0.4R edges for S with p ≥ 1, at most λ+2.1R for p = 0 with the extra cap or arc, at most 2.1R for the lender. With n short stretches the lender has at least 200R·max(n, 1) edges, and 2.1R(n+1)+2.1R+R < 200R·max(n, 1). So the claim |Λ_i−F_i| ≤ R+10ĥ holds by the same proof, and for the same reason the gifts do not run out. *(First gifts take at most N/(20R)+2m ≤ 0.06w arcs, or caps. There are at least 0.48w.)*
* *Even:* each S and each lender by itself, as in B§6.1; the extra cap or arc is even.

So |e_i| ≤ 0.505R. **Passing on between neighbouring families is done by their lenders,** with two pairs of exchange rows for each i, in open rows between 0.1R and 0.9R (B§6.2). Each S has its length exactly, by 1.3. The rows of S change nothing in the total of its family. So the families have their totals exactly, hence every lender too.

*Strands of a lender at every moment.* Put n′ = max(n, 1). Before all exchanges it has at least 195n′R edges in its share, each strand at most R+11ĥ, so at least 190n′ strands. It lends at most 8 to each of its n stretches at a time (three intervals; or an arc that begins at the row r in T₂), and passes on at most 8. So at least 174n′ remain, at most two of them special: **at least 86n′ arcs.** In one period it must give at most 4 strands to each of its stretches (their rows are in different periods), and 16 for passing on: at most 20n′ different arcs. ∎

*Tracks.* There are at most 6m+4m = 10m ≤ w/200 exchange rows in all, so even in a single period there is a track for each (w/9), and 4·10m ≤ w−2 prescribed positions. The rest is B§6.3: one sorting at the beginning of the period brings all strands to their tracks; every arc is used once in a period; the piece of E, too, as S has one row in a period. So different pieces are joined, except at r, where S is finished: E's and E′'s pieces belong to different special nodes, and the closed part is S. No cycle.

### 1.6 The end

One sorting before row R. The lenders and the short stretches with p ≥ 1 have the orders of B§6.4. A short stretch with p = 0 in T₂ has E, arc, E′. One with p = 0 in T₁ is finished already. Every arc and every cap is in exactly one order. So the graph is the given tree, and the labelling is an α-labelling, as in B§6.4. ∎ **(Theorem 13)**

**A little more general.** In (B) T₂ may be any set of special nodes with (leaves) = 1+Σ(d−2) in it, at least m/Q branch nodes in it and outside it, and only stretches of at least N/(10m) edges between it and the rest. The proof is the same: these stretches are all lenders.

## 2. The wall

### 2.1 An identity for every row

Let a labelling in rows be given, places as in W§1 (place = x+y; the length is N minus the place). The edges of the first stages use the first places. Take row r. X is how many numbers its side has used up to this row, the row included; Y the same for the other side; S = X+Y, δ = X−Y. Let F be the number of edges above row r, so the places 0, …, F−1. Give a node of the rows above weight 2−d (d its degree), a node of row r weight 2−(its edges upwards). B is the sum of the weights. Put η(v) = S/2−(number of v), the *depth*.

> **(I)  Σ weight·η = S/2+B²/8+B/4−δ²/2.**

*Proof.* The edges above row r have 2F ends: 2S−B = 2F. Adding up the places: F(F−1)/2 = Σ(edges used)·(number) = X(X−1)+Y(Y−1)−Σ weight·(number). Put F = S−B/2 and X²+Y² = (S²+δ²)/2. ∎ (B§9(b) is the case of a row in balance.)

**Lemma 16.** *Let p be the number of nodes of row r with exactly one edge up, c the sum of 2−(edges up) over the nodes of row r with at most 2 edges up. Let ℓ be the number of leaves in the rows above. For the other special nodes let b_v = d−2 for a branch node above, b_v = 1 for a node of row r with 3 edges up (all degrees being ≤ 3). β = Σb_v. Then*

> **(II)  p² ≤ 2S+½(ℓ−β)²+½ℓ²+c+ℓ+4·Σ b_v·η(v).**

*Proof.* In row r a number x has X−x ∈ {1, …, n}, all different, and η = X−x−δ/2. If p₂ nodes have weight 2 and p weight 1, c = 2p₂+p, then Σ weight·(X−x) is smallest when the weights 2 come first: it is at least p₂²+p₂+p₂p+p(p+1)/2 ≥ (c²+p²)/4. So (I), times 4, with B = c+ℓ−β:

> c²+p² ≤ 2S+½(c+ℓ−β)²+(c+ℓ−β)+2cδ−2δ²−4Σ_leaves η+4Σb_vη(v).

Put δ = c/2+ε; then 2cδ−2δ² = c²/2−2ε². *Each leaf above has η ≥ c/4−|ε|/2:* on the side of row r its number is at most X−n−1, so η ≥ n+1−δ/2, and n ≥ c/2; on the other side its number is at most Y−1, so η ≥ δ/2+1. So −4Σ_leaves η ≤ −cℓ+2ℓ|ε|, and 2ℓ|ε|−2ε² ≤ ℓ²/2. The terms c² and cℓ cancel, −cβ ≤ 0. ∎

*Addition.* If j of the leaves have even η ≥ c/4−|ε|/2+G, the right side may be lowered by 4jG.

*In words:* rows above which there are few leaves and no branch nodes have at most about √(4N) nodes that pass. The fan is the best possible case: the program finds a quotient of 1.03 between the two sides there.

### 2.2 Proof of Theorem 14

Y has N = Da+(edges between branch nodes) ≤ Da+Db ≤ 1.001Da edges. Call the branch nodes with the paths between them the *core*. Rows are neighbours when an edge joins them, so **the core lies in at most b+1 consecutive rows.** Above and below there are only nodes of legs. D ≥ 8000a gives 4(N+1) ≤ 4.1·Da ≤ D²/1900. Count p for each row; every node that passes is counted.

**Rows of the core.** β ≤ D, ℓ ≤ D, η ≤ S/2 ≤ (N+1)/2, c ≤ 2(N+1). By (II) p² ≤ 2D(N+1)+4(N+1)+D²+D ≤ 2.01·D²a. At most b+1 ≤ 1.1b rows (b ≥ log₂D ≥ 12): together at most 1.57·bD√a ≤ **0.05·Da,** as √a ≥ 31b.

**Rows above the core.** No branch node: p² ≤ 4(N+1)+ℓ²+ℓ. So always p ≤ 1.01D. Let r₂ be the last of these rows, and r₁ the last of them with ℓ ≤ D/40 leaves above it.
*Up to r₁.* In r₁: p ≤ √(D²/1900+D²/1600+D) ≤ 0.037D. The nodes above r₁ form paths, each inside one leg, so with at most a nodes. Each such path (it has an edge) has two ends, each a leaf above or a node of r₁ with one edge up. So there are at most (p+ℓ)/2 of them, with **at most (0.037+0.025)Da/2 ≤ 0.032·Da nodes.**
*After r₁* (if r₁ < r₂). Let s = r₁+1. More than D/40 leaves are above s; at least D/80 of them have numbers on one side, σ. Let G be the number of nodes on side σ in the rows s, …, r₂−1. For row r₂ these leaves have η larger by G than Lemma 16 uses, whichever side σ is. By the addition 4·(D/80)·G ≤ 4(N+1)+D²+D ≤ 1.01D², so G ≤ 21D. *The rows of the other side between them:* a row has at most (edges to the row above + edges to the row below + its leaves)/2 nodes, and these edges are at most twice the nodes of those rows. So a row strictly inside has at most as many nodes as its two neighbours together, plus half its leaves; in all at most 2G+D/2. The rows r₁, s, r₂−1, r₂ have p ≤ 1.01D each. Together at most 63.5D+4.1D ≤ 68D ≤ 0.001·Da, as a ≥ 1000b² ≥ 144,000.

**Rows below the core:** turn the labelling over (low x → n₀−1−x, high y → n₁−1−y, rows and places in the opposite order); it is again a labelling in rows, and nodes that pass still do. So the same bound.

*Sum:* at most (0.05+2·0.033)·Da < N/8. ∎

### 2.3 What it says and what it does not say

* In Theorems 8, 11, 12, 13 the nodes that do not pass are special nodes, places where an arc turns, and ends of joined strands: at most a constant times w, plus a constant for each exchange, plus the growing steps. That is a share of order 1/R of all nodes. So none of them, with any other constants, can reach Y.
* *Every* α-labelling is "in rows" in a trivial way: one row of all low, one of all high numbers. There no node passes, and the theorem is silent. **What Y needs is legs that go to and fro between two neighbouring rows for a long time,** many side by side. That is another machine than strands.
* *The size of the hole.* Y is graceful by Theorem V if D ≥ n^(1−c). It has an α-labelling by Theorem 12 if ℓ ≥ C√(a·ln N), and by Theorem 13 (A) if D ≤ √(N/C). Open: a between n^c and about √n, ℓ below √a.
* Constants 1000, 8000, 1/8 are not optimised.

## 3. Which trees with bounded degree and stretches of at least polylogarithmic length are left

Take Q = (ln N)², and call a stretch long if it has at least N/(10m) edges. If (A) and (B) both fail, then **N < C·m², and every long stretch has a side with fewer than m/Q branch nodes.** Let each long stretch point to its other side. Following the arrows one comes to one cluster (special nodes joined by stretches that are not long) to which all arrows lead. *So what is left is: one central cluster, whose stretches are all below a tenth of the average, and thin branches hanging on it by long stretches, each with fewer than a (ln N)^(−2) share of the branch nodes.* Some of these are done by the general form of (B): several thin branches may be collected into T₂, if the count of leaves is right. Y is the pure case: the branches are bare legs.

*A lead for these (not worked out).* Let ℓ_t be the number of leaves left when all twigs of height below t are pruned. The number of edges is ∫ℓ_t dt. So if t₀ is half the shortest length and t₀ > 2P, there is always a height t ≥ t₀ with t²·ℓ_t ≥ P·N/2: otherwise ∫ would be below N. *At this height the tree looks like one with enough leaves for its width;* but its "stretches" there are paths with small twigs on them, and rows would have to place those twigs. In Y this height is between about √(P·a) and a: the pruned tree is the core with D shorter legs. There its *own* short stretches are the trouble; so the lead cannot do without Theorem 14's other machine.

## 4. A look at stretches shorter than (ln N)³

1. *Where they are harmless.* A piece of tree of bounded size with out ≥ 2 long stretches leaving it can stand in place of a branch node (Lemma 11 of [`WEAVE_SHORT.md`](WEAVE_SHORT.md), computer-assisted; [`pendant_B`](../../notes/proofs/pendant_B.md) §8 for pieces of small total size). For Theorem 13 one would need them *many at a time:* g equal pieces side by side by Lemma 14. The number of rows is the number of different **kinds** of piece. So, if at most (ln N)^C kinds occur, and each kind fits in two or a few rows, the method of §1 should go on. *Expected, not proved.*
2. *Where they are not.* If the number of kinds is not small, different pieces must stand side by side in one row. Lemma 14 does not do that, but tracks may: a piece in a block of its own, if the block of the ordinary stage has the same sums. This is a finite question about blocks, like the table of 5.4. *That is the smallest next step here:* does a block of 27 positions, or 81, admit "one branch node with a leaf at distance 1"? The leaf ends an edge of the short stretch and takes no strand; the number of strands and of sums must still agree.
3. *The wall stays.* Theorem 14 has no lower bound for the inner stretches: with inner stretches of bounded length b is of order ln D, and legs of (ln N)³ edges are already too long for rows. But then D ≥ n^(1−o(1)), and Theorem V does it.
4. So the two behaviours meet: *few kinds or few pieces* are like the clusters of `pendant_B`; *many leaves* belong to Theorem V; between them, trees like Y with a > n^c, neither works.

## 5. What was checked by program

None of this is needed for the proofs. `sh src/blurred/unequal.sh`, about five minutes; [output](unequal.out).
* [`unequal.py`](unequal.py): **whole trees by §1, built in one pass, nothing corrected;** final check by [`final.cpp`](../../notes/proofs/check_below_root_B/final.cpp), which sees only the edges and the given tree. **9 of 9 right:** 5 in case (A) (w = 243), 4 in case (B) (w = 243, 729); N from 2.9·10⁷ to 6.7·10⁷; longest/shortest stretch from 53 to 220; 41 short stretches in all, from 0.29R to 5.3R, in both parts, with p = 0, 1, 2.
* *Narrower than the page:* w between 13m and 52m in place of 2000m; "short" below 7R in place of 200R; R about 4 to 22 heights; rows placed by trial. In these trees the shortest stretch is still 29 to 75 times the root of the average: that the count goes below it rests on the proof.
* [`unequal_wall.py`](unequal_wall.py): (I) and (II) in every row of 10 beginnings with fans and growing steps and of 20,000 random labellings in rows (forests; at most two edges up): right. Theorem 14 itself is far out of reach of a computation (D ≥ 8000·a, a ≥ 144,000).

## 6. For the referee

New: the fresh arcs in (A) and the lengths at the centre (1.2); families (1.4, 1.5); (I), (II) and the count above the core (§2). *Smallest places to attack:* in 1.5, that the first gifts of a family stay below its length for p = 0; in 1.3, first case, that a, b, r find open rows when M is only 400V; in 2.2, the rows after r₁, where one side σ has the leaves and the other side's rows are bounded by their neighbours. Theorem 14 speaks about nodes that pass, not about all ways to use rows.
