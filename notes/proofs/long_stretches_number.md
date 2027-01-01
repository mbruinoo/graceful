# Trees whose stretches are long on average are graceful, with a number (1 Jan 2027 UTC)

*Replaced by [reader B's version](long_stretches_number_B.md), Proved 1 Jan 2027.*

## 1. In ten minutes

> **Theorem L.** *Let a tree have N edges and m stretches. If N ≥ A·m with **A = 10^5610**, the tree is graceful.*

A *stretch* is a bare path between two nodes that are leaves or have three or more neighbours. Only the **average** stretch has to be long; single ones may have length 1. There is no condition on degrees. *Example:* any tree with m edges, one of them replaced by a path of A·m edges.

**Why it matters.** F. Folz proved this with an A that is not stated. It is one of the three cases that together cover all trees. With [the middle case](middle_case_B.md) and [nearly all leaves](../briefs/2027-01-01_few_nonleaves_number.md) it gives one written size for all trees.

**Status.** A complete written argument by one AI writer, **not yet read by a referee**, so it has no status word. No step is machine-only; [programs](../../tools/meet/referee/check_long_stretches_number/) test the finite pieces and the main inequalities between constants (§9).

**Credit.** The plan and the method of §§3 to 7 are those of F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§3 to 8 (read only; nothing run or copied), who builds on Younso, Montgomery and Dumas. Ours: [Lemma Q](contacts_B.md#2-lemma-q), which puts a number in place of his limits; the packets and the rotation as written in [the reserve](reserve_B.md); all constants. Not needed here: his matching property of the edges that miss the cut, and his second choice of scales.

**The plan.** Number an *outer* node "left i" (number i) or "right j" (number N−j). An edge from left i to right j has length N−(i+j), so the *long* lengths are the *small sums* i+j. Start at the middle of 0..N instead and count outwards: an edge from i on one side to j on the other has length i+j+1, so the *short* lengths are also small sums. So two forests can be grown with consecutive sums, one from the ends and one from the middle, and they meet.

| | what is done | § |
|---|---|---|
| 1 | **Matching.** Three nearly full intervals with total sum zero can be split into triples of sum zero | 3 |
| 2 | **Passes.** k paths grow by two edges at each end; three ends can change places, or trade two edges, in four passes | 4 |
| 3 | **Cover.** Around prescribed nodes, all free numbers and sums are used by short paths, layer by layer | 5 |
| 4 | **Two openings.** The branch nodes and the leaves, with the short stretches, are prescribed; the cover fills in the rest | 6 |
| 5 | **Joining.** The short paths are strung together to long stretches of exactly the right lengths | 7 |

**Why our own tools for the middle case do not do it** (tried first). There the last step sets aside a fixed share of N rows (a, x, y, b), most of which lose a fixed share of N against the best possible sum of lengths. But all lengths add to N(N+1)/2, and no numbering reaches more than about N²/2+(m+2)N, since Σ|x−y| ≤ Σ deg(v)·|x_v−N/2|. So the losses may add to (m+3)N only, and a fixed share of N rows is too many once N/m is large. Leaves give the room there; here there are few. Theorems [11](spread_B.md), [12](below_root_B.md), [15](unequal_B.md) ask for *every* stretch to be long, so they do not apply.

## 2. Words and constants

| word | plain meaning | example |
|---|---|---|
| principal node | a node that is a leaf or has ≥ 3 neighbours; at most m+1 | both ends of a stretch |
| list X, list Y; index | the two sides of the cut; place 0, 1, 2, … counted from the ends (outer) or from the middle (inner) | left 3, right 5 |
| sum | i+j for an edge between X and Y | 3+5 = 8 |
| free | not prescribed; x₀ < x₁ < … the free places of X, y_j of Y, z_j the free sums | |
| mark | the end of a path, where it will go on | |
| cover at b | paths on the first b+l free places of X and the first b of Y, using the first 2b free sums once each, all ends (2l marks) on X | §5 |
| connection | a stretch of at least Kh edges; the rest of the tree are the *pieces* | |
| incidence | an end of a connection at a piece | |
| exception | an edge inside one list (it misses the cut) | |
| a₊ | max(a, 0) | |

| constant | value | | constant | value |
|---|---|---|---|---|
| ε (gaps in §3) | 10⁻⁹³ | | g (spacing) | 10⁷⁶⁷ |
| δ (share of pairs in §4) | 10⁻⁹⁴ | | E (bands) | 10⁸⁸⁶ |
| θ (layers) | 10⁻¹⁹¹ | | J (last gap) | 2000/θ |
| ξ = θ⁴; ν = ξ/10 | 10⁻⁷⁶⁴; 10⁻⁷⁶⁵ | | B₀ | 10¹⁰¹⁰ |
| H; D₀ | 1000; 10⁶ | | h₀ | 10²⁸⁰⁰ |
| L | 10⁹ | | γ | 10⁻⁷ |
| D | 3·10⁹ | | **A** | **10⁵⁶¹⁰** ≥ h₀(h₀+B₀)/γ |
| K | 10¹¹⁵ | | c\* | 1/200 |

Each uses only earlier ones, in the order ε, δ, θ, ξ, L, g, K, E, J, B₀, h₀, A; H, D₀, D, γ, c\* are plain numbers. The comparisons between constants that decide are in `constants.py` (50 of them); the small ones are left to the reader of each line.

**The mean rule.** *Wanted: n ≥ 2 whole numbers with a given total nµ, each within R of µ. For each at most B values are forbidden by earlier choices, and for the last two together B more. If R > 3B+2, they exist.* Choose all but two within R/2 of µ, on the side that reduces the running error; so this error stays ≤ R/2. The last two have a mean within R/4 of µ; take them within R/2 of that mean. There are at least R−1 ways and at most 3B are forbidden. ∎

---

## 3. Matching three intervals

> **Lemma I.** *Let n ≥ 10¹⁸⁰⁰, and let X, Y, Z be sets of whole numbers in [−n, n], equally large, each missing at most εn of them, with the sum of all their entries zero. Then they split into rows (x, y, z) with x+y+z = 0.*

**3.1 Packets.** Let c₀ = ⌊n/100⌋, centres (c₀, c₀, −2c₀), K₁ = ⌊n/10⁶⌋. Write a row near the centres as (c₀+Z, c₀−X, −2c₀+X−Z). The three differences (Z, X, X−Z) are those of the three points 0, Z, X, so the packets for leaf windows in [the reserve, §3.1](reserve_B.md) serve, with K₁ for K: for each column i and each |t| ≤ 6K₁ a packet of 6 rows, with the *port* (i, t) among its entries. Proved there: all entries of all packets in one column are different; and if t₁, t₂, t₃ is a row, the three packets (i, tᵢ) can be regrouped so that exactly the three ports come free. All displacements are at most 2018K₁ < 0.0021n. So in packet rows x, y > 0.0078n and |z| > 0.0178n. Each packet is *active* with chance θ₁ = 10⁻⁹, by its own coin. An entry is *available* if it is in no active packet.

**3.2 Weights.** Give each zero-sum row in [−n, n]³ the weight w₀ = max(|x|, |y|, |z|)/(n(n+1)). *Every entry has load 1:* if x = a ≥ 0 is fixed, the y from −a to 0 give a(a+1), and the others give each j = a+1, …, n twice; a(a+1)+2Σj = n(n+1).

Let v give each packet row the weight θ₁. For a column f let U_f be the average over the shifts of the other two entries by u and −u, |u| ≤ K₁. Put w₁ = v−(1−U₁)(1−U₂)(1−U₃)v. The U's commute, and 1−U_f makes all sums over column f zero; so w₁ has the loads of v, namely θ₁ at packet entries. In w₁ the term v cancels; each of the other 7 terms is, at each point, an average over 2K₁+1 points with one value of f, so |w₁| ≤ 7θ₁/(2K₁+1) ≤ 3.7·10⁶θ₁/n. It lives within 2K₁ of packet rows, where w₀ ≥ 0.017/n. So **w = w₀−w₁ ≥ w₀/2, and the load of each entry is exactly its chance to be available.** Also w ≤ 2/n.

**3.3 Designated entries.** *The rule:* given an entry with displacement t from its centre, give the other two displacements ⌈−t/2⌉+s and the rest, |s| ≤ ⌊K₁/100⌋, but so that neither of the two entries is smaller than K₁/1000 in size. There are q = 2⌊K₁/100⌋+1 values s; at least q/2 are allowed. Displacements are at most 1.021n, so the new ones stay below 0.52n: in range. And

> (R) *new displacements are at most |t|/2+K₁/100+2.*

For each entry and each completion by the rule, carve the weight 10⁻¹⁰/n out of w for a copy of this row in which the given entry is *designated*. A row serves at most 3 entries, and w ≥ w₀/2 ≥ 4.9·10⁻¹⁰/n on it, so this fits. Each entry is two objects, "designated" and "rest"; one more choice splits an available entry between them in proportion to the loads. So the chance of each object is its load; for "designated" it is at least p₁ = 0.99·10⁻¹⁸.

**3.4 Selection.** Apply [Lemma Q](contacts_B.md#2-lemma-q) with H = 2n+1, rows of 3 objects, at most 6H objects (C₀ = 6), no pair objects (λ = 1), b = 36 (a test looks at a coin and a split; a coin touches 18 entries), e = 10⁻⁹³. Two objects determine the row, so the pair load is at most 2/n. Its demands are:

* s = e/480, c = (e·s⁸/2400)² > 10⁻¹⁷²⁴, and 2/n ≤ c/b²: true for n ≥ 10¹⁸⁰⁰.
* *"H large":* a tracked sum moves by at most Δ = 36s⁻³ < 10²⁸⁹ for each choice; there are at most H¹² counts; H^(1/6)/Δ ≥ 10⁶ is above 12·ln H plus constants as soon as H ≥ 10¹⁸⁰⁰ (and grows faster). The deviations in all ln(1/s)/s+2 ≤ 10¹⁰⁰ rounds add to less than 10¹⁰⁰·H^(2/3) ≤ eH/100.

*Score:* 1 for each row. *Further counts*, each then within H^(q′−1/3) of its mean (q′ = number of whole numbers chosen): the available objects; for each entry, the completions by the rule whose other two entries are available and designated (mean ≥ (q/2)p₁²), or are ports of active packets (mean ≥ (q/2)θ₁²); rows of ports with both potentials ≤ K₁/3; and for each list of at most 8 forms ±u+const, each with a column, the u in [−K₁/10, K₁/10] for which all these ports are active (mean ≥ θ₁⁸K₁/6).

At least (weight)−eH rows are selected, each with 3 objects, and the mean number of available objects is 3·(weight). So at most 4eH+H^(2/3) available entries are in no selected row; these are *uncovered*.

**3.5 Repair.** Destroy each selected row and each active packet that holds a missing entry. *Terminals* are the entries that must be covered and are not: at most T₀ = 3εn·17+4eH+H^(2/3) ≤ 6·10⁻⁹²n. At every moment, what must be covered = final rows + terminals + intact rows + intact packets. Whole rows are taken out, so the terminals have equal counts in the three columns and total sum zero.

*Basic step* at a terminal with displacement |t| > K₁: complete it by the rule with two entries that are designated on intact selected rows. This row is final. The two rows are different, since each has one designated entry. Open them: their 4 other entries are new terminals, with displacements at most |t|/4+0.016K₁ ≤ 0.27|t|. As 1.03·0.27¹¹ < 0.99·10⁻⁶, eleven rounds lead to |t| ≤ K₁. At most (4/3)·4¹¹T₀ ≤ 6·10⁶T₀ =: T terminals ever appear. *There is a choice:* at least (q/4)p₁² > 4·10⁻⁴⁵n completions pass; each uncovered or opened row spoils at most one for each column, far fewer.

*Last step:* complete each remaining terminal by the rule with two ports of intact active packets; by (R) they are at most K₁. This row is final. Now each column has lent the same number s ≤ T of ports, and the displacement sums of the lent ports form a row, by subtraction. If 0 < s < 3, lend three further rows of ports and put them back at the end.

*Rotation.* [Lemma 3 of the reserve](reserve_B.md) (§5 there; three columns): such a list of s ≥ 3 requests can be freed exactly, with 9s further ports of size ≤ 6K₁, all different, chosen by whole numbers u one after another, each deciding at most 8 ports ±u+const. For each u at least θ₁⁸K₁/12 values have all ports active. Spoiled are at most 8 for each used or requested port or destroyed packet and 64 for coincidences: in all at most 96(s+3)+24εn+64 < 4·10⁻⁸³n, and θ₁⁸K₁/12 > 8·10⁻⁸⁰n. So there is always a choice. Exactly the lent ports come free, and X, Y, Z are covered exactly. ∎

---

## 4. Passes

Let k ≡ 2 (mod 3), p = 2k−1 = 3v, v odd, k ≥ 10¹⁸⁰¹. Suppose a forest uses the places 0..U−1 of X and 0..V−1 of Y and the sums 0, …, U+V−k−1, and its p marks are the last p places of X. **A pass** adds p places to each list: match the old marks with the new places of Y, and these with the new places of X. Number each block of p places from 0. Since U−p+V = (U+V−k)−(k−1), a matching of two blocks uses consecutive sums if its p local sums run through k−1, …, 3(k−1); call it *admissible*. Then a pass uses the next 2p sums, each end gains two edges, and the marks are again the last p places.

*The shift* i → (i+k−1) mod p is admissible: its sums are k−1, k+1, … before the wrap and k, k+2, … after it. The inverse of an admissible matching is admissible.

> **Lemma 2.** *In four passes one can exchange the ends in any at most δp disjoint pairs, all others returning to their places. In each pair one may also give one end two edges more and the other two fewer than the usual eight.*

*Proof.* **The middle two passes.** Cut the 3p places of X (old marks, first, second new block) and the 2p new places of Y into blocks of v, numbered from 0. Put a = (v−1)/2. For each t < v use the place t in every X-block and the place u = (t+a) mod v in every Y-block, and one line of this table; the digits are blocks, alternately of X and Y.

| | from 0 | from 1 | from 2 |
|---|---|---|---|
| keep | 0 2 3 5 6 | 1 0 4 3 7 | 2 1 5 4 8 |
| exchange | 0 1 4 2 7 | 1 3 5 5 6 | 2 0 3 4 8 |
| exchange and trade | 0 2 7 | 1 0 3 1 5 5 6 | 2 3 4 4 8 |

In each line the X-digits are 0..8, the Y-digits 0..5, and the sums of neighbouring digits 1..12, each once. An edge between blocks i, j has local sum (iv+t)+(jv+u)−(k−1) = v(i+j−1)+(t+u−a), as k−1 = v+a; and t+u−a runs through 0..v−1 (it is 2t or 2t−v). So all 4p sums and all new places are used once, and the marks end in blocks 6, 7, 8. (The table is Folz's; `pieces.py` checks it.)

**First and last pass.** The first pass brings the chosen pairs to blocks 0 and 1 at a common t from the middle third of 0..v−1, a different t for each pair; the last is its inverse. Count places from the middle of their block: they lie in [−(k−1), k−1], the targets within 0.9(k−1). For each chosen end at x with target z choose a place y of Y with sign opposite to x, |y| ≤ (k−1)/10. Then x+y and y+z are in range. Avoid used y's and used sums: at most 3 values for each earlier end. Both partial matchings are completed by Lemma I with n = k−1 (rows: place, place, minus the sum): at most 2δp ≤ ε(k−1) entries of each list are gone, and the total stays zero. ∎

**All permutations.** Every permutation is a product of two involutions (on each cycle i → −i, then i → 1−i). Cut each into batches of at most ⌊δp⌋ swaps: **R₀ ≤ 5/δ passes realise any permutation of the marks**, every end gaining 2R₀.

---

## 5. The path cover

Some places of X and Y and some sums are prescribed; x_j, y_j, z_j are the free ones. Put

> W(t) = 2Σ_j[(t−x_j)₊+(t−y_j)₊]−Σ_j(2t−z_j)₊, w(t) = √W(t).

A cover at b with l paths has 2b edges; counting each place once for each of its edges,

> **(I1)** 2Σ_{j<b+l} x_j+2Σ_{j<b} y_j−Σ(marks) = Σ_{j<2b} z_j.

**Hypotheses.** Boundaries b₀ < … < b_last = b\*; t = x_b, F = x_{b\*}, w = w(t), and t′, w′ at the next boundary. All w ≥ 10¹⁸⁰¹.

* (H1) t ≥ 100w; |y_b−t| ≤ ξw; the number of z_j < 2t is 2b±ξw; X and Y each miss at most ξw places within 10w of t, and the sums at most ξw within 10w of 2t.
* (H2) (2+30θ)w ≤ b′−b ≤ (2+40θ)w and |w′−w| ≤ θ²w.
* (H3) At b₀ there is a cover with l = q₀, |q₀−w(b₀)| ≤ θ²w(b₀), its marks the last 2q₀ free places of X, all paths at most Hh long. At b\* the marks are prescribed as the last 2k′ free places, |k′−w(F)| ≤ θ²w(F), and (I1) holds exactly with l = k′.
* (H4) Each step is *direct* or *resting*. At most Hh steps are direct, and they start at t ≤ Hh·w. Let P(t) be the latest start ≤ t of a resting step (0 if none). Then P(F) ≤ ξk′, and 6P(t)·t ≤ ξD₀h·w(t)². If there are resting steps, the sums miss at most k′/100 numbers within 3k′ of F.

> **Lemma C.** *Then there is a cover at b\* with the prescribed marks, and all its paths have at most D·h edges.*

**5.1 Resting.** At the start of a resting step every path with more than D₀h edges *rests*: it keeps its ends but is not continued until the last step. All paths that rest up to t have at most 3P(t) places together. So the number r of resting ends is at most 6P(t)/(D₀h): **r·t ≤ ξw²**, so r ≤ ξw/100, and r ≤ ξk′ at the end.

For each newly resting end u reserve a free place y of Y in F−[0.7, 0.8]k′ and a final mark x in F−[0.5, 0.6]k′; the path will go u, y, x. These places lie in the last layer. The sums u+y and y+x are within 3k′ of F and 2F (u ≤ 2P(F) is small), beyond all sums used so far (2t+w < F/2), and below 2F−k′, so within the first 2b\*. Choose y, then x: of 0.1k′ places at most k′/100+10ξk′ are lost to gaps and used ones. From now on the reserved sums are deleted from the list of free sums. This changes nothing in (I1) at the present boundary. In the final (I1), treat u as an end and leave x, y out: both sides lose u+2y+x.

**5.2 Marks at an intermediate boundary.** Take l = ⌊(1−θ²)w⌋ and try as marks the resting ends and the last 2l−r free places up to rank b+l. Let Δ be the right side of (I1) minus the left. Write every place as t−(t−x), every sum as 2t−(2t−z); the t's cancel, and

> Δ = W(t)−l²+error, |error| ≤ 4lξw+20(ξw+1)²+6rt ≤ 12ξw² .

(The places b, …, b+l−1 would give −l(l−1), the 2l marks −l, if there were no gaps; gaps move a place by at most ξw; near the cutoffs of Y and of the sums at most 3ξw+1 terms of this size are wrong; resting ends and deleted sums change at most 3r terms by at most 2t+3w.) So Δ = (2±0.1)θ²w² > 0. *Move the first a = ⌊θw/2⌋ tried marks back,* by Δ/a on average, which is between 7.6a and 8.7a: by the mean rule with radius 4a and at most a+ξw+2 forbidden values. Their new places are before all other tried marks and above t−(1+7θ)w. Now (I1) holds. *All marks that do not rest are new places of this layer*, since the cover at the boundary before ended below t−(1+29θ)w. The same is true at b\*.

**5.3 Counts in a layer.** Let Q = b′−b, d = l′−l (so |d| ≤ 3θ²w), f = r in the last step, else 0. After 5.1 and 5.2, new places of X: Q+d−f, of which 2l′−r are marks; the other D₂ = Q−2l−d+r−f get two edges. New places of Y: Q−f, two edges each. New sums: 2(Q−f).

If d < 0, *merge* −d disjoint pairs of paths of at most D₀h edges, each pair through a new y in t+[1, 1.2]w, with ends in t+[0.3, 0.5]w. In a direct step at most 6t/(D₀h) ≤ 0.006w ends belong to longer paths, in a resting step none that is not resting. So there are enough, and the sums lie in 2t+[1.3, 1.7]w, inside the layer; only few y are lost.

Left are n = Q−f−(−d)₊ places of Y. Match them twice:

* *first* with X₁ = the old ends left, the D₂ places with two edges, and the first d₊ new marks;
* *second* with X₂ = all new places of X except these d₊ marks.

Both have n entries.

**5.4 Dividing the sums.** Use coordinates relative to t, and 2t for sums. Put the lists in increasing order, ranks i = 0, …, n−1. Up to errors of at most 7θ²w for each entry, X₁ is i−w, Y is i, the sums are i (up to 2n), X₂ is i+w; only in X₁ there are at most a+41θw+d₊ entries with errors up to 43θw (moved marks; the D₂ places and the first new marks, which all lie within 43θw above w). So the first matching needs the smallest n sums plus

> Σ((i−w)+i−i)±2200θ²w² = (1±150θ)R², R := √(w(Q−2w)), √(30θ)·w ≤ R ≤ √(40θ)·w.

Take ⌊R/10⌋ sums lying 5R to 6R below the first sum of the upper half, and exchange them for as many above it, with the mean distance that is wanted: it is between 3.8R and 5.3R above, so the mean rule with radius R applies. Now the first matching has exactly its total, and by (I1) at both boundaries so has the second.

Centre X₁ at 0, Y at ⌊w⌋, X₂ at 2⌊w⌋, the sums at ⌊w⌋ and 3⌊w⌋. All entries lie within n₁ = ⌈w+8R⌉ of their centres, and each list misses at most 16R+3 places of this range. As 17R ≤ 17·√(40θ)·w ≤ εw, **Lemma I gives the first matching.**

Whenever a y now has as partner a new place with two edges or one of the d₊ marks, give this y at once a *private mark* v as second partner: v in t+[1.01w, 2.99w], with v+y among the upper sums outside the 7R exchanged near the border. At least 0.9w marks v qualify; gaps and earlier choices take less than 100θw. This removes at most 42θw rows, so at most 17R places are missing, and **Lemma I gives the second matching.**

**5.5 Result.** An old end goes through its y to a mark (two edges), or to a doubled x, whose first y leads to a private mark (four edges). The d₊ marks start new paths in the same way. No cycle arises. *Lengths:* a merger gives at most 2D₀h+10 edges. Once above D₀h, a path gains at most 8 edges in each direct step, and rests at the next resting step: at most 2D₀h+10+8Hh. At the end restore the resting paths, 4 edges each. All at most 2D₀h+8Hh+20 ≤ D·h. ∎

---

## 6. The two openings

### 6.1 Scales

A path is graceful, so let **m ≥ 3**. N ≥ A·m. Let h be the largest whole number with h(h+B₀m) ≤ γN, and u = h+B₀m. Since h₀(h₀+B₀m) ≤ h₀(h₀+B₀)m ≤ γAm, **h ≥ h₀**; and 0.99γN ≤ hu ≤ γN. From now on "small" means: by `constants.py`, with h ≥ h₀.

*Connections:* all stretches with at least Kh edges. There is one: Kh ≤ KγN/(B₀m) < N/m. They cut the tree into pieces, which form a tree; so at least two pieces are *leaf pieces* (one incidence). Let the leaf piece with fewer principal nodes be the **inner piece**. The other pieces are *outer*; they have at least (m+1)/2 principal nodes. Colour the nodes of the tree properly with the two lists X, Y.

> **Lemma O.** *There is k ≡ 2 (mod 3), c\*u ≤ k ≤ 4u, such that with p = 2k−1:*
> * ***outer opening:*** *a forest with k components on full lists 0..U−1 of X, 0..V−1 of Y, n₁ = U+V, all edges between X and Y, sums 0, …, n₁−k−1 once each;*
> * ***inner opening:*** *the same with n₂, indices from the middle, paying the lengths 1, …, n₂−k once each; d₀ edges lie inside one list, d₀ even, d₀ ≤ k/h;*
> * *the last p places of the list X (outer), Y (inner) are marks, of components as follows. Each piece is in one component of its opening, respecting the colours, with each incidence continued by a path to a mark. All other components are paths with two marks (auxiliary); exactly d₀ of them contain one of the d₀ edges. Incidence and auxiliary paths have at most Dh edges;*
> * *n₁+n₂ ≤ N/4, and N+1−n₁−n₂ is a multiple of 2p.*

**In each opening call the marked list X**; so in the inner one the names are changed. In the inner opening a "sum" is the length minus one: i+j for an edge between the lists, j−1 for an exception between i and i+j.

### 6.2 Prescribed nodes and the total

Prescribed are: all principal nodes, all short stretches, the continuations of the incidences, and in the inner opening d₀ auxiliary paths with an exception each, half of them on either list. Let s₀ be the number of prescribed components (outer: s₀ ≤ m; inner: 1+d₀ ≤ m+1). The cover must supply k′ = k−s₀ more paths.

Prescribed places are at least g apart, also between X and Y, except the two ends of an exception; prescribed sums of edges between the lists are at least g apart.

For a principal node v with place i_v put S = Σ(2−deg v)·i_v, ∆ = Σ_{v on X}(2−deg v). A prescribed component with its marks counted as one more degree has Σ(2−degree) = 2; there are 2s₀−1 marks; so **Σ(2−deg v) = 1**, and since leaves contribute +1 each, |∆| ≤ m+1. On X the degrees of the prescribed nodes, marks counted once more, add to (number of edges)+2s₀−1; so there are ∆+s₀−1 more prescribed places on X than on Y.

Take U = F+k′ and V = F−∆−s₀+1, where F is beyond all prescribed places. Then b\*, the number of free places of X below F, is also the number of free places of Y below V; and U−V = k−1+∆. With C₂(x) = x(x−1)/2,

> **(I3)** C₂(U)+C₂(U−2k+1)+2C₂(V)−C₂(U+V−k) = k(k−1)+C₂(∆).

The left side is what (I1) is off by if every place had two edges and the last 2k−1 places of X were the marks. Correct for the principal nodes and for the exceptions (at i, i+j: paid j−1, not 2i+j): (I1) holds at b\* exactly if

> **(I4)** S+Σ_exceptions(2i+1) = k(k−1)+C₂(∆).

**The width.** With full lists W(t) = t. Each prescribed place i removes 2(t−i)₊, each prescribed sum z adds (2t−z)₊, and for i < j (2t−i−j)₊ = (t−i)₊+(t−j)₊−min((t−i)₊, (j−t)₊). So, exceptions apart,

> **(I2)** W(t) = t−Σ_v(2−deg v)(t−i_v)₊−Σ_{prescribed marks i}(t−i)₊−Σ_{prescribed edges i<j} min((t−i)₊, (j−t)₊).

Only edges that *straddle* t cost anything in the last sum.

### 6.3 Places for the principal nodes

Cut the connection of the inner piece. Each of the two parts is a tree of stretches; root it at the node where the cut connection was attached. In either, deg v = (children)+1, so **S = (place of the root)+Σ(spans)**, the span of a child being its place minus its parent's.

*Coordinates* (relative to the root, unit Λ): number the nodes with children i = 0, 1, … in breadth-first order, those without children j = 1, 2, … by increasing number i_j of the parent. Coordinates 2Λi and Λ(2i_j+2j+1). All are different and at most Λ(2m+1); parents come before children; a child has coordinate ≥ 2Λ. The sums parent+child are different multiples of Λ: even ones increase along the first kind of child, odd ones along the second.

**Squares.** *For a ≡ 1 (mod 4), l ≥ 1, d₀ = (a−1)/2, q₀ = al, b₀ = al²: on the first b₀+q₀ places of X and b₀ of Y there are q₀ paths with at most 4l edges, using the sums d₀, …, d₀+2b₀−1 once each, with the last 2q₀ places of X as ends.* *Proof.* a = 1: for r = 0, …, l−1 the 2r old ends and the 2r+2 next places of X form two blocks of 2r+1, and the next 2r+1 places of Y start at r². Match either block with them by the shift by r; by the argument in §4 these are 2(2r+1) consecutive sums from 2r². Each old end gains two edges, one new path starts, and the new places are the ends. General a: use a copies; in copy x ∈ 0..a−1 the place i of X becomes ai+x, the place j of Y becomes aj+((−1−2x) mod a). The offsets of the sums are a−1−x for x ≤ d₀ and 2a−1−x for x > d₀: all of d₀, …, d₀+a−1. ∎ Here W(b₀) = q₀²−d₀(d₀−1)/2.

### 6.4 The outer opening up to T

Λ = B₀², a = 1, l = h: b₀ = h² = W(b₀), q₀ = h. Root at P₀ = b₀+h+2 for the moment. Move the last childless node to 10Λm; up to Λm more is allowed. Its sum is then at least 4Λm above all others.

**Spans.** *For 1024Λ ≤ τ ≤ 32Λm the spans of the children with coordinate q ≤ τ add to at least 10⁻⁷τ²/Λ.* Let r = ⌊τ/(256Λ)⌋ ≤ m/8. Every node with children has at least two (the root too: if it had only the cut connection, it would be the whole part, too few nodes).

* *At least r nodes have children.* Take the first 2r children in the order of their parents, without the moved node. Their numbers are at most 2r in either kind, so q ≤ (6r+1)Λ ≤ τ. Leave out those of the first kind numbered below 5r/4 and of the second below r/4. At least r/2−1 ≥ r/4 are left, each with span ≥ Λr/2.
* *Fewer.* There are at least m/3 ≥ 8r/3 children, so more than 1.6r childless nodes; those with j ≤ 126r have q ≤ 256rΛ ≤ τ. Leave out j < r/4 and the moved one: at least r/4 are left, with span ≥ Λr/2.

So the sum is at least Λr²/8, and r ≥ τ/(512Λ). ∎

Hence the sum L₀ of all spans is at least 10⁻⁴Λm² (τ = 32Λm if m ≥ 32; else the moved node alone gives 7Λm) and at most 12Λm².

**k.** Take the least k ≡ 2 (mod 3) with k(k−1)+C₂(∆) ≥ P₀+L₀. As 0 ≤ C₂(∆) ≤ 3m², the right side minus C₂(∆) is between 4·10⁻⁵u² and 13u². So **c\*u ≤ k ≤ 4u**. The excess is below 6k ≤ 24h+24B₀m. Spend it by moving the last node up by at most Λm, and the rest, at most 24h, by moving everything. S grows by the same amounts, so (I4) holds (there are no exceptions). P₀ ≤ h²+25h+2.

**Starting the stretches.** Let T′ = 32Λm, T = P₀+T′, Q₀ = 3L², and for a child with coordinate q, coordinates relative to P₀,

> I_j = ((1+j/L)q, (1+(j+½)/L)q), 0 ≤ j ≤ L², as long as it ends before T′.

* *A stretch with at most Q₀ edges:* all its inner nodes in I₀, increasing from the parent's end, and back to q with the last edge.
* *Longer:* from each of its two ends one step into each I_j in turn, then one to a place in the *anchor band* [T, T+Em). So L²+2 edges at most from either end. In a connection these start the two continuations; in other stretches the middle is filled in 6.6.
* The cut connection: from the root one step to an anchor.

*There is room.* Treat the children by increasing q. At that time at most 3L²q/Λ inner nodes exist, principal places up to (L+2)q number at most (L+2)q/Λ+2, and sums in reach at most (3L²+1)q/Λ+(2L+4)q/Λ+2. A new node has at most two neighbours already placed, and these are g apart, so its two new sums are. In all at most 20gL²q/Λ places are forbidden; I₀ cut into Q₀ parts offers at least q/(7L³) each. Enough, as Λ ≥ 140gL⁵. For anchors: at most 10gL²m forbidden, Em offered.

**The width before T.** Let t = P₀+τ, 0 ≤ τ ≤ T′. In (I2) the first two terms give P₀+Σ[(τ−p)₊−(τ−q)₊] over all pairs parent p, child q. The costs:

* root to anchor: at most τ;
* q > τ: only the first edge from the parent can straddle; it costs at most τ−p, which its bracket pays. If q > 2τ it costs exactly that;
* q ≤ τ: bracket q−p. At most two edges straddle. Each costs at most 2q/L if τ ≤ Lq (steps are at most 1.5q/L long; and a jump to an anchor starts within 1.5q/L of T′ or above Lq). If τ > Lq it costs at most τ.

At most τ/Λ children (and the moved one) have q ≤ τ, at most τ/(LΛ) have q < τ/L. So

> W(t) ≥ P₀−τ+Σ_{q≤τ}(q−p)−10τ²/(LΛ), W(t) ≤ P₀+3τ²/Λ.

For τ ≥ 10⁸Λ the spans outweigh both losses: W ≥ P₀+0.8·10⁻⁷τ²/Λ. For smaller τ the losses are below 3·10⁸Λ, far below h². For b₀ ≤ t ≤ P₀, W = t. Hence

> **(W1)** for b₀ ≤ t ≤ T, τ = (t−P₀)₊: 10⁻⁴(h+τ/B₀) ≤ w(t) ≤ 1.1h+2τ/B₀, and w(t) ≥ 0.8h.

### 6.5 The inner opening: start

Λ = E; the spans add to L₁ ≤ 3Em². Let a = 1 if k ≤ 128h; otherwise the least a ≡ 1 (mod 4) with a ≥ k/(2h). So d₀ = (a−1)/2 is even and ≤ k/h; if it is not 0 then d₀ ≥ 32, and d₀ ≤ m, as h ≥ 5B₀. Root at b₀+q₀+r. For j = 1, …, d₀ an exception at b₀+t_j, b₀+t_j+j pays the "sum" j−1; half of them on either list. So the sums 0..d₀−1 that the squares leave out are paid. Since (1+2d₀)b₀ = q₀², (I4) reads

> q₀²+q₀+d₀+r+2Σt_j = k(k−1)+C₂(∆)−L₁.

Take the largest l for which the left side with r = 0, t_j = 2k is smaller; the difference M₀ is between 1 and a(2q₀+a+1). Then **|q₀/k−1| ≤ θ²/10**, since d₀k, M₀, L₁ and m² are all small against k²; and c\*h/2 ≤ l ≤ 129h. Needed is r+2Σt_j = 4d₀k+M₀. If d₀ = 0, r = M₀ ≤ 2l+2. Otherwise r ∈ {1, 2} with the parity of M₀, and the t_j have a mean between 2k and 4.1k: mean rule, radius k/20; for g apart each earlier pair forbids 8g values, in all at most 8gm, far less than k/60. All principal places are then in b₀+q₀+[1, 3.1k] and below b₀+4k, and if d₀ > 0 below b₀+1.3k, so away from the exceptions.

Put T = b₀+6k.

### 6.6 Both openings: bands, last gap, final marks

*Bands* [T+jEm, T+(j+1)Em), j ≥ 0; band 0 is the anchor band of the outer opening. K as in §2.

* *Short stretches not finished yet:* between the two anchors (outer; at least L²−4 edges are left) or between the two principal nodes (inner), an inner node at distance j from the nearer end goes into band j. So at most 2m nodes in a band, and neighbours are in the same or in neighbouring bands.
* *Continuations:* from each anchor of an incidence, and in the inner opening from the root and from both ends of each exception, one step into each of the bands K, 2K, …, hK, one more into (h+1)K if the colour asks for it, then one step to a final mark on X.

*Room.* Place by increasing band. An edge whose sum could come within g of a new one has both ends within K+3 bands below, or was made before T; that is at most 10(K+4)m+(3L²+4)m edges. With two neighbours and the places themselves at most 50g(K+L²)m < Em/2 places are forbidden.

*The end:* F = T+((h+2)K+1)Em+Ju+v, 0 ≤ v < p; v is chosen last. The 2s₀−1 final marks go to places U−λ, 1.3k ≤ λ ≤ 1.6k. Their sums are above all earlier sums, as Ju > k+Em, and below U+V−k. At most 10³gm values of λ are forbidden, 0.3k ≥ 0.0015B₀m are there. All other prescribed places are below U−2k. So the last 2k−1 places of X are exactly the 2s₀−1 prescribed marks and 2k′ free places.

### 6.7 The hypotheses of Lemma C

**Width from T on.** *For T ≤ t ≤ F (outer) and b₀ ≤ t ≤ F (inner): |W(t)−k(k−1)| ≤ 8J·u·m, so |w(t)/k−1| ≤ θ²/5.* In (I2) the first two terms are S, up to 48um in the inner opening while principal nodes are still above t. Marks cost at most 8um. At most 6m+1 edges straddle t (three for each stretch, one for each continuation), each costs at most (J+12)u: an edge into an anchor costs at most Em for t ≥ T, the others are at most that long. An exception changes the formula by 2i+1, up to 11k. Now use (I4). The relative size is below 4·10⁵·J/B₀. ∎ As k−k′ = s₀ ≤ 2m ≤ 400k/B₀, also |k′−w(F)| ≤ θ²w(F), and |q₀−w(b₀)| ≤ θ²w(b₀): (H3).

**Counts.** Let R_X, R_Y be the numbers of prescribed places below t, Z of prescribed sums below 2t. *Then*

> **(C)** |R_X−R_Y|+|Z−R_X−R_Y| ≤ νw(t).

*From T on, and in the inner opening:* below t the prescribed forest has at most s₀+7m components, so its edges number R_X+R_Y up to that; Z differs from this number only by straddling edges and exceptions. Take away the principal nodes: at most 5m+1 paths are left, cut by t into at most 12m+1 intervals, in each of which X and Y alternate. In all at most 40m ≤ νw, as w ≥ 0.9c\*B₀m. *Before T in the outer opening:* only children with q ≤ 2τ, or anchors when τ > T′/2, take part: at most 20L²(1+τ/Λ) places and sums. Divide by (W1): at most 4·10⁵L²(1/h+1/B₀) ≤ ν.

**(H1).** Prescribed places and sums are g apart; exceptions come in pairs, and their sums are below m, away from 2t. So at most 2+40w/g ≤ ξw are missing within 10w. At t = x_b: b = t−R_X, so (number of z_j < 2t)−2b = 2R_X−Z, at most νw by (C); and y_b differs from t by at most 3νw+3. t ≥ 100w: by (W1) before T; then by T ≥ h²+32B₀²m against w ≤ 1.1k ≤ 5u; in the inner opening by b₀ = q₀l.

**(H2).** W(t+1)−W(t) is at most 10+2νw in size, so w changes by at most 2ν in a unit step, by at most 8νw over 4w places. Let J₀ = ⌈100/θ⌉. Go on by ⌊(2+35θ)w⌋ free places until at most J₀(2+36θ)w are left; at the start there are more, as the last gap alone has Ju. Then at least J₀(2+34θ)w are left. Divide them into J₀ steps, equal up to 1. The widths change by less than θ/10 meanwhile.

**(H4).** F−T ≤ c\*hu. *Inner:* F ≤ 132hk+hk, all steps direct: t ≤ 150h·w, at most 75h steps. *Outer:* T ≤ 1.5hu, F ≤ 2hu. The resting steps are those with start 2b₀ ≤ t ≤ u/h. The direct ones:

| start | number | t/w |
|---|---|---|
| t < 2b₀ = 2h² | ≤ h | ≤ 2.5h |
| u/h < t ≤ T, t ≥ 2b₀ | here w ≥ 4·10⁻⁵t/B₀, so t grows by a factor 1+8·10⁻⁵/B₀ in each step, from u/h to 1.5hu: at most 2·10⁴B₀(2·ln h+1) ≤ h | ≤ 2.5·10⁴B₀ ≤ h |
| T < t ≤ F | ≤ h | ≤ 1000h |

So H = 1000 serves; squares have at most 4·129h edges. *Resting:* P(F) ≤ u/h ≤ ξk′. Up to T: 6P(t)t ≤ 6t² ≤ 6(2.5·10⁴B₀)²w² ≤ ξD₀h·w². After T: 6(u/h)(2hu) = 12u² ≤ ξD₀h·w². Spacing g gives the clause on sums near F.

**Lemma C applies.** The prescribed part and the cover together give both openings. Incidence paths have at most L²+h+4 edges, auxiliary paths with an exception at most 3h.

**Sizes and parity.** n₁+n₂ ≤ 1100hu ≤ 1100γN < N/4. The order of an opening is 2F+k′+1−s₀−∆ ≡ k+1+∆ (mod 2). Inner: Σ(2−deg) = 1 over its principal nodes, so the ∆ for its marked colour Y is 1 minus the sum over colour X. Hence n₁+n₂ ≡ 1+Σ_{v of colour X}deg v = 1+N, every edge having one end of colour X. So N+1−n₁−n₂ is even, and raising v from 0 to p−1 in *one* opening changes it through all even steps below 2p. One v makes it a multiple of 2p. (k, (I4) and all places below the last gap do not depend on v.) **This proves Lemma O.** ∎

---

## 7. Joining

Divide the Π = (N+1−n₁−n₂)/(2p) passes between the openings as equally as possible. kh ≤ 4hu ≤ 4γN, so each opening gets at least N/(16k)−1 ≥ 10⁵h passes. And N ≤ hu/(0.99γ) ≤ D·k·h.

**The meeting.** Put the grown outer lists and the reversed grown inner lists end to end; together they have N+1 places. Let n be the order of the outer one. Missing are exactly the sums n−k, …, n+k−2. Outer marks: the last p places of X, local i; inner marks: the next p places of Y, local j. A join i–j has the sum n+(i+j−p). Use j = (i+k−1) mod p: admissible, so i+j−p runs through −k, …, k−2. **So whatever permutation the marks have undergone, all numbers 0..N and all lengths 1..N are used once.** It remains to make the result our tree.

**Values.** Give each end 2 for each pass of its opening, and each inner end 1 more for its join. The *value* of an incidence or auxiliary path is its number of edges plus what its ends get. All values add to the sum of the lengths of the connections, since the whole graph has N edges. Parity: count colours, the mark's side taken as X after the join. An incidence path has the parity of the colour of its attachment; an auxiliary path is even, or odd if it has an exception.

**Packets.** In a connection, outer and inner paths must alternate, from one incidence path to the other. One connection has one incidence in either opening; the others have both in the outer one and get one inner auxiliary path without exception each (there are k−1−d₀ ≥ m of them). Now equally many auxiliary paths are left in both openings. Pair them, outer with inner; combine the d₀ pairs with an exception two by two. *Packets:* even value, equally many outer and inner paths, at most 4 paths, so at most 12Dh+8 ≤ H′h with **H′ = 20D**. The same bound holds for the two incidence paths of a connection with its extra path.

**Distribution.** From the length of each connection (≥ Kh) subtract the values it already has; the rest is even, since the colours are proper. Put connections and packets in a row, and give out the packets greedily: up to each border between two connections, the longest initial part that does not exceed what is needed up to there. At each border an even amount below H′h is missing. So each connection gets at least (K−2H′)h, hence at least M = H′ packets.

**Trading.** At each border transfer the missing amount from the next connection to the one before: then every connection has exactly its length. Do it in the outer opening: one exchange with trade (Lemma 2) between an end of a path of the one and an end of the other moves two edges. Use M exchanges at each border at once; a connection has an outer path in each of its ≥ M packets, so 2M outer ends for its two borders. There are at most N/(Kh) ≤ Dk/K connections, so at most MDk/K ≤ δp pairs at once: allowed. At most 4⌈H′h/(2M)⌉ ≤ 2h+4 passes are needed. All other passes are shifts, but for the last R₀ ≤ 5/δ ≤ h passes of the outer opening. These bring every outer end to the place where the join meets the inner end that follows or precedes it in its connection.

So the joins string the paths to connections of the right lengths, between the right principal nodes. **The tree is graceful, and Theorem L is proved,** up to a reader's check. ∎

*By the way:* at most d₀ ≤ k/h edges miss the cut, and none if k ≤ 128h. That is the first half of Folz's Proposition 1.4; k/h is at most a constant times m²/N when k > 128h.

---

## 8. Result, and what is still taken from the paper

**A = 10^5610.** What makes it large: Lemma Q asks for n ≥ 10¹⁸⁰⁰ in §3 (exponents 2K+2 = 8, then squared). θ must be of the size ε², and ξ = θ⁴; then h₀ ≥ 4000B₀²/ξ ≈ 10²⁷⁸⁸, and A ≈ h₀²/γ. No exponential occurs. I did not try to make A small.

| his place | here | difference |
|---|---|---|
| §2, Lemma 2.1 | [Lemma Q](contacts_B.md) | error e = 10⁻⁹³ for o(H) |
| §§3, 4, intervals | §3 | packets and rotation from [the reserve](reserve_B.md); fixed errors |
| §5 | §6.1 | one B₀; h₀ for h → ∞; paths left out |
| §6 | §5 | each o(·) a power of θ |
| §7 | §6 | every implied constant written; k ≤ 4u |
| §8 | §§4, 7 | balance of the exceptions not needed |

**Still taken from that paper without a proof of ours: nothing.** The method is his, and the table in §4 is his. From our own pages: Lemma Q (Proved); §3.1 and Lemma 3 of the reserve (Proved).

*One slip in his text, harmless:* in his §7.1 the width after several squares is given as ab₀−d₀²; I find ab₀−d₀(d₀−1)/2. Only the leading term is used.

## 9. My check

By hand: every line above, and every error term of his §§4 to 8 redone with a number. **Programs** ([folder](../../tools/meet/referee/check_long_stretches_number/), `run.sh`, about 10 seconds); what they show is an **Observation**.

| program | what it does | result |
|---|---|---|
| `constants.py` | 50 inequalities between constants, in exact fractions, tree quantities at their worst | all hold |
| `pieces.py` | load 1 in §3.2; packets and spread weights for small K₁; squares, one and several, with W(b₀); the table of §4 for odd v < 40 with random lines; (I2) on 400 random forests, (I3) on 2000 cases; coordinates, sums and spans of §6.3, 6.4 on 120 trees | all hold; spans at least 2.5·10⁻⁴τ²/Λ where 10⁻⁷ is used |
| `cover.py` | one layer of §5 with toy widths 10 to 27: marks moved back, both matchings found by a solver, every end followed | 8 layers built; gains 2 or 4 |

*Not tested:* Lemma I as proved, the two openings on one tree, the joining. No graceful labelling was made.

**Where a referee should press:** (1) §5.4, the error 2200θ²w² and the 17R; (2) §6.4, the cost of straddling edges for q ≤ τ, and the count of children; (3) §6.7, (C) before T; (4) (H4), the number of direct steps between u/h and T; (5) §3.4, whether all demands of Lemma Q are met by H ≥ 10¹⁸⁰⁰.
