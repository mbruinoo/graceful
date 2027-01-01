# Trees whose stretches are long on average are graceful, with a number (reader B, 1 Jan 2027 UTC)

## 1. In ten minutes

> **Theorem L.** *Let a tree have N edges and m stretches. If N ≥ A·m with **A = 10^5610**, the tree is graceful.*

A *stretch* is a bare path between two nodes that are leaves or have three or more neighbours. Only the **average** stretch has to be long; single ones may be one edge. Nothing is asked of the degrees. *Example:* take any tree with m edges and replace one edge by a path of A·m edges.

**Why it matters.** Three cases cover all trees: few leaves (this page), nearly all leaves, and [the middle](middle_case_B.md). A written number for each of the three would give one written size from which *every* tree is graceful. This page gives the number for the first.

**Status.** **Proved (1 Jan 2027).** A complete written argument. No gap was found by [referee A](../../tools/meet/referee/long_stretches_A.md) or by me. All readers are AI; no mathematician has read it. No step is machine-only; [programs](../../tools/meet/referee/check_long_stretches_number_B/) only test.

**Credit.** That some A exists is a theorem of F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§3 to 8; the plan and the method of §§3 to 7 here are his, and he builds on Younso, Montgomery and Dumas. Ours: [Lemma Q](contacts_B.md#2-lemma-q), which puts numbers in place of his limits; packets and rotation as written in [the reserve](reserve_B.md); every constant. [First version](long_stretches_number.md).

**The picture.** ![A graceful tree with three legs, grown from the ends and from the middle](../../figures/long_stretches_number.png)

Put the numbers 0..N on a line. Count places from the two ends: "left i" is the number i, "right j" the number N−j. An edge between them has length N−(i+j). So *long* lengths are *small sums* i+j. Now count from the middle outwards: an edge from place i on one side to place j on the other has length i+j+1. So *short* lengths are small sums too. Two forests can therefore be grown by the same rule, "use the sums 0, 1, 2, … once each": one from the ends (blue), one from the middle (orange). They meet, and a last few joins (grey) use the lengths between.

| | what is done | § |
|---|---|---|
| 1 | **Matching.** Three nearly full intervals with total sum zero split into triples of sum zero | 3 |
| 2 | **Passes.** Both forests end in p = 2k−1 loose ends. In one pass every end grows by two edges. In four passes ends can change places, or one end can take two edges from another | 4 |
| 3 | **Cover.** If some nodes have fixed places, short paths can use up *all* other places and sums below a given height, layer by layer | 5 |
| 4 | **Two openings.** Fixed places go to the branch nodes, the leaves and the short stretches. All but one small piece of the tree sits at the ends, that one piece in the middle. The cover fills in the rest | 6 |
| 5 | **Joining.** The short paths are strung together into the long stretches. Whole paths give the length roughly, trades of two edges make it exact | 7 |

**Where the number comes from.** The matching lemma needs intervals of size 10¹⁸⁰⁰. The layers are thin (θ = 10⁻¹⁹¹), so the heights must be large against 1/θ⁴ and its consequences: h₀ = 10²⁸⁰⁰. And A is about h₀². No exponential occurs. I did not try to make A small.

**Verdict of reader B:** the theorem holds as stated, with all constants as printed. One hypothesis is made a little stronger (§10, B1), one table is replaced by our own (B2), and one printed comparison has ten times more room than was thought (B3).

## 2. Words and constants

| word | plain meaning | example |
|---|---|---|
| principal node | a leaf, or a node with ≥ 3 neighbours; there are m+1 | both ends of a stretch |
| list X, list Y; place | the two sides of the cut; places 0, 1, 2, … are counted from the ends (outer opening) or from the middle (inner opening) | left 3, right 5 |
| sum | i+j for an edge between place i of X and place j of Y | 3+5 = 8 |
| prescribed; free | fixed beforehand; not fixed. x₀ < x₁ < … are the free places of X, y_j of Y, z_j the free sums | |
| mark | the loose end of a path, where it will go on; always on X | |
| cover at b with l paths | paths on the first b+l free places of X and the first b of Y, using the first 2b free sums once each, all 2l ends (marks) on X | §5 |
| connection; piece | a stretch of at least Kh edges; the connections cut the tree into pieces | |
| incidence | an end of a connection at a piece | |
| exception | an edge with both ends on one list (it misses the cut) | 3 and 5, both left |
| auxiliary path | a path in an opening that holds no principal node | |
| a₊; C₂(x) | max(a, 0); x(x−1)/2 | |

| constant | value | | constant | value |
|---|---|---|---|---|
| ε (gaps in §3) | 10⁻⁹³ | | g (spacing) | 10⁷⁶⁷ |
| δ (share of pairs in §4) | 10⁻⁹⁴ | | E (bands) | 10⁸⁸⁶ |
| θ (layers) | 10⁻¹⁹¹ | | J (last gap) | 2000/θ |
| ξ = θ⁴; ν = ξ/10 | 10⁻⁷⁶⁴; 10⁻⁷⁶⁵ | | B₀ | 10¹⁰¹⁰ |
| H; D₀ | 1000; 10⁶ | | h₀ | 10²⁸⁰⁰ |
| L | 10⁹ | | γ | 10⁻⁷ |
| D; H′ = 20D | 3·10⁹; 6·10¹⁰ | | c\* | 1/200 |
| K | 10¹¹⁵ | | **A** | **10⁵⁶¹⁰** ≥ h₀(h₀+B₀)/γ |

Each uses earlier ones only, in the order ε, δ, θ, ξ, L, g, K, E, J, B₀, h₀, A; the others are plain numbers. `constants.py` compares them in exact fractions.

**The mean rule.** *Wanted: n ≥ 2 whole numbers with a given total nµ, each within R of µ. For each, at most B values are forbidden by earlier choices, and for the last two together B more. If R > 3B+2, they exist.* Choose all but the last two within R/2 of µ, on the side that brings the running error back; the error stays ≤ R/2. So the last two have a mean within R/4 of µ. Take one within R/2 of that mean; the other mirrors it. There are at least R−1 ways, and at most 3B are forbidden. ∎ *Example:* three numbers near 10 with total 31, where 10 and 11 are forbidden for the last two: 10, then 9+12.

---

## 3. Matching three intervals

> **Lemma I.** *Let n ≥ 10¹⁸⁰⁰. Let X, Y, Z be sets of whole numbers in [−n, n], equally large, each missing at most εn of them, the sum of all entries being zero. Then they split into rows (x, y, z) with x+y+z = 0.*

*Example:* n = 1: (1, 0, −1), (0, −1, 1), (−1, 1, 0).

The way: most rows are found by a random choice; a few rows are kept in packets that can be rearranged; what the choice misses is pushed towards the centre and absorbed by the packets.

**3.1 Packets.** Let c₀ = ⌊n/100⌋, centres (c₀, c₀, −2c₀), K₁ = ⌊n/10⁶⌋. The *displacement* of an entry is its distance, with sign, from the centre of its column; in a row they add to 0. Write a row as (c₀+Z, c₀−X, −2c₀+X−Z). Up to sign its displacements are the differences of three points 0, Z, X. So the packets for leaf windows of [the reserve, §3.1](reserve_B.md) serve, with K₁ for K: for each column i and each |t| ≤ 6K₁ a packet of 6 rows, one of whose entries is the *port* (i, t). It is shown there, for every size of K:

* all entries of all packets in one column are different;
* if t₁, t₂, t₃ form a row, the three packets (i, tᵢ) can be regrouped so that exactly the three ports come free.

All displacements are at most 2018K₁ < 0.0021n. So in packet rows x, y > 0.0078n and |z| > 0.0178n. Each packet is *active* with chance θ₁ = 10⁻⁹, by its own coin. An entry is *available* if it is in no active packet.

**3.2 Weights.** Give each zero-sum row in [−n, n]³ the weight w₀ = max(|x|, |y|, |z|)/(n(n+1)). *Every entry has load 1* (the load is the sum of the weights of its rows): fix x = a ≥ 0. The y from −a to 0 give a(a+1); the others give each size j = a+1, …, n twice; and a(a+1)+2Σj = n(n+1).

Let v give each packet row the weight θ₁. For a column f let U_f be the average over the shifts of the other two entries by u and −u, |u| ≤ K₁. Put w₁ = v−(1−U₁)(1−U₂)(1−U₃)v. The U's commute, and 1−U_f makes all sums over column f zero. So w₁ has the loads of v: θ₁ at packet entries, 0 elsewhere. The term v cancels in w₁. Each of the other 7 terms is, at each point, an average over 2K₁+1 points with one value of f, and v has at most one row for each such value. So |w₁| ≤ 7θ₁/(2K₁+1) < 3.7·10⁶θ₁/n. Also w₁ lives within 2K₁ of packet rows, where w₀ ≥ 0.017/n. Hence **w = w₀−w₁ ≥ w₀/2, and the load of each entry is exactly its chance to be available.** And w ≤ 2/n.

**3.3 Designated entries.** *The rule:* given an entry with displacement t, give the other two displacements ⌈−t/2⌉+s and the rest, |s| ≤ ⌊K₁/100⌋, but so that neither of the two entries is smaller than K₁/1000 in size. There are q = 2⌊K₁/100⌋+1 values s, and at least q/2 are allowed. Given displacements are at most 1.021n, so new ones are below 0.52n: in range. And

> (R) *new displacements are at most |t|/2+K₁/100+2.*

For each entry and each completion by the rule, carve the weight 10⁻¹⁰/n out of w for a copy of this row in which the given entry is *designated*. A row serves at most 3 entries, and w ≥ 4.9·10⁻¹⁰/n on it, so this fits. Each entry becomes two objects, "designated" and "rest"; one more choice splits an available entry between them in proportion to the loads. So the chance of each object is its load. For "designated" it is at least p₁ = 0.99·10⁻¹⁸.

**3.4 Selection.** Apply [Lemma Q](contacts_B.md#2-lemma-q) with H = 2n+1, rows of 3 objects, at most 6H objects (so C₀ = 6), no pair objects (λ = 1), b = 36 (a test looks at one coin and one split; a coin touches 18 entries with two objects each), e = 10⁻⁹³. Two entries determine their row, so the pair load is at most 2/n. Its demands:

* *Pair load.* s = e/480, c = (e·s⁸/2400)² > 2·10⁻¹⁷²⁴, and 2/n ≤ 2·10⁻¹⁸⁰⁰ < c/b².
* *"H large"* enters its proof in two ways only. (a) One choice moves a tracked sum by at most Δ = 36s⁻³ < 10²⁸⁹, and there are at most H¹² counts; needed is H^(1/6)/Δ above 12·ln H and some constants. The left side is above 10¹⁰, the right side about 5·10⁴, and the left side grows faster. (b) The deviations H^(2/3) of all ln(1/s)/s+2 < 10⁹⁹ rounds must add to less than eH/100: true by far.

*Score:* 1 for each row. *Further counts*, each then within H^(q′−1/3) of its mean (q′ = how many whole numbers are chosen freely):

* the available objects;
* for each entry, the completions by the rule whose other two entries are available and designated: mean ≥ (q/2)p₁²;
* the same with ports of active packets: mean ≥ (q/2)θ₁²;
* the rows of ports with both potentials Z, X at most K₁/3 in size, all three active: mean ≥ θ₁³·(4/9)K₁²;
* for each list of at most 8 forms ±u+const, each with a column, the u in [−K₁/10, K₁/10] for which all these ports are active: mean ≥ θ₁⁸K₁/6.

*Entries that share a coin.* These means multiply single chances, though two entries may lie in one packet. That only helps: both need "idle", or both need "active", so the joint chance is at least the product.

At least (weight)−eH rows are selected, each with 3 objects, and the mean number of available objects is 3·(weight). So at most 4eH+H^(2/3) available entries are in no selected row. These are *uncovered*.

**3.5 Repair.** Destroy each selected row and each active packet that holds a missing entry. *Terminals* are the entries that must be covered and are not; there are at most T₀ = 3εn·17+4eH+H^(2/3) ≤ 6·10⁻⁹²n. At every moment: what must be covered = final rows + terminals + intact rows + intact packets. Whole rows are added or taken out, so the terminals have equal counts in the three columns and total sum zero.

*Basic step,* at a terminal with displacement |t| > K₁. Complete it by the rule with two entries that are designated on intact selected rows. This row is final. Open the two rows; they are different, since each has one designated entry. Their 4 other entries are new terminals, with displacements at most |t|/4+0.016K₁ ≤ 0.27|t|, by (R) twice. As 1.03·0.27¹¹ < 0.99·10⁻⁶, eleven rounds lead to |t| ≤ K₁. At most (4/3)·4¹¹T₀ ≤ 6·10⁶T₀ =: T terminals ever appear. *There is a choice:* at least (q/4)p₁² > 4·10⁻⁴⁵n completions pass. Each uncovered or opened entry spoils at most one for each column: fewer than 10⁻⁸³n.

*Last step.* Complete each remaining terminal by the rule with two ports of intact active packets; by (R) they are at most K₁. This row is final. Now each column has lent the same number s ≤ T of ports, and the sums of the lent displacements form a row, by subtraction. If 0 < s < 3, lend three further rows of ports with potentials ≤ K₁/3, and put them back at the end. *There are such rows:* at least θ₁³K₁²/5 are active. Each of the fewer than 10⁻⁸³n used ports and destroyed packets spoils at most K₁ of them, and θ₁³K₁/5 > 10⁻³⁴n.

*Rotation.* [Lemma 3 of the reserve](reserve_B.md) (§5 there; three columns): such a list of s ≥ 3 requests can be freed exactly, with 9s further ports of size ≤ 6K₁, all different. They are chosen by whole numbers u, one after another, each deciding at most 8 ports of the form ±u+const. For each u at least θ₁⁸K₁/12 > 8·10⁻⁸⁰n values have all ports active. Spoiled are at most 8 for each used or requested port or destroyed packet, and 64 for coincidences: in all at most 96(s+3)+24εn+64 < 4·10⁻⁸³n. So there is always a choice. Exactly the lent ports come free, and X, Y, Z are covered exactly. ∎

---

## 4. Passes

Let k ≡ 2 (mod 3), p = 2k−1 = 3v, a = (v−1)/2, k ≥ 10¹⁸⁰¹. Then v is odd and k−1 = v+a. Suppose a forest uses the places 0..U−1 of X and 0..V−1 of Y and the sums 0, …, U+V−k−1, and its p marks are the last p places of X. **A pass** adds p places to each list: match the old marks with the new places of Y, and these with the new places of X. Number each block of p places from 0. As U−p+V = (U+V−k)−(k−1), a matching of two blocks uses the right consecutive sums if its p local sums are k−1, …, 3(k−1), each once; call it *admissible*. Then a pass uses the next 2p sums, each end gains two edges, and the marks are again the last p places.

*The shift* i → (i+k−1) mod p is admissible: its sums are k−1, k+1, …, 3k−3 before the wrap and k, k+2, …, 3k−4 after it. *Example,* k = 3, p = 5: 0→2, 1→3, 2→4, 3→0, 4→1 has the sums 2, 4, 6, 3, 5. The inverse of an admissible matching is admissible.

> **Lemma 2.** *In four passes one can exchange the ends in any at most δp disjoint pairs, all others returning to their places. In each pair one may also give one end two edges fewer and the other two more than the usual eight.*

*Proof.* **The middle two passes.** Cut the 3p places of X (old marks, first new block, second new block) and the 2p new places of Y into blocks of v, numbered from 0. For each t < v use the place t in every X-block and the place u = (t+a) mod v in every Y-block, and one line of this table. The digits are blocks, alternately of X and Y; neighbours are joined by an edge.

| | from 0 | from 1 | from 2 |
|---|---|---|---|
| keep | 0 1 3 4 6 | 1 2 4 5 7 | 2 0 5 3 8 |
| exchange | 0 1 4 2 7 | 1 3 5 5 6 | 2 0 3 4 8 |
| exchange and trade | 0 2 7 | 1 0 3 1 5 5 6 | 2 3 4 4 8 |

In each line the X-digits are 0..8, the Y-digits 0..5, and the sums of neighbouring digits 1..12, each once. *First line:* 1, 4, 7, 10; then 3, 6, 9, 12; then 2, 5, 8, 11. An edge between blocks i, j has, counted from the first new sum, the sum (iv+t)+(jv+u)−(k−1) = v(i+j−1)+(t+u−a), and t+u−a runs through 0..v−1 (it is 2t or 2t−v). So all 4p sums and all new places are used once. The marks end in blocks 6, 7, 8. In the third line the end that starts in block 0 gets 2 edges here in place of 4, the other 6. (The idea of such a table is Folz's. This one comes from our own search of all tables; the two exchange lines are the only ones of their kind.)

**First and last pass.** The first pass brings the chosen pairs to blocks 0 and 1 at a common t from the middle third of 0..v−1, a different t for each pair; the last is its inverse. Count places from the middle of their block: they lie in [−(k−1), k−1], the targets within 0.9(k−1). For each chosen end at x with target z choose a place y of Y with sign opposite to x, |y| ≤ (k−1)/10. Then x+y and y+z are in range. Avoid used y's and used sums: at most 3 values for each earlier end. Both partial matchings are completed by Lemma I with n = k−1 and rows (place, place, minus the sum): at most 2δp ≤ ε(k−1) entries of each list are gone, and the total stays zero. ∎

**All permutations.** Every permutation is a product of two involutions (on each cycle first i → −i, then i → 1−i). Cut each into batches of at most ⌊δp⌋ swaps: **R₀ ≤ 5/δ passes realise any permutation of the marks**, every end gaining 2R₀.

---

## 5. The path cover

Some places of X and Y and some sums are prescribed; x_j, y_j, z_j are the free ones. Put

> W(t) = 2Σ_j[(t−x_j)₊+(t−y_j)₊]−Σ_j(2t−z_j)₊, w(t) = √W(t).

It measures how many paths a cover that ends near t must have. *Example:* with nothing prescribed W(t) = t, so a cover at 100 has about 10 paths.

A cover at b with l paths has 2b edges. Count each place once for each of its edges:

> **(I1)** 2Σ_{j<b+l} x_j+2Σ_{j<b} y_j−Σ(marks) = Σ_{j<2b} z_j.

**Hypotheses.** Boundaries b₀ < … < b_last = b\*. At a boundary b: t = x_b, w = w(t); t′, w′ belong to the next one; F = x_{b\*}. All w ≥ 10¹⁸⁰¹.

* (H1) *At every boundary, b\* included:* t ≥ 100w; |y_b−t| ≤ ξw; the number of z_j < 2t is 2b±ξw; X and Y each miss at most ξw places within 10w of t, and the sums at most ξw within 10w of 2t.
* (H2) (2+30θ)w ≤ b′−b ≤ (2+40θ)w and |w′−w| ≤ θ²w/2.
* (H3) At b₀ there is a cover with l = q₀, |q₀−w(b₀)| ≤ θ²w(b₀), its marks the last 2q₀ free places of X, all paths at most Hh long. At b\* the marks are prescribed as the last 2k′ free places, |k′−w(F)| ≤ θ²w(F), and (I1) holds exactly with l = k′.
* (H4) Each step is *direct* or *resting*. At most Hh steps are direct, and they start at t ≤ Hh·w. Let P(t) be the latest start ≤ t of a resting step (0 if none). Then P(F) ≤ ξk′, and 6P(t)·t ≤ ξD₀h·w(t)². If there are resting steps, the sums miss at most k′/100 numbers within 3k′ of F.

> **Lemma C.** *Then there is a cover at b\* with the prescribed marks, and all its paths have at most D·h edges.*

**5.1 Resting.** At the start of a resting step every path with more than D₀h edges *rests*: it keeps its ends but is not continued until the last step. The paths that rest at some boundary up to t lie on places of a cover that ended below 2P(t), so they have at most 3P(t) places together. So the number r of resting ends is at most 6P(t)/(D₀h). By (H4) **r·t ≤ ξw²**, so r ≤ ξw/100; and r ≤ ξk′ at the end.

For each newly resting end u reserve a free place y of Y in F−[0.7, 0.8]k′ and a final mark x in F−[0.5, 0.6]k′. The path will go u, y, x. *Example:* F = 10000, k′ = 100, u = 2: y = 9925, x = 9945, with sums 9927 and 19870. These places lie in the last layer. The sums u+y are within 3k′ of F, as u ≤ 2P(F) is small; the sums y+x are within 3k′ of 2F and below 2F−k′. All are beyond the sums used so far (2t+w < F/2) and within the first 2b\*. Choose y, then x. *There is room:* each has about 0.1k′ places. Gaps near F in the lists and near 2F in the sums are at most ξw each by (H1) at b\*, gaps in the sums near F at most k′/100 by (H4), and earlier reservations spoil at most 10ξk′.

From now on the reserved sums are deleted from the list of free sums. They are all large, so nothing changes in (I1) at the present boundary. In the final (I1), treat u as an end and leave x, y out: both sides lose u+2y+x.

**5.2 Marks at an intermediate boundary.** Take l = ⌊(1−θ²)w⌋ and try as marks the resting ends and the last 2l−r free places up to rank b+l. Let Δ be the right side of (I1) minus the left. Write every place as t−(t−x), every sum as 2t−(2t−z). The t's cancel, and

> Δ = W(t)−l²+error, |error| ≤ 4lξw+20(ξw+1)²+6rt+9rw ≤ 12ξw² .

*Main part.* The places of rank b, …, b+l−1 are about t, t+1, …, so they give −2(0+1+…+(l−1)) = −l(l−1). The 2l marks, about t−l, …, t+l−1, give −l. *Errors.* Gaps move a place by at most ξw. Near the cutoffs of Y and of the sums at most 3ξw+1 terms of this size are wrong. Resting ends and deleted sums change at most 3r terms by at most 2t+3w.

*Example:* nothing prescribed, t = b = 100, w = 10, l = 9. Tried marks 91..108. The sides of (I1) are 19881 and 19900; Δ = 19 = 10²−9². So the marks must move back by 19 in all.

In general Δ = (2±0.1)θ²w² > 0. *Move the first α = ⌊θw/2⌋ tried marks back,* by Δ/α on average, which is between 7.6α and 8.7α. Use the mean rule with radius 4α; forbidden are at most α+ξw+2 values. Every one moves by more than 3α, so the new places are before all other tried marks, and by less than 13α, so they are above t−(1+7θ)w. Now (I1) holds. *All marks that do not rest are new places of this layer*, since the cover at the boundary before ended below t−(1+29θ)w. The same is true at b\*.

**5.3 Counts in a layer.** Let Q = b′−b and d = l′−l. By (H2), (H3) each of l, l′ is within θ²w+1 of its own width, and the widths differ by at most θ²w/2; so |d| ≤ 3θ²w. Let f = r in the last step, else 0.

| after 5.1, 5.2 there are left | number | edges each gets |
|---|---|---|
| old ends that do not rest | 2l−r | 1 |
| new places of X that are marks | 2l′−r | 1 |
| other new places of X | D₂ = Q−2l−d+r−f | 2 |
| new places of Y | Q−f | 2 |
| new sums | 2(Q−f) | |

*Example,* continued: Q = 25, t′ = 125, l′ = 10, d = 1. New places of X: 109..134, 26 of them; 20 are marks, 6 get two edges. 18+20+12 = 50 = 2Q.

If d < 0, *merge* −d disjoint pairs of paths of at most D₀h edges: join an end of each to a new y in t+[1, 1.2]w, the ends being in t+[0.3, 0.5]w. In a direct step at most 6t/(D₀h) ≤ 0.006w ends belong to longer paths; in a resting step such paths rest. So there are enough pairs of different paths. The sums lie in 2t+[1.3, 1.7]w, inside the layer, and each pair has 0.2w places y to choose from, of which at most 20θ²w are lost.

Left are n = Q−f−(−d)₊ places of Y. Match them twice:

* *first* with X₁ = the old ends left, the D₂ places with two edges, and the first d₊ new marks;
* *second* with X₂ = all new places of X except these d₊ marks.

Both have n entries: 2l−r−2(−d)₊+D₂+d₊ = n, and Q+d−f−d₊ = n.

**5.4 Dividing the sums.** Use coordinates relative to t, and 2t for sums. Put each list in increasing order, ranks i = 0, …, n−1.

*The lists.* Y starts at 0±ξw and loses at most 3θ²w+r entries: entry i is i, with error ≤ 4θ²w. The sums lose at most 6θ²w+2r entries: i, for i < 2n, error ≤ 7θ²w. X₂ starts at l: i+w, error ≤ 7θ²w. X₁ starts at −l: i−w, error ≤ 7θ²w, with exceptions: the α moved marks (error ≤ 7θw); the D₂ places and the first d₊ marks, which are at most 41θw+d₊ and all lie within 43θw above w.

*The total of the first matching* is Σ((i−w)+i) up to these errors. The smallest n sums have total Σi. The difference is

> n(n−1−2w)/2±error = (1±150θ)R², R := √(w(Q−2w)), √(30θ)·w ≤ R ≤ √(40θ)·w.

*Errors:* three lists of at most 2.02w entries with 7θ²w each, and 41.5θw+3θ²w entries with 43θw: together at most 1900θ²w². Against R² ≥ 30θw² this is 64θ. Putting 2w(Q−2w)/2 for n(n−1−2w)/2 costs at most 21θ more. *Example,* continued (marks not moved): X₁ is −9..15, Y is 0..24, total 75+300; the smallest 25 sums give 300; so 75 is missing.

*The exchange.* Let β be the first sum of the upper half. Take ⌊R/10⌋ sums lying 5R to 6R below β and give them to the second matching, for as many above β. Each exchange must raise the total by 10R on average (up to a factor 1±151θ). So the sums above lie on average between 3.8R and 5.3R above β. The mean rule with radius R gives them: forbidden are at most R/10+ξw+3r values. All exchanged sums are within 7R of β. Now the first matching has exactly its total, and by (I1) at both boundaries so has the second.

*Lemma I applies to the first.* Centre X₁ at 0, Y at ⌊w⌋, X₂ at 2⌊w⌋, the two families of sums at ⌊w⌋ and 3⌊w⌋. All entries lie within n₁ = ⌈w+8R⌉ of their centres: the lists themselves reach w+81θw < w+R, the exchanged sums w+40θw+7R. The range has 2n₁+1 ≤ 2w+16R+3 places and n ≥ 2w, so each list misses at most 16R+3. And 17R ≤ 17·√(40θ)·w < 3.5·10⁻⁹⁴w ≤ εn₁. So **Lemma I gives the first matching.**

*Private marks.* Some y now have as partner a place with two edges or one of the d₊ marks; at most 42θw. Give each such y at once a *private mark* v as second partner: a mark of X₂ in t+[1.05w, 2.95w], with v+y among the upper sums more than 7R above β. For y at the relative place η ∈ [0, 2w] the v lie between 2w−η+7R and 4w−η: at least 0.9w marks qualify, the fewest at the two ends η = 0, 2w. Gaps and earlier choices take less than 100θw. This removes at most 42θw rows, so at most 16R+3+42θw ≤ 17R places are missing, and **Lemma I gives the second matching.**

**5.5 Result.** Follow an old end to its y and on to the second partner. This is a mark (two edges), or a place x with two edges. In the second case the other y of x has x as *first* partner, so it has a private mark: four edges, and the walk ends. The d₊ marks start new paths, mark–y–private mark. Every place with two edges is met in this way from an old end, since its second-matching y cannot have a private mark. So no cycle arises.

*Lengths.* A path gains at most 4 edges at each end in a step. A merger gives at most 2D₀h+10 edges. Once above D₀h, a path grows in direct steps only and rests at the next resting step: at most 2D₀h+10+8Hh. At the end the resting paths get their 4 edges. All at most 2D₀h+8Hh+20 ≤ D·h. ∎

---

## 6. The two openings

### 6.1 Scales

A path is graceful, so let **m ≥ 3** (m = 2 does not occur). Let h be the largest whole number with h(h+B₀m) ≤ γN, and u = h+B₀m. Since h₀(h₀+B₀m) ≤ h₀(h₀+B₀)m ≤ γAm ≤ γN, **h ≥ h₀**; and 0.99γN ≤ hu ≤ γN. "Small" below means: by `constants.py`, with h ≥ h₀ and u ≥ B₀m.

*Two regimes.* With few stretches u is about h; with many, about B₀m. *Example:* m = 3 gives u = h+3B₀, hardly more than h.

*Connections:* all stretches with at least Kh edges. There is one, as Kh ≤ KγN/(B₀m) < N/m. They cut the tree into pieces, which again form a tree; so at least two pieces are *leaf pieces* (one incidence). The leaf piece with fewer principal nodes is the **inner piece**. The other pieces are *outer*; they have at least (m+1)/2 principal nodes. Colour the nodes of the tree properly with the two lists X, Y.

*In the figure:* the three legs are the connections; the inner piece is the single leaf 33; the outer pieces are the node 4 and the leaves 2 and 46.

> **Lemma O.** *There is k ≡ 2 (mod 3), c\*u ≤ k ≤ 4u, such that with p = 2k−1:*
> * ***outer opening:*** *a forest with k components on full lists 0..U−1 of X, 0..V−1 of Y, n₁ = U+V, all edges between X and Y, sums 0, …, n₁−k−1 once each;*
> * ***inner opening:*** *the same with n₂, places counted from the middle, lengths 1, …, n₂−k once each; d₀ edges lie inside one list, d₀ even, d₀ ≤ k/h;*
> * *the last p places of the list X (outer), Y (inner) are marks, as follows. Each piece is in one component of its opening, respecting the colours, with each incidence continued by a path to a mark. All other components are auxiliary paths with two marks; exactly d₀ of them contain one of the d₀ edges. Incidence and auxiliary paths have at most Dh edges;*
> * *n₁+n₂ ≤ N/4, and N+1−n₁−n₂ is a multiple of 2p.*

**In each opening call the marked list X**; so in the inner one the names are changed. In the inner opening a "sum" is the length minus one: i+j for an edge between the lists, j−1 for an exception between the places i and i+j.

### 6.2 Prescribed nodes and the total

Prescribed are: all principal nodes, all short stretches, the continuations of the incidences, and in the inner opening d₀ auxiliary paths with an exception each, half of them on either list. Let s₀ be the number of prescribed components (outer: the number of connections, s₀ ≤ m; inner: 1+d₀). The cover must supply k′ = k−s₀ more paths.

Prescribed places are at least g apart, also between X and Y, except the two ends of an exception; prescribed sums of edges between the lists are at least g apart.

**The total of 2−degree.** For a principal node v with place i_v put S = Σ(2−deg v)·i_v, ∆ = Σ_{v on X}(2−deg v). Here deg v is the degree in the tree. In each prescribed component the sum of 2−degree over *all* its nodes is 2, since it is a tree; so over all components it is 2s₀. The marks have degree 1 and give 1 each; all other nodes that are not principal give 0. There are 2s₀−1 marks: in the outer opening s₀ connections have 2s₀ incidences, one of them inner; in the inner opening one incidence and two marks for each exception. So **Σ(2−deg v) = 2s₀−(2s₀−1) = 1.** Since the tree has at most m leaves, |∆| ≤ m+1. *In the figure:* −1+1+1 = 1 outside, 1 inside.

**Places on X and on Y.** From here count each mark as having one more edge (this matches (I1), where a mark counts as −1+2). Exceptions are balanced, so the degrees on Y add to the number e of prescribed edges, those on X to e+2s₀−1. And 2·(number of places)−(sum of degrees) is ∆ on X and 1−∆ on Y. Hence there are ∆+s₀−1 more prescribed places on X than on Y.

Take U = F+k′ and V = F−∆−s₀+1, where F is beyond all prescribed places. Then b\*, the number of free places of X below F, is also the number of free places of Y below V. And U−V = k−1+∆. Further

> **(I3)** C₂(U)+C₂(U−2k+1)+2C₂(V)−C₂(U+V−k) = k(k−1)+C₂(∆).

The left side is what (I1) is off by if every place had two edges and the last 2k−1 places of X were the marks. Correct for the principal nodes, and for the exceptions (at i, i+j: paid j−1, not 2i+j). So (I1) holds at b\* exactly if

> **(I4)** S+Σ_exceptions(2i+1) = k(k−1)+C₂(∆).

*In the figure,* before its one pass: k = 3, and node 4 is left 4, node 2 is left 2, node 46 is right 8. S = −4+2+8 = 6 = k(k−1), ∆ = 0, and U−V = 13−11 = 2 = k−1+∆.

**The width.** With full lists W(t) = t. Each prescribed place i removes 2(t−i)₊, each prescribed sum z adds (2t−z)₊, and for i < j (2t−i−j)₊ = (t−i)₊+(t−j)₊−min((t−i)₊, (j−t)₊). So, exceptions apart,

> **(I2)** W(t) = t−Σ_v(2−deg v)(t−i_v)₊−Σ_{prescribed marks i}(t−i)₊−Σ_{prescribed edges i<j} min((t−i)₊, (j−t)₊).

Only edges that *straddle* t cost anything in the last sum. *Example:* an edge from 10 to 50 costs 5 at t = 15 and at t = 45, and nothing at t = 60.

### 6.3 Places for the principal nodes

Cut the connection of the inner piece. Each of the two parts is a tree of stretches; root it at the node where the cut connection was attached. In either, deg v = (children)+1, so **S = (place of the root)+Σ(spans)**, the span of a child being its place minus its parent's.

*Coordinates* (relative to the root, unit Λ): number the nodes with children i = 0, 1, … in breadth-first order, those without children j = 1, 2, … by increasing number i_j of the parent. Coordinates 2Λi and Λ(2i_j+2j+1). *Example:* the root has a leaf a and a node b, and b has two leaves. Coordinates, in units of Λ: root 0, b 2, a 3, the leaves of b 7 and 9. Sums parent+child: 2, 3, 9, 11. Spans: 2, 3, 5, 7.

All coordinates are different and at most Λ(2m+1); parents come before children; a child has coordinate ≥ 2Λ. The sums parent+child are different multiples of Λ: even ones increase along the first kind of child, odd ones along the second.

**Squares.** *For a ≡ 1 (mod 4), l ≥ 1, d₀ = (a−1)/2, q₀ = al, b₀ = al²: on the first b₀+q₀ places of X and b₀ of Y there are q₀ paths with at most 4l edges, using the sums d₀, …, d₀+2b₀−1 once each, with the last 2q₀ places of X as ends.*

*Proof.* a = 1: for r = 0, …, l−1 the 2r old ends and the 2r+2 next places of X form two blocks of 2r+1, and the next 2r+1 places of Y start at r². Match either block with them by the shift by r; by §4 these are 2(2r+1) consecutive sums from 2r². Each old end gains two edges, one new path starts, and the 2r+2 new places are the ends. *Example,* l = 2, places of X before the bar, of Y after it: 0|0, 1|0; then 0|2, 1|3, 2|1, 3|2, 4|3, 5|1. Sums 0 to 7. Two paths, with the ends 2, 3, 4, 5. (The orange part of the figure is the case l = 3.)

General a: use a copies; in copy x ∈ 0..a−1 the place i of X becomes ai+x, the place j of Y becomes aj+((−1−2x) mod a). The offsets of the sums are a−1−x for x ≤ d₀ and 2a−1−x for x > d₀: all of d₀, …, d₀+a−1. ∎ Here W(b₀) = b₀+Σ_{z<d₀}(2b₀−z) = q₀²−d₀(d₀−1)/2.

### 6.4 The outer opening up to T

Λ = B₀², a = 1, l = h: b₀ = h² = W(b₀), q₀ = h. Root at P₀ = b₀+h+2 for the moment. Move the last childless node to 10Λm; up to Λm more is allowed. Other sums parent+child are at most about 4Λm, so its sum is at least 4Λm above all others.

**Spans.** *For 1024Λ ≤ τ ≤ 32Λm the spans of the children with coordinate q ≤ τ add to at least 10⁻⁷τ²/Λ.* Let r = ⌊τ/(256Λ)⌋; so 4 ≤ r ≤ m/8. Every node with children has at least two. So has the root: with one child it would have two neighbours and not be principal, with none it would be the whole part, which has at least (m+1)/2 ≥ 2 principal nodes.

* *At least r nodes have children.* Take the first 2r children in the order of their parents. The moved node may be among them; drop it, so at least 2r−1 are left. Their parents have numbers below r. Their own numbers are at most 2r in either kind, so q ≤ (6r+1)Λ ≤ τ. Leave out those of the first kind numbered below 5r/4 and of the second below r/4. More than 2r−1−3r/2 = r/2−1 are left, so at least r/4. Each has span ≥ Λr/2: 2Λ(i−i_parent) > 2Λ·r/4 in the first kind, Λ(2j+1) in the second.
* *Fewer.* The part has at least (m−1)/2 ≥ m/3 ≥ 8r/3 children, and fewer than r of them have children; so more than 1.6r are childless. Those with j ≤ 126r have q ≤ Λ(2r+252r+1) ≤ 256rΛ ≤ τ. Leave out j < r/4 and the moved one: at least r/4 are left, with span Λ(2j+1) ≥ Λr/2.

So the sum is at least (r/4)(Λr/2) = Λr²/8, and r ≥ τ/(512Λ). ∎ *Example:* one node with m leaves: q = Λ(2j+1), all equal to their spans; those up to τ add to about τ²/(4Λ).

Hence the sum L₀ of all spans is at least 10⁻⁴Λm²: τ = 32Λm if m ≥ 32, else the moved node alone gives 7Λm. And L₀ ≤ 12Λm².

**k.** Take the least k ≡ 2 (mod 3) with k(k−1)+C₂(∆) ≥ P₀+L₀. As 0 ≤ C₂(∆) ≤ 3m², the right side minus C₂(∆) is between 4·10⁻⁵u² and 13u². So **c\*u ≤ k ≤ 4u**. The excess is below 6k ≤ 24h+24B₀m. Spend it by moving the last node up by at most Λm, and the rest, at most 24h, by moving everything, the root included. S grows by the same amounts, so (I4) holds (there are no exceptions). Now P₀ ≤ h²+25h+2.

**Starting the stretches.** Let T′ = 32Λm, T = P₀+T′, Q₀ = 3L². For a child with coordinate q put, in coordinates relative to P₀,

> I_j = ((1+j/L)q, (1+(j+½)/L)q), 0 ≤ j ≤ L², as long as it ends before T′.

* *A stretch with at most Q₀ edges:* all its inner nodes in I₀, increasing from the parent's end, and back to q with the last edge.
* *Longer:* from each of its two ends one step into each I_j in turn, then one to a place in the *anchor band* [T, T+Em). So at most L²+2 edges from either end, in all fewer than Q₀. In a connection these start the two continuations; in other stretches the middle is filled in 6.6.
* *The cut connection:* from the root one step to an anchor.

*Example,* L = 2, parent at 0, child at q = 100 (relative to P₀). A stretch of 4 edges: 0, 107, 118, 121, back to 100. A long one: from 0 to 110, 160, 210, 260, 310, then far up; from 100 to 115, 165, 215, 265, 315, then far up. At any height t the picture is crossed at most twice.

*There is room.* Place all principal nodes first, then treat the children by increasing q. When q is treated, at most 3L²q/Λ inner nodes exist, principal places up to (L+2)q number at most (L+2)q/Λ+2, and sums in reach at most (3L²+1)q/Λ+(2L+4)q/Λ+2. A new node has at most two neighbours already placed, and these are g apart, so its two new sums are. A place spoils 2g values, a sum 2g for each neighbour: in all at most 20gL²q/Λ. And I₀ cut into Q₀ parts offers at least q/(7L³) in each, I_j more. Enough, as Λ ≥ 140gL⁵. For anchors: at most 10gL²m are forbidden, Em offered.

**The width before T.** Let t = P₀+τ, 0 ≤ τ ≤ T′. In (I2), 2−deg v = 1−(children of v), so the first two terms give P₀+Σ[(τ−p)₊−(τ−q)₊] over all pairs parent p, child q (relative coordinates): the root's own τ cancels against the τ in t. The straddling edges cost:

* *root to anchor:* at most τ;
* *q > τ:* all nodes of the stretch but the parent are at q or above, so only the first edge can straddle. It costs at most τ−p, and the bracket is exactly that. If q > 2τ the edge reaches beyond 2τ and costs exactly τ−p: such a pair contributes 0;
* *q ≤ τ:* the bracket is q−p. At most two edges straddle, one on the way from either end. If τ ≤ Lq each costs at most 2q/L: a step from I_j to I_{j+1} is at most 1.5q/L long; the first and the last edge of the stretch reach at most 0.5q/L above q ≤ τ; a jump to an anchor starts either above (1+L)q > τ, or within 1.5q/L of T′ ≥ τ. If τ > Lq each costs at most τ.

At most τ/Λ children (and perhaps the moved one) have q ≤ τ, at most τ/(LΛ) have q < τ/L. So the costs for q ≤ τ are at most (4+2)τ²/(LΛ) and a little for the moved node:

> W(t) ≥ P₀−τ+Σ_{q≤τ}(q−p)−10τ²/(LΛ), W(t) ≤ P₀+3τ²/Λ.

For τ ≥ 10⁸Λ the two losses are at most 2·10⁻⁸τ²/Λ, the spans at least 10⁻⁷τ²/Λ: W ≥ P₀+0.8·10⁻⁷τ²/Λ. For smaller τ the losses are below 3·10⁸Λ, far below h². For b₀ ≤ t ≤ P₀, W = t. Hence

> **(W1)** for b₀ ≤ t ≤ T, τ = (t−P₀)₊: 10⁻⁴(h+τ/B₀) ≤ w(t) ≤ 1.1h+2τ/B₀, and w(t) ≥ 0.8h.

### 6.5 The inner opening: start

Λ = E; the spans add to L₁ ≤ 3Em². (If the inner piece is a single leaf, L₁ = 0.) Let a = 1 if k ≤ 128h; otherwise the least a ≡ 1 (mod 4) with a ≥ k/(2h). So d₀ = (a−1)/2 is even and ≤ k/h; if it is not 0 then d₀ ≥ 32.

*Also d₀ ≤ m.* Let d₀ > 0. Then 128h < k ≤ 4h+4B₀m, so B₀m > 31h, and m is huge, as h > B₀². And d₀ ≤ k/(4h)+2 ≤ 3+B₀m/h ≤ 3+m/B₀ < m.

Root at b₀+q₀+r. For j = 1, …, d₀ an exception at b₀+t_j, b₀+t_j+j pays the "sum" j−1; half of them on either list. So the sums 0..d₀−1 that the squares leave out are paid. *Example,* d₀ = 2: an edge of length 1 inside one list and one of length 2 inside the other. Since (1+2d₀)b₀ = q₀², (I4) reads

> q₀²+q₀+d₀+r+2Σt_j = k(k−1)+C₂(∆)−L₁.

Take the largest l for which the left side with r = 0, t_j = 2k is smaller than the right; the difference M₀ is between 1 and a(2q₀+a+1). Then **|q₀/k−1| ≤ θ²/10**, since d₀k, M₀, L₁ and m² are all small against k²; and c\*h/2 ≤ l ≤ 129h. Needed is r+2Σt_j = 4d₀k+M₀. If d₀ = 0, take r = M₀ ≤ 2l+2. Otherwise r ∈ {1, 2} with the parity of M₀, and the t_j have a mean between 2k and 4.1k: mean rule with radius k/20. For spacing g each earlier pair forbids 8g values, in all at most 8gm, far less than k/60. All principal places are then in b₀+q₀+[1, 3.1k] and below b₀+4k, and if d₀ > 0 below b₀+1.3k, so away from the exceptions, which lie in b₀+[1.9k, 4.2k].

Put T = b₀+6k.

### 6.6 Both openings: bands, last gap, final marks

*Bands* [T+jEm, T+(j+1)Em), j ≥ 0; band 0 is the anchor band of the outer opening.

* *Short stretches not finished yet:* between the two anchors (outer; at least L²−4 edges are left) or between the two principal nodes (inner), an inner node at distance j from the nearer end goes into band j. *Example:* five nodes to place go into the bands 1, 2, 3, 2, 1. So at most 2m nodes are in a band, and neighbours are in the same or in neighbouring bands.
* *Continuations:* from each anchor of an incidence, and in the inner opening from the root and from both ends of each exception, one step into each of the bands K, 2K, …, hK, one more into (h+1)K if the colour asks for it, then one step to a final mark on X.

*Why not in small steps:* a continuation must get from height T to F ≈ T+c\*hu in at most about h steps, so that it stays shorter than Dh.

*Room.* Place by increasing band. Let y be a new node in band j, joined to y′ already placed. If y′ is in a band, it is at most K bands lower; an edge with a sum within g of y+y′ then has an end in the bands j−K−2, …, j, or both ends below band 0. If y′ is below band 0, then j is 0, 1 or K, and the same holds. In each band at most 2m nodes of short stretches have at most two edges downwards or within; continuations add at most 3m in each of at most two bands. That makes at most 10(K+4)m+(3L²+4)m edges. With two neighbours, and the places themselves, at most 50g(K+L²)m < Em/2 places are forbidden.

*The end:* F = T+((h+2)K+1)Em+Ju+v, 0 ≤ v < p; v is chosen last. The 2s₀−1 final marks go to places U−λ, 1.3k ≤ λ ≤ 1.6k. Their sums are above all earlier sums, as Ju > k+Em, and below U+V−k. At most 10³gm values of λ are forbidden, and 0.3k ≥ 0.0015B₀m are there. All other prescribed places are below U−2k. So the last 2k−1 places of X are exactly the 2s₀−1 prescribed marks and 2k′ free places.

### 6.7 The hypotheses of Lemma C

**Width from T on.** *For T ≤ t ≤ F (outer) and b₀ ≤ t ≤ F (inner): |W(t)−k(k−1)| ≤ 8J·u·m, so |w(t)/k−1| ≤ θ²/5.* In (I2) the first two terms are S once all principal nodes are below t, as Σ(2−deg v) = 1. In the inner opening some may still be above t, by at most 4k ≤ 16u; this changes the value by at most (2m+1)·16u ≤ 48um. Marks lie above F−k, so they cost at most k each, 8um in all. At most 6m+1 edges straddle t (at most three for each stretch, one for each continuation), and each costs at most (J+12)u: for t ≥ T an edge into an anchor costs at most Em, and all others are at most that long or cost at most half their length. An exception at i, i+j adds 2i+1 to the formula as soon as t ≥ i+j; for smaller t it adds less, by at most 11k, in all at most 44um. Now use (I4); C₂(∆) ≤ 3m². The relative size is below 4·10⁵·J/B₀. ∎

As k−k′ = s₀ ≤ 2m ≤ 400k/B₀, also |k′−w(F)| ≤ θ²w(F), and |q₀−w(b₀)| ≤ θ²w(b₀) by the value of W(b₀): **(H3)** holds.

**Counts.** Let R_X, R_Y be the numbers of prescribed places below t, Z of prescribed sums below 2t. *Then*

> **(C)** |R_X−R_Y|+|Z−R_X−R_Y| ≤ νw(t).

*Example:* a path that climbs through 11, 20, 32, 41, 50, alternately on X and Y, seen at t = 35: R_X = 2, R_Y = 1, sums 31, 52, 73, 91, of which 2 are below 70. So 1+1.

*From T on, and in the inner opening.* Below t the prescribed forest has at most s₀+7m components (each straddling edge adds one), so its edges number R_X+R_Y up to that; Z differs from this number only by straddling edges and exceptions. Take away the principal nodes: at most 5m+1 paths are left, cut by t into at most 12m+1 intervals, in each of which X and Y alternate, but for the exceptions. In all at most 40m ≤ νw, as w ≥ 0.9c\*B₀m. *Before T in the outer opening.* A place below τ or a sum below 2τ comes from a child with q ≤ 2τ: every edge of its stretch but the first has both ends at q or above, and the first has one. So at most 20L²(1+τ/Λ) places and sums take part. Divide by (W1): at most 4·10⁵L²(1/h+1/B₀) ≤ ν.

**(H1).** Prescribed places and sums are g apart; exceptions come in pairs, and their sums are below m, away from 2t. So at most 2+40w/g ≤ ξw are missing within 10w. At t = x_b: b = t−R_X, so (number of z_j < 2t)−2b = 2R_X−Z, at most νw by (C); and y_b differs from t by at most 3νw+3 ≤ ξw. t ≥ 100w: by (W1) before T; then by T ≥ h²+32B₀²m against w ≤ 1.1k ≤ 5u; in the inner opening by b₀ = q₀l. All this holds at F too.

**(H2).** W(t+1)−W(t) = 2+2(Z−R_X−R_Y) up to 2, which is at most 10+2νw in size. So w changes by at most 2ν in a unit step, and by at most 8νw ≤ θ²w/2 over 4w places. Let J₀ = ⌈100/θ⌉. Go on by ⌊(2+35θ)w⌋ free places until at most J₀(2+36θ)w are left; at the start there are more, as the last gap alone has Ju places. Then at least J₀(2+34θ)w are left. Divide them into J₀ steps, equal up to 1. The widths change by less than a share θ/10 meanwhile, so all steps are between (2+30θ)w and (2+40θ)w. *Example:* with steps of 20 to 24 one can reach 1000 exactly: go on by 22 until about 200 are left, then divide evenly.

**(H4).** F−T ≤ c\*hu. *Inner:* F ≤ 132hk+hk, all steps direct: t ≤ 150h·w, at most 75h steps. *Outer:* T ≤ 1.5hu, F ≤ 2hu. The resting steps are those with start 2b₀ ≤ t ≤ u/h (none, if u/h < 2b₀). The direct ones:

| start | number | t/w |
|---|---|---|
| t < 2b₀ = 2h² | ≤ h | ≤ 2.5h |
| u/h < t ≤ T, t ≥ 2b₀ | here w ≥ 4·10⁻⁵t/B₀, so t grows by a factor 1+8·10⁻⁵/B₀ in each step, from u/h to 1.5hu: at most 2·10⁴B₀(2·ln h+1) ≤ h | ≤ 2.5·10⁴B₀ ≤ h |
| T < t ≤ F | ≤ h | ≤ 1000h |

So H = 1000 serves; squares have at most 4·129h edges. *Resting:* P(F) ≤ u/h ≤ ξk′. Up to T: 6P(t)t ≤ 6t² ≤ 6(2.5·10⁴B₀)²w² ≤ ξD₀h·w². After T: 6(u/h)(2hu) = 12u² ≤ ξD₀h·w². Spacing g gives the clause on sums near F.

**Lemma C applies.** The prescribed part and the cover together give both openings. Incidence paths have at most L²+h+4 edges, auxiliary paths with an exception at most 3h.

**Sizes and parity.** n₁+n₂ ≤ 1100hu ≤ 1100γN < N/4. The order of an opening is U+V = 2F+k′+1−s₀−∆ ≡ k+1+∆ (mod 2). In the inner one the marked colour is Y, and ∆ is 1 minus the sum of 2−deg over colour X. Hence n₁+n₂ ≡ 1+Σ_{v of colour X}deg v = 1+N, every edge having one end of colour X. So N+1−n₁−n₂ is even. Raising v from 0 to p−1 in *one* opening changes it through all even steps below 2p, so one v makes it a multiple of 2p. (k, (I4) and all places below the last gap do not depend on v.) *In the figure,* before the pass: n₁+n₂ = 24+21 = 45, and 55−45 = 10 = 2p: one pass. **This proves Lemma O.** ∎

---

## 7. Joining

**How many passes.** N+1−n₁−n₂ = 2pΠ. Each pass adds 2p places to its opening, so Π passes are needed; divide them between the openings as equally as possible. Each gets at least (3N/4)/(4p)−1 ≥ N/(16k)−1. As kh ≤ 4hu ≤ 4γN, that is at least h/(64γ)−1 ≥ 10⁵h. And N ≤ hu/(0.99γ) ≤ 2.03·10⁹·k·h ≤ D·k·h, as u ≤ 200k. So each gets at most N/(8k−4)+1 ≤ Dh/7 passes.

**The meeting.** Let n be the order of the grown outer opening, N+1−n that of the inner. The outer one has used the sums 0, …, n−k−1. The inner one has used the lengths 1, …, N+1−n−k, which are the sums n+k−1, …, N−1. Missing are exactly the 2k−1 = p sums n−k, …, n+k−2. Put the grown outer lists and the reversed grown inner lists end to end. Outer marks: the last p places of X, local i. Inner marks: the next p places of Y, local j. A join i–j has the sum (U−p+i)+(V+j) = n+(i+j−p). Use j = (i+k−1) mod p: this is admissible, so i+j−p runs through −k, …, k−2. **So whatever permutation the marks have undergone, all numbers 0..N and all lengths 1..N are used once.** It remains to make the result our tree.

**Values.** Give each end 2 for each pass of its opening, and each inner end 1 more for its join. The *value* of an incidence or auxiliary path is its number of edges plus what its ends get. All edges outside the pieces are counted once, so all values add to the sum of the lengths of the connections. *Parity:* after its join an inner path stops at an outer mark, on X; so count all paths as ending on X. An incidence path then has the parity of the colour of its attachment; an auxiliary path is even, or odd if it has an exception.

**Packets.** In a connection, outer and inner paths must alternate, from one incidence path to the other. The connection of the inner piece has one incidence in either opening. Each of the others has both in the outer one and gets one inner auxiliary path without exception (there are k−1−d₀ ≥ m of them). With s₀ connections, k−s₀ auxiliary paths are then left in the outer opening and k−1−(s₀−1) in the inner one: equally many. Pair them, outer with inner; combine the d₀ pairs with an exception two by two. These are the *packets:* even value, equally many outer and inner paths, at most 4 paths. A path has at most Dh edges and gets at most 4Dh/7+2, so a packet has value below 7Dh ≤ H′h. The same bound holds for the incidence paths of a connection with the extra path.

*Example:* in the figure the leg with 21 edges is outer–inner–outer; the leg with 15 is outer–inner; there are no packets, as k = 3.

**Distribution.** From the length of each connection (≥ Kh) subtract the values it already has. The rest is even, since the colours are proper, and at least (K−H′)h. All rests add to all packet values. Put connections and packets in a row, and give out the packets greedily: up to each border between two connections, the longest initial part that does not exceed what is needed up to there. At each border an even amount below H′h is missing. So each connection gets packets of value at least (K−2H′)h, hence at least K/H′−2 ≥ M := H′ packets.

**Trading.** At each border transfer the missing amount from the next connection to the one before. Then every connection has exactly its length. Do it in the outer opening: one exchange with trade (Lemma 2) between an end of a path of the one and an end of the other moves two edges. Use up to M exchanges at each border at once. A connection has an outer path in each of its ≥ M packets, so 2M outer ends for its two borders. At most 4⌈H′h/(2M)⌉ ≤ 2h+4 passes are needed.

*How many pairs at once.* Connections have at least Kh edges, so there are at most N/(Kh) ≤ Dk/K of them, and fewer borders:

> pairs at once ≤ M·D·k/K = 20D²k/K = 1.8·10²⁰·k/10¹¹⁵ = **1.8·10⁻⁹⁵k**, allowed are ⌊δp⌋ ≥ **1.99·10⁻⁹⁴k**.

So there is a factor of 11 to spare.

**The last permutation.** All other passes are shifts, but for the last R₀ ≤ 5/δ ≤ h passes of the outer opening. Together 2h+4+R₀ < 10⁵h, so there are enough passes. The last ones bring every outer end to the place where the join meets the inner end that follows or precedes it in its connection. Outer and inner ends are equally many, p each, and every one has exactly one such partner.

So the joins string the paths to connections of the right lengths, between the right principal nodes. **The tree is graceful, and Theorem L follows.** ∎

*By the way:* at most d₀ ≤ k/h edges miss the cut, and none if k ≤ 128h. This is the first half of Folz's Proposition 1.4.

---

## 8. What the page leans on

Two things are shown on other pages of ours: Lemma Q ([contacts_B](contacts_B.md)), and the packets with Lemma 3 of [the reserve](reserve_B.md). I read both proofs where they are used here. Nothing is taken from Folz's text without a proof; the method is his. I have not opened his text myself: what this page says of it rests on the first version and on referee A. Where his paper has limits, this page has: e = 10⁻⁹³ (Lemma Q), powers of θ (§5), and h ≥ h₀ (§6).

*Why our tools for the middle case do not do it.* There the last step keeps a fixed share of N rows in reserve, and most of them lose a fixed share of N against the best possible sum of lengths. But all lengths add to N(N+1)/2, and no numbering reaches more than about N²/2+(m+2)N, since Σ|x−y| ≤ Σdeg(v)·|x_v−N/2|. So the losses may add to (m+3)N only. Leaves give the room there; here there are few.

## 9. My check

**By hand.** Every line above was worked out again. §§5.4, 6.4 and 7 were derived again step by step, and the results then compared with the first version. No step rests on a computation.

**By program** ([folder](../../tools/meet/referee/check_long_stretches_number_B/), `run.sh`, about 4 minutes, one thread), written from the page. What they show is an **Observation**.

| program | what it does | result |
|---|---|---|
| `constants.py` | 67 comparisons between constants, exact fractions, set up anew | all hold |
| `finite.py` | *all* tables of §4; passes for odd v < 60; squares, followed path by path; (I2) with exceptions, (I3); load 1; the mean rule at its limit | all hold; 6 keep lines, one exchange line, one with trade |
| `width.py` | §6.4 on 12 trees (stars, binary, combs, mixed; to 27,647 nodes) with L = 10: W from its definition against both bounds at 300 heights | loss at most 0.67 where 10 is written; upper 0.46 where 3 |
| `layer.py` | §§5.2 to 5.4 on true lists of about 10⁷ places, θ = 1/500: marks moved, merging, counts, total, exchange, range | 2 layers; total 1.04R², where 1±150θ is allowed |
| `join_exceptions.py` | **§7 end to end, with two exceptions** (k = 8), for a tree *given first*: openings by a solver, trades, permutation by Lemma 2, meeting | graceful labellings of three-legged spiders with exactly the legs asked for, e.g. 1995, 1484, 273 (N = 3752) |

*Not tested by any program:* Lemma I as proved, and the bands of §6.6 on a tree. These rest on the written argument.

**The tightest comparisons** by `constants.py`: losses against spans at τ = 10⁸Λ (§6.4; equality with the rounded numbers, the true loss is a little smaller), p₁ (§3.3; 1%), T₀ (§3.5; 2%), L₀ (§6.4; 2%). None of them fixes the size of A.

## 10. What differs from the first version

**Arguments changed: none. Constants changed: none.**

| | where | now |
|---|---|---|
| A1 | §6.2 | the false sentence on "marks counted once more" is gone: the total is 2s₀ over all nodes, minus 2s₀−1 for the marks |
| A2 | §5.1, (H1) | (H1) is asked at b\* too, and used for the sums y+x near 2F |
| A3 | §3.4 | entries that share a coin: one sentence |
| A4 | §3.5 | the three padding rows are counted |
| A5 | §6.4 | 2r−1 children, if the moved node is among the first 2r |
| A6 | §6.5 | d₀ ≤ m shown from m huge |
| B1 | §5, (H2) | \|w′−w\| ≤ θ²w/2 for θ²w. With θ²w the count \|d\| ≤ 3θ²w could fail by a term θ⁴w. §6.7 gives far less than θ²w/2 |
| B2 | §4 | the table is our own; a search shows that the two exchange lines are the only ones |
| B3 | §7 | pairs at once: 1.8·10⁻⁹⁵k. Referee A's 1.8·10⁻⁹⁴k is a slip by a factor of ten, on the safe side. So this is not the tightest comparison; K could be 10¹¹⁴ |
| B4 | §5.4 | private marks are looked for in [1.05w, 2.95w], surely inside the block of new marks |
| B5 | §6.6 | which edges can have a sum near a new one: edges with one end below band 0 and one in a band are now included; the count stands |
| B6 | §6.7 | an exception still above t: the formula is off by at most 11k, not "changes by 2i+1" |
| B7 | §7 | packets: value below 7Dh, with the count behind it |
