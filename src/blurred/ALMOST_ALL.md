# Almost every tree is graceful

[Brief](../../notes/briefs/2026-12-31_almost_every_tree.md) · 31 Dec 2026 · **status: complete argument, unrefereed; one step is a table checked by computer**

## 0. What was found

**Theorem 1 (unrefereed).** For every δ > 0 there are c₁ > 0 and n₀ such that every tree on n ≥ n₀ nodes with these properties is graceful:

1. two neighbouring nodes u, v, with at least 5 leaves at u and at least 6 leaves at v;
2. at least δn nodes with exactly 13 neighbours, 12 of them leaves;
3. at least δn nodes with exactly two neighbours, one of them a leaf;
4. at least (1/3+δ)n leaves;
5. every node has at most n^(c₁) neighbours.

**Theorem 2 (unrefereed).** Of the n^(n−2) labelled trees on n nodes, the share that is graceful tends to 1 as n → ∞.

(4) is where 1/3 < 1/e = 0.3679… is used: a random tree has about n/e leaves. The conjecture itself stays open: nothing is said about the other trees, and n₀ is not computed (it is astronomically large; property 2 alone has a share of about 10^(−14) in a random tree).

![the law: how often each pair of numbers gets an edge near the ends, and the share of leaves](../../figures/almost_law.png)

*The law behind the front (Lemma 1). Left: which pairs of numbers get an edge, near the two ends. Right: the share of the free numbers that goes to waiting leaves: few leaves at the free numbers next to the front, about 1/3 further in.* ([Script](../figs/almost_law.py).) *A real tree with a front, and its linear diagram: [the 61-node picture](../../figures/no_stars.png).*

**How it goes.** (a) Small stars supply exactly the longest lengths ([front, Theorem 1](../../notes/proofs/no_stars_front_B_31dec.md)). (b) A law on whole numbers tells how often each pair of free numbers should be an edge: §2. (c) The rest of the tree is placed at random by that law, piece by piece, as in the [two-star proof](../../notes/proofs/two_stars_B_31dec.md): §3. (d) The waiting leaves are placed exactly, by prepared switches: §4.

**Method and credit.** Random placing that keeps what is left even: [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577). Matchings and absorption: as credited in [`SWITCHES.md`](SWITCHES.md).

## 0.1 Words

| handle | plain meaning | example |
|---|---|---|
| base | [the two-star proof](../../notes/proofs/two_stars_B_31dec.md); "base §6" is its section 6 | |
| front | u, v with 5+6 leaves, 3^K−1 stars, (3^K−1)/2 single edges, numbered as in the front theorem | coloured nodes in the 61-node picture |
| unit U | 3^(K−1); cell i at the low end = numbers [iU, (i+1)U), at the high end mirrored | front stars' leaves at the low end fill cells 17–27, 30 |
| low x, high y, place | the number x; the number N−y; place = N − length = x+y | |
| hook | a node of the front that is joined to the rest of the tree: a star centre, or the node q of a path p–q–(leaf) | |
| hook place | a star centre's number, or a single edge of the front with either end | |
| waiting leaf, slot | as in SWITCHES | |
| inner node | every node of the tree that is not in the front and not a waiting leaf | |
| J(x→y) | expected number of waiting leaves on y whose neighbour is on x | |

## 1. The parts of the tree

N = n−1. "Constant" means depending on δ only. Constants are chosen in the order ε (small), η ≤ ε³ (smaller), then n large. K is such that εn/3 < 3^K ≤ εn, with 20ε < δ/10; U = 3^(K−1).

* **Front:** u, v and 11 of their leaves; 3^K−1 stars from property 2; (3^K−1)/2 pairs from property 3 (q and its leaf). u, v and their neighbours are not used for the stars and pairs. No two hooks are neighbours (otherwise the tree has at most 26 nodes). Free numbers: those not used by the front. **Which** star takes which star place is decided later, at random; the set of numbers and lengths of the front is fixed now. At the high end the front uses exactly [0, 21U) up to O(1) numbers; at the low end the cells 4, 15, 17–27, 30 and, below cell 11, what the lower levels use. The free part of the low numbers below 11U is the **thin set** 𝒫; it has 3U+O(1) elements. Lengths of place < 36U are used, and every other place in [36U, 39U).
* h₀ = 3(3^K−1)/2 hooks; m_L = ⌈(free numbers)/3⌉; m = (free numbers) − m_L. *Count:* the number of free lengths is h₀ + m + m_L (each hook has one edge to the rest, each node outside the front has one edge towards u; the edge uv is in the front).
* **Spare hooks.** Fix c₂ > 0 small (§3), β = n^(−c₂). A share β of the hook places is kept open during the placing. The same number of stars and pairs, and n^(1−c₂/2) more of each, are set aside completely ("spare").
* **Waiting leaves:** m_L leaves outside the front and the spares, not at u or v. By (4) there are enough. The inner nodes then number m+O(n^(1−c₂/3)). They form, with u and v, a connected tree, since hooks and waiting leaves are leaves of what is left when the front leaves are deleted.

## 2. The law

### 2.1 What is wanted

**Lemma 2 (law).** *For large n there are a function c on the free numbers, a symmetric J_I(x, y) ≥ 0 and a J(x→y) ≥ 0 on pairs of different free numbers, and for every free x a probability law α(x, ·) on hook places of each kind (star, single edge), such that, with ρ = m_L/m and a constant κ₀ > 0:*

* *(L1) Σ_x c(x) = m, Σ_y J_I(x, y) = 2c(x), Σ_y J(x→y) = ρc(x), Σ_x J(x→y) = 1−c(y); and every hook place of a kind has the same Σ_x c(x)α(x, ·).*
* *(L2) For every free length ℓ: I(ℓ) + H(ℓ) + J(ℓ) = 1, where I(ℓ), J(ℓ) are the sums of J_I over unordered and of J over ordered pairs at distance ℓ, and H(ℓ) is the expected number of hook edges of length ℓ when each hook's neighbour has law c/m and the hook then follows α. For used lengths all three are 0.*
* *(L3) κ₀ ≤ c ≤ 1−κ₀, J(ℓ) ≥ κ₀ for free ℓ; J_I, J ≤ 1/(κ₀n); α ≤ 1/(κ₀n). Where J(x→y) is not 0 it is at least κ₀/n.*
* *(L4) J(x→y) ≥ κ₀/n for all free x ≠ y with |x−y| ≤ N/2, and also for x, y in cells i, j at opposite ends with |i−j| ≤ 35 and |x−y| a free length. So each free number, and each free length, is in at least κ₀n such pairs of each possible parity type.*

(L1) says: inner nodes have law c/m, leaves fill what inner nodes leave; and if a parent has law c/m and its child is drawn with probability J_I(x, y)/2c(x), the child has law c/m again.

### 2.2 The table (Lemma 1, computer-assisted)

Take the unit as 1 and densities in place of sums. *One total density.* Let F be the density of all edges J_I+J, and D(x) the total of F at the number x. From (L1), with λ = 1/3 the share of waiting leaves, ρ = λ/(1−λ): D = 2c + ρc + 1 − c, so

> c = (1−λ)(D−1) = ⅔(D−1). So D is free between 1 and 2.5.

Split F into three parts: F_I, F₁ (low parent, high leaf), F₂ (high parent, low leaf). Then (L1) becomes: F₁ has total λ(D−1) at a low number and 1−⅔(D−1) at a high number; F₂ the other way round. *Then F_I has total 2c automatically.*

**Lemma 1.** *There are F_I, F₁, F₂ with these totals, with total density 1 on every place > 39, ½ on places in (36, 39), and nothing below 36, on the free numbers behind the front; D between 1.3 and 2.45; each part at least 0.0008 on all free pairs of cells with |i−j| ≤ 35 (place > 36), and ≤ 1; for places above 120 the law depends only on the pair of triangles and i−j, with D = 2 and the part F centred (Σ(i−j)F = 0).*

*Form.* A cell pair (i, j), with x = i+a, y = j+b, is cut into the triangles a+b < 1 and a+b ≥ 1. Each part is constant on each triangle. For the thin set (measure 3) the parts are functions ψ(place), constant on place cells. Then:

* *places:* at place s+r the full cells give r·Σ(first triangles, i+j = s) + (1−r)·Σ(second triangles, i+j = s−1), and the thin set gives 3ψ(s). So the place total is exactly constant if both sums are β−3ψ(s);
* *totals at a number* are linear in a (or b) inside a cell. So they need only be right at the two ends of the cell. The thin set adds a function g(y) whose average over a cell is an exact rational number; its oscillation e(y) inside the cell has average 0 and is spread evenly over the free low cells i with |i−j| ≤ 35.

So Lemma 1 is a finite system of linear equations and inequalities. The [linear program](almost_law.py) gives a [table](almost_law.json) of 15,000 whole numbers (unit 1/3,000,000), which satisfies the equations up to 5·10^(−6). A [second program](almost_law_check.py), sharing no code, checks this with whole numbers and fractions only ([output](almost_law_check.out)).

*From nearly to exactly.* First multiply F on each place by the right factor (1+O(3·10^(−6))): places are exact. The totals of F₁ and F₂ are then repaired as follows.

**Repair.** Let F₁ have the residuals a(x) at parents and b(y) at leaves (wanted minus present), with equal totals. Call cells i, j partners if they are free, |i−j| ≤ 35, i+j ≥ 39. By the check, any two consecutive free cells of one end have at least 19 common partners. (i) Add a(x), spread evenly over the partner cells of x. (ii) Now only leaf residuals are left; subtract from b its average on each cell, and add the difference spread evenly over the partners. (iii) Now b is constant on each cell. Move the surplus along the chain of cells: to move an amount Φ from leaf cell j to the next one, subtract Φ and add Φ on these two cells, spread evenly over their common partners. That changes no parent total. The amount moved past a cell is the sum of the residuals before it, the **flux**. (Residuals of the thin set are first spread over the places 50 to 81, where ψ also has the margin.)
Every density changes by at most 4·(sum of all residuals)/19 + the part of e(y). The check bounds this by 0.62 of the margin 0.00215, for F₁ and F₂ together, so also for F_I = F−F₁−F₂. ∎

*Why it is not done by hand.* The table is a solution with room to spare, not a formula. A hand-made one with ten or so pieces probably exists; I did not find it.

*The flux of the far strip.* Far from the ends F₁ and F₂ each carry a flux of exactly 4.5: near each end, what is left of the tree has 4.5 U more parents' ends than leaves' room, because the front has 4.5 U = h₀ hooks, each a missing edge. The hook edges, which use lengths further in, take this flux up again (2.4).

### 2.3 Hook edges and wide edges

*Hooks.* Star hooks: α(x, ·) = with probability q(x) a uniform low star place, otherwise a uniform high one. Single edges: a uniform edge, its low end with probability q(x), otherwise its high end. q = 1 for x ≤ 0.49N, 0 for x ≥ 0.51N, and a constant between, chosen so that Σc·q = m/2 (possible: c is ⅔+O(ε) in the bulk, so Σc below 0.49N is less than m/2, and below 0.51N more). There are as many low as high star places, so (L1) holds for hooks. Hook edges have length ≤ 0.52N (all free), and H(ℓ) ≤ Cε, since for each hook place and length there are at most two x.

*Wide edges.* W(x→y) = η/n for all free x ≠ y with |x−y| ≤ 0.52N. W(ℓ) ≤ 2η.

*c and H depend on each other.* Given c, we get q, H, and by 2.4 a new c. Take the convex set of all c with Σc = m, κ₀ ≤ c ≤ 1−κ₀, and |c−⅔| ≤ C(ε+10^(−4)) at places above 120U. For every c in it q exists and H ≤ Cε, so the new c is in the set again (2.4). The map is continuous, so it has a fixed point (Brouwer). Use that one.

### 2.4 The law on whole numbers

*F.* Let Ψ(x, y) be the table's F divided by U, on pairs of free numbers at opposite ends (cells as in 2.2; doubled on the free places between 36U and 39U), continued by the periodic law through the whole tree: for x < y it is a function of x+y−N. (Across the middle this makes sense for every pair x < y.) For each free length put

> F(x, y) = Ψ(x, y)·(1−H(ℓ)−W(ℓ))/Σ_{pairs at distance ℓ}Ψ.

So F+H+W is exactly 1 on every free length. The denominator is 1+O(1/U)+O(3·10^(−6)), by 2.2 with sums for integrals. (The free numbers in the thin set are intervals of 3^k consecutive numbers, 3^k ≤ U, so half of them have each parity up to O(log n); and in every pair of cells at least one cell is completely free.)

*c.* Let D(x) = Σ_y (F(x, y) + W(x→y) + W(y→x)) and c = (D−1)/(1+ρ). Then ΣD = 2(m+m_L), by the count in §1, so Σc = (2m+2m_L−m−m_L)/(1+ρ) = m, exactly. D differs from the table's D by O(ε+η+1/U), and in the bulk D(x) = 2−2H(place 2x)+O(η)+O(H's change over 50 cells). So κ₀ ≤ c ≤ 1−κ₀.

*First splitting.* J⁰ = W + the table's F₁, F₂ shares of F near the ends. In the bulk use the shares

> φ·(table's far F₁/F) + (1−φ)·λ/2, φ(z) = 1 − (number of hook edges of place ≤ z)/(4.5U),

and the same for F₂. φ is exactly 1 for lengths above 0.52N, and goes down to O(1/U) in the middle. Both shares have the right totals when D = 2, since λ/2 of F gives λ to a parent and λ to a leaf.

*Residuals are small, and so are the fluxes.* The residual at each number is that of the table plus O(ε+η+1/U). For the flux, sums of small residuals over a long strip have to be controlled; this is done by counting. Let S_L, S_H be the sums of D over the free low and high numbers below X, in units, and n_X = X−21 the number of free numbers at either end. Parents minus leaves of F₁ up to X:

> wanted: λ(S_L−n_X) − (n_X−⅔(S_H−n_X)) = λS_L+(1−λ)S_H−2n_X.

Because F is centred, S_L and S_H are both equal to the number of non-hook edges with place ≤ 2X, up to O(ε)+O(ηN/U)+(table's error): the edges that cross X are given by the local law. That number is 2X−37.5−(hook edges of place ≤ 2X). So the wanted flux is 4.5 − (hook edges of place ≤ 2X) + small. The first splitting carries φ(2X)·4.5 + (1−φ)·0 + O(ε). They agree up to the small terms. For F₂ the same. (ηN/U = O(η/ε) is small as η ≤ ε³.)

*Repair,* as in 2.2, on whole numbers: cells are blocks of U numbers (the cells at the middle a little longer), and near the middle the chain of leaf cells simply goes on from the low to the high end, since F₁ and F₂ both have the share λ/2+O(ε) there, on both sides of the middle. The pairs x = y, which do not exist, make relative errors O(1/U); repeating the repair removes them. All changes are at most (0.62·margin + O(ε+η/ε+1/(εU)))/U. So for small ε, then η, and large n, all three parts stay ≥ 0, and ≥ κ₀/n on partner cells. (Elsewhere the parts are not repaired. There J is at least η/n if the length is ≤ 0.52N; for longer lengths φ = 1, and the table's entries are 0 or at least 1/3,000,000.) The result: J = W + repaired F₁ + F₂, and J_I = the rest of F. J_I has totals D−ρc−(1−c) = 2c. (L1)–(L4) hold. The parity types in (L4): in every pair of cells one cell is completely free, so contains both parities equally; and each x has partner cells of place > 39U. ∎

## 3. The placing

This is base §§3–6 with a different law. The base has its numbers 0 to M, zones, corner and cherries; here there are none of these, and the start is not random. What changes:

**S.** As in base §3, with γ = 1/10, L = n^(1/2−γ): at most n/L cut nodes; add u, v and all their inner neighbours, then all lowest common ancestors. |S| ≤ 3n^(1/2+γ). A piece (a component of inner nodes and non-spare hooks without S) has at most L nodes and at most two edges to S, going to different nodes of S. No piece touches u or v. There are at most |S|·n^(c₁) pieces. S is placed from the root down on different free numbers in [N/4, 3N/4] so that the at most 3 lengths to earlier nodes of S are new; all lengths ≤ 3N/4 are free at the start, so this is easy.

**Bookkeeping.** After i pieces let μ_i, σ_i, σ′_i be the shares of m placed inner nodes, of placed star hooks and of placed pair hooks (σ, σ′ ≤ 1−β). Put

> A(x) = 1−μ_i c(x); B(ℓ) = 1−μ_i I(ℓ)−σ_i H_star(ℓ)−σ′_i H_pair(ℓ); ι(x) = 1/A, ι(ℓ) = 1/B if still free, otherwise 0; for hook places ι = 1/(1−σ_i) or 1/(1−σ′_i) if still open, otherwise 0.

By (L3) A and B stay ≥ κ₀/2. **So only the hook places run low (down to β).** In the base's notation 1/β, κ₀^(−1) and n^(c₁) are "at most P = n^(K₂c₂)".

**The draw.** The top node of a piece gets y with probability ∝ c(y)ι(y)Πι(|y−g|), g the touched numbers. An inner child of a node on x: ∝ J_I(x, y)ι(y)ι(|x−y|)(ι(|y−g|)). A hook whose neighbour is on x: ∝ α(x, e)ι(e)ι(length). Hooks at nodes of S are pieces of one node. As in the base, steps with two equal lengths are excluded, and the piece is conditioned on having no number, length or hook place twice.

**Core tests** (with none, one or two further factors ι(|·−g|), g ∈ S, where a number not on a hook place is summed over). Sums over y or x of

| test | terms | value at the start |
|---|---|---|
| R | (c(y)/m) ι(y) | 1 |
| F_x | J_I(x, y)/(2c(x)) · ι(y)ι(\|x−y\|) | 1 |
| H_ℓ | J_I(x, y)ι(x)ι(y), \|x−y\| = ℓ | I(ℓ) |
| hook tests at x, each kind | α(x, e)ι(e)ι(length) | 1 |
| at a hook place e | h·(c(x)/m)·α(x, e)ι(x)ι(length), divided by its value 1 | 1 |
| at ℓ, for hooks | (h/m)·c(x)α(x, e)ι(x)ι(e), length ℓ | H_star(ℓ), H_pair(ℓ) |

*Start.* All ι are 1 on free elements, and J_I, α live on free elements only. So all core tests have exactly their ideal values, up to O(|S|·P/n) from S. (No randomness, so base Lemma 4 is not needed. The exceptional lengths g, M−g of the base came from the fold pairs of its random start; here only the O(1) terms with two equal lengths are left out.) For tests with ideal value I(ℓ) or H(ℓ), which may be small, all errors below are absolute; they enter only through "probability that ℓ is used", also absolute.

*Laws.* W(x, y) = J_I(x, y)ι(x)ι(y)ι(|x−y|) is symmetric, Σ_y W = 2c(x)ι(x)F_x. So base 6.2 applies word for word with π(x) = c(x)ι(x)/m: every inner node not touching S is on x with probability π(x)(1±O(e)), at any depth, also below nodes that touch S (by F(g)). A hook's neighbour has that law, so an open hook place e is taken by a given hook with probability ι(e)/h(1±O(e)), a free length ℓ by a given inner edge with probability ι(ℓ)I(ℓ)/m ± O(e/n), by a given hook edge with probability ι(ℓ)H(ℓ)/h ± O(eP/n) (h: number of hook places of the kind). These are exactly the rates at which A, B and 1−σ drop. So base 6.3–6.4 hold: for a piece with k nodes, k* of them hooks,

> |E(change of a core test)| ≤ K₁·e_i·(k/n + k*/(h(1−σ_i))) + ω(C), with K₁ constant (depending on δ only).

*Here* K₁ is not absolute: it depends on δ (through ε, η, κ₀), but not on c₂. So c₂, and with it c and c₁, are chosen after δ. The sum of the brackets over all pieces is at most C+2·ln(1/β). The base's spread bounds 6.1(a)–(d) hold with the same P. (New case in 6.1(b): one hook can use both a given place e and a given length ℓ. Then its neighbour is on one of at most two numbers. So this has probability at most 2(P/n)², as for two nodes; for a hook whose neighbour is in S it belongs to the term τP/n.)
*Stopping time:* as in base 6.5, e ≤ P·n^(−γ)·exp(K₁(C+2 ln(1/β))) ≤ n^(−2γ/3), if c₂ is small against γ/(K₁+K₂). The number of tests is n^(O(1)).

**Follower tests.** A slot factor V_i(x) = (number of waiting leaves at the inner node on x, 0 if none) + ρ_i c(x)ι_i(x)/m, with ρ_i the number of waiting leaves at nodes not yet placed. Base 6.4 ("A factor V") is linear in the number of cherries a node carries, so it holds with waiting leaves in place of cherries; V ≤ P. At the start V = ρc(x)(1+o(1)). The follower tests are

* **(S1):** Σ_y J(x→y)/(ρc(x))·ι(y)ι(ℓ); Σ_x V(x)J(x→y)/(ρc(x)(1−c(y)))·ι(ℓ); and Σ V(x)J(x→y)/(ρc(x)J(ℓ))·ι(y) over pairs at distance ℓ. All start at 1 by (L1).
* **(S0), (S2), (S3), (S4) of §4:** sums over one parameter (weight 1/n) or two (weight 1/n²) of a product of at most 90 factors V(·), ι(·), over those terms whose edges all have J ≥ κ₀/n. An element lies in O(1) terms of weight 1/n, or O(n) terms of weight 1/n². So a piece still changes a test by at most kP/n. At the start each is at least a constant (§4).
* **spares:** Σ over x of V*(x)·ι(|x−e|)/n for each hook place e and each of its ends, over x with |x−e| ≤ 0.52N, where V* is V for "x is the neighbour of a spare star" (or pair) divided by the share of such; start ≥ constant.

They stay within n^(−γ/2) of their start, as in the base.

**After the last piece.** μ, σ, σ′ are 1−O(n^(−c₂/3)) or 1−β. *Open hook places:* each gets a spare star (or pair) whose neighbour x is on a suitable number, one after the other: ≥ n^(−c₁)·constant·n^(1−c₂/2) choices each, of which the O(βn·n^(c₁)) made before spoil O(1)·n^(c₁) each. *The other spares:* the centre (or q) gets any free number with a free length to its neighbour: a constant share of n choices, of either parity. Its leaves become waiting leaves. All this changes O(n^(1−c₂/3)) elements, hence each test by O(n^(−c₂/4)). (Spares whose neighbour is in S: at most |S|n^(c₁), harmless; they are placed the same way as "other spares".)

**Parity.** Let A be the slots, Y the free numbers, 𝔻 the free lengths, now |A| = |Y| = |𝔻|. ΣY+Σ𝔻 ≡ (used numbers)+(used lengths), as Σ_{0..N} x = Σ_{1..N} ℓ. Each used length is ≡ the sum of its ends. So

> ΣA+ΣY+Σ𝔻 ≡ Σ over placed nodes of (1+deg)·number, deg the degree in the whole tree.

The last of the "other spares" to be placed is a pair: its q has degree 2, so its number's parity decides the parity of this sum. Choose it so that the sum is even.

## 4. The finish

*The clean proof is now [`switches_B`](../../notes/proofs/switches_B_31dec.md) (Proved); its Theorem 1, (S1)–(S4), Lemmas 1 and 2 and section numbers 1 to 6 match those cited here, so "SWITCHES" below may be read as that page. Its condition on long lengths (its §7), n−ℓ ≥ n/(4P²) for every free ℓ, holds: free lengths have n−ℓ ≥ 36U, a constant share of n. (S3′) is also needed, and holds with the same choices, when u and u′ are two leaves at one number.*

[`SWITCHES.md`](SWITCHES.md), Theorem 1, is used with P = n^c, where c ≤ 10^(−6) is so small that 10c < c₂/5, and c₁ < c/100. (Its proof uses only upper bounds on c.) A, Y, 𝔻 are as at the end of §3. H is the set of triples (slot on x, y, ℓ = |x−y|) with J(x→y) > 0, and

> w = J(x→y)/(ρc(x)(1−c(y))J(ℓ)), between 1/(Pn) and P/n by (L3).

**(S1)** holds: at the end 1/A = 1/(1−c(y)) and 1/B = 1/J(ℓ) by (L2), up to a factor 1+O(n^(−c₂/3)); so the three follower tests (S1) are the three sums Σw. The error is O(n^(−c₂/4)) ≤ P^(−10).

**What is different from SWITCHES §2.** There (S4) is asked for lists of *any* elements. Here it fails for lists of long lengths: a triple with a long length must lie close to the mirror line, so the pair (a, y) has no room. The remedy is to let the flexible set contain only lengths ≤ N/2. Call the other lengths **long**.

**Theorem 3 (finish, second form).** *SWITCHES Theorem 1 stays true if (S2)–(S4) are replaced by:*

* *(S2′) every element lies in at least n/P triples of H, and every even element v in at least n/P triples of H with three even elements, in which no length other than v is long;*
* *(S3′) = (S3) with: f, f′ are not long;*
* *(S4′) = (S4) for lists without long lengths, and the pairs contain no long length;*

*and (S0) also holds for the lengths that are not long.*

*Proof.* Go through the proof there. *§3:* F¹, F² and the private lists Y* are taken from elements that are not long. (F-a) for every even v, long or not, is (S2′). (F-b) and (F-c) are (S3′). The switches are made for lists without long lengths: (S4′). *§4:* Lemma 1 uses only Lemma 2 and (S1). In Lemma 2, Steps 1 to 3 give, for the slots, the numbers and the lengths that are not long: f is close in square mean to a trivial k, with Σ(f_v−k_v)² ≤ C·P⁶·Q(f). For a long length z: f_z = s(e)−f_a−f_y for each of the at least n/(2P) triples e = {a, y, z} of H′, and k_z = −k_a−k_y. So (f_z−k_z)² ≤ 3·(average of s(e)²+(f_a−k_a)²+(f_y−k_y)²). Sum over z: a slot or number is in at most 2n triples, and Σs(e)² ≤ PnQ(f). So the sum is at most C·P·(PQ(f)+P⁶Q(f)). The gap holds with P⁷ in place of P⁶. In the proof of Lemma 1 max|f| ≤ O(P⁹)·2P^(−10), still small. *§5:* elements to be covered may be long (they are in U or in a broken triple); they are covered by (F-a), with f, f′ not long. Everything else is unchanged. ∎

**(S0), (S2′)–(S4′) hold.** Each is a follower test with a lower bound at the start: there V = ρc ≥ constant and ι = 1 for free elements. So it is enough to find a constant share of the parameters for which all elements are free and all triples have J > 0. (At the end a slot factor V is at most n^(c₁); so counting values costs at most n^(90c₁) ≤ P^(9/10).) Recall that J > 0 for all free x ≠ y with |x−y| ≤ N/2, and that all numbers in the middle half and all lengths ≤ N/2 are free.

* *(S0):* clear.
* *(S2′):* a slot or number v: the other number of the same parity, within N/2, free. A long length: by (L4), with both ends even. (If a long length is even, half of its pairs are even.)
* *(S4′):* the ranges in SWITCHES §6: a, y, a₁, y₂, a₂, y₁. There a₁ and y₂ are in the middle [N/8, 7N/8], and all five lengths are at most N/2. For a list of slots (numbers), the elements a₂, y₁ are middle numbers moved by at most N/8. In all cases the elements that are not given lie outside the front's cells, so are free, and the triples have J > 0.
* *(S3′):* for u, u′ that are not long, as in SWITCHES §6 (all lengths ≤ N/2, all chosen numbers in the middle). For a long u and any u′: take p a slot (or a number) on an odd free number such that {u, p, f} ∈ H with f the partner of p at distance u; f is even. By (L4) there are κ₀n such p, and by symmetry of the pairs of cells we can take p at either end. Then q: if u′ is a slot, p is a slot and q a number; if u′ is a number, p is a number and q a slot; if u′ is a length that is not long, p is a slot, q a number and f′ = q±u′. Take p at the end nearer to u′ and q in the middle half on that side: then q is within N/2 of p and of u′, for a constant share of n. e = |p−q| ≤ N/2. If u′ is long too: p a slot and q a number, both at the same end, by (L4); then e = |p−q| is short, and {p, q, e} ∈ H. ∎

So Theorem 3 places the waiting leaves with all remaining numbers and lengths, each once. Every number 0, …, N and every length 1, …, N is used exactly once: the tree is graceful. **This proves Theorem 1.** ∎

## 5. Random trees have the five properties

Let T be uniform among the n^(n−2) labelled trees. A **pendant copy** of a rooted tree R with k nodes: k nodes of T that span a copy of R and are joined to the rest of T by exactly one edge, at the root.

*Count.* Fix k labels and a copy of R on them. The number of trees in which it is pendant is (n−k)^(n−k−2)·(n−k) (a tree on the other labels, and the node to join to). There are n!/((n−k)!·aut R) copies. So the mean number of pendant copies, divided by n, tends to e^(−k)/aut R > 0. *Pairs.* Two different pendant copies of the same size either have no node in common or, for large n, cannot exist together (n > 2k). For two disjoint copies, not joined to each other, the number of trees is (n−2k)^(n−2k−2)(n−2k)²; copies joined to each other exist only if n = 2k. The ratio to the square of the single count tends to 1. So by Chebyshev the number of pendant copies is (1+o(1))·n·e^(−k)/aut R with probability 1−o(1).

* *Leaves:* k = 1: n/e. As 1/e > 1/3 + 0.03: property 4 for δ ≤ 0.03.
* *Property 2:* R = star with 12 leaves, root the centre: about n·e^(−13)/12! ≥ 4·10^(−15)·n.
* *Property 3:* R = one edge: about n·e^(−2).
* *Property 1:* R = u with 5 leaves, joined to v with 6 leaves, root v: at least one, in fact a constant share.
* *Property 5:* deg−1 is the number of times the label occurs in the Prüfer code; P(some label occurs k times) ≤ n·C(n,k)·n^(−k) ≤ n/k!, which tends to 0 for k = log n.

With δ = 10^(−15) all five hold with probability tending to 1. **This proves Theorem 2** from Theorem 1. ∎

(These counts are classical: leaves [Rényi 1959], fringe subtrees [Aldous 1991]; the short proof is given to keep the page complete.)

## 6. What rests on what

| part | rests on | status today |
|---|---|---|
| front | [`no_stars_front_B`](../../notes/proofs/no_stars_front_B_31dec.md) | Proved (README) |
| law | Lemma 1: a table and a [check in whole numbers](almost_law_check.py), then §2.2–2.4 by hand | unrefereed, computer-assisted |
| placing | [two-star proof](../../notes/proofs/two_stars_B_31dec.md) §6, with the changes of §3 | base Proved; changes unrefereed |
| finish | [`SWITCHES.md`](SWITCHES.md) and Theorem 3 | SWITCHES Proved (README); Theorem 3 unrefereed; quotes Ehard–Glock–Joos Theorem 1.2 and Montgomery's lemma |
| random trees | §5 | unrefereed, short |

**Expected and found.** I had expected the law to be a problem near the ends. The first linear program with the exact conditions was infeasible, and by exactly 1. The reason was a mistake of form: the far strip had been forced to have the same density on both triangles. With two values it is feasible with margin. The fluxes of 4.5, computed by hand from the count of hooks, came out as 4.5000.

**For the referee, where an error would be fatal.**
1. *§2.4, fluxes:* a small error for each number adds up over a strip of 1/ε units. The count there is what prevents it. Is F centred enough, and is every term O(ε)?
2. *§2.2, Lemma 1:* that the finite system really gives exact totals inside every cell, for the thin set too.
3. *§3:* hook places run down to β while the rest does not; the two new cases (a hook uses a place and a length); that K₁ does not depend on c₂.
4. *§4, Theorem 3:* the flexible set without long lengths.
5. *§3, last paragraphs:* spares and parity.

**One check from the [referee of SWITCHES](../../tools/meet/referee/switches_A.md).** That finish needs every free length ℓ to satisfy n−ℓ ≥ n/(3P²). Here free lengths have place at least 36U, a constant share of n.

**Not done.** No run of the whole construction: it only starts at astronomically large n. The [runs on 109,600 nodes](NO_STARS.md) use the same front and a similar strip, but not these switches. The law is not found by hand. Prior work: [Dumas](../../notes/papers_read_7.md) claims the statement of Theorem 2 by another route; not used here.
