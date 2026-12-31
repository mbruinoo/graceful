# Every tree whose stretches are all at least C·√n long has an α-labelling (reader B, 31 Dec 2026)

**Status: Proved** (31 Dec 2026, set by the acting helm after the [fresh reader](long_stretches_fresh_31dec.md), whose three clarifications are in the text). By hand; all readers are AI models, no mathematician has read it yet.

A *stretch* is a bare path between two nodes that are leaves or branch nodes; its length is its number of edges.

> **Theorem 11 (stronger than asked).** *There is an absolute constant C such that every tree with N edges, all of whose stretches have length at least C·√N, has an α-labelling. So it is graceful. C = 30,000 will do.*

**There is no condition on the degrees and none on the number of leaves, and no logarithm.** The number m of stretches can be as large as √N/C. *Example:* take any tree with m edges and replace each edge by a path of length ℓ. If ℓ ≥ 9·10⁸·m, the result has an α-labelling, whatever the tree (N = mℓ, so ℓ ≥ C√N says ℓ ≥ C²m).

![a tree with seven edges; each edge replaced by a path of four edges; the same tree on the number line](../../figures/longstretch.png)

*The statement on a small scale ([script](../../src/figs/longstretch_fig.py); this α-labelling was found by a solver, not by the construction below).*

The method is that of [`WEAVE.md`](../../src/blurred/WEAVE.md) (numbers in rows, every path running straight through them) and of [`SPREAD.md`](../../src/blurred/SPREAD.md) (every stretch gets its share of all rows, small differences are passed on), with [referee A's mend](../../tools/meet/referee/sorting_A.md) for the arcs. `SPREAD.md` claimed C·√n·ln n with C depending on the largest degree. Two things are new here: the rows for branch nodes of [`weave_B.md`](weave_B.md), which take any degree; and moving strands in 2 stages where the same thing took a multiple of ln n (§§2, 3, 5). **If a reader finds these fast moves too delicate: §8 proves C·√(N·ln N), still for all degrees, without them and without any sorting lemma.**

*Prior work.* One stretch long enough: Kotzig 1973, Theorem 6. Spiders with nearly equal legs: Bahls, Lake, Wertheim 2010. Equal subdivision of a tree already known to be graceful: Burzio, Ferrarese 1998. Zhang, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026: any stretches and degrees, but N at least about the 50,001st power of the number of leaves, so it does not contain Theorem 11. Younso, hexagon 2612.01478v1, Theorem 2: a central tree and any number of outer trees of bounded order, joined by long paths of nearly equal length; overlaps for nearly equal spiders. Younso, hexagon 2612.01789v4, claims every large tree. None of these three is checked by us, and nothing is taken from them. Sorting on products of graphs by parallel steps: Alon, Chung, Graham 1994.

**What is quoted.** From [`weave_B.md`](weave_B.md), quoted as W§: rows in balance, plain stages and turned lines (W§3), the fan and turning over (W§4), the special rows (W§5), the giving out of leaves in one part (W§6), the choice of s and the side of the last leaf (W§7). All else is written out. **The proof rests on no computation**; one classical fact is used, that a 3-regular bipartite graph (parallel edges allowed) is the union of three perfect matchings (König).

**Words.** Row, position, stage, strand, arc, cap, piece, special node, exchange row, in balance: as in W§1. "Up" is towards the first row. New:

| word | plain meaning | example |
|---|---|---|
| plain stage with directions ε | each digit j of the position (base 3) is changed by ε_j = +1 or −1, mod 3 | P: all ε_j = +1 |
| translation by v | digit j of every position goes up by v_j mod 3 | w = 9, v = (1, 0): 0→1→2→0, 3→4→5→3, 6→7→8→6 |
| step | one direction j; every line in direction j is turned by 0, 1 or 2 places, each as it likes | |
| share c_i | number of strands of the stretch S_i in a row | |
| batch, zone | special rows (exchange rows) served by one sorting before them | |

## 1. Constants, in this order

A path has an α-labelling, so let the tree have at least 3 leaves. L is the number of leaves, m of stretches, λ the shortest length; mλ ≤ N, and 3 ≤ L ≤ m (each leaf has its own stretch). Let λ ≥ 30000·√N.

1. **w = 3^k**, the smallest power of 3 with w ≥ 80N/λ. So w < 240N/λ. As N/λ ≥ m ≥ 3: w ≥ 243, k ≥ 5, and **L ≤ m ≤ w/80.** q = (w−1)/2.
2. **K = 40k²+2**: stages for one sorting (Lemma S).
3. **h = 13w**: a bound for the number of stages of the upper part (§3).
4. **V = 4(K+3)**: the period of the zones (§5). (K+3)/w is largest for k = 5, where it is 1005/243; so V ≤ 17w ≤ 2h.
5. **R**, the number of stages of the long part (§3). It will be about N/w, and **R ≥ 1000h**; that is where λ ≥ C√N is used.

## 2. Moving strands

Plain stages p → θ(p), with p+θ(p) running over q, …, 3q once each, lead from a row in balance to a row in balance (W§3, Lemma 1).

**Directions.** For any ε ∈ {+1, −1}^k the stage with directions ε is plain: the digit sums are 1, 2, 3, each once, in every digit. More generally one may fix ε_i for i ≠ j and choose the direction of digit j *for each line in direction j separately*: on one line, reversing only permutes the three sums of this line (W§3).

**Lemma T2 (translations).** *Every translation can be done in 2 plain stages, and in every number n ≥ 2 of plain stages.*
*Proof.* Two stages with directions ε, ε′ add ε_j+ε′_j to digit j. For v_j = 0 take +1, −1; for v_j = 1 take −1, −1; for v_j = 2 take +1, +1. For n > 2 begin with n−2 stages P; they are a translation, and the last two correct it. ∎

**A step is two plain stages.** Let the lines in direction j be turned by t = 0, 1 or 2, depending on the line. First stage: digits i ≠ j by +1, digit j by d₁; second: digits i ≠ j by −1, digit j by d₂; with (d₁, d₂) = (+1, −1), (−1, −1), (+1, +1) for t = 0, 1, 2. ∎

**Lemma S (sorting).** *Every even permutation of the w = 3^k positions, k ≥ 2, can be done in every number n ≥ K = 40k²+2 of plain stages.*

*Proof.* (a) *Layers.* Any permutation π is a product of at most 2k−1 *layers*; a layer has a direction j and permutes the places on each line in direction j in any way. Induction on k; k = 1 is clear. Write a position as (x, y), x its digit 0. Make a bipartite graph: for each strand that is to go from (x, y) to (x′, y′) an edge from y on the left to y′ on the right. It is 3-regular, so its edges can be coloured with the colours 0, 1, 2 so that each y and each y′ has each colour once. Layer in direction 0: the strand with colour c goes from (x, y) to (c, y). Then for each c separately, in the other k−1 digits, (c, y) → (c, y′): by induction 2(k−1)−1 layers, with the same directions for all three c. Last layer: (c, y′) → (x′, y′).

(b) *One layer, direction j.* On each line the wanted permutation is a turn, or a turn followed by the swap of the places 0 and 1. Do all the turns: one step. The lines on which the swap is still to be done are called waiting. Now take the other directions i ≠ j one after the other. Three lines that differ only in digit i form a block of 9 positions (a, b), a the digit j and b the digit i. *In such a block the swap in the columns b and b+1 at once (mod 3) can be done in 6 steps.* For b = 0:

| step | direction | what is turned |
|---|---|---|
| 1 | i | row a = 2 by 1 |
| 2 | j | column b = 1 by 1 |
| 3 | i | row a = 1 by 1 |
| 4 | j | column b = 1 by 1 |
| 5 | i | rows a = 1 and a = 2 by 2 |
| 6 | j | column b = 0 by 1 |

Follow the nine: (0,0) stays until step 6 → (1,0). (1,0) → (1,1) → (2,1) → (2,0) → (0,0) in steps 3, 4, 5, 6. (0,1) → (1,1) → (1,2) → (1,1) in 2, 3, 5. (1,1) → (2,1) → (0,1) in 2, 4. (2,0) → (2,1) → (0,1) → (1,1) → (1,0) → (2,0) in 1, 2, 4, 5, 6. (2,1) → (2,2) → (2,1) in 1, 5. (1,2) → (1,0) → (1,2) in 3, 5. (2,2) → (2,0) → (2,2) in 1, 5. (0,2) stays. So exactly (0,0)↔(1,0) and (0,1)↔(1,1) are exchanged. For other b shift the columns. The directions of the six steps do not depend on b, so all blocks are treated at the same time, and a block that needs nothing turns nothing.
In a block with lines b = 0, 1, 2: if 0 and 1 are waiting, do the swap in these two; if only one of them is waiting, do it in this one and in line 2. Afterwards only line 2 can be waiting. After all k−1 directions i the only line that can still be waiting is the one with all other digits 2. **So one layer costs at most 1+6(k−1) steps, and leaves at most one swap of two places.**

(c) *The swaps left over,* at most 2k−1. Do not do them, but go on, and keep in mind which two places must be exchanged in the end: if a swap τ is followed by E, then τ, E is the same as E, τ′ with τ′ the swap of the images. So at the end at most 2k−1 swaps are to be done. All steps are even permutations, and π is even; so the number of swaps is even, at most 2k−2. Two swaps one after the other are the identity, a 3-cycle, or two 3-cycles. So at most 2k−2 3-cycles are left; each takes at most 4k+1 turned lines (W§3, Lemma 2), so at most 4k+1 steps.

*Sum:* (2k−1)(6k−5)+(2k−2)(4k+1) = 20k²−22k+3 ≤ 20k² steps, 40k² stages. "Nothing moves" is possible in every number ≥ 2 of stages. ∎

**Lemma S′.** *If at most w−2 strands have prescribed places and the others may go anywhere, Lemma S applies.* (Make the permutation even by exchanging two of the others.)

## 3. The upper part

**The list.** Let z₂ be a leaf and S_m its stretch; S₁, …, S_(m−1) are the others in any order. Cut an edge of S_m. One part has all special nodes except z₂, the other only z₂. Lemma 3 of W§6 for the first part gives: a centre (a leaf, or a branch node with own leaves only); single branch nodes with an even number of own leaves; pairs of branch nodes on one side with odd numbers of own leaves and no others. (W§6 cuts a longest stretch; the lemma and the count of leaves before it hold for any cut edge.) W§5 asks only that L is small against w: L ≤ w/80 gives δ < L/2 < 3^(k−2)/2, b < w/9, and the room in 5.2.

**What is built,** from the top:
1. The fan, starting on the side that puts its last row on the side of the centre; then the centre as in W§7: a leaf at q and a plain stage, or the row 5.1′.
2. The other single branch nodes and the pairs, each by a row 5.1 or 5.2; brought there **in batches** (below).
3. s rows 5.3, 0 ≤ s < w, each with **exactly 2 plain stages before it** (below).

A *special strand* is one whose piece contains a special node; there are 2m−1 of them at the end. All other pieces are arcs. At every moment there are at least q−2L ≥ 0.47w arcs: at the start q; a branch node of degree d uses d−1 ≤ 2(d−2), and Σ(d−2) = L−2; a row 5.3 uses two arcs and leaves two.

**Batches.** A row 5.1 or 5.2 needs strands of different arcs at t given positions: t = d−1 for one branch node, t = d₁+d₂−2 for a pair. Together Σt ≤ 2L. It is also true that t new strands begin in it. Put the rows, in any order, into batches of consecutive rows: a batch is one row, or several rows with Σt ≤ √w; fill greedily. Two consecutive batches together have Σt > √w, so there are at most 4L/√w+1 ≤ √w/20+1 batches.

*Within a batch* there are 2 or 3 plain stages between a row and the next (whichever gives the right side), and they are a translation, chosen as follows. All stages, the special rows too, are fixed maps of positions. So a strand standing somewhere in the batch either comes from a known position in the first row of the batch, or has begun in the batch. *Claim: the translation before each row can be chosen so that no strand that began in this batch stands at one of the t positions this row needs.* Each such strand and each needed position exclude exactly one translation of the w. So at most t·t′ are excluded, t′ the number of strands begun in the earlier rows of the batch; t+t′ ≤ √w, so t·t′ ≤ w/4 < w. ∎
Choose these translations for the whole batch first. Then trace all needed positions back to the first row of the batch: they come from different positions there (every strand standing at a needed position ends in that row, or enters v, and its continuations count as begun; so it is needed once only. The translations are chosen row by row, from the first to the last), at most 2L in all. *Before the batch,* K or K+1 plain stages (for the side) bring strands of different arcs to these positions (Lemma S′; there are enough arcs). So every row of the batch finds what it needs.

**The rows 5.3: arcs must not become long.** (This is where `SPREAD.md` broke, and referee A's mend is to join short arcs.) A row 5.3 joins the strands at q and q+1.
*Before each such row there are two strands, at positions x and x+1 mod 3 in digit 0 (other digits equal), that belong to two different arcs of length at most 8h.* The edges made so far are at most 1.02w·h, since a stage has at most w+max(b, 2) ≤ 1.02w edges. Arcs have no edge in common, so fewer than 0.13w of them are longer than 8h. They and the special pieces have at most 0.26w+w/40 < w/3 strands. So one of the w/3 lines in direction 0 has none of these: its three strands belong to arcs of length at most 8h. Not all three belong to the same arc, so two that follow each other round the line belong to different arcs. ∎
The translation that takes x to q takes the other one to q+1, as q has last digit 1. Two plain stages (Lemma T2).

*So every arc has at most 18h edges when the upper part is finished:* an arc that was never joined has two strands, each with at most h edges below its turning node: at most 2h. A joined arc had at most 8h+8h edges when it was chosen, and grows by at most 2h afterwards; if it is joined again, it was at most 8h long then. *The piece from a special node to one of its strands* has at most 2h edges, as rows 5.3 join only arcs.

**Height.** Fan and centre: at most w stages. Batches: (√w/20+1)(K+1). Rows of step 2: at most L−2, with at most 3 stages before and 2 in each: 5L ≤ 0.07w. Rows 5.3: 4(w−1). Now (√w/20+1)(40k²+3)/w is largest for k = 5 (from k to k+1 the first factor over w falls to at most 0.58, the second rises to at most 1.44 times): 1.78·1003/243 < 7.4. Together less than 12.5w ≤ h.

**The last part, s and R.** The second part is the fan with z₂ at its position q, and one plain stage; it has 2q(q+1)+w ≤ w² edges and is turned over (W§4, Lemma T; W§7 for a part with a single leaf). Its arcs are the **caps**: q of them, each with at most 2w ≤ h edges. The strand of z₂ has 1 edge. As in W§7, the number of edges outside the long part is ≡ 4q(q+1)+Σb+2s mod w, so there is one s, 0 ≤ s < w, for which it is ≡ N. Then **N = U+Rw,** where U ≤ 1.02wh+w² is the number of edges of the two parts. **Row 0** is the last row of the upper part, **row R** the first of the turned-over fan, R stages apart. W§7 also shows that z₂ comes out on the right side.

*R is large.* From λ ≥ 30000√N: N ≥ 9·10⁸·(N/λ)² > 15,600·w², as N/λ > w/240. And U/w ≤ 1.02h+w < 15w. So R > 15,585w > 1000·13w = 1000h. Also **λ ≥ 80N/w ≥ 80R.**

*Result.* Row 0 is in balance with w strands: for each S_i, i < m, two strands E_i, E_i′ (each branch node of degree d has d strands; give one to each of its stretches), one strand of S_m, and arcs. No piece contains two special nodes. No cycle.

## 4. The shares

*Assume first that all R stages are plain, and that S_i gets certain pieces:* its two strands E_i, E_i′, some arcs, and as many caps as it has pairs of strands. A strand has one edge in each stage. So its total number of edges is known. Let F_i be the total for S₁, …, S_i, and Λ_i = λ₁+…+λ_i.
* E_i, E_i′ and one cap: 2R and between 0 and 5h more.
* One more arc with one more cap: 2R and between 0 and 19h more.

Go through i = 1, …, m−1. Give S_i its two strands and a cap; then go on giving an arc and a cap, any that are left, as long as Λ_i−F_i > R+9.5h.

**Claim.** |Λ_i−F_i| ≤ R+9.5h for all i < m, and Λ_i−F_i is even.
*Proof.* Let it hold for i−1 (Λ₀ = F₀ = 0). After the first gift F_i ≤ Λ_(i−1)+R+9.5h+2R+5h < Λ_(i−1)+80R ≤ Λ_i. Each further gift adds at most 2R+19h and is made only while the difference is more than R+9.5h; so the difference never falls below −(R+9.5h), and at the end it is at most R+9.5h.
*The arcs do not run out.* If all arcs had been given and still Λ_i−F_i > R+9.5h, then what is not given are the strands E, E′ of S_(i+1), …, S_(m−1), the strands of S_m and z₂, and m−1−i caps (count the strands: w = c₁+…+c_i+2(m−1−i)+1, and q caps). That is at most (m−i)(2R+5h) edges. So F_i ≥ N−(m−i)(2R+5h) > N−(m−i)·80R ≥ Λ_i, a contradiction. The caps run out together with the arcs, one cap being kept for each later stretch.
*Even.* Arcs and caps have an even number of edges, both ends being in one row. The pieces of E_i and E_i′ lead from row 0 to the two ends of S_i, which are on the right sides; so together they have ≡ λ_i edges mod 2, and the long part adds 2R. ∎

S_m gets all that is left. *It fits:* a strand from above, arcs, as many caps, and the strand of z₂. Its total is N−F_(m−1), as all edges are given out.

**Shares are at least 77.** S_i, i < m, has c_i strands, an even number, and at most (c_i/2)(2R+19h) edges; it has at least λ_i−2(R+9.5h) ≥ 78R−19h. So c_i ≥ (78R−19h)/(R+9.5h) > 77. For S_m: its total is at least 79R−9.5h and at most c_m(R+9.5h)+3h: c_m > 77. *(These are the numbers of strands before anything is passed on.)*

## 5. Passing on

Let e_i = (Λ_i−F_i)/2 for i < m: a whole number, |e_i| ≤ R/2+4.75h ≤ 0.505R.

**One exchange row** (W§5.4) in row r, *from S to S′*: four strands of S, of four different arcs, are joined in two pairs. Of the two arcs that begin, one goes to S′ and one to S. In all later stages S has two strands fewer and S′ two more. No edge is lost or counted twice: the joined strands end in row r, and the new arcs begin in row r.

**A pair of exchange rows for i:** one in row r from S_i to S_(i+1), one in row r′ from S_(i+1) to S_i; either may come first. S_i loses 2(R−r) edges and gains 2(R−r′). So **F_i grows by 2(r−r′), and no other F_j changes,** since S_i and S_(i+1) together keep their number of strands in each stage. After both, all shares are as before.

For each i < m take **two** pairs, with r−r′ = e_i+x and r−r′ = −x, where x = ⌈R/10⌉ if e_i ≥ 0 and x = −⌈R/10⌉ if e_i < 0. Together they change F_i by 2e_i. So **if all rows can be placed, F_i = Λ_i for all i < m**, and then the total of S_m is N−Λ_(m−1) = λ_m. All lengths are exact; nothing has to be corrected afterwards. The differences are between R/10 and 0.606R in absolute value.

**Where the rows may stand.** There are 4(m−1) ≤ w/20 exchange rows. They stand between 0.1R and 0.9R, any two at least 4 apart, and only in *open* rows: divide the rows into periods of V = 4(K+3), beginning at row 0; row r is open if r mod V ≥ K+3. So a quarter of the rows is closed.
*They can be placed,* one pair after the other: a pair with difference δ, |δ| ≤ 0.606R, can be moved along at least Z = ⌊0.19R⌋ positions. For each of its two rows at most Z/4+V/4 of these are closed, and each of the fewer than 4m earlier rows forbids at most 7. So at least Z/2−V/2−56m positions are left, and this is positive: Z/2 ≥ 90h, V ≤ 2h, 56m ≤ w.

**Zones.** Let g ≥ 1 exchange rows stand in one period, which begins at row u. Rows u to u+K: one sorting. The exchange rows r₁ < r₂ < … of this period satisfy r₁ ≥ u+K+3, two of them are at least 4 apart, and r_g+1 is at most the first row of the next period. An exchange row r takes the two stages r−1 → r → r+1, and needs its four strands in row r−1, at the positions 4, 5 (joined) and 3, 7 (joined). Between row u+K and row r₁−1, and between r_j+1 and r_(j+1)−1, there are at least 2 stages: they are a translation, chosen as for the batches: *no strand that began in this period shall stand at one of the four positions.* Each earlier exchange row of the period began 4 strands, so at most 4·4(g−1) < 16·w/20 < w translations are excluded.
Now trace the needed positions back to row u+K: they are 4g ≤ w/5 different positions (each strand at a needed position ends there, so it is needed once only). *Which strands go there?* For an exchange row from S to S′: four strands of S. In all, S gives in at most 4 exchange rows (two of its own pairs' rows with the next stretch, two with the one before). So choose for S in row u at most 16 strands of 16 different arcs of S. They are there: S has at least 77−8 = 69 strands at every moment (each of the at most two passings-on it takes part in has at most −4 at a time), at most two of them special, so at least 33 arcs. The sorting brings them to their places (Lemma S′).
*An arc of which one strand has been joined* has become a part of a longer piece, but no other strand of it is used in this period; so in each exchange row four different arcs meet, and no cycle closes. In periods without exchange rows, and wherever nothing is asked, the stages are P and P⁻¹ in any way.

The special strands E_i, E_i′, and those of S_m, are never joined in an exchange row. So after each row the pieces of S_i are: its special ones, and arcs.

## 6. The end

After the last exchange row (at most 0.9R, its period ends before 0.9R+V) there are more than K stages before row R. In row R write for each stretch a sequence of its pieces; a cap joins each piece from above to the next one:

| stretch | sequence |
|---|---|
| S_i, i < m | E_i, cap, arc, cap, arc, …, arc, cap, E_i′ |
| S_m | its strand from above, cap, arc, cap, arc, …, cap, arc, the strand of z₂ |

The number of strands of each stretch is again its share c_i, so the caps **given to it in §4** are the right number, c_i/2, or (c_m−1)/2 for S_m. *It must be these caps,* since they have different lengths and were counted. The table prescribes the position of every strand in row R. Lemma S does it if the permutation is even; if it is odd, exchange the two strands of one arc, which is then run through backwards.

**It is the given tree.** Each S_i is one path between its two special nodes, of length exactly λ_i. Each special node is joined to the right stretches, and nothing is left over: all arcs and caps belong to some stretch. So the graph is connected, without cycle, and it is the given tree.

**It is an α-labelling.** In every stage the next places are used once each (W§§3–5), and the turned-over part goes on without a gap (W§4). So the places are 0, …, N−1 and the lengths N, …, 1, once each. The low numbers are 0, …, n₀−1, the high ones, counted from the upper end, 0, …, n₁−1; n₀+n₁ = N+1, as a tree with N edges has N+1 nodes. So every number 0, …, N is used once, and each edge joins a number below n₀ to one from n₀ on. ∎ **(Theorem 11)**

## 7. Few leaves as well as many

Nothing in the proof asks m to be large or small. With m = 3 and equal legs w = 243 and everything is a fixed multiple of w; the shares are about 80. With m of order √N the shares are between 77 and about 240·(length)/λ. Stretches may be as unequal as they like: a long one simply has a large share. The condition is only on the shortest.

## 8. The short version: C·√(N·ln N), without sorting, batches and zones

> **Theorem 11′.** *Every tree with N edges, all stretches at least 30000·√(N·ln N) long, has an α-labelling.*

This is contained in Theorem 11, but its proof needs only Lemma 2 of W§3: *(b)* t ≤ w−2 strands can be brought to t given positions in every number ≥ t(8k+2)+2 of plain stages; *(a)* any even permutation in every number ≥ 10kw. Changes:

* **h = 20kw** in place of 13w. *Special rows:* before each, t(8k+2)+2 stages or one more. *Rows 5.3:* before each 2(8k+2)+2 stages that bring strands of **the two shortest arcs** to q and q+1 (referee A's choice). Height: w+2L(8k+2)+5L+(w−1)(16k+8) ≤ 18.2kw ≤ h, with L ≤ w/80, k ≥ 5. *Arcs:* there are at least 0.47w arcs before such a row, of total length at most 1.02wh, so the two shortest have at most 3h each, and every arc ends with at most 6h+2h ≤ 18h.
* **R ≥ 1000h** again: λ ≥ 30000√(N ln N) gives N ≥ 15,600·w²·ln N, and w < 240N/λ ≤ √N gives k < 0.46·ln N; so N ≥ 33,000·k·w², while 1000hw+U ≤ (20,000k+20.4k+1)w².
* §4 is unchanged (caps have at most 2w ≤ h edges).
* §5: exchange rows at distances at least D = 4(8k+2)+4 from each other, anywhere between 0.1R and 0.9R. Between two of them there are at least 4(8k+2)+2 plain stages, enough to bring the four strands. *Room:* fewer than 4m earlier rows forbid at most 2D positions each, for two rows: 16mD ≤ (w/5)(32k+12) ≤ 7kw < h, against 0.19R ≥ 190h. No open or closed rows, no translations. S has at least 33 arcs, and 4 are needed at a time.
* §6: 0.1R ≥ 100h > 10kw stages for the last rearrangement. ∎

## 9. Own lead: where √N comes from

The logarithm was the price for carrying strands k digits far before each of about w rows. It is not needed, because in a row 5.3 *any* two neighbours on a line will do, and all rows of a batch or zone can be prepared by one sorting. What remains is a real limit of this method: the width w must be at least the number of stretches, and a fan of width w, growing by one number per row, has about w²/2 edges; in it the stretches cannot be controlled. So N must be a multiple of m², and for equal stretches this is λ ≥ C√N. *To get below √N* one must put branch nodes into the fan, or begin with a wider first row. C = 30,000 is not optimised.

*For other pages:* Theorem 10 of [`SORTING.md`](../../src/blurred/SORTING.md) (trees with a very long stretch and others from C·L² on) is not contained in Theorem 11. Its bound on the degrees and its rows of Lemma 13 could be replaced by the rows of W§5 and by §3 here. Not worked out.

## 10. What was checked by program

None of this is needed for the proof. From the repository root: `sh notes/proofs/check_spread_B/run.sh`; [output](check_spread_B/run.out).
* [`sorting.py`](check_spread_B/sorting.py): Lemma S step by step as in its proof, k = 2 to 7, 95 permutations; every stage tested for its sums; most steps for k = 5: 323 (bound 393).
* [`spread.py`](check_spread_B/spread.py): **whole trees, built in one pass, no length corrected;** rows and special rows from my [`build.py`](check_weave_B/build.py), final check by [`final.cpp`](check_weave_B/final.cpp), which sees only the edges and the given tree. *The way of §§2–6* (batches, translations, zones): 20 trees right, among them **a spider with 24 legs** (w = 729, N = 57,600,012; its branch node has degree 24 with k = 6) and a tree with 29 stretches (w = 729, s = 722, 2 batches, up to 13 exchange rows in one zone, longest arc 12.2 heights). *The way of §8:* 4 trees right. The random runs also gave 10 stops for lack of room or of strands; no wrong tree.
* *Narrower than the page:* w between 18m and 81m in place of 80m, R from 3 to 200 heights of the upper part in place of 1000h, rows placed by trial. The constants of the page are far out of reach.

## 11. Changes against `SPREAD.md`, and answers to the brief

1. **The bound on the degrees is gone.** It came only from k ≥ Δ+2 for own leaves at q±3^j; W§5 has them at q±δ. The giving out of leaves needs nothing new: it is W§6's lemma for the part with all special nodes except z₂, where (leaves) = 1+Σ(d−2).
2. **The logarithm is gone:** translations in 2 stages, batches, zones (§§2, 3, 5).
3. **Lemma 13 is not used** (referee A). Rows 5.3 join two arcs of length at most 8h, or the two shortest in §8. *Is A's bound right through the special rows too?* Yes: they turn arcs into special pieces and join none, so before the first row 5.3 every arc is an arc of the fan, at most 2h long; and at least 0.47w arcs remain after them. A's numbers (w/7+1 arcs, 30h) are safe; with the constants here it is 18h.
4. **Lemma 12 is replaced by Lemma S,** with 40k² in place of 20k² stages. `SORTING.md` uses blocks of 9 in both directions and a machine count (8 steps). Here layers have one digit, and the only block fact is a table of 6 steps, checked by hand. So no computation is left.
5. *Passing on:* always two pairs of rows for each i, in place of a case distinction for small e_i; all counts written out. The special strands are never touched, so "never join the pieces of the two ends" is automatic.
6. The caps counted in a share are the ones used (referee A's smaller words).
7. Not needed any more: w > 9L as a separate condition; distances 10K.
