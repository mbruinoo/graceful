# Almost every tree is graceful: the whole proof in one file (reader B, 31 Dec 2026)

*Words added after the [audit of constants and counts](../../tools/meet/referee/almost_all_audit.md), 1 Jan 2027: in §0.3 the exponent K₂ covers powers of n^(c₁) because c₁ ≤ c₂ always (c₁ = c/200, c ≤ c₂/60); the "pair" that is placed last in §4.8 is one of the ⌈n^(1−c₂/2)⌉ spare pairs. Nothing breaks: the constants have no circle, and the leaves used are at most n/3 + 7.84εn + o(n), below (1/3+δ)n.*

[Brief](../briefs/2026-12-31_almost_all_reader_B.md) · first version [`ALMOST_ALL.md`](../../src/blurred/ALMOST_ALL.md) · referees [A1](../../tools/meet/referee/almost_all_A1.md), [A2](../../tools/meet/referee/almost_all_A2.md) · own check [`check_almost_all_B/`](check_almost_all_B/) ([output](check_almost_all_B/output.txt)) · status: **Proved** (README §49); the five slips found by the [fresh reader](almost_all_fresh_31dec.md) are corrected here by the helm, in that reader's words

## 0. The result

**Theorem 1.** *For every δ > 0 there are c₁ > 0 and n₀ such that every tree on n ≥ n₀ [nodes](../../GLOSSARY.md#node) with these five properties is [graceful](../../GLOSSARY.md#graceful-labelling):*

1. *two neighbouring nodes u, v, with at least 5 [leaves](../../GLOSSARY.md#leaf) at u and at least 6 leaves at v;*
2. *at least δn nodes with exactly 13 neighbours, 12 of them leaves;*
3. *at least δn nodes with exactly two neighbours, one of them a leaf;*
4. *at least (1/3+δ)n leaves;*
5. *every node has at most n^(c₁) neighbours.*

**Theorem 2.** *Of the n^(n−2) labelled trees on n nodes, the share that is graceful tends to 1 as n → ∞.*

A random tree has about n/e leaves, and 1/e = 0.3679… > 1/3; this is where (4) comes from. n₀ is not computed and is astronomically large. Nothing is said about the remaining trees.

![the law: how often each pair of numbers gets an edge near the ends, and the share of leaves](../../figures/almost_law.png)

*The law behind the front (§3). Left: which pairs of numbers get an edge, near the two ends. Right: the share of the free numbers that goes to waiting leaves.* ([Script](../../src/figs/almost_law.py).) *A real tree with a front, and its linear diagram: [61 nodes](../../figures/no_stars_front.png).*

**How it goes.** (a) Small stars supply exactly the longest lengths (§1). (b) A law on whole numbers says how often each pair of free numbers should be an edge (§§2, 3). (c) The tree is placed at random by that law, piece by piece (§4). (d) The last third, all leaves, is placed exactly (§§5, 6). (e) Random trees have the five properties (§7).

**Method and credit.** Random placing that keeps what is left even: Adamaszek, Allen, Grosu, Hladký ([arXiv:1608.01577](https://arxiv.org/abs/1608.01577)). The matching: Ehard, Glock, Joos. Absorption with a sparse pattern: Montgomery, Kwan. (These three as quoted in [`switches_B`](switches_B_31dec.md), §2.) [Dumas](../papers_read_7.md) claims Theorem 2 by another route; not used.

**One step rests on a computation:** a table of about 15,000 whole numbers, checked in whole numbers by a program (§2).

### 0.1 Pages used

| short name | page | what is used |
|---|---|---|
| **Front** | [`no_stars_front_B`](no_stars_front_B_31dec.md) | its Theorem 1, and the lists A, B in its 1.3 |
| **Base** | [`two_stars_B`](two_stars_B_31dec.md) | arguments of its §§3, 4, 6, each named by number where used |
| **Switches** | [`switches_B`](switches_B_31dec.md) | its §1, and its §§3–5 with the changes of §5 below |

### 0.2 Words

| handle | plain meaning | example |
|---|---|---|
| low x, high y | the number x; the number N−y | N = 60: high 7 is 53 |
| place of a length | N − length. An edge from low x to high y has place x+y | N = 60: edge 4–52 has place 12 |
| front | u, v with 5+6 leaves, 3^K−1 stars, (3^K−1)/2 single edges, on the numbers of Front | the coloured nodes in the picture of 61 nodes |
| unit U, cell | U = 3^(K−1). Cell i at the low end: numbers [iU, (i+1)U); at the high end: the same, mirrored | |
| free | number or length not used by the front. X = the free numbers | |
| thin set | the free low numbers below 11U; there are 3U of them | |
| hook | a front node joined to the rest of the tree: a star centre, or the node q of a path p–q–leaf | |
| hook place | a star centre's number (kind "star"), or a single edge of the front with either end (kind "pair") | |
| waiting leaf, slot | a leaf left for the finish; its slot is the number of its neighbour | |
| inner node | a node outside the front that is not a waiting leaf (spares: §1) | |
| J(x→y) | expected number of waiting leaves on y whose neighbour is on x | |
| long | a length above N/2 | |

### 0.3 The constants, in the order in which they are chosen

γ = 1/10 throughout; N = n−1. We may take δ ≤ 1/100 (a smaller δ asks less).

| step | constant | chosen | depends on |
|---|---|---|---|
| 1 | ε | ε ≤ δ/200 and ε ≤ ε₀, ε₀ an absolute constant (§3.7) | δ |
| 2 | η | η = ε³ | ε |
| 3 | K, U | εn/3 < 3^K ≤ εn, U = 3^(K−1); so εn/9 < U ≤ εn/3 | ε, n |
| 4 | κ₀ | the lower bound in the law (§3.1) | ε |
| 5 | K₁ | growth constant of core tests (§4.6) | κ₀ |
| 6 | K₂ | each of finitely many products of powers of 1/κ₀, 1/β, n^(c₁) called "at most P" is at most P = n^(K₂c₂) | an absolute list |
| 7 | c₂; β = n^(−c₂) | (2K₁+2K₂)c₂ ≤ γ/4 | K₁, K₂ |
| 8 | c; P_F = n^c | c = min(10^(−6), c₂/60) | c₂ |
| 9 | c₁ | c₁ = c/200 | c |
| 10 | n₀ | last | all |

β is the share of the hook places kept open during the placing. P_F is the "P" of Switches; P is the "P" of Base. K₁ does not depend on c₂ (§4.6), so the order is not circular. "O(1)", "a constant" and C mean: depending on δ (through ε, η, κ₀), never on c₂, c, c₁, n; in §3 they are absolute.

## 1. The parts of the tree

**The front.** Take u, v, 5 leaves of u and 6 leaves of v; 3^K−1 nodes of property 2 with their 12 leaves; (3^K−1)/2 nodes q of property 3 with their leaf. Do not use u, v or their neighbours for the stars and pairs (that excludes at most 2n^(c₁) nodes). Two hooks are never neighbours: otherwise the tree consists of these two and their leaves. So the tree has no further edge among these nodes, and Front, Theorem 1, applies: 14·3^K−1 = 42U−1 numbers are used, and 37.5U−½ lengths. **Which** star takes which star place, and which pair takes which single edge and which way round, is decided later; all choices use the same numbers and lengths.

**Free numbers** (from Front 1.3). *High end:* used are high 0, …, 5 and the levels' numbers [7·3^k, 21·3^k), k < K, together high 7, …, 21U−1. **So high 6, the number x\* = N−6, is free**, and all high numbers from 21U on are. *Low end:* used are cells 4, 15, 17–27, 30 (top level), and below 11U also the lower levels and 0, 6, …, 11. That is 42U−1−(21U−1) = 21U numbers, 13U of them above 11U. So 8U are used below 11U, and the thin set has exactly 3U elements. Free cells from 11 on: 11, 12, 13, 14, 16, 28, 29, and all from 31.

*Thin numbers in intervals.* Level k uses 14 intervals of 3^k consecutive numbers. So in any interval of numbers the thin set has (its share in the picture with infinitely many levels)·U + O(log n) elements, and as many even as odd ones up to O(log n). (Each used interval has odd length and unbalances the parities by at most 1; the levels missing below k = 0 have total length O(1).)

**Free lengths.** Places below 36U are used; of the places 36U+j, 0 ≤ j < 3U, those with j odd are used; all others are free.

**Counts.** Let f = N+2−42U be the number of free numbers, m_L = ⌈f/3⌉, m = f−m_L, and h_s = 3^K−1, h_p = (3^K−1)/2 the numbers of star and pair hooks, h₀ = h_s+h_p = 4.5U−1.5. The number of free lengths is N−37.5U+½ = **h₀+m+m_L**.

**Spares.** Of the hook places of each kind, ⌈βh_s⌉ and ⌈βh_p⌉ are kept open while the tree is placed. As many stars and pairs, and ⌈n^(1−c₂/2)⌉ more of each, are set aside: the *spares*. By 2 and 3 there are enough.

**Waiting leaves.** m_L leaves outside the front and the spares, not at u or v. *There are enough:* the front uses at most 12.5εn+11 leaves, the spares o(n), u and v at most 2n^(c₁), and δ > 12.5ε+o(1).
Everything else outside the front is an **inner node**; there are m−15⌈n^(1−c₂/2)⌉ of them (the additional spares have 13 and 2 nodes). The neighbour of a waiting leaf is an inner node. Delete the waiting leaves and the leaves of the hooks: u, v, inner nodes and hooks form a tree in which every hook is a leaf. So u, v and the inner nodes form a tree; root it at u. A hook is always the lower end of its edge.

## 2. The table (computer-assisted)

Take U as the unit of length. A pair low x, high y has place x+y; write x = i+a, y = j+b, 0 ≤ a, b < 1. The cell pair (i, j) is cut into triangle 0 (a+b < 1) and triangle 1 (a+b ≥ 1). There are three **parts**, I, 1, 2. The file [`almost_law.json`](../../src/blurred/almost_law.json) gives densities T_k(t; i, j), constant on each triangle t, for free cells i ≥ 11 and j ≥ 21, and functions ψ_k(place cell) for pairs of a thin low number with a high number. For i+j ≥ 120 they depend only on t and i−j: the **far law**.

For a number x let D(x) be the total density at x of the three parts. *Wanted* are, with weights ⅓, ⅔:

> parent total ⅓(D−1), leaf total 1−⅔(D−1).  (W)

In part 1 the parent is the low number and the leaf the high one; in part 2 the other way round. *Residual* = wanted minus present.

**Lemma 1 (what the table proves).** *All entries are whole multiples of 1/3,000,000, at least 0 and at most 1.*

| | statement |
|---|---|
| T1 | the density is 0 if \|i−j\| > 50 and on places below 36; ψ is 0 from place 85 on |
| T2 | the total over a place is ½ on [36, 39) and 1 above, with error at most 2.7·10^(−6), and with no error from place 124 on |
| T3 | the residuals at both ends of every cell, and at the thin set, are at most 6·10^(−6); all of them together, plus what correcting T2 changes, have sum of sizes **t₁+t₂ ≤ 0.0018** (t₁ for part 1, t₂ for part 2). At high numbers this is meant for the cell average of what the thin set gives; the oscillation inside a cell is at most o₁ for the leaf residual of part 1 and o₂ for the parent residual of part 2, o₁+o₂ ≤ 0.0181 |
| T4 | *margin:* each part is at least **μ = 0.00215** on all free cell pairs with i ≥ 11, \|i−j\| ≤ 35 and place ≥ 36; and each ψ_k ≥ μ on the 31 place cells 50, …, 80 |
| T5 | call free cells i ≥ 11 and j ≥ 21 at opposite ends *partners* if \|i−j\| ≤ 35 and i+j ≥ 39. Two consecutive free cells of one end have at least **19** common partners |
| T6 | the far law has on each triangle: part 1 total ⅓, part 2 total ⅓, all parts total 2; total 1 on the i−j of each parity; and Σ(i−j)·(density) is 0 up to 1.2·10^(−5) |
| T7 | 1.34 ≤ D ≤ 2.41 everywhere |

*Why finitely many numbers are enough.* (Checked by hand.) *Places.* At place s+r, 0 ≤ r < 1, a full cell pair with i+j = s contributes on triangle 0 the length r, one with i+j = s−1 on triangle 1 the length 1−r, and the thin set contributes 3ψ(s). So the total is constant in r once Σ_{i+j=s} T(0) and Σ_{i+j=s−1} T(1) are both the wanted value minus 3ψ(s). *Numbers.* The total at low i+a is (1−a)·Σ_j T(0; i, j)+a·Σ_j T(1; i, j): linear in a; the residuals are linear too. So the two ends of the cell suffice. For high j+b the same holds, plus the thin part ∫ψ(⌊x+y⌋)dx over the thin set. For thin x = i+a it takes the value ψ(i+j) for b < 1−a and ψ(i+j+1) after; its average over b is ψ(i+j)(1−a)+ψ(i+j+1)a, and its distance from the average is at most Σ_i (measure of the thin set in cell i)·|ψ(i+j)−ψ(i+j+1)|. A thin x has total Σψ, whatever x is, as all j ≥ 25 are free. *Rows from cell 90 on* only meet the far law and are exact by T6.

*Machine part.* T1–T7 are finite statements about whole numbers. They are checked by [`almost_law_check.py`](../../src/blurred/almost_law_check.py), by A1's [`lemma1.py`](../../tools/meet/referee/work_almost_A1/lemma1.py) and by my [`table_B.py`](check_almost_all_B/table_B.py) (three readings of the file sharing no code). My reading gives smaller values than needed: t₁+t₂ = 1.7·10^(−4) after places are corrected, o₁ = 0.0110, o₂ = 0.0070. ∎

**The number**

> θ := (4(t₁+t₂)+o₁+o₂)/19 ≤ 0.00134 = 0.63·μ  (2.1)

is what the repair in §3.7 costs. (With my values: 0.45·μ.)

## 3. The law on whole numbers

### 3.1 The statement

ρ = m_L/m, λ = m_L/f = ρ/(1+ρ). So λ ≥ ⅓ and λ = ⅓+O(1/n), ρ = ½+O(1/n).

**Lemma 2 (law).** *There are κ₀ > 0 depending on ε only and, for large n, a function c on X, a symmetric J_I(x, y) ≥ 0 and J(x→y) ≥ 0 on pairs x ≠ y in X, and for every x ∈ X and each kind of hook a probability law α(x, ·) on the hook places of that kind, with:*

* **(L1)** Σ_x c(x) = m; Σ_y J_I(x, y) = 2c(x); Σ_y J(x→y) = ρc(x); Σ_x J(x→y) = 1−c(y); and Σ_x c(x)α(x, e) = m/h_s for every star place, m/h_p for every single edge e.
* **(L2)** For every free length ℓ: I(ℓ)+H_s(ℓ)+H_p(ℓ)+J(ℓ) = 1. Here I(ℓ), J(ℓ) are the sums of J_I over unordered and of J over ordered pairs at distance ℓ, and H_s(ℓ) = (h_s/m)Σ c(x)α(x, e) over |x−e| = ℓ; H_p the same for pairs, e then being an end. For used lengths all four are 0.
* **(L3)** κ₀ ≤ c ≤ 1−κ₀; J(ℓ) ≥ κ₀ for free ℓ; J_I, J, α ≤ 1/(κ₀n); and J(x→y) is 0 or at least κ₀/n.
* **(L4)** J(x→y) ≥ κ₀/n and J(y→x) ≥ κ₀/n for x ≠ y in X if (a) |x−y| ≤ N/2; or (b) x ≥ 11U is low in cell i, y is high in cell j ≥ 21, |i−j| ≤ 35 and |x−y| is a free length; or (c) x is thin, y is high and 50U ≤ place < 81U.

*Meaning.* If a parent has law c/m and the child is drawn with probability J_I(x, y)/2c(x), the child has law c/m. (A2's repairs do not touch this lemma; (L4) is cut down to what is true for thin numbers.)

Write H = H_s+H_p. All sums below are over X unless said otherwise.

### 3.2 Three ingredients

**Hooks.** There are h_s/2 low and h_s/2 high star places. Given c, put q(x) = 1 for x ≤ 0.49N, 0 for x ≥ 0.51N, and a constant q₀ between. α(x, ·) for stars: with probability q(x) a uniform low star place, otherwise a uniform high one. For pairs: a uniform single edge, its low end with probability q(x), otherwise its high end. q₀ is fixed by Σc·q = m/2; then the last part of (L1) holds. Hook places lie below low 16U and high 21U, so hook edges have length ≤ 0.52N: free. For each hook place (and end) and each ℓ at most two x are at distance ℓ, and c ≤ 1; so

> H(ℓ) ≤ 4h_s/m+4h_p/m ≤ 12·3^K/(2m) ≤ 12ε, and Σ_ℓ H(ℓ) = h₀.  (3.1)

This bound does not use anything else about c.

**Wide edges.** W(x→y) = η/n for x ≠ y in X with |x−y| ≤ 0.52N. Row sums w(x) = Σ_yW(x→y) = Σ_yW(y→x) ≤ η; at a length W(ℓ) ≤ 2η.

**The second far law** (A1's mend). For x < y in X put

> G(x, y) = 1/(50U) if |x+y−N| < 50U, otherwise 0.

*Places.* At a place z ≥ 120U, G has total 1−O(1/U): with x low, y = N−j, the condition is |2x−z| < 50U, that is 50U or 50U−1 values x, all in X (x, j > 34U).
*Numbers.* A number x at distance ≥ 90U from both ends has Σ_y G = (100U−1 or 100U−2)/(50U) = 2−O(1/U), **also near N/2**, where some y are below and some above x.
*Symmetry.* G does not change if low x, high j are exchanged.

*Why it is needed.* The far law of the table depends on where x and N−y lie inside their cells, and differs on the two triangles. Within about 50 cells of N/2 a number is the low end of some pairs and the high end of others; the two half-rows then do not add up to 2. The error is of constant size (up to 0.3 in c, measured by A1).

### 3.3 The total density F, given c

Let Ψ_k(x, y), for x < y in X with |x−y| free, be 1/U times the table's density of part k at (x/U, (N−y)/U), **doubled** on places in [36U, 39U) (only every other place is free there), and put Ψ = Ψ_I+Ψ₁+Ψ₂. *The number x\* = N−6* is not in the table. Give it by hand Ψ_k(x, x\*) = s_k/U for x in cells 45, 46, where

> s_I = 1−λ, s₁ = s₂ = λ/2.

These lengths have places ≥ 45U: free. Let

> φ(z) = 1 − (Σ H over the places ≤ z)/h₀

for the current c. So 0 ≤ φ ≤ 1, φ = 1 for places below 0.48N, and φ = O(ε) at places above N−300U (by (3.1): 300U·12ε/h₀). Put, with z = N−|x−y|,

> E_k = φ(z)Ψ_k+(1−φ(z))·s_k·G, E = E_I+E₁+E₂,
> F_k(x, y) = E_k(x, y)·(1−H(ℓ)−W(ℓ))/Σ_{pairs at distance ℓ}E, F = F_I+F₁+F₂.

So **F+H+W is exactly 1 at every free length.** The second factor is 1+O(ε)+O(1/U)+2.7·10^(−6) in size: the sums of Ψ over a place are r-weighted sums as in §2 with r+1 and U−1−r pairs in place of lengths, and the thin set has exactly 3U elements.

*Sums at a number* are those of §2 up to O(log n/U): a row meets O(1) triangles, in each a full interval of numbers or an interval of the thin set (§1). On places in [36U, 39U) only one parity of the partner counts, doubled; full intervals and the thin set have half of each parity up to O(log n).

### 3.4 The choice of c

Put D(x) = Σ_y F(x, y)+2w(x) and c_new = (D−1)/(1+ρ) = (1−λ)(D−1).

*The sum is right.* Σ_ℓF(ℓ) = (free lengths)−h₀−ΣW(ℓ), so ΣD = 2(m+m_L), and Σc_new = (2(m+m_L)−(m+m_L))/(1+ρ) = m **exactly**.

*Size of D.* (i) *Less than 90U from an end:* only places below 231U ≤ 77εn+… < 0.48N occur, so φ = 1 and H = 0. Thus D is the table's D up to O(η+log n/U)+10^(−5); for x\* it is 2+O(η+1/U). So 1.33 ≤ D ≤ 2.42.
(ii) *Otherwise, not within 60U of N/2:* only places ≥ 120U occur, in a window of 102U places. In it φ varies by at most 102U·12ε/h₀ = O(ε). With φ constant, both laws have total 2. So D = 2+O(ε+1/U).
(iii) *Within 60U of N/2:* φ = O(ε), and G has total 2−O(1/U). So D = 2+O(ε+1/U).

*Fixed point.* Let 𝒞 be the set of c on X with Σc = m, 0.2 ≤ c ≤ 0.96, and |c−⅔| ≤ C₁ε at distance ≥ 90U from the ends. It is convex and compact, and contains the constant m/f = 1−λ. For c ∈ 𝒞 the constant q₀ exists and lies in [0, 1]: Σc over x ≤ 0.49N is at most ⅔·0.49N+O(εn) < m/2, and over x < 0.51N it is more than m/2, for small ε. By (i)–(iii), whose constants do not depend on C₁ (they use only (3.1)), c_new ∈ 𝒞 if C₁ is large and then n is large. All steps are continuous in c. By Brouwer's theorem there is c with c_new = c. **Use this c from now on.** Then

> D = 1+(1+ρ)c = 2c+ρc+(1−c),  (3.2)

so if J has parent totals ρc and leaf totals 1−c, the rest F+W+W^T−J−J^T has totals 2c.

### 3.5 The first splitting, and its residuals

Put J⁰(x→y) = F₁(x, y) for x < y and F₂(y, x) for x > y, plus W(x→y). By (3.2) wanted are

> parents ρc = λ(D−1), leaves 1−c = 1−(1−λ)(D−1).

Let a(x), b(y) be the residuals (wanted minus present). Σa = Σb, since Σρc = m_L = Σ(1−c).

*Sizes.* Less than 90U from an end: those of T3 up to O(η+log n/U); for x\*: O(η+1/U), since D = 2 asks for parent total λ and leaf total λ, and density s₁/U or s₂/U = λ/(2U) on 2U numbers gives λ for each. In the strip and in the middle: with φ constant the table's part gives φλ (T6) and G gives (1−φ)·(λ/2)·2, so together λ, as wanted for D = 2. So **a, b = O(ε+1/U)** there. (In the middle the table's part is O(ε), whatever it is.)

### 3.6 The fluxes

O(ε) at each of the numbers in a strip of 1/ε units would add up to a constant. This is excluded by counting. Let X be a whole number of cells with 90 ≤ X and XU ≤ N/2−51U. Let

> R₁(X) = (1/U)·[Σ a₁(x) over free low x < XU − Σ b₁(y) over free high y < XU],

where a₁, b₁ are the residuals there; all edges of F at these numbers go to the other end, so a₁ is the parent residual of part 1 and b₁ the leaf residual of part 1. R₂(X) is the same with low and high exchanged.

**Lemma 3.** |R₁(X)| ≤ t₁+3·10^(−5)+C(ε+log n/U), and the same for R₂ with t₂. (C absolute.)

*Proof.* Let S_L, S_H be 1/U times the sum of D over the free low, high numbers below XU. Both ends have (X−21)U+O(1) free numbers there: 3U+7U+(X−31)U at the low end.

*Wanted.* λ(S_L−X+21)−[(X−21)−(1−λ)(S_H−X+21)] = λS_L+(1−λ)S_H−2(X−21), up to O(1/U).

*S_L and S_H by counting edges.* Leave W out for the moment. An edge of F with place below (2X−51)U has both ends below XU; one with place above (2X+51)U has none. For the places between, use that F is there, up to a factor 1+O(ε+1/U), φ₀·(far law)+(1−φ₀)·G with φ₀ = φ(2XU) constant.
* S_L−S_H is the number of edges with only the low end below XU, minus that with only the high end below. For the far law this is Σ(j−i)·(density) = O(1.2·10^(−5)) by T6; for G it is 0 by symmetry.
* S_L+S_H−2·(edges of place < 2XU)/U gets contributions only from edges with exactly one end below: +1 if the place is ≥ 2XU, −1 if it is below. For G the reflection (low x, high y) → (low 2XU−y, high 2XU−x) exchanges the two cases, up to O(1/U). For the far law take an offset d = |i−j| > 0 and the d cell pairs with one cell below X. On triangle 0 the signs add up to −1 for d odd and 0 for d even; on triangle 1 to +1 for d odd and 0 for d even. (Triangle 0 of (X−k, X−k+d) is below 2X iff 2k ≥ d+1, triangle 1 iff 2k ≥ d+2; k = 1, …, d.) By T6 the odd offsets have total 1 on both triangles. So the sum is 0.

Hence S_L and S_H are both (edges of F with place < 2XU)/U, up to 1.2·10^(−5)+O(ε+1/U). There are (1.5+2X−39)U+O(1) free places below 2XU, and F has 1−H−W edges at each; W adds at most O(ηN/U) = O(η/ε) = O(ε) to every quantity here. With h(X) = (1/U)·(ΣH over places < 2XU):

> S_L, S_H = 2X−37.5−h(X), so **wanted = 4.5−h(X)**, up to 1.2·10^(−5)+O(ε+1/U).

*Present.* Parents of part 1 below XU minus leaves of part 1 below XU: each edge with both ends below cancels. What is left is local: φ₀·f₁+(1−φ₀)·0+O(ε+1/U), with f₁ = Σ(j−i)·(far density of part 1); G gives 0 by symmetry.

*f₁ = 4.5.* Apply the same count to the table alone, continued periodically, with places corrected and without hooks or wide edges: wanted is 4.5 up to 1.2·10^(−5), present is f₁, and the difference is a sum of residuals, so at most t₁. So |f₁−4.5| ≤ t₁+1.2·10^(−5).

*Together.* φ₀·4.5 = 4.5−h(X)·4.5U/h₀ = 4.5−h(X)+O(1/U), as h₀ = 4.5U−1.5. So wanted minus present is at most φ₀(t₁+1.2·10^(−5))+1.2·10^(−5)+O(ε+1/U). ∎

*In words.* Near each end the front's 4.5U hooks are missing edges; so what is left has 4.5U more parents' ends than leaves' room. The far law carries this along. The hook edges, further in, take it up again, and φ switches the far law off at exactly that rate.

For X < 90 the partial sums of residuals are at most t₁+O(η+log n/U) directly. Within 51U of N/2 and beyond, going on from X = N/(2U)−51 past at most 102 cells changes a partial sum by O(ε+1/U) by §3.5.

### 3.7 The repair

**Blocks.** Cut X without the thin set and x\* into blocks in the order of the numbers: the free low cells 11, …, 14, 16, 28, 29, 31, …, then the high cells …, 22, 21; the fewer than 2U numbers left at the middle are divided between the two innermost cells. So a block has between U and 2U numbers. *Partner blocks:* (1) cells at opposite ends that are partners in the sense of T5; (2) near the middle, that is if one of the two is an innermost block or both lie at one end, two **different** blocks B, B′ with |x+y−N| ≤ 35U for all x ∈ B, y ∈ B′. Partner blocks have no number in common, so a pair x = y never occurs.

*Each part has margin on partner blocks:* for x ∈ B, y ∈ B′ and k = I, 1, 2,

> U·F_k ≥ (φμ+(1−φ)·s_k/50)(1−O(ε+1/U)−3·10^(−6)) ≥ μ(1−O(ε+1/U)−3·10^(−6)),  (3.3)

as s_k/50 ≥ 1/300 > μ. (|x−(N−y)| ≤ 35U makes the cells differ by at most 35.) For x\* and cells 45, 46 the parts are at least about 1/(6U).

*Common partners.* Two neighbouring blocks have at least 19 common partner blocks: T5 near the ends; from cell 90 on, away from the middle, 70; in case (2) the numbers x with |x+y−N| ≤ 35U for all y in both blocks form an interval of at least 66U numbers, so at least 31 blocks lie in it, and at most two of them are the blocks themselves.

**Steps.** a and b always mean the residuals that are left at that moment. "Add r to x, spread over a set M" means: add r/|M| to each pair of x with the members of M.

* **(0) Thin numbers and x\*.** A thin x has no partner cell. Add a(x) to J(x→y), spread over the 31U high y with place in [50U, 81U), and b(x) to J(y→x) over the same y. For x\* use cells 45, 46. By T3 this changes each pair by at most (10^(−5)+O(η+log n/U))/(31U), or O(η+1/U)/U for x\*, inside the margin of ψ (T4), and each other residual by at most 3U times that, plus O(η+1/U)/U.
* **(i) Parents.** For every other x add a(x) to J(x→·), spread over the partner blocks of its block. All parent totals are now right. All leaves of one block get the same.
* **(ii) Leaves inside a block.** For every y add (b(y) minus the mean of b over its block) to J(·→y), spread over the partner blocks. Parent totals do not change, because each parent gets the sum over a block, which is 0.
* **(iii) The chain.** Now b is constant on each block, thin numbers and x\* are done, and Σb = 0. Let Φ_B be the sum of b over the blocks up to B. For each pair of neighbouring blocks B, B⁺ add Φ_B to B and −Φ_B to B⁺, both spread over all pairs with the same common partner blocks. No parent total changes, and each block's leaves receive Φ_B−Φ_{B⁻}, their missing amount.

**What it costs.** Φ_B/U is a sum of residuals of leaves up to B minus those of the parents that were moved there. For blocks up to cell 125, Φ_B/U is a sum of some of the residuals counted in t_k, plus at most O(ε+log n/U), so at most t_k+C(ε+log n/U) directly. Further in, everything from the table's part has passed B, and parents in transit are within 40 cells. So at the high end it is ∓R₁ and at the low end ∓R₂ up to the residuals of at most 40 cells, which are part of t₁, t₂ (the table's part) or O(ε+log n/U). By Lemma 3: |Φ_B|/U ≤ t₁+3·10^(−5)+C(ε+log n/U) for blocks at the high end, with t₂ at the low end; the oscillation has mean 0 on each block and does not enter. A pair is changed by (i), (ii) once and by (iii) at most twice, each time spread over at least 19U numbers. So for a pair low x, high y, U times the change of J(x→y) plus U times the change of J(y→x) is at most

> [4(t₁+t₂)+o₁+o₂]/19+2·10^(−5)+C(ε+log n/U) ≤ θ+2·10^(−5)+C(ε+log n/U).

(In a = residual + oscillation, the first is again at most t_k.) In the middle, where both ends of a pair may belong to either end, the same holds; there t₁, t₂ come from the ends and o₁ = o₂ = 0.

By (2.1) this is at most 0.65μ+C(ε+log n/U). **Choose ε₀ so small that Cε₀ and the O(ε) in (3.3) are below 0.1μ each.** Then for large n, J(x→y), J(y→x) and

> J_I(x, y) := F(x, y)+2η/n·1[|x−y| ≤ 0.52N]−J(x→y)−J(y→x)

are at least 0.1μ/U on all changed pairs. On unchanged pairs J_I = F_I ≥ 0 and J = J⁰ ≥ 0. ∎(repair)

### 3.8 Lemma 2 holds

(L1): the sums of J by the repair, those of J_I by (3.2), the hooks by §3.2. (L2): J_I+J = F+W at each length. (L3): c by §3.4. Upper bounds: all densities are at most 3/U ≤ 27/(εn). *J is 0 or not small:* changed pairs have J ≥ 0.1μ/U; unchanged pairs with length ≤ 0.52N have J ≥ η/n; for longer lengths φ = 1 and the table's entry is 0 or at least 1/(3,000,000U), up to the factor in F. (L4): (a) by W; (b) by T4 and the repair; (c) by T4 and step (0).

*Many pairs at each length.* **(L5)** *For each free place z with 36U ≤ z ≤ N/2 there is an interval I(z) of 4U consecutive low numbers x such that x and x+(N−z) are as in (L4)(b):*

| z/U in | I(z) |
|---|---|
| [36, 56) | [11U, 15U) |
| [56, 62) | [31U, 35U) |
| [62, …) | [z/2, z/2+4U) |

(High coordinate z−x: above 21U or equal to it, up to 45U, difference of cells at most 35, in the first row; in [21U, 31U] in the second; within 8U of x and at least 27U in the third. In the first row at z = 36U the largest x is 15U−1, with high coordinate 21U+1.) So J(ℓ) ≥ κ₀ for long ℓ; for ℓ ≤ N/2 by W. ∎

*Hidden dependence.* All terms called small are: O(ε), O(η/ε) = O(ε²), O(log n/U) = O(log n/(εn)), with absolute constants. The margin μ does not depend on ε. This is the answer to "do the small terms stay below the margin over U".

## 4. The placing

We place inner nodes and the hooks that are not spare. An **element** is a free number, a free length or a hook place (of either kind). For x let w_L(s) be the number of waiting leaves at the inner node s; w_L ≤ n^(c₁).

### 4.1 The set S and the pieces

*(Base §3, "S".)* L = n^(1/2−γ). In the tree of inner nodes, hooks (not spare), u, v, rooted at u: repeatedly take a deepest node whose remaining subtree has more than L nodes and cut it off: at most n^(1/2+γ) cut nodes. A hook is never one, being a leaf. Add u, v and all their inner neighbours, then all lowest common ancestors of pairs. This is S; |S| ≤ 3n^(1/2+γ) for large n. A component of the rest without S is a **piece**: at most L nodes; its top has its parent in S, and at most one node of S has its parent in the piece. So a piece has one or two edges to S, to different nodes of S. No piece touches u or v (their inner neighbours are in S, hooks are not their neighbours). There are at most |S|n^(c₁) pieces. A hook with its neighbour in S is a piece of one node.

*Placing S.* From the root down (u, v have numbers 0, N). Each further s ∈ S has at most one neighbour already placed, on g. Give s a free number y ∈ [N/4, 3N/4] not used, with |y−g| not used. |y−g| ≤ 3N/4+1 is a free length, and at most 3|S| values are spoiled. So this is possible. All nodes of S other than u, v are now in [N/4, 3N/4]; call their numbers g, g′.

### 4.2 The draw

The order of the pieces is fixed in advance. After i pieces let μ_i be (number of inner nodes in them)/m, σ_i, σ′_i the shares of h_s, h_p of placed star and pair hooks. So μ_i ≤ 1 and σ_i, σ′_i ≤ 1−β. Put

> A_i(x) = 1−μ_i c(x), B_i(ℓ) = 1−μ_i I(ℓ)−σ_i H_s(ℓ)−σ′_i H_p(ℓ);

> ι_i(x) = 1/A_i(x), ι_i(ℓ) = 1/B_i(ℓ), ι_i(e) = 1/(1−σ_i) or 1/(1−σ′_i) for a hook place e, as long as the element is not used; ι_i = 0 once it is used, and for elements that are not free.

By (L2), (L3), A, B ≥ κ₀. So ι ≤ 1/κ₀ for numbers and lengths. **Only hook places run low**; there ι ≤ 1/β+o(1). All are at most P.

*Free draw of a piece C* (ι = ι_i): the top first, then each node after its parent; g (g′) are the numbers of S that the node touches.
* Top, inner: y with probability ∝ c(y)ι(y)ι(|y−g|)(ι(|y−g′|)).
* Inner child of a node on x: ∝ J_I(x, y)ι(y)ι(|x−y|)(ι(|y−g′|)).
* Hook with neighbour on x: ∝ α(x, e)ι(e)ι(length), e a hook place (for pairs, with an end).
* Values for which two lengths of the same step are equal are not allowed (at most 2 values).

C is placed by the free draw conditioned on the event 𝒢 that no element is used twice.

### 4.3 The tests, in full

A test is a weighted sum of products of factors. *Rule for all tests* (A2's R2): **a term is left out if an element occurs twice in it, if two lengths in it agree, or if a slot value V(x) and a number factor ι(x) at the same number x occur in it.** (A number cannot carry a slot and be free.)

**Core tests.** For all x ∈ X, free ℓ, hook places e, and g ≠ g′ numbers of S, both different from x in F_x. "(g)", "(g, g′)": also with the further factors ι(|·−g|), or ι(|·−g|)ι(|·−g′|), at the variable marked •.

| test | sum | versions | ideal value Φ° |
|---|---|---|---|
| R | Σ_• (c(•)/m)·ι(•) | –, (g), (g, g′) | 1 |
| F_x | Σ_• J_I(x, •)/(2c(x))·ι(•)ι(\|x−•\|) | –, (g), (g, g′) | 1 |
| H_ℓ | ½·Σ over **ordered** (•, y), \|•−y\| = ℓ, of J_I(•, y)ι(•)ι(y) | –, (g), (g, g′) | I(ℓ) |
| K_x, each kind | Σ_e α(x, e)ι(e)ι(\|x−e\|) | – | 1 |
| K^e, each hook place | (h/m)·Σ_• c(•)α(•, e)ι(•)ι(\|•−e\|) | –, (g), (g, g′) | 1 |
| K^ℓ, each kind | (h/m)·Σ over (•, e), \|•−e\| = ℓ, of c(•)α(•, e)ι(•)ι(e) | –, (g), (g, g′) | H_s(ℓ) or H_p(ℓ) |

(h = h_s or h_p; for pairs, e runs over edges with an end, and ι(e) is that of the edge. In H_ℓ the marked variable is the upper node; this is A2's R3.)

**Follower tests.** For a number x let V_i(x) = (waiting leaves at the inner node on x, if there is one)+ρ_i c(x)ι_i(x)/m, where ρ_i is the number of waiting leaves at inner nodes in pieces not yet placed. V*_i(x), one for each kind, is the same for the spare hooks of that kind in place of waiting leaves, multiplied by m/h*, h* the number of those spares. So V ≤ n^(c₁)+1 and V* ≤ n^(c₂/2+c₁)·O(1), both at most P.

| test | sum | number of parameters |
|---|---|---|
| (S1) slot, x ∈ X | Σ_y J(x→y)/(ρc(x))·ι(y)ι(\|x−y\|) | 1 |
| (S1) number, y ∈ X | Σ_x J(x→y)/(ρc(x)(1−c(y)))·V(x)ι(\|x−y\|) | 1 |
| (S1) length, ℓ free | Σ over ordered pairs at distance ℓ of J(x→y)/(ρc(x)J(ℓ))·V(x)ι(y) | 1 |
| (S2′), (S3′), (S4′) | (1/n)Σ or (1/n²)Σ over the parameters in the ranges of §6, of the product of V(·) for the new slots, ι(·) for the new numbers and lengths | 1 or 2 |
| open places: each hook place e (and end) | (1/n)Σ_x V*(x)ι(\|x−e\|) over \|x−e\| ≤ 0.52N | 1 |
| other spares (A2's R4): each x ∈ [0, N], each parity | (1/n)Σ_y ι(y)ι(\|x−y\|) over y of that parity, 0 < \|x−y\| ≤ N/2 | 1 |

Each has at most 90 factors. For followers Φ° is the value at the start before S is placed. There are n^(O(1)) tests. All terms have weight at most P/n (one parameter) or P/n² (two). A given element lies in O(1) terms of a sum with one parameter, or O(n) of one with two.

### 4.4 The start

Before S is placed all ι of free elements are 1, and J_I, J, α, c live on free elements at free distances; |·−g| ≤ 3N/4 is free. V = ρc(x)(1+o(n^(−1/3))). So every core test has its ideal value by (L1), (L2), up to the terms left out: O(1) of them, each at most P/n. (R: Σc = m. F: Σ_yJ_I = 2c. H_ℓ: I(ℓ). K_x: α is a law. K^e: (L1). K^ℓ: definition of H.) The (S1) tests have the value 1 by (L1) and the definition of J(ℓ). Placing S uses at most 2|S| elements and changes each test by O(|S|P/n). So

> |Φ₀−Φ°| ≤ n^(−1/3) for all tests.

No probability is involved, and Base Lemma 4 is not needed. (Its exceptional lengths g, M−g came from the random start; here "number y" and "length y" are independent of each other at the start.)

### 4.5 Every choice is spread out

Call a time **good** if |Φ_i−Φ°| ≤ n^(−2γ/3) for core tests and ≤ n^(−γ/2) for follower tests. All of §§4.5–4.6 is at a good time, for one piece C with k nodes. The normalisers of the draw are R, F_x, K_x (with g, g′): at least ½. So, given the nodes before, **each node is at a given number or hook place with probability at most P/n** (for a hook place: α·ι(e)ι(ℓ)·2). Consequences, as in Base 6.1 with hooks added:

* **(a)** A given element is used with probability at most kP/n.
* **(b)** Two given elements are both used with probability at most k²P/n²+τP/n, τ ≤ 2 the number of nodes that touch S. *Proof.* Each is used by an item: a node (its number or hook place), an edge to a parent, an edge to S. For items at different lower nodes see Base 6.1(b), word for word. New: *one hook w with parent on x uses both the hook place e and the length ℓ.* Then x is one of at most 4 numbers (two ends, two sides). If the parent is in C this has probability at most 4(P/n)², since x is drawn first and then w; if the parent is in S, the piece is w alone and the bound is P/n, counted in τP/n. One inner node touching S that uses its number and its length to S, or two lengths to S: the term τP/n, as in Base.
* **(c)** P(not 𝒢) ≤ Pk²/n ≤ Pn^(−2γ) < ½. (Each collision of two items fixes at most 4 values of the later node.)
* **(d)** One piece changes a test by at most kP/n, whatever happens. (At most 3k+2 elements are used; the others change by a relative amount O(k/(βn)).)

### 4.6 Laws and drift; K₁ does not depend on c₂

Let e_i = max(n^(−1/2), |Φ_j−Φ°| for j ≤ i and core tests Φ). "O(e)" has a constant depending on κ₀ only.

**Inner nodes.** W(x, y) = J_I(x, y)ι(x)ι(y)ι(|x−y|) is symmetric, and Σ_yW = 2c(x)ι(x)F_x. With π(x) = c(x)ι(x)/m, Base 6.2 applies with h, n′, k there replaced by c, m, J_I (and 2h(x) by 2c(x)): *every inner node that does not touch S is on x with probability π(x)(1±O(e)), at every depth.* The points of that argument: one step of the draw maps the law fπ* (π* = ιcF/Σ) to f̄π*, where f̄ is an average of values of f, so the error does not grow; below the top on g one needs F(g) or, if it touches both, F(g, g′); a second touching node r has the law π(y)ι(|y−g′|)(1±O(e)), and its children again π by F(g′); a path meets at most these two.

**Edges between inner nodes** whose lower node does not touch S: the pair (x, y) (upper, lower) has probability W(x, y)/(2m)·(1±O(e)), or this times ι(|x−g|) and so on. So length ℓ occurs with probability ι(ℓ)H_ℓ/m·(1±O(e)) = **ι(ℓ)I(ℓ)/m ± O(e/n)**.

**Hooks** (A2's R1). Let the neighbour of the hook be an inner node on •, not touching S. The hook takes the place e with probability

> Σ_• π(•)(1±O(e))·α(•, e)ι(e)ι(|•−e|)/K_• = (ι(e)/h)·K^e·(1±O(e)) = **(ι(e)/h)(1±O(e))**,

a relative error. It takes length ℓ with probability

> Σ_{|•−e|=ℓ} π(•)α(•, e)ι(e)ι(ℓ)/K_•·(1±O(e)) = (ι(ℓ)/h)·K^ℓ·(1±O(e)) = **ι(ℓ)H_s(ℓ)/h ± O(e/h)** (or H_p),

because K^ℓ has the absolute error e and ι(ℓ) ≤ 1/κ₀. *There is no factor P or 1/β in the error:* the factor ι(e) sits inside the test K^ℓ. If • touches g (g′), use the versions (g), (g, g′).

*Exceptional items,* at most O(1) per piece, for which only (a) is used: the numbers of the top and of a second touching node, the edges to S, the edge down to the second touching node, and a hook whose neighbour is in S.

**These are the rates at which A, B, 1−σ, 1−σ′ drop.** Let C have k₀ inner nodes, k_s star hooks, k_p pair hooks, k* = k_s+k_p. When C is placed, A(x) drops by k₀c(x)/m, B(ℓ) by k₀I(ℓ)/m+k_sH_s(ℓ)/h_s+k_pH_p(ℓ)/h_p, 1−σ by k_s/h_s, 1−σ′ by k_p/h_p. So for an unused element the expected change of ι is ι·[relative drop − P(used)] to first order (Base 6.4, "A factor ι"), and the first-order terms cancel:

> |E Δι| ≤ C·ι·e·q_C+(P/n+k²P/n²), q_C := k/n+k_s/(h_s(1−σ_i))+k_p/(h_p(1−σ′_i)).

(For a length: errors O(e k₀/n)+O(e k*/h), with ι ≤ 1/κ₀, so relative to ι they are at most C·e·q_C. For a hook place: relative error e times k_s/(h_s(1−σ)).)

**Factors V, V\*.** Base 6.4, "A factor V", with cherries replaced by waiting leaves (or spares): let C have κ_C waiting leaves. For unused x with V = ρ_ic(x)ι(x)/m, the expected number of waiting leaves put on x is κ_C·c(x)ι(x)/m, up to errors, and otherwise V becomes (ρ_i−κ_C)c(x)/(mA_{i+1}); the first-order terms cancel. It is linear in the number of leaves a node carries. The error is at most P·e·q_C+P/n+k²P/n².

**Whole tests.** Multiply out as in Base 6.4 ("A product", "A whole test"); by the rule of §4.3 the elements in a term are different, and no term has V(x) and ι(x) at one x, so (b) covers all terms with two changes. Conditioning on 𝒢 costs at most 4P(not 𝒢)·kP/n. With ω(C) = P/n+k²P/n²+k³P/n²:

> **core tests:** |E(Φ_{i+1}−Φ_i | past)| ≤ K₁·e_i·q_C+ω(C);  (G)
> **follower tests:** |E(Φ_{i+1}−Φ_i | past)| ≤ P·e_i·q_C+ω(C).

*K₁ depends on κ₀ only:* a core test has at most 4 factors, each changing on average by C·e·q_C relative to itself, and its value is at most 2; the constants in the laws come from normalisers 1±e and from ι(ℓ) ≤ 1/κ₀. P enters only through ω(C). For pieces that are a hook at a node of S use (d).

*Total of ω.* At most |S|n^(c₁) pieces, Σk ≤ n, k ≤ L: Σω ≤ P(3n^(−1/2+γ+c₁)+L/n+L²/n) ≤ 3Pn^(−2γ), and the one-node pieces at S add at most |S|n^(c₁)P/n.

*Total of q_C.* Σk/n ≤ 1. Σk_s/(h_s(1−σ_i)) is a sum for ∫ds/(1−s) up to 1−β, with steps at most L/h_s ≪ β: at most ln(1/β)+o(1). The same for pairs. So Σq_C ≤ 2+2ln(1/β).

### 4.7 The stopping time

*(Base 6.5.)* Let T be the first time that is not good. The sums of Φ_{j+1}−Φ_j minus their conditional means, up to T, are martingales with steps at most 2kP/n; Σ(2kP/n)² ≤ 4P²L/n = 4P²n^(−1/2−γ). By Azuma's inequality (form with a maximum) all n^(O(1)) of them stay below n^(−1/5) with probability 1−o(1), as n^(−2/5+1/2+γ) = n^(1/5). On this event, for i ≤ T and core tests,

> |Φ_i−Φ°| ≤ δ₀+K₁Σ_{j<i}e_jq_{C_j}, δ₀ = n^(−1/3)+2n^(−1/5)+4Pn^(−2γ)+n^(−1/2) ≤ 10P·n^(−γ),

so (discrete Gronwall) e_T ≤ 10P·n^(−γ)·exp(K₁(2+2ln(1/β))) = 10e^(2K₁)·n^(−γ+K₂c₂+2K₁c₂) ≤ n^(−2γ/3)/2 for large n, more precisely ≤ C·n^(−3γ/4), by the choice of c₂. For follower tests: δ₀+P·e_T·(2+2ln(1/β)) ≤ n^(−3γ/4+γ/8)·C·ln n < n^(−γ/2)/2, as K₂c₂ ≤ γ/8. If T ≤ the last time before the last piece, T itself would be good: a contradiction. The last piece changes tests by at most LP/n. **So with positive probability all pieces are placed and all tests are within n^(−γ/2) of Φ°.** Fix such an outcome. Nothing is random from here on.

### 4.8 The spares

Now 1−μ = O(n^(−c₂/2)) (the 15⌈n^(1−c₂/2)⌉ missing nodes and S), 1−σ, 1−σ′ = β+O(1/n); ρ_i = 0, so V(x) is the number of waiting leaves at the node on x, and V* that of spares, times m/h*.

**Open hook places.** Exactly ⌈βh_s⌉ star places and ⌈βh_p⌉ single edges are open. Fill them one after the other with spares of the kind. For e (pairs: with the end that the test uses) the test had at the start the value (1/n)Σc(x) ≥ a constant, so it still has at least half; as ι ≤ 1/κ₀, at least C^(−1)·h* ≥ C^(−1)n^(1−c₂/2) spares of the kind have their neighbour on an x with |x−e| free. The steps before used at most O(βn) lengths and spares, and each spoils at most 4n^(c₁) of these spares. As n^(1−c₂+c₁) is smaller than n^(1−c₂/2) by a power, there is always a choice.

**The other spares**, ⌈n^(1−c₂/2)⌉ of each kind, and last a pair. The hook (star centre, or q), whose neighbour is on x, gets a free number y with |x−y| free and at most N/2. By the test for x, both parities offer at least C^(−1)n values y, and the steps before spoil O(n^(1−c₂/2)). Its leaves (12, or 1) become waiting leaves with slot y.

**Effect on the tests.** O(n^(1−c₂/2)) elements are used, and slots added, after the last piece. The factors in (S1)–(S4′) are now at most n^(c₁)+12 (V) and 1/κ₀, so each of these tests changes by at most

> C·n^(−c₂/2+90c₁) ≤ n^(−c₂/3).  (4.1)

**Parity.** Let A be the slots (with multiplicity), Y the free numbers, 𝔻 the free lengths that are left. Every node not placed is a waiting leaf, and has the one edge that is not placed: |A| = |Y| = |𝔻|. The numbers 0, …, N and the lengths 1, …, N have the same sum, and a length has the parity of the sum of its ends. So

> ΣA+ΣY+Σ𝔻 ≡ Σ (1+deg s)·(number of s) over the placed nodes s, deg = degree in the whole tree  (mod 2).

(A placed node s occurs deg(s) times, in ΣA for its waiting leaves and in Σ𝔻 for its placed edges, and once in ΣY.) The last spare's q has degree 2, so weight 3; its leaf is included. **Choose the parity of its number so that ΣA+ΣY+Σ𝔻 is even.**

## 5. The finish, allowing long lengths

Notation of Switches, §§1, 2, with its P now P_F = n^c, c ≤ 10^(−6). (Its proofs use only upper bounds on c, and P → ∞: the exponents in its "Plan", 12c < κ and 4c < κ in its §§3, 4, and (1−c)/900 > 0.0011 in its §5.) Slots, numbers, lengths are **elements**, D the set of lengths. A length above N/2 is **long**; call every other element *usable*.

* **(S2′)** Every element lies in at least n/P_F triples of H; every even element v lies in at least n/P_F triples of H with three even elements in which no length other than v is long.
* **(S3′)** Switches (S3), with f and f′ usable.
* **(S4′)** Switches (S4) for lists without long lengths, where the pairs contain no long length.

**(S1)**: as in Switches, with P_F.

**Theorem 3.** *For n large: if (S1), (S2′), (S3′), (S4′) hold and ΣA+ΣY+ΣD is even, the leaves can be matched to Y so that the lengths |a−y| are exactly D, each once.*

*Proof.* We go through Switches §§3–5. What is not mentioned stays as it is there.

| place in Switches | change | why it works |
|---|---|---|
| §2, (S0) | each class of usable elements has at least n/P_F values | same proof: take v ∈ Y, then v ∈ A, as lists of one in (S4′) |
| §3, F¹, F² , Y* | all taken from usable elements | (S0); for F², (S2′) for even slots v gives n/P_F·n/P_F triples of three even usable elements |
| §3, (F-a) | for every even v, long or not | (S2′): the two others are usable |
| §3, (F-b), (F-c) | for all odd u ≠ u′, long or not | (S3′): f, f′ are usable. The counts in (F-c)(i)–(v) are upper bounds and need nothing |
| §3, the pattern | lists are neighbours in F or Y*, or their analogues, so usable; pairs usable | (S4′). Private lengths \|t\|, \|g+t\| may be anything |
| §4, Lemma 2 | see below | |
| §5 | U may contain long elements | they are covered by (F-a), or by (F-b), (F-c), and nothing else is asked of them |

*Lemma 2 of Switches, new form:* ‖f−k‖² ≤ C·P_F⁶·𝓠(f) for some trivial k. Steps 1 to 3 there use (S0) and (S4) for lists of one and two only for slots, numbers and usable lengths here; the counts of roles in Step 1 are upper bounds. They give a trivial k with

> Σ (f_v−k_v)² ≤ C·P_F⁵·𝓠 over all slots, numbers and usable lengths v in V′.

Let z ∈ V′ be a long length. By (S2′), and since each of the O(n^(1−κ)) elements of the reserve is with z in at most 2 triples of representatives, z lies in at least n/(2P_F) triples e = {a, y, z} of H′. Since k_z = −k_a−k_y,

> f_z−k_z = s(e)−(f_a−k_a)−(f_y−k_y), so (f_z−k_z)² ≤ 3s(e)²+3(f_a−k_a)²+3(f_y−k_y)².

Take the mean over n/(2P_F) such triples and add over z. As w ≥ 1/(P_Fn) on H, Σ_e s(e)² ≤ P_Fn𝓠; and a slot or number is in at most 2n triples (Switches (B2)). So

> Σ_{z long}(f_z−k_z)² ≤ (6P_F/n)·[P_Fn𝓠+2n·C·P_F⁵𝓠] ≤ C′·P_F⁶·𝓠.

*Lemma 1 of Switches:* now ‖f‖₂ ≤ CP_F⁶(3n)^½·b with b = max|β| ≤ 2P_F^(−10), and the step from the mean to the maximum gives |f_v| ≤ 2(1+C·P_F⁸)b = O(P_F^(−2)), still at most 1/6 for large n. The rest is unchanged. ∎

*Long lengths are not too long* (Switches §7): a free length has N−ℓ ≥ 36U, a constant share of n. So this is not in conflict with (S1).

## 6. The conditions hold

A, Y, D = 𝔻 as at the end of §4. H: the triples (slot on x, number y, length ℓ = |x−y|) with J(x→y) > 0, and

> w = J(x→y)/(ρc(x)(1−c(y))J(ℓ)).

It depends on values only. By (L3) it lies between 1/(Cn) and C/n: within [1/(P_Fn), P_F/n]. At most n^(c₁)+12 ≤ P_F slots have one value.

**(S1).** At the end ι(y) = 1/(1−μc(y)) = (1+O(n^(−c₂/2)))/(1−c(y)) for free y, and by (L2) ι(ℓ) = (1+O(n^(−c₂/2)))/J(ℓ) for free ℓ. So the three (S1) tests are the three sums Σw at a slot, a number and a length, up to such factors. By §4.7 and (4.1) they are 1±n^(−γ/2)±n^(−c₂/3). As 10c ≤ c₂/6, this is 1±P_F^(−10).

**(S2′)–(S4′): method.** Each is a count of parameter values for which certain *new* elements are all present and certain edges are in H. If for a constant share ξ of the parameters all new elements are free and all edges have J > 0 by (L4), then the test has Φ° ≥ ξ·(κ₀/3)^90 (V = ρc at the start), so at least half of this at the end. At the end each factor is 0 if the element is not present, and otherwise at most 13n^(c₁) or 1/κ₀. So the number of parameter values with everything present is at least n^(1 or 2)·C^(−1)·n^(−90c₁) ≥ n^(1 or 2)/P_F, since 90c₁ < c/2. Slots are counted by values, that is, with representatives. **So only ranges have to be given.**

*Ranges in which everything is free:* [31U, N−21U] ⊇ [N/32, 31N/32], as 31U ≤ 11εn; all lengths ≤ N/2. All edges below have length ≤ N/2, so (L4)(a) applies, except those named "(b)", which are the pairs of (L5). *Near middle* of x: [3N/8, N/2] if x ≤ N/2, otherwise [N/2, 5N/8]; its distance from x is at most N/2. *Low middle:* M₀ = [3N/8, 7N/16].

**(S2′).**

| element v | parameter | others |
|---|---|---|
| slot (or number) x | y free, of the parity of x, within N/2 of x | number (or slot) y, length \|x−y\|, even |
| length ℓ ≤ N/2 | x ∈ [N/32, 31N/32−ℓ], even if ℓ is even | slot x, number x+ℓ |
| long length ℓ, place z | x ∈ I(z), even if ℓ is even | slot x, number x+ℓ (b) |

**(S3′).** u, u′ are different odd elements. p, q are odd, e, f, f′ even. l, l′ are the values of lengths u, u′; otherwise u, u′ stand for the numbers. For "number, number", "number, length" exchange slots and numbers. The pair (u, u′) may be taken in either order.

| u, u′ | p | q | e | f | f′ |
|---|---|---|---|---|---|
| slot, slot | number, near middle of u | length in [N/16, N/8] | slot p+q | length \|u−p\| | number u′+q if u′ ≤ N/2, otherwise u′−q |
| slot, number | number, near middle of u | slot, near middle of u′ | length \|p−q\| | length \|u−p\| | length \|u′−q\| |
| slot, usable length | number, near middle of u | slot in M₀ | length \|p−q\| | length \|u−p\| | number q+l′ |
| two usable lengths | slot in M₀ | number in M₀ | length \|p−q\| | number p+l | slot q+l′ |
| long length, slot | slot, odd end of a pair of length l (b), at the end where u′ is | number, near middle of u′ | length \|p−q\| | number, the other end of the pair | length \|u′−q\| |
| long, usable length | slot in I(N−l) | number in M₀ | length \|p−q\| | number p+l (b) | slot q+l′ |
| two long lengths | slot in I(N−l) | number in I(N−l′) | length \|p−q\| | number p+l (b) | slot q+l′ (b) |

*Checks.* u odd length, p odd: the other end is even. e = |p−q| is even, and p+q is even. *Everything free:* u′±q ∈ [N/16, 15N/16] in row 1; q+l′ ≤ 7N/16+N/2 = 15N/16. *Lengths ≤ N/2:* I(z) for z ≤ N/2 lies in [11U, N/4+4U], or mirrored; so |p−q| ≤ N/2 in rows 5 to 7. f, f′ are never long. In each row p and q run through a constant share of n, given ε.
*Coincidences* (terms left out; also e = 0, or two of e, f, f′ equal): each is one linear equation in (p, q), not an identity, so costs O(n) of the pairs:
row 1: p = u, p+q = f′; row 2: p = q, p = u, q = u′, |p−q| = |u−p| or |u′−q|, |u−p| = |u′−q|; row 3: p = q, p = u, q = q+l′ (never), |p−q| = |u−p|; rows 4, 6, 7: p = q, f = f′; row 5: p = q, q = u′, |p−q| = |u′−q|. A slot that is odd and a number that is even never coincide.

**(S4′).** Switches §1: a₁ = (a+y−z)/2, y₂ = (a+y+z)/2, y₁ = a₁−t, a₂ = y−t, g = (z−y+a)/2; the five edges have lengths |t|, |g+t|, |g+t|, |t|, z.

| list of | pair | a₁ | y₂ | \|g\| at most |
|---|---|---|---|---|
| usable lengths z_i | a, y ∈ [3N/8, 5N/8] | [N/8, 5N/8] | [3N/8, 7N/8] | 3N/8 |
| slots a_i | y ∈ [3N/8, 5N/8], z ≤ N/8 | [N/8, 13N/16] | [3N/16, 7N/8] | 3N/8 |
| numbers y_i | a ∈ [3N/8, 5N/8], z ≤ N/8 | [N/8, 13N/16] | [3N/16, 7N/8] | 3N/8 |

**Values t:** |t| ∈ [N/32, N/16], with t > 0, except for a list of numbers with y_i < N/2: there t < 0. So |g+t| ≤ 7N/16.

| case | y₁ | a₂ |
|---|---|---|
| lengths, slots (t > 0) | [N/16, 25N/32] | [5N/16, 19N/32] |
| numbers, y ≥ N/2 (t > 0) | [N/16, 25N/32] | [7N/16, 31N/32] |
| numbers, y < N/2 (t < 0); here a₁ ≤ 9N/16 | [5N/32, 5N/8] | [N/32, 9N/16] |

So everything new is free and all edges have length ≤ N/2, **for every element v in the list, also one next to the front.** (With t from 1 on, as in Switches §6, y₁ or a₂ can fall into the front's cells: A2's R5.)

*Two tests.* *Pairs:* for each list of at most 40 (or of one or two) free values of one kind and parity, and the wanted parities: (1/n²)Σ over the pair of the product of its two factors and those of a₁, y₂ for each member: at most 82 factors. *Values t:* for each (a, y, z) in these ranges with even sum, a₁ ≠ a and a₁ ≠ y: (1/n)Σ_t V(a₂)ι(y₁)ι(|t|)ι(|g+t|). There are n^(O(1)) tests.

*Coincidences in the pairs test,* for members i, j of the list; each is one linear equation:

| list of | equations |
|---|---|
| lengths | a = y; a₁ = a or y₂ = y (y−a = z_i); a₁ = y or y₂ = a (a−y = z_i); a₁ = y₂ would need z_i+z_j = 0: never |
| slots | a₁ = y or y₂ = a_i (y+z = a_i); a₁ = a_i or y₂ = y (y−z = a_i); a₁ for i = y₂ for j: 2z = a_i−a_j |
| numbers | a₁ = a or y₂ = y_i (a+z = y_i); a₁ = y_i or y₂ = a (a−z = y_i); a₁ for i = y₂ for j: 2z = y_i−y_j |

For different members the a₁ are different, and so are the y₂. Leaving these out, a₁ ≠ a and y₂ ≠ y hold, as "switchable" asks.
*In the values test:* a₂ = y₁ holds for all t if a₁ = y, and for no t otherwise. If a₁ = y the slot a₁ and the number y would both be present, which is impossible; such triples are left out above. |t| = |g+t| only for t = −g/2, since g = a−a₁ ≠ 0; g+t = 0 for one t.

So for every list of present elements at least n²/P_F pairs have all their new elements present; the edge a₁–y₂ is in H; and for every such triple at least n/P_F values t have the other four edges in H. This is (S4′). ∎

**Proof of Theorem 1.** By Theorem 3 the waiting leaves take all remaining numbers and lengths, each once. So every number 0, …, N and every length 1, …, N is used exactly once. ∎

## 7. Random trees have the five properties

T is uniform among the n^(n−2) labelled trees. A **pendant copy** of a rooted tree R with k nodes: k nodes of T that span a copy of R and are joined to the rest of T by exactly one edge, at the root.

*Mean.* There are n!/((n−k)!·aut R) possible copies, and each is pendant in (n−k)^(n−k−2)·(n−k) trees (a tree on the other labels, and the node to join to). So the mean number is (1+o(1))·n^k·(n−k)^(n−k−1)/(aut R·n^(n−2)) = (1+o(1))·n·e^(−k)/aut R.

*Pairs.* Let two different pendant copies of R sit in one tree. Each is one side of an edge of T. If their node sets meet, neither contains the other properly (same size), and equal sets give equal copies; so their union is everything, and n < 2k. So for n > 2k they are disjoint, and not joined to each other (that needs n = 2k). There are (n−2k)^(n−2k−2)·(n−2k)² trees for two given disjoint copies. The second moment is (1+o(1))·mean². By Chebyshev the number of pendant copies is (1+o(1))·n·e^(−k)/aut R with probability 1−o(1).

| property | R | number, about |
|---|---|---|
| 4 | one node | n/e; and 1/e−1/3 > 0.034 |
| 2 | a centre (root) with 12 leaves, k = 13 | n·e^(−13)/12! ≥ 4.7·10^(−15)·n |
| 3 | an edge, one end the root, k = 2 | n·e^(−2) |
| 1 | v (root) with 6 leaves and a neighbour u with 5 leaves, k = 13 | n·e^(−13)/(5!·6!): at least one |

*Property 5.* deg−1 is the number of times the label occurs in the Prüfer code. P(some label occurs at least k times) ≤ n·C(n, k)·n^(−k) ≤ n/k!, which tends to 0 for k = ⌈log n⌉; and log n+1 < n^(c₁) for large n.

With δ = 10^(−15) all five hold with probability tending to 1. By Theorem 1, Theorem 2 follows. ∎ (Counts of this kind are classical: leaves, Rényi 1959; fringe subtrees, Aldous 1991.)

## 8. Reader B's own check: **stands with changes**

No gap was found. The first version is right after the repairs of A1 and A2 and the small ones below, all built in. 

**What remains machine-only.** Lemma 1, T1–T7: a table with 0.35μ or more to spare. I did not look for a table made by hand. Everything else is by hand, from Front, Base, Switches and the theorems quoted there (Ehard–Glock–Joos; Montgomery), whose proofs I did not check.

**Steps that no referee has read in this form.** A fresh reader should start here.

1. *§3.7, the chain at the middle.* Blocks of U to 2U numbers, partner blocks always different: the pairs x = y never occur, and the repair is done once, not repeated.
2. *§3.7, step (0).* Thin numbers and x\* are repaired first. ψ has its margin on the 31 place cells 50 to 80; cell 81 does not have it (0.00115).
3. *§3.6, Lemma 3.* The count for the mixture of the two far laws, with the parity classes written out, and f₁ = 4.5 derived from the table's own residuals.
4. *§3.4.* The convex set for c no longer contains 10^(−4), and its constants do not depend on C₁.
5. *(L4), (L5).* (L4) as first written is false for thin numbers with small places; it is now three cases, and (L5) gives the pairs for each long length.
6. *§4.3.* All tests listed; the left-out terms are a rule for every test. One coincidence is an identity in t (a₂ = y₁ if a₁ = y); it is excluded already in the choice of the pair.
7. *§4.8.* After the last piece the factors are bounded by n^(c₁) and 1/κ₀, not by P = n^(K₂c₂). With P the change would not be small.
8. *§6, tables.* |t| ≥ N/32 (A2's R5 bounds t from above and leaves a share of the t; with a lower bound too, nothing new falls into the front for any member of any list); q ≤ 7N/16 for usable lengths (otherwise q+l′ can reach the high end).
9. *§5.* P_F⁶ in Lemma 2 and P_F^(−2) at the end, as A2 found.

**By program** (all mine, written from the statements; [output](check_almost_all_B/output.txt); controls, except the table). About two minutes: [`run.sh`](check_almost_all_B/run.sh).

* [`law.cpp`](check_almost_all_B/law.cpp): the law of §3 as numbers, with x\*, the mixture, the fixed point and **the chain repair of the text** (A1 used a least-squares repair), for three N that A1 did not use. Sums at 140 numbers and 60 lengths are added up again entry by entry.

| K, N | N/U | largest \|c−⅔\|, middle | flux/U, strip | least partner entry × U, ends: leaves / inner | from cell 90 on, with the middle |
|---|---|---|---|---|---|
| 4; 40,111 | 1,486 | 0.027 | 0.44 | 0.0008 / 0.0002 | **−0.0039 / −0.0030** |
| 6; 2,430,013 | 10,000 | 0.0040 | 0.063 | 0.0020 / 0.0018 | 0.0013 / 0.0017 |
| 6; 12,150,067 | 50,000 | 0.0008 | 0.016 | 0.0020 / 0.0018 | 0.0020 / 0.0020 |

  The flux goes down like U/N until it meets the term log n/U, and the least entries go up to the table's margin 0.00215. In the first line ε = 0.002 is too large for the chain, and the repair fails; that agrees with "ε below an absolute constant". (L1) holds to 10^(−7) and (L2) to 10^(−12) in all three. The last two columns are lower bounds for all partner pairs, not samples.
* [`ranges.py`](check_almost_all_B/ranges.py): every row of the tables in §6 with the real front, U = 3 and 9, N = 3,000 to 20,000, for elements next to both ends, the longest and shortest lengths and random ones: all new elements free, all parities right, all edges allowed by (L4); only the listed coincidences occur.
* [`table_B.py`](check_almost_all_B/table_B.py): T1–T7 and (2.1) in fractions.

*Not done:* no run of the whole construction (it starts at astronomically large n).
