# Trees in which a fixed share of the nodes are leaves (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_every_leafy_tree.md) · builds on [`almost_all_B`](../../notes/proofs/almost_all_B_31dec.md) ("**AA**" below; its section numbers and words are used) and [`BEYOND.md`](BEYOND.md)

*Read by referee A ([report](../../tools/meet/referee/leafy_A.md)): sections 1 and 2 stand; section 3 needed three small repairs and Lemma 2 one; all four are made below, marked R1 to R4. The referee did not re-prove the placing (AA §§4–6) with extra stars. Reader B is still to come.*

## 0. What was found

**Theorem 1 (unrefereed; one step is a table checked by computer).** *For every δ > 0 there are c₁ > 0 and n₀ such that every tree on n ≥ n₀ nodes with the following properties is graceful:*

1. *two neighbouring nodes u, v with at least 5 leaves at u and at least 6 at v;*
2. *at least δn nodes with exactly 13 neighbours, 12 of them leaves;*
3. *at least δn nodes with exactly two neighbours, one of them a leaf;*
4. *at least **(1/5+δ)n** leaves* (AA: (1/3+δ)n);
5. *every node has at most n^(c₁) neighbours.*

**The new idea.** Close to the front the numbers need nodes with up to about 2.4 neighbours on average. AA gets them from a leaf share of 1/3 in the *whole* tree. But they are needed only on a small share εn of the numbers. So put **extra stars** there: a star brings 12 leaves, and its own edge to the rest of the tree may be long. About 1.4 U extra stars are enough (U = the unit, the front has 4.5U hooks).

**How far it goes.** The number 1/5 is only what was computed. For each fixed share 1/k the theorem follows in the same way from one table (Lemma 1 for 1/k). To replace 1/5 by any δ, one lemma is missing; §4 states it, with evidence that it holds and the shape a proof should have. §5 lists the pieces every tree of the target class must contain; for the smallest of them, a node with two leaves, a front was found since, when eight of them hang on a path ([`FRONTS.md`](FRONTS.md)).

![left: which nodes stand at which distance from the end; right: how fast the share of leaves may come down](../../figures/leafy.png)

*Left: the table of §2. A real tree with a front, and its linear diagram: [61 nodes](../../figures/no_stars_front.png). Right: the taper of §4.*

### 0.1 Words (others as in AA)

| handle | plain meaning | example |
|---|---|---|
| extra star | a node with 12 leaves, all waiting, that stands behind the front; its 13th edge goes to an ordinary inner node | 1.37U of them |
| s(x) | the share of number x given to extra star centres | about 0.4 at most |
| c(x) | the share given to ordinary inner nodes | 0.8 far from the ends |
| r | waiting leaves per ordinary inner node; far away the leaf share is λ = r/(1+r) | r = ¼, λ = 1/5 |
| taper | the zone in which the leaf share comes down to λ | |
| leg | a bare path from a leaf to the first node with 3 or more neighbours | |

## 1. The balance at one number

A free number is a leaf, an ordinary inner node or an extra star centre. Leave out, for the moment, the hook edges and the stars' own edges. Then x carries 2c edges between inner nodes, sends rc+12s leaf edges, and receives 1−c−s. With D(x) the total,

> D = 1+(1+r)c+11s, that is c = (D−1−11s)/(1+r).  (1)

So s can be prescribed and c follows from D.

*The sums are right.* Let h₁ = Σs and m_L = rm+12h₁. The free numbers are m+h₁+m_L, the free lengths h₀+h₁+m+m_L. If all lengths are filled, ΣD = 2(m+m_L), and by (1) Σc = (2m+2m_L−(m+h₁+m_L)−11h₁)/(1+r) = (m+m_L−12h₁)/(1+r) = m. ∎

## 2. The table

**Lemma 1 (computer-assisted).** *[`leafy_law_1_5.json`](leafy_law_1_5.json) holds densities as in AA §2 (parts I, 1, 2; triangles; thin set; periodic from place 160 on; |i−j| ≤ 60) with leaf share λ = 1/5, and with s ≥ 0 read off as 1−(leaf total)−½(total of part I), so that:*

| | statement |
|---|---|
| places | totals ½ on [36, 39) and 1 above, error below 10^(−6); the far law is exact, on both parities, with parts 1 and 2 of total 1/5 on each triangle |
| numbers | wanted (by (1)) minus present: at most 2·10^(−6) each; the sum of all, with the correction of the places, at most 0.0008; inside high cells a wobble of at most 0.0063+0.0027 |
| shares | c ≥ 0.049, leaf share ≥ 0.05, c+s ≤ 0.95 |
| stars | 0.683714U at the low end, and the same at the high end |
| flux | parts 1 and 2 of the far law each carry 5.8674 = 4.5+h₁/U |
| margin | μ = 0.0012 for \|i−j\| ≤ 42, and for the thin part on places 50 to 80; two neighbouring cells have at least 26 common partners |

*So the repair of AA §3.7 costs (4·0.0008+0.0090)/26 < 0.0005 = 0.39 μ.*

Made by [`leafy_law.py`](leafy_law.py) (linear program); checked by [`leafy_law_check.py`](leafy_law_check.py) in whole numbers ([output](leafy_law_check.out)). Why finitely many numbers suffice: AA §2, unchanged; s is linear inside a cell, like the other totals. *Run it:* `TAU=.1 SAVE=1 python3 leafy_law.py 160 60 1 5 60000000`.

**The equal numbers of stars at both ends are needed.** By (1), the parents of part 1 minus its leaves, over all numbers below a cut at either end, are

> 4.5+h_L(12−11λ)−h_H(10−11λ) (in units, h_L and h_H the stars at the low and high end),

while hook and star edges take up 4.5+h_L+h_H further in. The two agree exactly if h_L = h_H. My first table missed this; the condition is now in the program.

## 3. Proof of Theorem 1: what changes in AA

What is not mentioned stays word for word.

**Parts of the tree (AA §1).** Constants as there, ε also small against the size of the table. h₁ is the even number nearest to 1.367428U. Set aside h₁ further nodes of property 2: the extra stars; all their leaves wait. There are enough, since 3^K+h₁+o(n) < 2εn < δn. An extra star has one neighbour that is not a leaf, and this is an inner node (two stars are never neighbours). Choose the number of the other waiting leaves so that r = ¼+O(1/n). Leaves needed: n/5+O(εn). Extra stars are not counted as inner nodes; like hooks they are lower ends. The extra stars, like the other stars and pairs, are not u, v or neighbours of u or v; this excludes at most 2n^(c₁) nodes (R1; AA §4.1 needs it).

**The function s.** Take s from the table (linear in each triangle row; the thin set has the constant value read off), corrected by O(log n/U)+10^(−6) so that both ends have the sum h₁/2 exactly. s = 0 from cell 112 on.

**Extra stars as a third kind of hook (AA §3.2).** An inner node on x sends an extra star, with probability q(x), to the low number y with probability s(y)/(h₁/2), otherwise to a high one in the same way. Then number y gets extra stars at the right rate: Σ_x c(x)α*(x, y) = (m/h₁)s(y), and the lengths are at most 0.52N. *A node cannot sit on its own number:* in the matrix c(x)α*(x, y) set the diagonal to 0. Rows and columns now lack the same amounts d(x) = c(x)s(x)/(h₁/2) ≤ C/U, with Σd ≥ 1/C at each end. Add, for each end, a symmetric matrix with diagonal 0, row sums d and entries O(1/U²); it exists because each d(x) is only a share O(1/U) of Σd (take u_xu_y off the diagonal and solve for u by iteration). H_*(ℓ) = (h₁/m)Σc(x)α*(x, y) over |x−y| = ℓ is O(ε), so (3.1) holds with another constant. H = H_s+H_p+H_*, φ = 1−(ΣH up to the place)/(h₀+h₁).

**Law (AA Lemma 2).** New form: Σ_yJ(x→y) = rc+12s =: E(x), Σ_xJ(x→y) = 1−c(y)−s(y), and 1−c−s ≥ κ₀. The rest as there.
* *Choice of c (§3.4):* c_new = (D−1−11s)/(1+r). The sum is m by §1. Near the ends D is the table's; elsewhere s = 0, D = 2+O(ε), c = 4/5+O(ε). Distances 90U, 120U, 60U there become 115U, 160U, 70U. The set of the fixed point is new (R2): all c on X with sum m, 0.04 ≤ c ≤ 0.96, and |c−4/5| ≤ C₁ε at distance at least 115U from the ends. (Near the ends D runs from about 1.2 to 6.2.) The sum of c over x ≤ 0.49N is 0.392N+O(εn) < m/2 = 0.4N−O(εn), and over x < 0.51N it is above m/2.
* *Far law G:* s_I = 1−λ, s₁ = s₂ = λ/2 = 1/10. Its margin is 1/500 > μ.
* *Fluxes (§3.6):* the count of S_L, S_H is unchanged (the far law has total 1 on both parities on both triangles): both are 2X−37.5−h(X), h(X) now with H_*. By §2, wanted is 4.5+h₁/U−h(X). The far law carries φ·(4.5+h₁/U), and φ = 1−h(X)U/(h₀+h₁). These agree up to O(1/U), so Lemma 3 holds. This is used for cuts X ≥ 115; below, the partial sums of residuals are at most those of Lemma 1.
* *Repair (§3.7):* with partners |i−j| ≤ 42 and 26 common partners. The cost is at most 0.39μ+C(ε+log n/U). s is held fixed. In AA §3.7, "What it costs", 40 cells become 60 cells, both times (R3), as the table has |i−j| ≤ 60.
* *(L4), (L5):* the same pairs, since 42 ≥ 35.

**Placing (AA §4).** Elements as before. An extra star uses a number and a length.
* A(x) = 1−μ_ic(x)−σ*_is(x), σ* the share of the extra stars placed; B(ℓ) with the further term σ*H_*(ℓ). Both are at least κ₀ to the end: **extra stars do not run low, no spares are needed for them.**
* Further core tests, each with the versions (g), (g, g′): Σ_yα*(x, y)ι(y)ι(|x−y|), ideal 1; for s(y) > 0, (h₁/(m·s(y)))Σ_•c(•)α*(•, y)ι(•)ι(|•−y|), ideal 1, *used multiplied by s(y)*, so that small s does no harm; and the length test as K^ℓ, ideal H_*(ℓ). In each a number occurs once as inner node, once as star; terms with an element twice do not occur, as the diagonal is 0.
* *Laws:* as for hooks in AA §4.6: number y is taken by a given extra star with probability ι(y)s(y)/h₁ ± O(e/h₁), length ℓ with ι(ℓ)H_*(ℓ)/h₁ ± O(e/h₁). These are the rates at which A and B drop. q_C gets the term k*/h₁, with Σk*/h₁ ≤ 1.
* V(x) = (waiting leaves at the node on x)+[ρ_ic(x)/m+12(1−σ*)s(x)]·ι(x). At the start V = E(x). In (S1), ρc(x) is replaced by E(x), and 1−c by 1−c−s.
* The parity count holds for all placed nodes.

**Finish (AA §§5, 6).** w = J(x→y)/(E(x)(1−c(y)−s(y))J(ℓ)). E ≥ rκ₀, so all lower bounds stay constants. The ranges are the same: outside the front's cells everything is free, and all edges used have length ≤ N/2 or are pairs of (L5). ∎

## 4. Every share δ: the missing lemma

> **Lemma M (missing).** *For every k there is k′ ≥ k and a table as in Lemma 1 with leaf share 1/k′, equally many stars at both ends, all shares positive, and repair cost below the margin.*

It would give Theorem 1 with (4) dropped: by (2) there are 12δn leaves anyway. A small share is enough because we choose how many leaves wait. **Smallest open case: any share below 1/5.** A run for 1/8 was stopped by the time limit.

**Why it is not just a limit of tables.** With share 0 far away the linear program ([`leafy_limit.py`](leafy_limit.py)) is infeasible, and a count shows why. Let the cut be at t units, h the stars before it. Counting edges as in AA §3.6, in every plan whose inner edges are centred on the mirror line,

> (leaf edges with parent before t, leaf behind t, and place below 2t), both ends together, twice = 9+2h.  (2)

The leaves in (2) lie between t and 2t. So the leaf share cannot fall faster than about 1/t: **the taper.** Its length is at least of order 1/λ.

**First-order form.** Behind the strip let m(x, y) be the density of leaf edges from x to y, L(z) that of leaf edges at place z. If inner edges stay near the mirror line, the condition at t is

> (leaf share at t)+s(t) = L(2t).  (3)

* *By hand, s = 0:* parents close to the end, leaf share a/t. Then L(z) = 2a/z, and (3) holds exactly. By (2) a·ln 2 = (9+2h)/4. The stars must supply a·ln(t₁/t₀) up to the place where a/t = λ. This is possible with h stars per 12 leaves as long as ln(t₁/t₀) < 12·ln 2 ≈ 8.3, so over a factor of about 4000. (This leaves out what ordinary nodes in the taper send.)
* *Any length:* spread stars over the taper, leaf share ~t^(κ−1), parents at θz and leaves at (1−θ)z. (3) becomes the mean of (1−θ)^(−κ)+θ^(−κ)/12 = 2^κ. At θ = ½ the left side is too large; at θ = 0.3, κ = ½ it is 1.347 < 1.414. So a mixture of the two solves it.
* *Joined to the strip law at the far end:* a linear program for (2), (3) with the stars' supply counted ([`leafy_taper.py`](leafy_taper.py), [output](leafy_taper.out)) is feasible for r = 0.1, 0.05 and 0.02 with at most 0.2U stars.

**Shape of a proof.** One table whose far law is the taper instead of a strip law; then the taper by hand; then one fixed transition at the scale 1/λ, where all leaf densities are small and only first order matters. Not done: second order, the margin of the leaf parts (it is only of order λ/t there), and the table.

## 5. Without stars: which pieces must occur

**Lemma 2 (unrefereed).** *Let a tree on n nodes, not a path, have at least δn leaves, and let B, M ≥ 2 be whole numbers. There are b > 0, C and n₀, depending on δ, B, M only, such that for n ≥ n₀ at least one of these occurs:* (n ≥ n₀ is R4: the star with three leaves is a counterexample for B = 4, M = 2 without it.)

* **(A) busy nodes:** *at least bn legs with at most C nodes hang at nodes that carry at least B such legs;*
* **(B) forks:** *at least bn nodes with 2 to B−1 legs, each with at most C nodes, and exactly one further neighbour;*
* **(C) combs:** *at least bn disjoint paths, each with M nodes that carry 1 to B−1 legs of at most C nodes, at most C nodes in all, and only the two ends joined to the rest.*

*Proof.* Let L ≥ δn be the number of leaves; there are L legs. At most n/C₁ legs have more than C₁ nodes; take C₁ so large that this is at most ηL, η small depending on B, M. Take b ≤ δ/4 and b ≤ ηδ. If (A) fails, at least L/2 short legs hang at nodes with fewer than B of them, so the set X of *all* nodes with 1 to B−1 short legs has at least L/(2B) members. Delete all legs: a tree T₁ with, say, ℓ₁ leaves (if T₁ is one node, that node is busy). A leaf of T₁ has at least 2 legs and one further neighbour.
*If ℓ₁ ≥ 4ηL+2bn/B:* at most ηL of these leaves have a long leg and at most bn/B are busy (otherwise (A)); the others are forks: (B).
*Otherwise* at most 2ℓ₁ nodes of X are leaves of T₁ or have 3 or more neighbours in T₁. The other nodes of X have two neighbours in T₁ and lie on at most 2ℓ₁ bare paths of T₁. Cut each path into groups of M consecutive members of X that have no busy node and no long leg between them or at a member. The number of groups is at least |X|/M−O(ℓ₁+ηL+bn/B), so at least L/(4BM) for small η, b. The groups are disjoint, so at most n/C₂ of them have more than C₂ nodes; choose C₂ large. ∎

(B) and (C) have finitely many shapes, so one shape occurs linearly often. In (A), with n^(c) neighbours allowed, the busy nodes themselves may be only about n^(1−c) many.

**What this means for the front.** (A) with single leaves gives stars with 12 or more leaves, near the present front. *Since then ([`FRONTS.md`](FRONTS.md)):* (B) with two single leaves cannot supply a front alone, but eight such nodes on a path can. The smallest case with no front known is now the comb whose nodes carry one leaf each. The sweep in [`BEYOND.md`](BEYOND.md) §3 for nodes with 1 or 3 neighbours chose its own shapes and does not settle this. No tree of the class without a front was found; I did not prove that one exists or not.

## 6. For the referee

1. §3: extra stars as hooks that land on *numbers*. The diagonal; the tests; V.
2. §2: h_L = h_H, and the count of the flux with s.
3. The checker shares no code with the program that made the table, but the same writer wrote both. A second reading of the file by someone else is needed.
4. (2) is used only to explain; nothing in Theorem 1 rests on §§4, 5.
