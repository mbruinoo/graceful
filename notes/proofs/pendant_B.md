# Long stretches, and any number of leaves at almost every node: Theorems P and P2 (reader B, 31 Dec 2026)

**Result of the deciding read: both theorems hold, and the argument of [`PENDANT.md`](../../src/blurred/PENDANT.md) §§1–4 is not changed.** By hand; all readers are AI models, no mathematician has read it yet. **Status of P and P2: Proved** (31 Dec 2026, set by the acting helm: referee A and reader B passed them, no argument changed). *§8 is my own lead, a stronger statement; it has been read since and is Proved too (see there).*

Let T be a tree and let T′ be what is left when some of its leaves are taken away; T′ keeps at least one edge, and N′ is its number of edges. A **special node** is a node of T′ that is a leaf of T′, or has three or more neighbours in T′, or lost a leaf. A **stretch** is a path of T′ between two special nodes with no special node inside.

> **Theorem P.** *If every stretch of T′ has at least 90,000·√N′ edges, and at most one end node (leaf) of T′ lost leaves, then T has an α-labelling. So it is graceful.*

> **Theorem P2.** *If every stretch of T′ has at least 90,000·√N′ edges, at most two end nodes of T′ lost leaves, and every node with three or more neighbours in T′ has exactly three there and lost at least one leaf, then T has an α-labelling.*

**What the condition means for the leafy nodes.** A node that lost a leaf ends a stretch. So *any two nodes that lost leaves are at least 90,000·√N′ apart in T′*, and each is as far from every branch node and every end of T′ other than itself. (§8 relaxes this.) The number of lost leaves at a node is any number ≥ 0; it does not enter N′. There is no bound on the degrees.

*Example.* Take any tree with m edges, replace each edge by a path of ℓ ≥ 8.1·10⁹·m edges, then hang any numbers of leaves at any old nodes that are not ends, and at one end. (N′ = mℓ, and ℓ ≥ 90,000·√(mℓ) says ℓ ≥ 8.1·10⁹·m.)

![a small tree with leaves added at three nodes; the same tree on the number line; the odd row](../../figures/pendant.png)

*Prior work.* The method is that of [`weave_B.md`](weave_B.md) (W§) and [`spread_B.md`](spread_B.md) (S§), both Proved. Leaves at node 0 and at the first node above the gap of an α-labelling: Chen, Lu, Yeh 1997. Barrientos and Minion 2017 ([doi](https://doi.org/10.20429/tag.2017.040103)), Theorem 3.1: *their tree is the spider with four legs of 3 edges (13 nodes); any numbers of leaves may be hung on the five nodes at even distance from its centre, and it keeps an α-labelling.* (The paper's host cannot be reached from here; this is from [our reading record](../pdf_batch5_24dec.md), row 239, where the paper was read twice.) Many leaves against few inner nodes: Liu, [arXiv:2612.24069](https://arxiv.org/abs/2612.24069).

**Words**, besides those of W§1 and S§0:

| handle | plain meaning | example |
|---|---|---|
| lost leaf | a leaf of T that is not in T′ | |
| given leaf | a leaf of T′ whose strand is ended in the row of some branch node; which leaf belongs to which node in the tree plays no part | W§6 |
| own / other | a given leaf on the same side as the branch node / on the other side | |
| plain / leafy node | a node of T′ with two or more neighbours that lost nothing (then it is a branch node) / that lost leaves | |
| broom | an end node of T′ that lost leaves | |
| main positions | in a row that begins with leaves of the row before: the w positions after them | w = 27, 5 lost leaves: positions 5–31 |

## 1. The even row

*Setting (W§3).* A row in balance starts at A, the other side at A′, and the next free place is A+A′+q. An edge from position p of this row to position p′ of the next has small sum p+p′. In the stage after that, an edge from p′ to p″ has small sum w+p′+p″, if both stages are counted from the first row.

**Lemma 1.** *Let v stand at position q of a row in balance, with a own leaves at q±δ, 1 ≤ δ ≤ a/2 (a even), b other given leaves, and c ≥ 0 lost leaves; a, b as in W§5.1. There is a passage to a row in balance in which v has one edge up and 1+a+b+c down. The strands that are used, and the positions to which all others go, do not depend on c.* (With b = 0 it has one stage if c = 0 and two if c > 0.) *The same holds for a node v with two neighbours in T′ (a = b = 0), and, without the edge up, for a centre v (W§5.1′) and for a centre z that is a leaf.*

*Proof.* First stage:

| edges | sums |
|---|---|
| q → i, 0 ≤ i < c (lost leaves) | q, …, q+c−1 |
| p → c+P(p), all p; for p = q±δ the edge is given to q | q+c, …, 3q+c |
| q → c+w+i, 0 ≤ i < b | 3q+c+1, …, 3q+c+b |

Each once: giving the edges of q−δ and q+δ to q exchanges their two sums (digit identity, W§5), also when both ends are moved by c. The next row has w+b+c numbers. Its positions 0, …, b+c−1 have one edge, up: first the c lost leaves of v, then the b other given leaves, which end the strands at P⁻¹(i), i < b. If b+c > 0, second stage: p → P(p−b−c) for p ≥ b+c, with sums q+b+c, …, 3q+b+c. *Balance:* after the first stage w+b+c places are used, the row starts at A′ and the other side at A+w, and the next place is A′+(A+w)+(q+b+c), as it must be; after the second the row starts at A+w, the other side at A′+w+b+c, and 2w+b+c places are used.
A strand at p goes to c+P(p) and then to P(P(p)−b); the strands of v go through c+P(q), c+P(q±δ), c+w+i in the same way: c drops out. For the centres q has no edge up; nothing else changes. ∎

## 2. The odd row

**k is odd.** O is the sum of the 3^i, i odd, i < k; E that of the 3^i, i even. In base 3: O = 0101…010, E = 1010…101. So E = 3O+1, O+E = q, w = 2q+1 = **2E+2O+1**.

**Lemma 2.** *Let k ≥ 3 be odd. Let v have a own given leaves, a odd, (a−1)/2 < 3^(k−2)/2, no other given leaf, and c ≥ 1 lost leaves. With v at position q of a row in balance there is a passage of two stages to a row in balance with w strands, in which v has one edge up and 1+a+c down. It uses the strands at q, at 2O and at q±δ, 1 ≤ δ ≤ (a−1)/2: a+1 of them. All others go to fixed positions, which do not depend on c.*

*Proof.* **First a = 1, c = 1.** Begin with Lemma 1 for a = b = 0, c = 1: first stage q → 0 and p → 1+P(p), second 1+u → P(u). Its sums are q, …, q+2w, once each. Now take these six edges out (second-stage sums counted from the first row):

| stage | out | sum | because |
|---|---|---|---|
| 1 | 2O → 1+E | O+(O+E)+1 = q+O+1 | P(0202…020) = 1010…101 |
| 1 | O → 1+E+2O | q+2O+1 | P(0101…010) = 1212…121 |
| 1 | 0 → 1+q | q+1 | P(0) = 11…1 |
| 1 | 2E+O → 1+2O | 2q+O+1 | P(2121…212) = 0202…020 |
| 1 | E+2O → 1+2E | 3E+2O+1 | P(1212…121) = 2020…202 |
| 2 | 1+2O → E | w+1+2O+E = 3E+4O+2 | P(2O) = E |

and put these six in:

| stage | in | sum |
|---|---|---|
| 1 | O → 1+E | q+1 |
| 1 | 0 → 1+E+2O | q+O+1 |
| 1 | 2E+O → 1+2E | 4E+O+1 = 3E+4O+2, as E = 3O+1 |
| 1 | E+2O → 1+q | 2q+O+1 |
| 1 | **q → 1+2O**, the lost leaf | q+2O+1 |
| 2 | **0 → E** | w+E = 3E+2O+1, as w = 2E+2O+1 |

*Sums.* Both columns are q+1, q+O+1, q+2O+1, 2q+O+1, 3E+2O+1, 3E+4O+2. So over the two stages *together* every sum is still used once. (One stage alone does not use an interval.)
*Upper ends, first stage.* Out: 2O, O, 0, 2E+O, E+2O. In: O, 0, 2E+O, E+2O, q. So 2O has lost its edge down: it is the own leaf. q has one more.
*Lower ends, first stage.* Both times 1+E, 1+E+2O, 1+q, 1+2O, 1+2E.
*Second stage.* 1+2O has lost its edge down: it is the lost leaf, joined to v. Position 0, which was the lost leaf of Lemma 1, has now an edge down: it is a strand of v. The lower end is E both times.
So v has the edges q → 0, q → 1+2O, q → 1+P(q) = w: two strands and a lost leaf. The numbers and places used are as many as in Lemma 1, so the last row is in balance.

**More own leaves.** Put the other a−1 at q±δ and give their edges to q. The positions q±δ have the two highest digits 1, 1, since δ < 3^(k−2)/2; the positions 2O, O, 0, 2E+O, E+2O have 02, 01, 00, 21, 12. So the edges p → 1+P(p), p = q±δ, are still there, and the digit identity exchanges two sums.

**More lost leaves.** For c > 1 put c−1 lost leaves q → 0, …, c−2 in front, and move all other positions of the middle row up by c−1. The new sums are q, …, q+c−2; all others, in both stages, go up by c−1. The first stage has c−1 more edges, the middle row c−1 more numbers: balance as in Lemma 1. ∎

**Where each strand goes** (position in the first row → main position in the middle row → position in the last row):

| strand at | middle | last |
|---|---|---|
| 0 | E+2O | 2E |
| O | E | 2E+O |
| 2E+O | 2E | O |
| E+2O | q | w−1 |
| any other p, not used | P(p) | P(P(p)) |
| 2O; q±δ | end there (own leaves) | |
| q | enters v; v goes on through the position before the main ones, | E |
| | through w−1, | 0 |
| | and through P(q±δ) | P(P(q±δ)) |

*Example, w = 27:* O = 3, E = 10, q = 13. Out: 6–11, 3–17, 0–14, 23–7, 16–21, then 7–10, with sums 17, 20, 14, 30, 37, 27+17 = 44. In: 3–11, 0–17, 23–21, 16–14, 13–7, then 0–10, with sums 14, 17, 44, 30, 20, 37.

## 3. Which leaf is given to which node

T′ has L ≥ 3 leaves. Let z₂ be the broom if there is one (P), otherwise any leaf. All other special nodes are in the first part of the construction. A node of T′ with d ≥ 2 neighbours in T′ gets d−2 given leaves, so a leafy node with two neighbours gets none. The numbers are right: in T′ the leaves other than z₂ are L−1 = 1+Σ(d−2).

**Lemma 3 (for Theorem P).** *The leaves of T′ other than z₂ can be handed out so that there is a centre, either a leaf z or a plain node v with own leaves only, an even number, d−1 of them; and*
* *every other plain node has an even number of own leaves, or is one of a pair: two plain nodes on the same side, each with own leaves only, an odd number;*
* *every leafy node has an even number of own leaves, or own leaves only.*

*Proof.* Choose a leaf z as centre and hand out the others in any way, d−2 to each node.
**Leafy nodes.** Take back all leaves given to leafy nodes and fill the leafy nodes one after the other, first with the leaves of one side, then with those of the other. Then *at most one leafy node y has leaves of both sides.* All others have own leaves only, or none.
**Plain nodes.** Call a node odd if its number of own leaves is odd; it then has one. Among the plain nodes only:
(i) two odd ones on different sides each give an own leaf to the other; for the receiver it is not own; both numbers fall by 1.
(ii) Two odd ones on one side, one of which also has a leaf of the other side: it exchanges this leaf for an own leaf of the other node; one number rises by 1, the other falls by 1.
Each step makes two nodes even. At the end the odd plain nodes are all on one side, and if there are at least two, they have own leaves only. Pair them; at most one, v, is left over.
**If v is left over.** *z on the other side than v:* exchange z for an own leaf of v. *z on v's side, and v has a leaf of the other side:* exchange z for that leaf. In both cases v becomes even and the centre is a leaf again. *Otherwise v, all its leaves and z are on one side.* Then:
* **(α)** *y exists and is odd.* It has leaves of both sides, so one not on v's side. Exchange it for an own leaf of v. v loses an own leaf: even. y loses a leaf of one side and gets one of the other, so its number of own leaves changes by 1: even. z stays the centre.
* **(β)** *Otherwise* v is the centre and gets z too: d−1 own leaves, an even number, as d−2 is odd.

**Last step.** If y is still odd with leaves of both sides, then neither (α) nor (β) was used, so the centre is a leaf z. Exchange z for a leaf of y that is on the other side than z. The number of own leaves of y changes by 1: even. The new centre is a leaf. A centre that is a leaf has no condition to fulfil. ∎

*Examples* (the trees of §7; sides 0 and 1). T′ of (α) and (β): v joined to a, b and y; y joined to c, d, e; z₂ = d, z = a; v gets b, y gets c and e.
* **(α)** All on side 0 but c. y has the own leaf e and the other leaf c: odd. Exchange c for b: v has c (no own leaf), y has e and b (two own). Centre a.
* **(β)** All on side 0. y has two own leaves: even. v gets a too: it is the centre with the own leaves a and b.
* **Last step.** y joined to a, b, c and to a path that leads through a leafy node x to d = z₂; c and x on side 1, the rest on side 0; z = b. There is no plain node. y has a (own) and c (other): odd. Exchange b for c: y has a and b, the centre is c.

**In Theorem P2** let z₂ and z be the two brooms (any leaf in place of a missing one). Every branch node is leafy, has d = 3 and gets one given leaf, any one: a = 0, b = 1 (Lemma 1), or a = 1 (Lemma 2). Nothing is exchanged, so z stays the centre, and no broom is a given leaf. (In Theorem P no given leaf is a broom either, as the only broom is z₂.)

## 4. Constants and counts

If T′ has two leaves, T is a caterpillar and has an α-labelling (Rosa 1967). Let L ≥ 3; m is the number of stretches of T′, λ the shortest length, λ ≥ 90,000·√N′; mλ ≤ N′.

**Lost leaves are never counted in a length, a share, or a number of edges mod w. They are in no strand, no arc and no stretch.**

1. **w = 3^k, the smallest *odd* power with w ≥ 80N′/λ.** The odd power before it is w/9, so w < 720N′/λ. As N′/λ ≥ m ≥ 3: w ≥ 240, so w ≥ 243 and k ≥ 5. **m ≤ w/80**, and L ≤ m.
2. **K = 40k²+2** (Lemma S), **h = 13w**, **V = 4(K+3)**. (K+3)/w is largest for k = 5, where V = 4020 ≤ 17·243. So V ≤ 17w ≤ 2h.
3. **Special nodes.** Let n be the number of those that are not leaves. T′ with its stretches as edges is a tree with L+n nodes, so **m = L+n−1**; and n = m+1−L ≤ m−2 < w/80. Σ(d−1) over them is (L−2)+n = **m−1**.
4. **What the rows need.** The row of one node uses d−1 strands and d−1 begin in it: even row 1+a+b, odd row 1+a, node with two neighbours 1. A pair: d₁+d₂−2. *All rows together: t-values with Σt ≤ m−1 < w/80,* in place of 2L ≤ w/40 in S§3.
5. **Room in the rows.** a, b ≤ L ≤ w/80. *Even:* δ ≤ a/2 < 3^(k−2)/2 and b < w/9. *Odd:* (a−1)/2 < w/160 < 3^(k−2)/2. *Pair (W§5.2):* 9δ < 9L/2 < w/17 < q−8 and δ < w/160 < 3^(k−2)/2. *Centre v:* W§5.1′.
6. **R ≥ 1000h, λ ≥ 80R** (R as in §5). N′ = N′²/N′ ≥ 8.1·10⁹·(N′/λ)² > (8.1·10⁹/720²)·w² = 15,625·w². With U ≤ 1.02wh+w² (§5), U/w ≤ 14.3w, so R > 15,610w > 13,000w = 1000h. And R < N′/w ≤ λ/80.

## 5. The upper part, for T′ (S§3 with its new numbers)

**What is built.** z₂ is as in §3, S_m its stretch, S₁, …, S_(m−1) the others. One edge of S_m is cut; the first part has all special nodes but z₂.
1. The fan, begun on the side that puts its last row on the side of the centre; then the centre: a leaf z at q by Lemma 1, with its lost leaves (P2) or c = 0; or W§5.1′ for v.
2. The rows for all other nodes, in batches: even rows (Lemma 1), odd rows (Lemma 2), pairs (W§5.2).
3. s rows 5.3, each with 2 plain stages before it, 0 ≤ s < w.

A pair and a centre v consist of plain nodes, so they have no lost leaves. A plain node outside a pair has an even row with c = 0; a leafy node an even row or, if a is odd, an odd one, with b = 0 and c ≥ 1, as Lemma 2 asks.

**Batches.** A batch is one row, or consecutive rows with Σt ≤ √w. Two neighbouring batches together have Σt > √w, so there are *at most 2(m−1)/√w+1 ≤ √w/40+1* batches (S§3: √w/20+1). Inside a batch there are 2 or 3 plain stages between rows, a translation. By Lemmas 1 and 2 all special rows are fixed maps for the strands that go through. So, as in S§3, each strand that began in the batch and each position needed by the row exclude exactly one translation, at most t·t′ ≤ w/4 in all. Traced back to the first row of the batch the needed positions are different, at most m−1 ≤ w−2 of them. The K or K+1 plain stages before the batch bring strands of different arcs there (Lemma S′).

**Arcs are enough.** The fan has q; a row uses at most as many arcs as strands; rows 5.3 use two and leave two. So at every moment there are at least q−(m−1) ≥ q−w/80 > **0.47w** arcs.

**Special strands.** A special node with d neighbours in T′ ends with d strands. The sum of all d is 2m, so without z₂ there are **2m−1 ≤ w/40** of them, and fewer before the end.

**Rows 5.3.** Leaving out lost leaves, a stage has at most w+max(b, 2) ≤ **1.02w** edges (2/243 < 0.01; both stages of an odd row have w). At most h stages: at most 1.02wh edges in arcs, so fewer than 0.13w arcs are longer than 8h. They have at most 0.26w strands, the special pieces 0.025w: together 0.285w < w/3. So one line in direction 0 has only strands of arcs of length at most 8h, two of its neighbours belong to different arcs, and a translation in 2 stages brings them to q, q+1. As in S§3: **every arc has at most 18h edges at the end, and the piece from a special node to one of its strands at most 2h.** (A strand that leaves its node downwards has at most h; one that goes up first turns once.)

**Height.** Fan w−1, centre at most 2: together at most w+1. Batches: (√w/40+1)(K+1), largest against w for k = 5: 1.39·1003/243 < 5.8, so at most 5.8w (for k = 7 it is 2.0w, and it goes on falling). Rows of step 2: at most n, with at most 3 stages before and 2 in each: 5n ≤ w/16. Rows 5.3: at most 4(w−1). *Sum: at most 10.9w ≤ h.* (S§3: 12.5w.)

**The second part** is the fan with z₂ at its free position q, then Lemma 1 for z₂ with its c lost leaves (one plain stage if c = 0), turned over by Lemma T, which holds for any beginning that ends in a row in balance. Without lost leaves it has at most 2q(q+1)+2w = (w²−1)/2+2w ≤ **w²** edges. Its q arcs are the caps; each has at most 2(w−1)+4 = 2(w+1) ≤ **h** edges. The strand of z₂ has at most **2**.

**s and R.** Without lost leaves the number of edges is: a multiple of w for plain stages, odd rows, pairs, centres; that plus b for an even row; 2w+2 for a row 5.3; 2q(q+1) for each fan. So the two parts have ≡ 4q(q+1)+Σb+2s mod w. As w is odd, exactly one s < w makes this ≡ **N′**. Then **N′ = U+Rw**, U ≤ 1.02wh+w².

**The side of z₂.** Let c be the number of its lost leaves, N the number of edges of T. Each edge has one high end, so N ≡ number of high nodes of odd degree (mod 2). This holds in the given tree T, coloured in two sides, and in what is built; and what is built has N edges by the choice of R. All nodes of the first part, *with their lost leaves,* are on their right sides, by the choice of 2 or 3, K or K+1 stages. Nodes inside stretches have degree 2. z₂ and its c lost leaves are all right or all wrong together. Their degrees in T are 1+c, 1, …, 1, with sum 2c+1, odd. So an odd number j of them have odd degree. If all were wrong, the number of high ones would be j−i in place of i, of the other parity: impossible. ∎
*(With c even z₂ itself is the odd one and the c leaves are an even number; with c odd z₂ has even degree and only its leaves count. For c = 0 this is W§7.)*

**Row 0** has w strands: for i < m two strands E_i, E_i′ (each special node gives one strand to each of its stretches; a leafy node with two neighbours has two), one strand of S_m, and arcs. No piece contains two special nodes; there is no cycle.

**The centre, or a node, that lost leaves** needs nothing further below: Lemma 1 and Lemma 2 leave a row in balance with w strands, and from there on lost leaves do not appear.

## 6. The long part and the end (S§§4–6 with the numbers)

Everything here is about strands and edges of T′. The rows below row 0 are plain stages and exchange rows with w edges each.

**Shares.** F_i is the total number of edges given to S₁, …, S_i, Λ_i = λ₁+…+λ_i. The two strands of S_i and one cap have between 2R and 2R+4h+h = **2R+5h** edges; one more arc with a cap between 2R and 2R+18h+h = **2R+19h**. S_i gets its two strands and a cap, then arc and cap as long as Λ_i−F_i > R+9.5h.
*Then |Λ_i−F_i| ≤ R+9.5h.* After the first gift F_i ≤ Λ_(i−1)+3R+14.5h < Λ_(i−1)+80R ≤ Λ_i; each further gift is at most 2(R+9.5h).
*Arcs and caps do not run out.* Else what is left are the strands and caps of the m−1−i later stretches, one strand of S_m (at most R+2h) and that of z₂ (at most 2): at most (m−i)(2R+5h) < (m−i)·80R. So F_i > N′−(m−i)·80R ≥ Λ_i, a contradiction. (The caps are counted right: c₁+…+c_i+2(m−1−i)+1 = w = 2q+1.)
*Λ_i−F_i is even,* since arcs and caps have an even number of edges, and the pieces of E_i and E_i′ lead from row 0 to two nodes on their right sides.
*Sizes.* For i < m, c_i ≥ (78R−19h)/(R+9.5h) ≥ 77,981/1009.5 > **77**. S_m has at least 79R−9.5h edges, and at most c_m(R+9.5h)+2: c_m > **77**. Its number c_m is odd.

**Passing on.** e_i = (Λ_i−F_i)/2, |e_i| ≤ R/2+4.75h ≤ **0.505R**. For each i < m two pairs of exchange rows with r−r′ = e_i+x and −x, |x| = ⌈R/10⌉ with the sign of e_i (+ for 0); F_i grows by 2e_i and no other F_j changes. The differences are between 0.1R and 0.606R.
*Room.* 4(m−1) ≤ **w/20** rows, between 0.1R and 0.9R, at least 4 apart, only where r mod V ≥ K+3. A pair can be moved along ⌊0.19R⌋ positions; closed for its two rows at most half of them and V/2; earlier rows forbid at most 2·7·4m = 56m ≤ 0.7w. Left: at least 95h−h−0.7w−2 > 0.
*Zones.* The g rows of one period need 4g ≤ w/5 strands; translations excluded at most 16(g−1) < 0.8w. A stretch gives at most 16 strands, of 16 different arcs, in one period. It has at least 77−8 = 69 strands at any time, at most two special, so at least 33 arcs. So Lemma S′ and the translations bring four different arcs of S to each row.

**The last row.** The last exchange row is at most at 0.9R; from the end of its period at least 0.1R−V ≥ 98h > K stages remain. Sequence in row R: E_i, cap, arc, cap, …, arc, cap, E_i′ for i < m, with c_i/2 caps; for S_m its strand from above, cap, arc, …, cap, arc, strand of z₂, with (c_m−1)/2 caps. Lemma S puts the strands there; if the permutation is odd, first exchange the two strands of one arc.

**It is T.** Each S_i is one path of λ_i edges between its two special nodes: for i < m by the passing on, and S_m has N′−Λ_(m−1) = λ_m. Nothing is left over, so without the lost leaves the tree is T′. Each lost leaf is joined to its node, in the number wanted. So the graph is T.

**It is an α-labelling.** The places used are 0, …, N−1, once each: Lemma F, Lemma 1 of W§3, Lemmas 1 and 2 here, W§5, Lemma T. So the lengths are N, …, 1. The low numbers are 0, …, n₀−1 and the high ones 0, …, n₁−1 from the upper end, the lost leaves among them, n₀+n₁ = N+1. So each number 0, …, N is used once, and every edge joins a number below n₀ to one from n₀ on. ∎ **(Theorems P and P2)**

## 7. Own check by program

Not needed for the proof. `sh notes/proofs/check_pendant_B/run.sh`, about one minute; [output](check_pendant_B/run.out). Own builder and own final check; no code of the writer, of referee A or of the older pages.
* [`rowcheck.py`](check_pendant_B/rowcheck.py): 276 odd rows (k = 3, 5, 7), 1,386 even rows, 49 pairs: every place, every position, every number of edges.
* [`lemma3.py`](check_pendant_B/lemma3.py): 100,000 random cases; (α) 2,996, (β) 20,778, last step 13,014, pairs 8,828.
* [`trees.py`](check_pendant_B/trees.py): whole trees, w = 243, about 14.58 million edges, no length corrected. The [final check](check_pendant_B/final.cpp) sees only the edges and the wanted tree. **All right:**

| tree | what it has | lost leaves |
|---|---|---|
| `pair` | **a pair (row 5.2)**, 6 leaves, 9 stretches, 32 exchange rows | 400 at a node with 2 neighbours, 7 at one with 4, 300 at the end |
| `alpha` | **case (α)** | 250 and 3 |
| `beta` | **case (β)**, a branch node as centre | 9 and 500 |
| `last` | the last step | 31; 1 at a node with 2 neighbours; 2 |
| `odd5` | odd row, 5 neighbours, 3 own leaves | 1,000 |
| `P2` | two brooms, two odd rows | 5, 700, 1, 600 |
| `cluster`, `cluster2` | §8 | |

  Two controls (one edge moved; one lost leaf at the wrong node) are refused.
* *Narrower than the page:* R is about 59,000 stages, 44 to 115 times the real height of the upper part, not 1000h; shares 21 to 58; one sorting by 3-cycles before each row in place of batches and zones; exchange rows placed by trial.

## 8. Own lead: leafy nodes may be close together

**One [referee](../../tools/meet/referee/leafy_ends_A.md) passes it (31 Dec 2026) with three clarifications: an inner piece may lie either way round, but each strand goes to the stretch at its own end; an end piece has one strand, from u_H, and u₀ stands at the free place q of the fan; "at most w² edges" for the second part fails with an end piece, while the bound U ≤ 1.02wh+w² holds. **Status: Proved** (1 Jan 2027); clean proof: [`leafy_ends_B.md`](leafy_ends_B.md) §7.** Yes, the condition can be weakened: a whole piece of caterpillar costs no more than one leafy node. The reason is not its own α-labelling, but that a path can stay at position q.

**Lemma C.** *For every k ≥ 2 there is a plain stage θ with θ(q) = q.*
*Proof.* For w = 9 and w = 27 take θ(0), θ(1), … =

| w | θ | p+θ(p) |
|---|---|---|
| 9 | 5 6 2 8 **4** 7 0 3 1 | 5 7 4 11 8 12 6 10 9 |
| 27 | 14 12 15 16 11 17 10 24 25 23 26 7 8 **13** 21 19 5 22 20 18 3 9 2 6 4 0 1 | 14 13 17 19 15 22 16 31 33 32 36 18 20 26 35 34 21 39 38 37 23 30 24 29 28 25 27 |

The sums are 4, …, 12 and 13, …, 39, once each. For other k cut the k digits into blocks of two, and one of three if k is odd, and use the table in each block. The sums in a block of M = 9 or 27 are M consecutive numbers, once each; so the totals are w different numbers from q to 3q. All blocks of q are middle ones, so q stays. ∎ *(w = 3 has none.)*

**Lemma D.** *Let u₀, u₁, …, u_H be nodes one after the other on a path, u_j with c_j ≥ 0 lost leaves. With the strand of u₀ at q, H+1 stages lead to a row in balance, u_j being at main position q of row j, whatever the c_j.*
*Proof.* Stage j: q → i for i < c_j, and p → c_j+θ(p), in main positions of row j. The sums are q, …, 3q+c_j. The next row begins with c_j finished numbers; its main part starts at A′+c_j, the other side at A+w, and the next free place is A+A′+q+w+c_j: the main part is in balance. θ takes u_j to u_(j+1) at q. ∎

A **cluster** is a path u₀, …, u_H in T′, H ≥ 0, all of whose nodes have two neighbours in T′, or that begins with an end node u₀ of T′ and has two neighbours at all others. Lost leaves may be at any of its nodes. In "special node" and "stretch" put *cluster* for *node that lost a leaf*; the stretches are the paths between clusters, branch nodes and ends.

> **Theorem P⁺.** *Theorems P and P2 hold with clusters in place of leafy nodes with two neighbours, and in place of brooms, if all clusters together have at most λ/10,000,000 edges, where λ ≥ 90,000·√N′ is the length of the shortest stretch.*

So a tree may have, far from each other, any pieces of caterpillar on its stretches and at one end. (λ ≥ 2.4·10¹⁰ always, so at least 2,400 edges of clusters are allowed.)

*Proof: changes only.* H is now the number of edges of all clusters.
* A cluster is one row with t = 1, one strand used and one begun, of (its edges)+1 stages, all fixed maps. u₀ is put on its right side; then the others are. The two strands belong to the two ends of the cluster, and each goes to the stretch at that end.
* **h = 13w+2H.** Height at most 10.9w+H. Caps at most 2(w+1+H) ≤ h. V ≤ 17w ≤ 2h, and U ≤ 1.02wh+w² (each stage of a cluster has w edges without lost leaves). Edges inside clusters are in U and in no stretch: in §6 put N′−H for N′ in the shares.
* **R ≥ 1000h** asks for N′/w ≥ 1001.02·(13w+2H)+w, for which 13,015w+2,003H is enough. As N′ ≥ 15,625w², 13,015w is at most 0.833·N′/w; and N′/w > λ/720. So 2,003H ≤ 0.167·λ/720 is enough, that is H ≤ λ/8,640,000.
* *Side of z₂:* the cluster with its lost leaves is a piece of T with V nodes, joined to the rest by one edge: the sum of its degrees is 2(V−1)+1, odd. ∎

*Checked:* `cluster` (a piece of 12 nodes with 3, 0, 50, 1, 1, 2, 0, 0, 300, 4, 1, 6 lost leaves inside a leg, and one of 6 nodes at an end) and `cluster2` (P2, pieces at both brooms and inside): both right.

*What is left.* Branch nodes inside a cluster: in Lemmas 1 and 2 no strand of v is at q in the next row, so a cluster beside a branch node, at a short distance, is not covered. And end pieces with leaves: still at most one (two in P2).

## 9. Notes on `PENDANT.md`

**No argument is changed, so I see no need for a further reader for P and P2.** Said differently or added:
1. Both theorems carry the condition on the stretches, and the distance between leafy nodes is said (referee A's two points).
2. Lemma 1, "every strand goes where it goes without them": for b = 0 there are two stages with lost leaves and one without. What is used is that the map is fixed and does not depend on c.
3. Lemma 2: the table of strands is new. The second stage's sums are over both stages; one stage alone has no interval.
4. The counts of S§3 are given with their new numbers: Σt ≤ m−1, √w/40+1 batches, height 10.9w, n ≤ w/80.
5. The first part, not only the second, needs "with their lost leaves" in the argument for the side of z₂.
6. The case T′ with two leaves is Rosa's caterpillars, for P and P2 alike.

*Not read:* `PENDANT.md` §5 and §7 are not used or judged here.
