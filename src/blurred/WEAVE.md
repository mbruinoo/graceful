# Trees with a few long stretches are graceful

31 Dec 2026 · [brief](../../notes/briefs/2026-12-31_few_leaves.md), part 2 · programs [`weave.py`](weave.py), [`weave_tree.py`](weave_tree.py) ([output](weave_tree.out)) · picture [`weave_fig.py`](../figs/weave_fig.py) · one writer; two referees pass it ([A1](../../tools/meet/referee/weave_A1.md): Theorem 7, [A2](../../tools/meet/referee/weave_A2.md): Theorem 8); their words are in this text; **unrefereed** until reader B has checked it, above all the bound B in §6 and §10

**Better page:** [`weave_B.md`](../../notes/proofs/weave_B.md), reader B's clean proof of Theorem 8 (two steps changed). **Theorem 8 is Proved** ([fresh reader](../../notes/proofs/long_stretches_fresh_31dec.md)); this page is kept as a record.

## 0. The result

A *stretch* is a bare path between two nodes that are leaves or branch nodes; its length is its number of edges.

> **Theorem 7 (unrefereed).** *For every L and every α > 0 there is n₀ such that every tree with n ≥ n₀ nodes, at most L leaves, and all stretches of length at least αn has an α-labelling. So it is graceful.*

> **Theorem 8 (stronger, same method, §10; unrefereed).** *For every L there is K_L such that every tree with at most L leaves, all of whose stretches have length at least K_L, has an α-labelling.*

**The same statement was public before (found 31 Dec 2026).** Zhang, *A polynomial order bound in the number of leaves for alpha labelings*, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026: every tree with ℓ leaves and N − 1 ≥ (2ℓ − 3)·[2^16·(2ℓ − 1)]^50000 has an α-labelling, short stretches allowed and no bound on the degrees. That contains Theorems 7 and 8. Its proof is mostly AI-generated, by its own account partly checked by a person; we have read the statement and the related-work section, not checked the proof. 

So no stretch has to be long *compared with the others*. Of each shape only trees with a stretch shorter than a fixed bound can fail. What remains of Kotzig's Remark 13 is: some stretches short, others long. That case is in [`WEAVE_SHORT.md`](WEAVE_SHORT.md) (unrefereed).

> **Corollary.** *Fix a shape (a tree without nodes of degree 2) and replace its edges by paths in all ways that give n nodes. The share of these trees that are graceful tends to 1 as n → ∞.* (With m stretches, the share in which one is shorter than αn is at most about m²α, up to a constant for the symmetries of the shape; α is arbitrary.)

So, for example, every large spider whose legs all have at least a fixed share of the nodes is graceful, with any number of legs L fixed in advance. Kotzig conjectured in 1973 (Remark 13 of his paper) that of each shape only finitely many trees lack an α-labelling. Theorems 7 and 8 settle the part without short stretches.

**The proof is a construction by hand.** Nothing is random and no outside theorem is used, except that 3-cycles which hang together generate the alternating group. A program follows it step by step: 26 trees of 480,000 to 1,030,000 edges, with 3 to 6 stretches of prescribed lengths, all right.

![a tree of 46 nodes with three legs, built in rows; the tree; its linear diagram](../../figures/weave.png)

*A small real example (w = 5). Left: the rows. Bold rings: the branch node 37 and the leaves 6, 9, 17.*

**The idea.** Put the numbers in rows, by turns from the lower and the upper end. Edges join neighbouring rows only. The fan makes rows of 1, 2, …, w numbers; then all rows have w numbers; at the end a mirrored fan. Every path runs straight through the rows, so *its length is just the number of rows it passes.* Between two rows the paths can be permuted freely, without wasting a place.

**Words.**

| handle | plain meaning | example (picture) |
|---|---|---|
| low x, high y, place | number x; y steps from the upper end; place = x+y = N − length | edge 0–45: place 0 |
| row, position | w consecutive low (or high) numbers; the p-th of them, p = 0, …, w−1 | 4, 5, 6, 7, 8 |
| stage | all edges between two neighbouring rows | |
| strand | the part of a path that crosses the present row and goes on downwards | |
| arc | a piece of path, both of whose ends are strands of the present row | 3–45–0–44–1 |
| special node | leaf or branch node | 6, 9, 17, 37 |
| line, digit j | three positions that differ only in digit j when written with base 3 | |
| exchange row | a row where some strands are joined and new arcs begin (§3.4) | |

**Constants.** w = 3^k is large, depending on α and L: k ≥ L+2, w > 9L and αw ≥ 20. q = (w−1)/2, the middle position. R, the number of rows, is about n/w and is large against everything that depends on w. "Bounded" means: by a function of w and L.

## 1. Rows in balance

A row of w numbers starts at A (on its side); the first free number of the other side is A′; the places used so far are 0, …, F−1. All numbers before these are finished. The row is **in balance** if **F = A + A′ + q.**

Suppose the edges of the next stage join position p of this row to the position p′ of the next (the number A′+p′), so that **the sums p+p′ are q, q+1, q+2, …, each once.** Then the next places are used, each once. We only have to look at these *small sums.*

**Lemma 1 (plain stage).** *Let θ be a permutation of 0, …, w−1 with p+θ(p) running over q, …, 3q. The stage p → θ(p) leads from a row in balance to a row in balance.* (F+w = A′+(A+w)+q.) ∎

*Digits.* Let P be the map 0→1→2→0. The sums d+P(d) are 1, 3, 2, and d+P^(−1)(d) are 2, 1, 3. So *apply to each digit of p either P or P^(−1), where for each line one may choose which*: digit by digit the sums take the values 1, 2, 3, so all sums q+0, …, q+2q = 3q occur once [Σ3^j = q]. Precisely: start from P or P^(−1) on each digit; on any one line in direction j the choice for digit j may be reversed, which only permutes the three sums on this line. So all these maps are allowed in Lemma 1. Write **P** also for the map that applies P to all digits. P(q) = w−1.

**Lemma 2 (free permutation).** *There is a bounded K such that for every even permutation π and every number of stages s ≥ K, s plain stages can be chosen that together carry position p to π(p).*

*Proof.* One line reversed, then P^(−1): two stages, and together they do nothing except on this line, where digit d goes to P^(−1)P^(−1)(d) = P(d): a 3-cycle on a line. The lines connect all positions (change one digit at a time), and 3-cycles whose supports hang together generate the alternating group. As P·P^(−1) and P·P·P are the identity, "do nothing" is possible with 2 and with 3 stages, so with every number ≥ 2. ∎

## 2. Beginning and end

**The fan** ([Lemma 6 of `PATHLIKE.md`](PATHLIKE.md)) with J = q: its last row has w = 2q+1 numbers, starts at A = q², the other side continues at A′ = q²+q, and F = 2q²+2q. So it is in balance. In it every position except the middle one, q, has one edge upwards. The strands are q arcs. *Which positions belong together?* In the row before the last, y and w−2−y (by induction over the rows: the lists join y = i and y = 2h−1−i to the positions h±(i+1) of the next row, and h′−1±i to y = i and 2h′−1−i).

We replace the last stage of the fan by the inverse of P: position x of the last row, x ≠ q, is joined to y = P(x). *(The old one uses the sums q, …, 3q−1. So does this one, as the sum of q and P(q) = w−1 = 2q is 3q, and it is the one left out.)*

**The mirrored fan** finishes: let a row in balance have the numbers A, …, A+w−1. Reflect the original fan: its number x on this side becomes A+q²+2q−x, its y becomes A′+q²+q−1−y. The places become A+A′+2q²+3q−1−(x+y), from A+A′+q = F upwards. It joins the positions q−i and q+i, i = 1, …, q, in pairs by paths, which we call *caps* (the pairs of the same induction, in the last row of the unchanged fan), and the strand at q ends there **in a leaf** (q has no edge downwards). ∎

## 3. Special rows

In each case the row is in balance and has w strands; the small sums are checked; what follows is again a row of w strands in balance.

**3.1 A branch node of degree d, with leaves near it.** Let d−2 = a+b, **a even**, a/2 ≤ k−1, b < w/9. The branch node sits at position q. a leaves sit in the same row at q±3^j, j = 0, …, a/2−1. b leaves sit in the next row at the positions 0, …, b−1.
*Edges.* Start with p → P(p). For each of the j's take the two edges from q−3^j and q+3^j and give them to q instead. Digit j of the three positions is 0, 1, 2, all other digits are 1; the partners have the digits P(0) = 1, P(2) = 0; the sums were 1 and 2 in this digit, and now are 1+1 and 1+0: *the same two sums, exchanged.* Further join q to the new positions w, …, w+b−1 of the next row, sums 3q+1, …, 3q+b (since q+w = 3q+1). So the sums are q, …, 3q+b, each once. Position q has 1+a+b = d−1 edges downwards and one upwards.
*Next row,* if b > 0: it has w+b numbers. Positions 0, …, b−1 get no edge downwards: leaves. Position p ≥ b goes to P(p−b). The sums start at q+b. Balance: this row starts at A′, the other side is at A+w, F has grown by w+b; so the places are the next ones. After it A″ = A+w, the other side is at A′+w+b, and F has grown by 2w+b in all: in balance. ∎
*The strands used:* one ends in the branch node, a+b in leaves. They come from different positions of the row (the b leaves are joined to P^(−1)(0), …, P^(−1)(b−1); none of these is q or q±3^j with j ≤ a/2−1 ≤ k−2, because P of those is at least w−1−2·3^(k−2) > b).

**3.2 Two branch nodes on the same side,** of degrees d₁, d₂ both odd, with d₁−2 and d₂−2 leaves on this side in the same row. Let all digits be 1 except the last two. Put the branch nodes at r₁, r₂ with last two digits 00 and 10 (values 0 and 3), and leaves at the values 1 and 2 (01 and 02). Under P the values 1, 2 go to 5, 3. Give the edge to 5 to value 0 and the edge to 3 to value 3: sums 5, 6 instead of 6, 5. The other (d_i−3)/2 pairs of leaves: as in 3.1, at r_i±3^j with j = 2, 3, …, k−1; these positions are all different. ∎

**3.3 Two more edges.** Add a new node T at position w of the row, with both edges downwards. The next row gets w+1 numbers. Edges: q → 0; w → q+1; i → q+2+i for 0 ≤ i < q; q+1+i → i for 0 ≤ i ≤ q. The sums are q; 3q+2; q+2, q+4, …, 3q; q+1, q+3, …, 3q+1. So q, …, 3q+2, each once. T (= w) has two edges, all others one. In the next row position 0 has two edges upwards and gets none downwards, every other position has one. Position p ≥ 1 goes to P(p−1); the sums start at q+1. In balance, as in 3.1. The number of edges is 2 more than in plain stages. *Effect:* the strands at q and q+1 are joined, and T begins a new arc. ∎

**3.4 Exchange row.** In an ordinary row let two positions u₁, u₂ have two edges upwards and none downwards, and t₁, t₂ two downwards and none upwards. All positions concerned lie in one block of 9 (same digits except the last two), with u = 0, 3 and t = 1, 2. In this block:

| | position in this row – position in the block of the other row |
|---|---|
| upwards | 0–4, 0–5, 3–3, 3–7, 4–8, 5–6, 6–1, 7–2, 8–0 |
| downwards | 1–3, 1–4, 2–5, 2–7, 4–8, 5–6, 6–0, 7–1, 8–2 |

*Both columns of sums are 4, …, 12, each once,* as for a plain stage; outside the block use P^(−1) upwards and P downwards. If the other digits of the block are m, the block in the row above has the other digits P^(−1)(m), the block in the row below P(m). *Effect:* two pairs of strands are joined, two new arcs begin, in the same row. ∎

## 4. Which leaf goes where

A tree with L ≥ 3 leaves is given (L = 2, a path: **Classical**). Colour its nodes in two sides. Rows 3.1, 3.2 must be on the side of their branch nodes; one more plain stage changes the side.

**Lemma 3.** *One can choose a last leaf z₂, a centre that is a leaf z₁ or a branch node v, and give each branch node of degree d, d−2 of the other leaves (the centre v: d−1), such that:* every branch node gets an even number of leaves of its own side; *except pairs of branch nodes on the same side which get only leaves of their own side, an odd number each; and the centre v gets only leaves of its own side, an even number.*

"Give" is only a count by sides: the leaves given to a branch node are made in its row or the next one, they need not be near it in the tree.

*Proof.* Σ(d−2) = L−2. Choose z₁, z₂ and distribute the other leaves in any way. Call a branch node *odd* if it has an odd number (so ≥ 1) of leaves of its own side.
*Two odd ones on different sides:* let each give a leaf of its own side to the other. Both are even now.
*Two odd ones on the same side, one of which has a leaf of the other side:* it gives this leaf for one of the other's own-side leaves. One goes up by 1, the other down by 1: both even.
So we reach: at most one odd one, or all odd ones are on one side and have own-side leaves only. Pair them up. One, v, may be left.
*If v is left:* if z₁ or z₂ is on the other side, exchange it for an own-side leaf of v. If z₁, z₂ are on v's side and v has a leaf of the other side, exchange this one for z₁. Then v is even. Otherwise z₁, z₂ and all leaves of v are on v's side; d−2 is odd: make v the centre and give it z₁ as well, d−1 leaves, an even number. ∎

**The centre.** The middle position q of the fan's last row has no edge upwards. *Centre z₁:* it gets one edge downwards, a plain stage. *Centre v:* 3.1 with a = d−1, b = 0: q has 1+a = d edges downwards. Here the leaves q±3^j, j ≤ (d−3)/2 ≤ k−2, take strands that come directly from the fan. *They belong to different arcs:* position q−3^j is joined to y = P(q−3^j) = w−1−3^j, and q+3^j to w−1−2·3^j. Two of them, y and y′, are ends of one arc only if y+y′ = w−2 (§2), so c·3^j+c′·3^(j′) = w with c, c′ ∈ {1, 2}. But the left side is at most 4·3^(k−2) < 3^k. ∎
The fan begins on the side that puts its last row on the side of the centre.

## 5. The upper part

After the fan come, one after the other: a row 3.1 or 3.2 for each branch node (pair) other than the centre, and s rows of type 3.3. Before each, K or K+1 plain stages (Lemma 2) *bring strands of different arcs* to all positions where strands are joined or end. (An odd permutation is no obstacle: exchange the two strands of an arc that is not concerned.) There are q arcs at the start; at most 2L are used up by special nodes, and a row 3.3 uses two and makes one of these and one new one. As q > 4L, there are enough.

*Result:* the pieces of path so far are: for each special node except z₂ one piece that contains it and no other special node, with as many strands as its degree; and arcs. No cycle. The rows and edges in this part are bounded in number. If z₂ is given, s is still free.

**The right number of edges.** Let N = n−1. The fan has 2q(q+1) edges, the mirrored fan as many. The centre, plain stages, exchange rows and rows 3.2 add multiples of w; a row 3.1 adds w, or 2w+b if b > 0; a row 3.3 adds 2w+2. So we need N ≡ 4q(q+1)+Σb+2s (mod w). As w is odd, there is such an s with 0 ≤ s < w. Then N minus the edges of the upper part and of the mirrored fan is a multiple Rw of w. This fixes R, about N/w.

**The side of z₂ is then right automatically.** Each edge has one low end and one high end, so N is the sum of the degrees over the high nodes; modulo 2 it is the number of high nodes of odd degree. This holds for the given tree and for what we build, and N and all special nodes except z₂ agree. ∎

## 6. The long part: lengths

Let S₁, …, S_m be the stretches, m ≤ 2L−3, the one with z₂ last; λ_i their lengths. The strands at special nodes are given to stretches after the upper part is made: the d strands of a branch node one each to its d stretches, in any way; the strand of a leaf to the stretch of this leaf. *Every strand passes one row per stage.* So the length of a stretch is, up to a bounded error, the sum over the rows of the number of its strands there.

**Numbers of strands.** Choose even numbers 0 = C₀, C₁, …, C_(m−1) and C_m = w (odd) with |λ₁+…+λ_i − C_iR| ≤ R; S_i gets c_i = C_i−C_(i−1) strands: the ones at its special nodes, and arcs. As R ≤ N/w, λ_i ≥ αn ≥ αwR ≥ 20R; so c_i ≥ 18.

**Moving strands from one stretch to the next.** In an exchange row at row r let u₁ join two strands of S_i, t₁ begin an arc for S_(i+1), and let u₂, t₂ join two strands of S_i and begin an arc for S_i. *Above r nothing changes; below r, S_i has two strands fewer and S_(i+1) two more.* The joined strands must belong to different pieces that do not both contain a special node; at this time S_i has at least 10 strands (its two neighbours take at most 8), so at least 4 arcs.
Take one such row at r_i and one in the opposite direction, from S_(i+1) to S_i, at r_i′. In all, λ₁+…+λ_i changes by 2(r_i−r_i′), and the other partial sums do not change. So we need

> r_i − r_i′ = ½(λ₁+…+λ_i − C_iR) + bounded, between −R/2 and R/2 up to a bounded error.

There are such rows between 0.2R and 0.8R. If the difference is less than R/50 in absolute value, use two pairs of rows, with differences R/10 more and −R/10. There are at most 8L rows in all; each pair can be moved along an interval of length R/20 at least, so all can be placed at distances more than 10K+2B from each other and from both ends of the long part. *Here B is a bound for half of every error of a partial sum before the last step ("Exactly").* It depends on w and L only: the errors come from the upper part and the last K stages, which have at most a bounded number of rows (at most s < w of them of type 3.3, each after at least K plain stages) with a bounded number of strands each, and from rounding. They do not depend on where the exchange rows are. So n₀ can be chosen after B. Between them K or more plain stages bring the right strands to the block (Lemma 2).

**The end.** In the last K stages before the mirrored fan: the pieces of each stretch S_i, i < m, are two pieces with a special node (one strand each) and arcs. Put them in a sequence, first and last the special ones, and let caps join each to the next. For S_m: one special piece, then arcs, and the last strand goes to q, where it ends in z₂. So the strands have prescribed positions, and Lemma 2 brings them there (again up to the two strands of one arc). *Now every stretch is one path between the right special nodes, and the whole graph is the given tree, up to the lengths.*

**Exactly.** Make all choices once. The lengths are wrong by a bounded amount. Each partial sum λ₁+…+λ_i is wrong by an even number: the ends of each stretch are on the right sides, so each length has the right parity. Move r_i by half the error of the partial sum, so by at most B; the rows stay more than 10K apart. This does not change the number of strands of any stretch before or after, or any other partial sum; the plain stages in between get more or fewer, still at least K (this is why the distances are 10K+2B; B can be much larger than K); the choices are made again in the same way, and lengths depend only on the numbers of strands in each row. *(In the upper and lower part the same choices are kept.)* So all partial sums are right for i < m, and the last one because the number of edges is N.

**It is an α-labelling.** All places 0, …, N−1 occur once, so all lengths N, …, 1. Every row is filled, so the low numbers are 0, …, n₀−1, the high ones 0, …, n₁−1. The graph is a tree with N edges, so n₀+n₁ = N+1: high number y becomes N−y, and all numbers 0, …, N are used. ∎

## 7. What was checked, and what not

* [`weave_tree.py`](weave_tree.py) follows §§2–6 with w = 27 for shapes with one or two branch nodes, of degree 3, 4, 5, in every parity type: 26 of 26 trees come out. The final check does not use the construction: numbers 0, …, N once; lengths 1, …, N once; connected; and the stretches between nodes of degree ≠ 2 are those of the given tree, with exact lengths. All rows 3.1 (a = 0, b > 0; a > 0, b = 0; both > 0), 3.2, 3.3, 3.4, and both kinds of centre occur.
* w = 27 is smaller than the constants in the proof ask for. These are chosen for simple counting.
* Two earlier versions of the *program* stopped for some trees (positions of the exchange rows; two stretches mixed up when correcting the lengths). No step of the construction failed.
* The table in 3.4 was found by a search and can be checked by eye.

## 8. Prior work, and what is next

*Known:* one stretch long enough against the others: Kotzig 1973, Theorem 6 (**Classical**). At most 4 leaves: graceful, Huang, Kotzig, Rosa (**Classical**). Legs that differ by at most 1: Bahls, Lake, Wertheim 2010 (**Classical**). Panpa and coauthors: spiders with at most five legs of more than one edge ([2025](https://doi.org/10.1155/jama/5826777), seen in summary). Two thorough web searches for Theorem 7 itself (31 Dec 2026) did not find it.

*Kotzig's paper* has Theorem 6 (one edge replaced by a long enough path) and, as Remark 13 (p. 287), the conjecture that only finitely many trees homeomorphic to a given tree have no α-labelling; ours is the case of all stretches long. It says nothing on "almost all trees"; the sentence in [Gallian's survey](https://www.combinatorics.org/files/Surveys/ds6/ds6v19-2016.pdf) is a loose reading. His Fig. 15 (2h+1 and 2h points, the middle one free, sums 0 to 4h−1) is a relative of two rows of the fan.

*Next:* (1) **Short stretches:** [`WEAVE_SHORT.md`](WEAVE_SHORT.md) (unrefereed) puts them into the upper part; that would be Kotzig's Remark 13 in full. (2) **L growing slowly with n;** all constants here are explicit, so some L → ∞ is included; how fast? (3) The start missing in [`PATHLIKE.md` §1.6](PATHLIKE.md).

## 9. For the referee

1. §2: which positions of the fan belong to one arc, and the new last stage.
2. §3.1 with both a and b positive; §3.2, that all positions differ.
3. §4, Lemma 3, all cases; the smallest example for "centre v" is a spider with three even legs.
4. §5: the side of z₂.
5. §6: moving r_i changes one partial sum only; enough arcs at every moment.

## 10. Theorem 8: all stretches at least K_L

Changes against §§1–6, which are used as they stand. m is the number of stretches, m ≤ 2L−3. **w = 3^k now depends on L only:** k ≥ L+2, w > 9L and w ≥ 40m². K is the bound of Lemma 2. B is a bound for half of every error of a length before the step "Exactly", as in §6; it depends on L only. Order of choice: L, m, w, K, the upper parts, B, K_L. *Programmed by referee A2:* [`work_weave_A2/`](../../tools/meet/referee/work_weave_A2/), with w = 27 and 81, below w ≥ 40m²; no wrong tree, 224 of 224 with w = 27 in the main run; the other stops were lack of room, or the too small distance that is now mended.

**Cut the longest stretch.** Let H be a longest stretch, λ_H ≥ N/m. Cutting an edge of H leaves two trees T₁, T₂ with a cut end each. *In each of them (number of leaves) = 1+Σ(d−2):* the degrees add up to twice the edges plus 1, and the cut end is not counted as a leaf. That is what an upper part needs (§5: centre leaf or centre branch node, then d−2 leaves for each other branch node).

*Lemma 3 for one side.* It holds without z₂. If one odd v is left: if z₁ is on the other side, exchange it for an own-side leaf of v; if z₁ is on v's side and v has a leaf of the other side, exchange these two; otherwise make v the centre. (A side with a single leaf: centre z₁.)

**Two upper parts, one turned over.** Build an upper part for T₁ and one for T₂. Turn the second over and put it at the end. *Turning over keeps balance:* let the last rows be A, A′, F and A₂, A₂′, F₂ with F₂ = A₂+A₂′+q; number x of the second part becomes A+A₂+w−1−x, number y becomes A′+A₂′−1−y. The places become A+A₂+A′+A₂′+w−2−(x+y), x+y ≤ F₂−1, so they start at A+A′+w−1−q = A+A′+q = F. The arcs of the second part are now the caps. (The mirrored fan with z₂ is the case T₂ = one leaf.) The s rows of type 3.3 go into the first part, and N fixes s and R as before; N ≥ K_L, so R is large against K.

*Sides.* The degrees of the special nodes of T₂ add up to an odd number (they are twice the number of T₂'s edges between them, counted as stretches, plus 1). So T₂ has an odd number of nodes of odd degree. If all of T₂ were on the wrong side, the number of high nodes of odd degree would have the wrong parity, against §5. So T₂ is on the right side.

**Lengths.** H takes all strands that no other stretch needs. Let S be another stretch, say in T₁ (in T₂: count rows from the other end). It has two strands E, E′ at its special nodes. Let μ = λ_S/2 up to a bounded number: S needs strands for μ "pairs of rows".

*(S in T₂: turn the exchange rows over too. Upside down, an exchange row again joins two pairs and begins two arcs, so table 3.4 serves; the lower end b, seen from the other end, is a row where an arc of S begins when read from above.)*

An *interval* for S from row a to row b, a < b: in an exchange row at a, two strands of H are joined and an arc begins for S; in an exchange row at b, a strand of this arc is joined to another strand of S that does not belong to it, and an arc begins for H. (The second pair in each of these rows joins two strands of H and begins an arc for H.) *Never join the piece of E to the piece of E′ in an interval:* S would be closed too early. This can be avoided: before the row at b, S has at least four strands, so an arc. S has gained b−a pairs of rows.

* *If μ ≤ ¾R:* E and E′ run down to a row r, where the last two strands of S are joined and an arc begins for H; and there is one interval [a, b] with a < b < r. So r+(b−a) = μ. Take b−a between μ/10 and μ/5.
* *If μ > ¾R:* let p = ⌊μ/R−¼⌋, so μ = pR+ρ with ¼R ≤ ρ < 5R/4. *If p ≥ 1:* E, E′ and p−1 arcs run all the way and are joined by caps to one path; at most three intervals, each of length between R/20 and R/2, add up to ρ. *If p = 0:* join the last two strands at r near ½R; at most two intervals before r, each of length at most ⅖R, add up to ρ−r, which is between about R/4 and ¾R. They may overlap.

*Places for the exchange rows.* There are at most 8m of them. They shall be at least 3K+2B apart from each other and from both ends. For each S the lengths and positions can be moved within ranges of size at least μ/100 or R/100. Both are large against m(3K+2B), as μ ≥ K_L/2−(bounded) and K_L is chosen after B. So all can be chosen one after the other.

*Enough strands for H.* A stretch S has at most 2(p+3) ≤ λ_S/R+6 strands in a row, up to a small error. N = Rw+(bounded), so the others together have at most w(N−λ_H)/N+6m+1 ≤ w−w/m+6m+1, and H has at least w/m−6m−1 ≥ 34m−1 > 10. So H has at least 4 arcs at all times. In the two upper parts there are enough arcs for all by the same count; which arc belongs to which stretch is chosen after each upper part is made.

*One path each.* An interval joins pieces of one stretch, never both ends of the same piece. At the end the pieces of every S are put in a sequence and joined by caps, as in §6. H: its special piece from above, arcs, then the strand that leads to its special node below.

*Exactly.* All lengths are right up to bounded even errors. For each S ≠ H move one exchange row (r, or the end b of an interval) by half the error, at most B; the rows stay at least 3K apart. This changes only S and H. H is right in the end because the number of edges is N. ∎

*What it says about counting.* Of the trees of a fixed shape with m stretches and n nodes, those with a stretch shorter than K_L are a share of at most (a constant)/n. So the Corollary holds with 1−O(1/n).

*Next: short stretches* ([`WEAVE_SHORT.md`](WEAVE_SHORT.md)). By the pigeonhole principle there is a scale, bounded in terms of L, such that every stretch is either below it or far above it. So what is needed is a special row (or a bounded number of rows) for a *small tree with several long stretches leaving it*, in place of a single branch node, with w large against the small tree. That would give Remark 13 in full.
