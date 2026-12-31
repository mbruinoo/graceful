# Trees with at most L leaves and only long stretches have an α-labelling (reader B, 31 Dec 2026)

**Status: Proved** (31 Dec 2026, set by the acting helm after the [fresh reader](long_stretches_fresh_31dec.md)). By hand; all readers are AI models, no mathematician has read it yet.

A *stretch* is a bare path between two nodes that are leaves or branch nodes (three or more neighbours); its length is its number of edges.

> **Theorem 8.** *For every L there is K_L such that every tree with at most L leaves, all of whose stretches have length at least K_L, has an α-labelling. So it is graceful.*

No stretch has to be long compared with the others. The proof is a construction by hand: no computation and no outside theorem is used. K_L is explicit (§2), and K_L ≤ C·L⁶·log L is possible (§10). **Theorem 7** (all stretches at least αn long, n large) is the special case n ≥ K_L/α.

*Prior work.* Kotzig 1973 (*On certain vertex-valuations of finite graphs*): Theorem 6 is the case of one long enough stretch, and Remark 13 (p. 287) the conjecture that only finitely many trees homeomorphic to a given tree have no α-valuation; ours is the case of all stretches long. His Fig. 15 is a relative of two rows of the fan (§4). Spiders with nearly equal legs: Bahls, Lake, Wertheim 2010. Zhang, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026, claims an α-labelling for every tree whose number of nodes is at least a polynomial in its number of leaves, which would contain Theorem 8; not checked by us, not read for this page, and nothing here is taken from it.

This page rewrites [`WEAVE.md`](../../src/blurred/WEAVE.md) §§1–5 and §10 after referees [A1](../../tools/meet/referee/weave_A1.md) and [A2](../../tools/meet/referee/weave_A2.md); the fan is Lemma 6 of [`PATHLIKE.md`](../../src/blurred/PATHLIKE.md). **Two steps of the argument are changed** (§12, items 1 and 2).

![a tree of 46 nodes with three legs, built in rows; the tree; its linear diagram](../../figures/weave.png)

**Example (picture, rows of w = 5, so q = 2).** Left: rows of 1, 2, 3, 4, 5 numbers, by turns low and high: the *fan*, with the 12 longest edges. Leaf 6 is the middle of the row 4–8 and starts there. The next stage has the edges 4–37, 5–36, 6–35, 7–39, 8–38, of lengths 33, 31, 29, 32, 30. Node 37 is the middle of its row and is the branch node: one edge up, two down (13, 14). The leaf 9 is one extra number at the front of the next row, which so has 6 numbers. After it the rows have 5 numbers again, and a fan upside down ends everything; leaf 17 is the middle of its first row. The three legs have 13, 15 and 17 nodes. (*Checked by program:* numbers 0–45, lengths 1–45 once each, low 0–23, high 24–45, every edge between neighbouring rows, each stage uses the next lengths.)

## 1. Words

| word | plain meaning | example (picture) |
|---|---|---|
| N | number of edges; the numbers are 0, …, N | 45 |
| low x, high y | the number x; the number N−y, so y steps from the upper end | 37 is high 8 |
| place of an edge | x+y, so its length is N − place | edge 0–45: place 0 |
| row, position | w consecutive low (or high) numbers; the p-th of them in the order of x (or y), p = 0, …, w−1 | row 4–8; 6 has position 2 |
| stage | all edges between two neighbouring rows; "up" is towards the first row | |
| q | (w−1)/2, the middle position | 2 |
| strand | a piece of path crossing a row and going on downwards; it is named by its position in the row | |
| piece | a connected part of what is built so far | |
| arc | a piece that is a path, both of whose ends are strands of the present row, without leaf or branch node | 4–41–1–44–0–45–3–42–8 |
| cap | the same upside down: a path below, both of whose ends go up to the row | 16–26–21–29–18 |
| special node | leaf or branch node | 6, 9, 17, 37 |
| exchange row | a row in which two pairs of strands are joined and two arcs begin (5.4) | |
| line in direction j | three positions that differ only in the digit j, written in base 3 (digit j has weight 3^j) | |

*side*: colour the nodes in two colours, every edge joining two different ones; low numbers will be one side and high numbers the other. "Own" leaf of a branch node: a leaf on its side.

## 2. Constants, in this order

A path has the α-labelling 0, N, 1, N−1, …; so let the tree have at least 3 leaves. L is given, L ≥ 3.

1. **m = 2L−3.** A tree with L′ ≤ L leaves has at most L′−2 branch nodes, so at most 2L′−3 ≤ m stretches. Also L ≤ m.
2. **w = 3^k**, the smallest power of 3 with w ≥ 40m². So 40m² ≤ w < 120m², and w ≥ 120L.
3. **K = 10kw**: any even rearrangement of the strands can be done in any number ≥ K of stages (Lemma 2).
4. **D = K+2**: the distance to be kept between exchange rows.
5. **B = 3w²K**: at least the number of edges in the two upper parts (§7).
6. **K_L = w(1250mD + 50B + 300).**

Nothing here depends on the tree. In what follows N ≥ 3K_L.

## 3. Rows in balance

We fill low and high numbers from both ends, and places from 0 upwards. Let a row of w numbers on one side start at A (that is, at low A or at high A); let A′ be the first free number of the other side, and let 0, …, F−1 be the places used. All numbers before these are finished. The row is **in balance** if

> **F = A + A′ + q.**

An edge from position p of this row to number A′+p′ has place A+A′+(p+p′). So if the row is in balance and the *small sums* p+p′ of a stage are q, q+1, q+2, …, each once, then the stage uses the next places, each once. **From now on we only look at small sums.**

**Lemma 1 (plain stage).** *Let θ be a permutation of 0, …, w−1 whose sums p+θ(p) are q, …, 3q, each once. The stage p → θ(p) leads from a row in balance to a row in balance.*
*Proof.* w = 2q+1 places are used. The next row starts at A′, the other side continues at A+w, and F+w = A′+(A+w)+q. ∎

**Digits.** Let P add 1 to every digit mod 3 (0→1→2→0), and let P⁻¹ be its inverse. The digit sums d+P(d) are 1, 3, 2 for d = 0, 1, 2, and d+P⁻¹(d) are 2, 1, 3. So for P and for P⁻¹ the sums are Σ_j t_j·3^j with t_j ∈ {1, 2, 3}, each choice once: these are the numbers q, …, 3q, each once, as Σ3^j = q. If on *one* line in direction j the digit j is changed the other way, the three images are the same three positions and the three sums are the same three sums, in another order. So P, P⁻¹, and each of them with one line reversed, are plain stages. Note P(q) = w−1.

**Lemma 2 (free rearrangement).**
*(a) For every even permutation π of the positions and every n ≥ K there are n plain stages that together carry each position p to π(p).*
*(b) If t ≤ w−2 strands are to come to t given positions, and nothing is asked of the others, every n ≥ t(8k+2)+2 will do.*

*Proof. A line turned.* Take P with one line reversed, then P⁻¹. A position off the line comes back. On the line, digit j goes d → d−1 → d−2 = d+1. So two stages turn one line by one step and move nothing else; with P⁻¹ and P exchanged it turns the other way.

*Any 3-cycle x → y → z → x takes at most 4k+1 turned lines.* Let three tokens lie on x, y, z.
*Step 1: make their digits 0 different.* If all three are equal, the tokens are on three different lines of direction 0: turn the lines of two of them. If exactly two are equal, these two tokens are on different lines of direction 0, and the third is on at most one of these: turn the other one so that its token gets the missing digit. (At most 2 turns.)
*Step 2:* for j = 1, …, k−1 make the digits j equal to that of the first token. The digits 0 are different, so the tokens are on three different lines of direction j, and each turn moves one token only. (At most 2(k−1) turns.)
Now the three tokens fill one line of direction 0. Call what was done g. Turn this line so that the tokens change places as wanted, and undo g. All other positions are back where they were.

*Counting.* A 3-cycle takes at most 8k+2 stages. For (b) bring the strands to their positions one after the other: a strand at x that belongs at p ≠ x is moved by a 3-cycle x → p → z → x, z any position other than x, p and those already settled; there is one, as at most w−3 are settled. For (a) do this for w−2 strands; the last two are then right, because π is even. That is at most (w−2)(8k+2) stages. "Nothing moves" is possible in 2 stages (P, P⁻¹) and in 3 (P, P, P), so in every number ≥ 2. And (w−2)(8k+2)+2 ≤ 10kw. ∎

## 4. The fan, and turning a part over

**Lemma F (the fan).** *There is a beginning with rows of 1, 2, 3, …, 2q+1 = w numbers, by turns on the two sides, starting on either side, such that: the places 0, …, 2q(q+1)−1 are used once each; every node but those of the last row has two edges; in the last row the middle position q has none and all others have one, upwards; the last row is in balance; it consists of q arcs and the free node q; and*

> *(∗) positions x ≠ x′ of the last row belong to the same arc exactly if P(x)+P(x′) = w−2.*

*Proof.* Say it starts low. Row i (i = 0, …, 2q) has i+1 numbers. For h = 1, …, q the rows 2h−2, 2h−1, 2h start at low a = (h−1)², high b = h(h−1), low c = h² (sums of the odd, of the even numbers before). For h = 1, …, q and 0 ≤ i < h take the edges from position to position

| rows 2h−2 → 2h−1 | small sum | rows 2h−1 → 2h | small sum |
|---|---|---|---|
| h−1+i → i | h−1+2i | i → h+1+i | h+1+2i |
| i → h+i | h+2i | h+i → i | h+2i |

*Places.* The left small sums are h−1, …, 3h−2, and a+b+(h−1) = 2h(h−1); so the places are 2h(h−1), …, 2h²−1. The right ones are h, …, 3h−1, and b+c+h = 2h²; places 2h², …, 2h(h+1)−1. The next h goes on from there.
*Edges at a node.* Row 2h−2: positions h−1, …, 2h−2 and 0, …, h−1 have one edge down for each time they are named, so all have one except the middle h−1, which has two. Row 2h−1: each position one up, one down. Row 2h: each position one up except the middle h, which has none.
*Arcs.* Each node has at most one edge up, so there is no cycle, and each piece contains exactly one node without an edge up, a middle one. *In row 2h−1 the positions y and 2h−1−y belong together.* For h = 1 this is clear. If it holds for h: y = i goes to h+(i+1) and 2h−1−i to h−(i+1) in row 2h. In the next stage (h+1 in place of h) position h+(i+1) goes to i+1, and h−(i+1) to 2h−i = 2(h+1)−1−(i+1); the middle h goes to 0 and 2h+1. So it holds for h+1.
*The last stage* (h = q, right half) is replaced: position x ≠ q of the last row is joined to position P(x) of row 2q−1. As P(q) = w−1, the P(x) are 0, …, w−2, each once. The small sums x+P(x) are q, …, 3q without q+P(q) = 3q: the same as in the table. The pairs of row 2q−1 were y, w−2−y, which gives (∗).
*Balance.* A = q², A′ = q(q+1), F = 2q(q+1) = A+A′+q. ∎

**Lemma T (turning over).** *Let two beginnings be built separately, on their own numbers. The first ends in a row in balance with A, A′, F, nothing yet below it. The second ends in a row of w numbers in balance with A₂, A₂′, F₂. Put the second below the first, upside down, by*

> *number x on the side of its last row → A+A₂+w−1−x, number y on the other side → A′+A₂′−1−y,*

*the first formula being on the side of the first one's last row. Then the two last rows become one row (position p of the first is position w−1−p of the second), all numbers after those of the first are used without a gap, and the places go on from F without a gap.*
*Proof.* x runs over 0, …, A₂+w−1, so the new number runs from A+A₂+w−1 down to A, and x = A₂+w−1−p goes to A+p. y runs over 0, …, A₂′−1 and goes to A′+A₂′−1, …, A′. The new place is A+A₂+A′+A₂′+w−2−(x+y); x+y runs over 0, …, F₂−1 = A₂+A₂′+q−1, so the smallest is A+A′+w−1−q = A+A′+q = F, as w−1 = 2q. ∎

The arcs of the second part are the caps.

## 5. Special rows

The row is in balance with w strands. What follows is again a row in balance with w strands. "Own side" is the side of this row.

**The digit identity.** *For 1 ≤ δ ≤ q: P(q−δ) − P(q+δ) = δ.* Write δ = Σε_j3^j with ε_j ∈ {−1, 0, 1} (possible in exactly one way). All digits of q are 1, so q+δ has the digits 1+ε_j and q−δ the digits 1−ε_j. For ε = 1: P(0)−P(2) = 1; for ε = −1: P(2)−P(0) = −1; for ε = 0: 0. ∎
So for the edges of P at q−δ and q+δ: **give both to q instead, and the two sums are only exchanged:**
q+P(q−δ) = (q+δ)+P(q+δ) and q+P(q+δ) = (q−δ)+P(q−δ).
*Example:* w = 9, q = 4, δ = 1: 3 → 7 and 5 → 6 have sums 10, 11; 4 → 7 and 4 → 6 have sums 11, 10.

**5.1 A branch node of degree d, with a own leaves and b others,** a+b = d−2, a even; d ≤ L. The branch node v is at q, the own leaves are at q±δ, δ = 1, …, a/2, and the b others are at the positions 0, …, b−1 of the *next* row.
*Edges.* p → P(p), but the edges of the positions q±δ are given to q. Also q → w+i, 0 ≤ i < b: sums 3q+1, …, 3q+b. So the sums are q, …, 3q+b, each once; v has 1+a+b = d−1 edges down and one up; the own leaves have one edge, up.
*If b > 0:* the next row has w+b numbers. Positions 0, …, b−1 have one edge, up, and none down: leaves. Position p ≥ b goes to P(p−b): sums q+b, …, 3q+b. This row starts at A′, the other side continues at A+w, and F has grown by w+b, so the next place is A′+(A+w)+(q+b), as it must be. Afterwards the row starts at A+w, the other side at A′+w+b, and F has grown by 2w+b: in balance.
*Which strands are used.* One strand ends in v, the others in leaves: those at q, at q±δ, and at P⁻¹(i), i < b. *These positions are different:* δ < L/2 < 3^(k−2)/2, so q±δ and q have the two highest digits 1, 1; and i < b < w/9 has the two highest digits 0, 0, so P⁻¹(i) has 2, 2.
*Number of edges:* w if b = 0, else 2w+b.

**5.1′ The same as a centre.** Directly on the last row of the fan, where q has no edge up: a = d−1 (even), b = 0. Then v has 1+a = d edges down. The leaves at q±δ, δ ≤ (d−1)/2 < L/2, end strands of *different arcs*: these positions have the highest digits 1, 1, so P of them is at least 8w/9, and two of these add up to more than w−2; see (∗).

**5.2 Two branch nodes on the same side,** of odd degrees d₁, d₂, each with d_i−2 own leaves and no others. Put them at r₁ = q−4 and r₂ = q−1. All digits of q are 1, so the last two digits of q−4, q−3, q−2, q−1 are 00, 01, 02, 10; P takes them to w−5, w−4, w−6, w−2. Put a leaf at q−3 and one at q−2, and give the edge to w−4 to r₁ and the edge to w−6 to r₂. The old sums q+w−7, q+w−8 become q+w−8, q+w−7. The other d_i−3 leaves of the i-th node are at r_i±9δ, δ = 1, …, (d_i−3)/2: the digit identity for the digits from 2 on, which are all 1 in r_i, says P(r_i−9δ)−P(r_i+9δ) = 9δ, so their edges can be given to r_i. All these positions are different: they are told apart by the last two digits (00 and 10; 01, 02 for the first two leaves). There is room: 9δ < 9L/2 < q−8. The i-th node has 1+1+(d_i−3) = d_i−1 edges down, one up. *w edges.*

**5.3 Two more edges.** Add a node t at position w of this row, without an edge up; the row has w+1 numbers now. The next row gets w+1 numbers. Edges:

| edge | | sums |
|---|---|---|
| q → 0 | | q |
| q+1+i → i | 0 ≤ i ≤ q | q+1, q+3, …, 3q+1 |
| i → q+2+i | 0 ≤ i < q | q+2, q+4, …, 3q |
| w → q+1 | | 3q+2 |

So the sums are q, …, 3q+2, each once. t = w = 2q+1 has two edges down (i = q, and the last line), all others one. In the next row position 0 has two edges up and gets none down, all others have one. Position p ≥ 1 goes to P(p−1): sums q+1, …, 3q+1. *Balance:* after the first stage the row starts at A′, the other side at A+w+1, and the next place is F+w+2 = A′+(A+w+1)+(q+1); after the second the row starts at A+w+1, the other side at A′+w+1, and F has grown by 2w+2. *Effect:* the strands at q and q+1 are joined, and an arc begins at t. *2w+2 edges.*

**5.4 Exchange row.** Positions q−4, …, q+4 of this row are those whose digits from 2 on are all 1. P takes the positions 0, …, 8 of the row above to them, and takes them to w−9, …, w−1 in the row below. In place of P use inside this block (numbers counted from q−4 here, from 0 above, from w−9 below), and use P outside:

| up: here – above | 0–4 | 0–5 | 3–3 | 3–7 | 4–8 | 5–6 | 6–1 | 7–2 | 8–0 |
|---|---|---|---|---|---|---|---|---|---|
| sum | 4 | 5 | 6 | 10 | 12 | 11 | 7 | 9 | 8 |
| **down: here – below** | 1–3 | 1–4 | 2–5 | 2–7 | 4–8 | 5–6 | 6–0 | 7–1 | 8–2 |
| sum | 4 | 5 | 7 | 9 | 12 | 11 | 6 | 8 | 10 |

Each line has the sums 4, …, 12 once each, as P has inside such a block (digit sums 1, 2, 3 in the last two digits); and each position above and below is used once. Positions 0 and 3 of the block have two edges up and none down, 1 and 2 have two down and none up, all others one and one. *Effect:* the strands at 4 and 5 of the row above are joined, and so are those at 3 and 7; two new arcs begin. *The two stages have w edges each,* and both rows after them are in balance.
*Seen from below* it is again a row that joins two pairs and begins two arcs.

## 6. Which leaf goes where

**Cut the longest stretch.** Let H be a longest stretch, λ_H its length; λ_H ≥ N/m. Cut one of its edges. This leaves two trees; T₁ and T₂ are their sets of special nodes. Every other stretch has both ends in T₁ or both in T₂; H has one end in each.
*In each part, (number of leaves) = 1+Σ(d−2) over its branch nodes.* Degrees are those in the given tree. With V nodes the part has V−1 edges, so its degrees add up to 2(V−1)+1, and Σ(d−2) over all its nodes is −1; a leaf counts −1, a node of degree 2 counts 0. ∎

**Lemma 3.** *In each part one can choose a **centre**, which is a leaf z or a branch node v, and give each other branch node of degree d exactly d−2 of the other leaves (the centre v: d−1), so that every leaf is used once and:*
* *the centre v gets own leaves only, an even number;*
* *some branch nodes are put into pairs; the two nodes of a pair are on the same side, and each gets own leaves only, an odd number;*
* *every other branch node gets an even number of own leaves (and any number of others).*

"Gives" is only a count by sides: which leaf is whose neighbour in the tree plays no part here.

*Proof.* Take any leaf z, and distribute the others in any way, d−2 to each branch node. Call a branch node *odd* if it has an odd number of own leaves; it then has at least one.
*(i) Two odd nodes on different sides:* each gives an own leaf to the other. For the receiver it is not an own leaf. Both numbers go down by 1: both are even.
*(ii) Two odd nodes on the same side, one of which also has a leaf of the other side:* it exchanges this leaf for an own leaf of the other node. One number goes up by 1, the other down by 1: both even.
Each step lowers the number of odd nodes by 2, so this ends. Then all odd nodes are on one side, and if there are two or more, they have own leaves only. Pair them up. If none is left over, z is the centre. Let v be left over.
*If z is on the other side than v,* exchange z for an own leaf of v. *If z is on v's side and v has a leaf of the other side,* exchange z for this leaf. In both cases v becomes even, and the leaf now in the place of z is the centre. *Otherwise* z and all leaves of v are on v's side, and d−2 is odd: v is the centre and gets z too, d−1 own leaves, an even number. ∎

## 7. The two upper parts

For T₁ and for T₂ separately build a beginning, as follows.
1. The fan, started on the side that puts its last row on the side of the centre (rows 0 and 2q are on the same side).
2. *Centre z:* z is the free node q; now a plain stage gives it one edge. *Centre v:* 5.1′.
3. For each other branch node a row 5.1, for each pair a row 5.2; before each K or K+1 plain stages, whichever puts the row on the right side.
4. In T₁ only: s rows 5.3, with K plain stages before each; s < w is chosen below.

*The strands.* The plain stages of 3 and 4 bring strands of *different arcs* to all positions whose strands are joined or end there (Lemma 2(b)). There are enough arcs: at the start q; a branch node of degree d uses up d−1 (one becomes a piece of the branch node and each leaf gets the other end of its arc), in all at most Σ2(d−2) ≤ 2L; a row 5.3 uses two arcs and leaves two. And q ≥ 60L−1.

*Result.* The last row is in balance and has w strands. The pieces are: for each special node one piece, which contains no other special node and has as many strands as the node has neighbours in the given tree; and arcs. No cycle.

*Number of edges.* The two fans have less than w² in all, the two centres less than 4w. There are at most L−2 further special rows and s < w rows 5.3; each comes with at most K+3 stages, of at most 2w edges. Together at most w²+4w+2w(L+w)(K+3) ≤ 3w²K = B, as L ≤ w/120 and K ≥ 10w.

*The choice of s.* Plain stages, 5.1′, 5.2 and 5.4 have a multiple of w edges. So the number of edges of the two parts is, modulo w, 4q(q+1)+Σb+2s. As w is odd, there is exactly one s, 0 ≤ s < w, for which it is ≡ N. Then N minus this number is **Rw**, and R is a whole number. Between the last row of the first part (**row 0**) and the last row of the second part, turned over (**row R**), we shall put R stages of w edges each: plain stages and exchange rows.

*The side of T₂.* The part T₂ is turned over by Lemma T; its last row must be on the side of row R. *It is.* Each edge has one high end, so N is the sum of the degrees of the high nodes: **N ≡ number of high nodes of odd degree (mod 2),** in the given tree (one side called high) and in what we build. The nodes of T₁ are on their right sides. Those of T₂ are all on the right side or all on the wrong one. The degrees in T₂ add up to an odd number (§6), so T₂ has an odd number of nodes of odd degree, and if all were on the wrong side, the number of high ones among them would have the other parity. ∎

## 8. The long part

**R is large.** R = (N−U)/w, where U ≤ B is the number of edges in the two parts. As N ≥ 3K_L: R ≥ 2K_L/w ≥ 1250mD+50B+300. Also N ≥ 2wB.

**What is assigned beforehand.** Give the strands of each special node, one each, to the stretches that start there. So each stretch S ≠ H has two strands E, E′ of its two special nodes, both in the row 0 (S *in T₁*) or both in the row R (S *in T₂*). H has one in each. Let λ be the length of S, μ = λ/2, and

> p = 0 if μ < 5R/4, otherwise p = ⌊μ/R − ¼⌋ ≥ 1; then ¼R ≤ μ−pR < 5R/4 if p ≥ 1.

If p ≥ 1, S gets p−1 arcs of row 0 and p caps of row R if it is in T₁; p arcs and p−1 caps if it is in T₂. If p = 0 it gets none. All other arcs and caps belong to H; there are enough of them, see "Strands of H". These choices are kept.

**The equation for the rows.** Let c_S be the number of edges of the two upper parts that lie in what S has got (the pieces of E and E′ up to their special nodes, the arcs, the caps). *c_S ≡ λ (mod 2):* an arc or a cap has an even number of edges, as both ends are in the same row; the pieces of E and E′ lead from one row to the two ends of S, which are on the right sides. Put

> M = (λ−c_S)/2, a whole number, μ−B/2 ≤ M ≤ μ.

In the long part a strand of S has one edge in each stage. So *S gets its right length if and only if the number of strands of S, added up over the R stages, is 2M.*

**What S does in the long part.** Let S be in T₁. An **interval** [a, b] of S, a < b: in an exchange row at row a two pairs of strands of H are joined, and of the two new arcs one goes to S and one to H. In an exchange row at row b two strands of S are joined, and two of H, and both new arcs go to H. In the stages between a and b, S has two strands more.
* *p = 0, μ ≤ ¾R:* E and E′ run down to a row r, where they are joined in an exchange row (the other pair is of H, both new arcs go to H). One interval [a, b] with b < r. **r+(b−a) = M.**
* *p = 0, μ > ¾R:* the same with two intervals, both ending before r; they may overlap. **r+(b₁−a₁)+(b₂−a₂) = M.**
* *p ≥ 1:* E, E′ and the p−1 arcs run through to row R. Three intervals, which may overlap. **pR+Σ(b_i−a_i) = M.**

If S is in T₂, do the same upside down, counting rows from row R upwards. By the last remark in 5.4 exchange rows serve again: *read from above,* at the upper end of an interval an arc of S begins, at the lower end two arcs of S are joined, and at the row r an arc of S begins, whose two strands run down to E and E′.

**The rows can be chosen** so that all exchange rows of all stretches are at least D apart from each other and from the rows 0 and R. Treat the stretches one after the other. There are fewer than 6m exchange rows in all. A row that must stay D away from all earlier ones loses fewer than 6m·2D = 12mD values; an interval of given length, moved as a whole, has two ends and loses fewer than 24mD positions. So **it is enough that each quantity can be chosen from at least 24mD whole numbers.** (All numbers below are rounded where necessary; the lengths of the intervals add up exactly to what is wanted.)
* *μ ≤ ¾R.* Here M ≥ (K_L−B)/2 ≥ 240mD+10. Choose δ = b−a from [M/10, M/5]: at least M/10−1 ≥ 24mD values; δ ≥ D. It fixes r = M−δ, 0.8M ≤ r ≤ 0.9M ≤ 0.675R, which is to stay away from the earlier rows. Then choose a from [D, r−δ−D]; r−δ ≥ 0.6M.
* *p = 0, ¾R < μ < 5R/4.* Choose r from [0.48R, 0.5R]: 0.02R−1 ≥ 24mD values. M−r is between ¼R−B/2 and 0.77R. Halve it: two intervals of lengths between 0.1R and 0.39R. Choose a_i from [D, r−D−(length)], at least 0.09R−2D values.
* *p ≥ 1.* ρ = M−pR is between ¼R−B/2 and 5R/4. Three intervals of about ρ/3, so between 0.08R and 0.42R. Choose a_i from [D, R−D−(length)], at least 0.58R−2D values.

The two ends of one interval are at least D apart, since the lengths are at least D. In the second case r−D ≥ b_i, in the first r−D ≥ b, as wanted. *(The bounds on the lengths follow from R ≥ 50B+300: ⅛R−B/4−1 ≥ 0.1R, R/12−B/6−1 ≥ 0.08R, 0.385R+1 ≤ 0.39R, 5R/12+1 ≤ 0.42R.)*

**Strands of H.** In each stage the w strands are divided among the stretches. S ≠ H has at most 2p+6 if p ≥ 1, and 2p ≤ λ/R−½; it has at most 6 if p = 0. So at most λ/R+6. Together at most

(N−λ_H)/R + 6(m−1) ≤ (1−1/m)·w·N/(N−B) + 6(m−1) ≤ (1−1/m)w + 1 + 6(m−1),

as N ≥ 2wB gives N/(N−B) ≤ 1+1/w. So **H has at least w/m−6m+5 ≥ 34m+5 strands in every stage** (w ≥ 40m²). This is so in the first and the last stage too, so the arcs and caps to be given away beforehand exist. One of the strands of H, seen from above, belongs to its special node in T₁, all others are arcs. So H has at least 4 arcs at every moment.

**Carrying it out.** Go down from row 0. Between two exchange rows, and before the first, there are at least D−2 = K plain stages; they bring the strands to be joined to the positions 4, 5 and 3, 7 of the row above the next exchange row (Lemma 2). *Which strands:*
* A pair of H: strands of two different arcs. If two pairs of H are joined in one row: four different arcs.
* At the lower end of an interval of S in T₁: *a strand of an arc of S and the strand of E* (more precisely, of the piece that contains the special node of E). There is an arc of S: S has at least 4 strands there, and only two belong to its special nodes. **Never the piece of E with the piece of E′:** S would be closed too early.
* At the lower end of an interval of S in T₂: strands of two different arcs of S. There are at least 4 strands, all of arcs.
* At the row r of S in T₁ (p = 0) all intervals are over, S has exactly two strands, those of E and E′: join them. S is complete.

Only different pieces are joined, so no cycle appears. After each exchange row the pieces of S ≠ H are again: those of E and E′ (S in T₁ and not complete), and arcs; those of H: one with its special node, and arcs.

## 9. The end

**The common row R.** From the last exchange row to row R there are at least K plain stages. The positions of row R are the ends of the second part, turned over: for each stretch in T₂ its two strands E, E′, for H one strand E_H′, and the caps. For each stretch arriving at row R write its pieces in a sequence:

| stretch | sequence |
|---|---|
| S in T₁, p ≥ 1 | E, cap, arc, cap, arc, …, arc, cap, E′: p−1 arcs, p caps |
| S in T₂, p ≥ 1 | E, arc, cap, arc, …, cap, arc, E′: p arcs, p−1 caps |
| S in T₂, p = 0 | E, arc, E′ |
| H | its piece from above, cap, arc, cap, arc, …, cap, arc, E_H′: as many caps as arcs |

(All intervals are over, so the numbers of strands of S from above are 2p, 2p and 2 (S in T₂, p = 0), the same as from below. The total is w on both sides, so H fits too.) This says for each strand to which position it must go. By Lemma 2(a) the plain stages can do it if the permutation is even. If it is odd, exchange the two strands of one arc of H: the sequence stays the same, the arc is only run through backwards.

**It is the given tree.** Each stretch is one path between its two special nodes; each special node is joined to the right stretches; nothing is left over. So the graph is connected, without cycle, and it is the given tree up to the lengths. Every stretch S ≠ H has its length by the choice of the rows, and H has the rest, which is right as the number of edges is N.

**It is an α-labelling.** The places 0, …, N−1 are used once each (Lemmas 1, F, T and §5), so the lengths are N, …, 1, once each. The low numbers used are 0, …, n₀−1, the high ones y = 0, …, n₁−1. A tree with N edges has N+1 nodes, so n₀+n₁ = N+1, and the numbers N−y are n₀, …, N. All numbers 0, …, N occur once, and every edge joins a number below n₀ to one from n₀ on. ∎ **(Theorem 8)**

## 10. How K_L grows (own lead)

> **Remark.** *K_L ≤ C·L⁶·log L is possible, with an absolute constant C.*

*Proof.* w < 120m² is of order L² and k of order log L. With §2 as it stands: K of order w·log L, B of order w³·log L, and K_L of order w⁴·log L, that is L⁸·log L. The waste is in the upper parts: there only few strands are prescribed. Use Lemma 2(b). Before a row 5.3 only two strands matter: 2(8k+2)+2 stages, or one more, are enough. Before a row 5.1 or 5.2 at most L strands: L(8k+2)+3 stages. So the two parts have at most a constant times w·(w·k+L²·k) edges, B is of order w²·log L, and K_L = w(1250mD+50B+300) is of order w·(L·w·log L+w²·log L), that is L⁶·log L. ∎

What makes w only of order L² is the digit identity in §5: a row of w can take up to (w−1)/2 pairs of own leaves. (With leaves only at q±3^j, as in `WEAVE.md`, a branch node of degree d needs k ≥ d/2, so w exponential in the degree.) *For [`SORTING.md`](../../src/blurred/SORTING.md):* its constants ask k ≥ Δ+2 for the same reason; rows 5.1 and 5.2 of this page seem to remove that. Not worked out.

## 11. What was checked by program

None of this is needed for the proof. From the repository root: `sh notes/proofs/check_weave_B/run.sh`; [output](check_weave_B/run.out).

* [`hand.py`](check_weave_B/hand.py): the fan and (∗)-pairs for 1 to 40 in place of q; the digit identity and all rows of §5 for w = 9 to 2187; Lemma 2's words, all 3-cycles for w = 9, 27 and 20,000 each for w = 81, 243, 729: the longest word is exactly 4k+1; Lemma 3 in 1,880 colourings; the picture.
* [`build.py`](check_weave_B/build.py): **own builder of this page,** which plans the rows from the equation in §8 and builds once; no length is corrected afterwards. [`final.cpp`](check_weave_B/final.cpp): own final check, which sees only the edges and the given tree.
  *Random shapes,* 3 to 7 leaves (3 or 4 for w = 27), lengths often within a few edges of the borders ¾R, 5R/4 and pR+¼R of §8: 372, 105 and 7 trees right for w = 27, 81, 243; 100 others stopped, no room for the exchange rows (or H short of strands) at these small sizes. No wrong tree, no failed assertion.
  *At the width of the page:* for three legs w ≥ 40·9 asks for w = 729. Legs 15999547, 16000001, 16000001 (nearly equal, p = 120 and 121) and legs 9000001, 70000, 39998991: **both right.** (The referees' and the writer's trees all had w ≤ 81.)
* [`compare.py`](check_weave_B/compare.py), [`compare_A1.py`](check_weave_B/compare_A1.py): trees of the three other builders (writer 5, A1 4, A2 4) passed my final check, all 13. The builder of this page makes the same tree, with a labelling of its own, in 11 of the 13; for two of the writer's trees it stops for lack of room (H runs out of strands at w = 27, and at w = 81 R is too small). *The writer's program follows `WEAVE.md` §6, not §10.*
* *The constants.* K, B, K_L are far too large to run. The builder uses as many stages as a route really needs, and places the rows by trial.

## 12. Every change against `WEAVE.md`

**Changes of the argument**
1. **The lengths are exact from the start.** `WEAVE.md` builds first, then moves rows by half the error; that needed referee A2's distances 3K+2B. Here arcs and caps are assigned first, M is computed, and the rows solve r+Σ(b−a) = M. The step "Exactly" is gone, and the distance is D = K+2. *A2's mend is right as well:* two neighbouring rows, each moved by at most B, stay 3K apart. (B is still needed, only to know that M is large and R large against c_S.) The writer has the same step in `SORTING.md` ("Exact planning"); I found it there after writing mine.
2. **Own leaves at q±δ, every δ,** in place of q±3^j, by the digit identity; in 5.2 at r_i±9δ. So k ≥ L+2 is not needed.

**Proofs written out or replaced**
3. Lemma 2 by hand with a number, K = 10kw, in place of "3-cycles that hang together generate the alternating group". No group theory is left.
4. The case ¾R < μ < 5R/4: always r in [0.48R, 0.5R] and two halves; p ≥ 1: always three thirds. *A2's row near ½R is right for the whole range:* the halves are at most 0.39R and end before 0.48R−D.
5. The counts "24mD values are enough", "H has at least 34m+5 strands", B and K_L are written out with numbers.
6. The mirrored fan is no separate case: T₂ is then a single leaf, and Lemma T does it.
7. Lemma 3 only for one part (that is what Theorem 8 needs); all cases by hand.
8. 5.4: the sums written out, the block fixed at q−4, …, q+4, so the neighbours are 0–8 above and w−9 to w−1 below. *The turned-over row* needs no table: the exchange row is built from above in any case, and only which arc belongs to whom is read from below.
9. "The pieces of E and E′ are not joined at b": now part of the rule for choosing strands (E with an arc of S), with the reason why an arc is there.
10. The table in §9 says which piece follows which; for S in T₂ with p = 0 that was not written.
11. A path is dealt with in one line, not quoted. The constant m is 2L−3, not the number of stretches of the given tree.

**Not on this page:** Theorem 7's own proof (`WEAVE.md` §6, moving strands from each stretch to the next). As a theorem it follows from Theorem 8; but a page that uses the *method* of §6 (such as [`SPREAD.md`](../../src/blurred/SPREAD.md)) cannot cite this page for it, only for §§1–5. Also not: the Corollary on shares of trees of one shape.
