# Every tree: all but n^(9/10) of the lengths, and all lengths different with n^(1−c) spare numbers (31 Dec 2026)

**What is shown** (hand proof; it cites one theorem, Molloy and Reed 2000; **not refereed**, no status set here). L = ln n, C = an absolute constant that may change from line to line.

* **Theorem 1.** Every tree on n nodes can be numbered 0, …, n−1 so that at least **n − C·n^(9/10)·L⁵** of its edge lengths are different.
  With at most n^(1/9) edges at a node (so for every bounded degree): at least **n − C·n^(8/9)·L^(1/4)**.
* **Theorem 2.** Every tree on n nodes can be given different numbers from 0, …, n + C·n^(1−c) so that **all** its edge lengths are different, with c = 1/130.

No condition on the tree. Before: at least (1−ε)n different lengths for n > n₀(ε), no rate ([Letzter, Pokrovskiy, Williams 2025](https://arxiv.org/abs/2511.11331)); all
lengths different with (1+ε)n numbers for trees with at most ηn/ln n edges at a node ([Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577)). The first of these papers names
"all lengths different with (1+o(1))n numbers, for every tree" as the natural next step (its §1.1); Theorem 2 is that statement, with a rate. The exponents are not optimised.

![One piece of a real tree in its blocks, and the share of edges that get a length of their own](../../figures/distinct.png)

*Left: a piece of seven nodes from a random tree with 1,000,000 nodes, with the numbers the program gave them; each child lands in its window, opposite its parent (a piece served completely was picked). Right: the runs of §7
([script](../figs/distinct.py)).*

## 1. The idea in five lines

1. Cut the tree into pieces of at most h nodes by removing few nodes (**hubs**). Number the pieces round by round: all roots, then all nodes one step below, and so on.
2. A child goes to a **random block in a window opposite its parent's block**. This alone spreads numbers and lengths evenly, whatever the tree. Which number inside the block is still free.
3. Before starting, deal numbers and lengths at random to the rounds. In its round, a child needs a number of its round, in its block, whose distance to the parent is an unused length of its round.
   That is a matching in a system of triples (child, number, length), almost regular, so almost all children can be served at once.
4. **Why errors do not pile up:** a random set is even against *every* set of parent positions of a given size, also a badly chosen one (second moment, §3). So nothing need be known about how earlier rounds chose
   *inside* the blocks; only counts per block matter, and those are controlled by step 2.
5. The few children left over go to a reserve. In Theorem 1 their length is given up; in Theorem 2 the reserve also holds lengths, and a fresh random block keeps the load even.

## 2. Set-up for both theorems

**Pieces.** Root T. A set S of nodes (**hubs**) containing the root, |S| ≤ 2n/h + 1, leaves components (**pieces**) of at most h nodes: go up from the leaves and cut a node whenever more than h uncut nodes hang at it (itself included);
in Theorem 2 also add the lowest common ancestor of any two hubs (this at most doubles S). A piece is rooted at its top node, whose parent is a hub. After the closure, **at most one hub hangs below a piece**, by one edge, its **tail** (two hubs
below the same piece would have their common ancestor in the piece).

**High hubs.** H = hubs with at least k* pieces hanging at them (Theorem 2: closed under common ancestors, if not empty); |H| ≤ 2n/k*. The others are *low*.

**Rounds.** Round H: tops of pieces at high hubs. Round 0: tops at low hubs. Round j ≥ 1: nodes j steps below the top; j < h. n_j = number of nodes in round j.

**Numbers.** Hubs get numbers in a **zone** [0, Z), high ones in [0, Z_H). Above it lie m **blocks** of B consecutive numbers; M = mB, block a = [Z+aB, Z+(a+1)B). Pieces live in the blocks.

**Windows.** w = 2K+1 ≈ √m. For a node in block a, the *window* is the set of w blocks m−1−a+ξ, |ξ| ≤ K. Let E be the set of blocks a with a < K or a > m−1−K (the window sticks out) or |m−1−2a| ≤ K (the window contains a).
So |E| ≤ 2w. For a ∉ E the window lies on one side of a: put ε = +1 if a < (m−1)/2 and ε = −1 otherwise; then the child's number is y + εd, where y is the parent's number and d the length.
For a top at a hub, ε = +1 always.

**Dealing.** Let q_H, q_j and ρ be densities with q_H + Σq_j + 2ρ ≤ 1.
* *Numbers.* Each number x ≥ Z is put, independently, into X_H, one of the X_j, or Res with these probabilities (else nowhere).
* *Lengths, no high round.* Each length d ≥ Z_H, independently, into D_j, ResD or HubD, with probabilities q_j, ρ, ρ (else nowhere).
* *Lengths, with a high round.* Cut the blocks into **strips** of g consecutive numbers (g divides B) and give each strip t a high hub s(t): with κ = Σk_s, k_s = number of tops at s to be served in round H, hub s gets ⌊(B/g)k_s/κ⌋ strips in every block, the rest go to any
  high hub. Write ℓ(s) for the number of s; the ℓ(s) of high hubs are fixed before the dealing. For a length d in strip t put **π(d) = d + ℓ(s(t))** if this is still in strip t. Then d ∈ D_H exactly when π(d) ∈ X_H. If π(d) is not defined (this includes every d < Z), d is taken out with
  probability q_H by a coin of its own. Every d not in D_H and not taken out goes into D_j, ResD, HubD with probabilities q_j/(1−q_H), ρ/(1−q_H), ρ/(1−q_H).

π is one-to-one. So **the classes of the lengths d are independent, with probability exactly q_j for D_j and ρ for ResD, HubD**; the same holds for the classes of the numbers. The two families are linked only through the pairs d, π(d).

**When d and x = y + εd are linked.** Let y ≥ Z_H. If ε = +1, π(d) = y + d would mean y = ℓ(s) < Z_H: never. If ε = −1, π(d) = y − d gives 2d = y − ℓ(s(t)) with d and y−d in one strip, which must then contain y/2: at most one d. *So for every y ≥ Z_H, all but
at most one of the pairs (class of d, class of y+εd) are independent pairs.* (★)

**High round.** A top at the high hub s with block b may take any x ∈ X_H in a strip t of block b with s(t) = s and x − ℓ(s) in the same strip. Then d = x − ℓ(s) has π(d) = x ∈ X_H, so d ∈ D_H, and different x give different d. **Served tops of round H therefore have
different lengths automatically**; all that can go wrong is that there are too few places.

## 3. The round lemma

"With high probability" (whp) means: failure at most n^(−10). Bernstein's inequality is used in this form: a sum of independent terms in [−1,1], with variances adding to v, is within C(√(vL) + L) of its mean whp. If each term shares its random
bits with at most a constant number of others, split the sum into constantly many sums of independent terms; the same bound holds. For a round j write q = q_j, X = X_j, D = D_j, **𝒟 = q²B**, V = C(√(q³BL) + L). X(·), D(·) are indicators.
All lengths d are ≥ Z_H.

**Facts about the dealing** (whp, for all choices at once; y, y′ ≥ Z_H, b a block):

* (F1) If y ∉ b: the number of x ∈ X∩b with |x−y| ∈ D is 𝒟 ± C(√(𝒟L) + L + q²Z_H + 1).
* (F2) An interval of B numbers holds at most 2qB + CL elements of X, and one of B lengths at most 2qB + CL elements of D.
* (F3) If y ≠ y′ are not in b: |Σ_{x∈b} X(x)(D(|x−y|)−q)(D(|x−y′|)−q)| ≤ V.
* (F4) If (y,ε) ≠ (y′,ε′), for any interval J of lengths d: |Σ_{d∈J} D(d)(X(y+εd)−q)(X(y′+ε′d)−q)| ≤ V.

*Proof.* (F1), (F2): Bernstein, with (★). (F3): |x−y| = |x−y′| for at most one x; for all but a constant number of x the three classes are independent by (★), so the term has mean 0 and variance at most q³. A random bit is used by a constant number of terms, as π is one-to-one
and x ↦ |x−y| is one-to-one on b. (F4): the same; y+εd = y′+ε′d for at most one d. Then a union bound over polynomially many choices. ∎

**Round lemma.** Let j be 0 or ≥ 1, and assume (F1)–(F4). Let 𝒞 be a set of nodes of round j whose parents are numbered, for j ≥ 1 with parents in blocks a ∉ E. Give each c ∈ 𝒞 a random block b(c), independently: uniform in the window of its parent's block (j ≥ 1), uniform in all blocks
(j = 0). Suppose that, whp,
* every block b is chosen by at most Γ·qB nodes c, and (j ≥ 1) every block a holds the parents of at most Γ·qB/(1+1/w) nodes c; (j = 0) |𝒞| ≤ Γ·qM; where 1 ≤ Γ ≤ 2;
* at most κ of the c have the same parent and the same b(c).

Then whp all but **C((Γ−1) + λ)·qM** of the c ∈ 𝒞 get different numbers in X_j∩b(c), with different lengths in D_j, where

  **λ = (κ/𝒟)^(1/3)·L⁵ + (L/(q³B))^(1/4) + √(L/(qB)) + Z_H/B.**

*Proof.* We may assume λ ≤ 1/C; so 𝒟 ≥ CκL^15, and q³B ≥ CL. Consider the **triples** (c, x, d) with x ∈ X∩b(c), d ∈ D, x = y(c) + ε(c)d. The parent's number y(c) is not in b(c).

*Children.* By (F1) each c is in 𝒟(1 ± Cλ) triples. (√(L/𝒟) ≤ (L/(q³B))^(1/4)·C since q³B ≤ 𝒟.)

*Numbers.* Fix b, let c₁, …, c_N be the nodes with b(c) = b, N ≤ ΓqB ≤ 2qB. The number of triples at x ∈ X∩b is deg(x) = Σ_i D(|x−y(c_i)|), to be compared with qN ≤ Γ𝒟. Sum the squares over x ∈ X∩b:

  Σ_x (deg(x) − qN)² = Σ_{i,i′} Σ_x X(x)(D(|x−y_i|)−q)(D(|x−y_{i′}|)−q) ≤ N·κ·C𝒟 + N²·V,

by (F1), (F2) for y_i = y_{i′} and (F3) otherwise. (Pairs with |x−y| < Z_H are left out of deg and of the comparison, which only lowers both.) **No property of the y_i is used.** By Cauchy–Schwarz over at most 2qB+CL numbers x, the sum of the excesses
(deg(x) − Γ𝒟)₊ over block b is at most C√(qB·(qBκ𝒟 + q²B²V)). Over all blocks this is at most qM𝒟 times C√(κ/𝒟 + V/(q³B)) ≤ Cλ·qM𝒟.

*Lengths.* Let R(d) be the number of c with y(c) + ε(c)d ∈ b(c), for any d. *Claim: whp R(d) ≤ ΓqB + C(√(qBL) + L) for all d.* Given everything up to the numbers of the parents, R(d) is a sum of independent indicators. For j = 0 each has mean at most 1/m, and |𝒞|/m ≤ ΓqB. For j ≥ 1 let d = δB + r,
0 ≤ r < B. If ε = +1, y + d lies in block a+δ or a+δ+1, and this can be in the window only if 2a ∈ [m−2−δ−K, m−1−δ+K], an interval of 2K+2 whole numbers, so for at most K+1 values a. For ε = −1 the same: K+1 values. So at most 2K+2 = w+1 blocks a matter, and each of their
c has probability at most 1/w. The mean is at most (w+1)/w · ΓqB/(1+1/w) = ΓqB. This proves the claim.
 The number of triples at d ∈ D is deg(d) = Σ_c X(y+εd) over the c counted in R(d); compare with qR(d). As before, using (F1), (F2), (F4),

  Σ_{d∈D} (deg(d) − qR(d))² ≤ |𝒞|·κ·C𝒟 + (number of overlapping pairs)·V.

For c, c′ with the same y and ε, the d's of c and c′ coincide or are disjoint, according to b(c) = b(c′) or not. For the others, c overlaps c′ if some d is counted for both; the d's of c form an interval of B lengths, and so do those of c′, so c′ is counted at one of the two ends of c's interval: at most
2 max R ≤ CqB nodes c′. With |𝒞| ≤ 2qM and |D| ≤ CqM the sum of the excesses of deg(d) over Γ𝒟(1+Cλ) is at most C√(qM·qM(κ𝒟 + qBV)) ≤ Cλ·qM𝒟.

*Matching.* Remove triples until every number and every length is in at most Γ𝒟(1+Cλ) of them: at most Cλ·qM𝒟 triples go. Two of c, x, d lie together in at most 2κ triples ((c,x) and (c,d) fix the third; (x,d) leaves two values y and κ nodes each).
Molloy and Reed, *Near-optimal list colorings*, Random Structures & Algorithms 17 (2000), 376–402: such a system of triples, with at most Δ′ triples at a point and at most C′ at a pair, splits into at most Δ′(1 + (C′/Δ′)^(1/3) ln⁵Δ′)
**matchings**, sets of triples without a common point (**Classical**; used in the form quoted as Theorem 1.9 in [Gould and Kelly](https://arxiv.org/abs/2511.11375)). There are at least |𝒞|𝒟(1−Cλ) − CλqM𝒟 triples. So one of the matchings has at least
(|𝒞| − CλqM)/(Γ(1+Cλ)) ≥ |𝒞| − C((Γ−1)+λ)·qM triples, as |𝒞| ≤ CqM. ∎

**Places in round H.** Let tops at s choose uniform blocks. Hub s has in block b at least q_H·((B/g)k_s/κ − 1)·(g − Z_H) places in the mean, and k_s/m tops in the mean. If q_H ≥ κ/M, whp the number of tops left over is at most
 **u_H ≤ C(κZ_H/g + m|H|g + √(m|H|nL) + m|H|L)**  (Bernstein for each s, b, then Cauchy–Schwarz). If moreover q_H ≥ (1+θ)κ/M with θ ≥ 2Z_H/g, the first term disappears. (1)

## 4. Theorem 1

Take h = n^(1/10), m = n^(1/5), k* = n^(7/10), g ≈ n^(2/5) (rounded), so B ≈ n^(4/5), |H| ≤ n^(3/10). No closure is needed. Zone: the hubs get 0, …, |S|−1, high ones first; Z_H = |H|. mB is the largest multiple of mg below n−|S|. ρ = C₁h√(L/B). HubD, ResD are not used.
Put whole pieces aside until the others have at most (1−2ρ)M nodes together; from now on n_j counts only nodes of pieces kept. q_j = n_j/M, q_H likewise.

**Blocks.** The top of each piece gets a uniform random block; a child of a node in block a gets block m−1−a+ξ **mod m**, ξ uniform in −K..K. All blocks are drawn independently of the dealing, ξ in the round where it is needed. Every node's block is then *exactly uniform*, and different pieces are independent. So whp,
for every round j and block b, the number N_{j,b} of its nodes in b, and also the number of its nodes with parent in b, is

  q_jB ± C(√(h·q_jB·L) + hL) =: q_jB(1 ± η_j),  and Σ_j q_jη_j ≤ C(h√(L/B) + h²L/B)  (2)

(sums over independent pieces, each contributing at most h; then Cauchy–Schwarz over at most h+1 rounds).

**Rounds.** In round j ≥ 1 apply the lemma to the nodes with parent not in E (there "mod m" changes nothing), in round 0 to all, with Γ = (1+1/w)(1+Cη_j); if this is over 2, serve nobody. In round H serve what §3 allows. *Every node not served gets any unused number of X_j∩b or Res∩b in its own block b.*
There is one: over all rounds, at most Σ_j(N_{j,b} − |X_j∩b|)₊ ≤ CB(h√(L/B) + h²L/B) ≤ |Res∩b| numbers of Res∩b are asked for, by (2), if C₁ is large. So the next round meets every parent in the block foreseen: failures do not change the counts.
At the end the pieces put aside take the unused numbers. All n numbers are used once.

**Count.** Served edges all have different lengths. Not served, as a share of n:

| edges | share of n | at the chosen sizes |
|---|---|---|
| edges at hubs other than from a top up to its hub (at most \|S\|−1, as there are n−1 edges and every node outside S has one edge up) | 2/h | n^(−1/10) |
| pieces put aside | (\|S\|+mg)/n + 2ρ + h/n | n^(−1/10) |
| parent in E | C·w/m, from (2) | n^(−1/10) |
| Σ_j q_j(Γ_j−1) | 1/w + Σq_jη_j | n^(−1/10) |
| Σ_{j≥1} q_j(h/(q_j²B))^(1/3)L⁵ ≤ (h/B)^(1/3)h^(2/3)L⁵ | hB^(−1/3)L⁵ | n^(−1/6)L⁵ |
| round 0: κ ≤ C(k*/m + L) | (k*/n)^(1/3)L⁵ + small | **n^(−1/10)L⁵** |
| Σ_j q_j(L/(q_j³B))^(1/4) ≤ (L/B)^(1/4)h^(3/4) | h^(3/4)(L/B)^(1/4) | n^(−1/8)L^(1/4) |
| Σ_j q_j(√(L/(q_jB)) + Z_H/B) | h√(L/B) + \|H\|/B | smaller |
| u_H/n, from (1) | \|H\|/g + m\|H\|g/n + √(m\|H\|L/n) | n^(−1/10) |

(Rounds where the lemma is empty, λ_j > 1/C, are covered as q_j ≤ Cλ_jq_j.) Together at most C·n^(9/10)L⁵.
**Degree at most Δ ≤ n^(1/9):** all hubs are low, κ ≤ Δ. With h = n^(1/9), m = n^(2/9), B ≈ n^(7/9) the lines give n^(−1/9), except the matching line, (Δ/B)^(1/3)h^(2/3)L⁵ ≤ n^(−4/27)L⁵, and h^(3/4)(L/B)^(1/4) = n^(−1/9)L^(1/4). ∎

## 5. Theorem 2

Two things change. Every edge must now be served, so unserved nodes need a reserve with *lengths*, and may have to leave their block. And n − o(n) is not enough: the rounds need room to spare.

**Sizes.** c = 1/130. h = n^(3.5c), m = n^(9.5c), w ≈ √m, k* = n^0.61; **θ = ρ = n^(−c)**; rounds with n_j < n^(1−7c) are called *thin*. Z_H = 6|H| if H ≠ ∅ (|H| ≤ 2n^0.39), else 0; g = |H|·n^(1.5c) rounded; Z = Z_H + C|S|/ρ². For rounds that are not thin q_j = (1+θ)n_j/M,
for thin ones 0. M is the least multiple of mg with (1+θ)n ≤ (1−2ρ)M. n is large (for small n number greedily with 3n numbers). The numbers used are fewer than Z + M ≤ n + Cn^(1−c), since |S|/ρ² ≤ Cn^(1−3.5c+2c) and mg ≤ n^0.6.

**Hubs.** Number the high hubs from the top down, inside [0, Z_H), greedily so that edges between them have different lengths: each has at most one numbered neighbour, so at most |H| numbers and 2|H| further ones (repeating a length) are excluded. These lengths are below Z_H; no others below Z_H will be used. *Then deal* (§2).
Then the low hubs, from the top down, in [Z_H, Z): each has at most two numbered neighbours among the hubs (its parent, and at most one high hub below it, as H is closed). Whp, for any y ≠ y′ in [0, Z), at least ρ²(Z−Z_H)/8 numbers x of this part have |x−y|, |x−y′| ∈ HubD, and at most 5|S|+1 are excluded
by used numbers, used lengths, and |x−y| = |x−y′|. So **all edges between two hubs get different lengths in HubD or below Z_H.**

**A round.** *Special by design:* all nodes of thin rounds, all nodes with a tail, all nodes whose parent is in a block of E. The others choose b(c) as in the round lemma, and are served by it (or by §3 in round H). Those left over (*left-overs*) and the special ones are now **placed in reserve**, one by one: choose a
**new uniform block b′** out of all m; in b′ take a number x ∈ Res, unused, with |x−y| ∈ ResD unused, y the parent's number; if the node has a tail to a hub numbered y′, also |x−y′| ∈ ResD unused, and different from |x−y|. The tail edge is thereby served as well.

So every edge gets a length of its own, provided (i) the lemma applies in each round and (ii) the reserve never runs out.

**(i) Loads.** *Claim: whp, for every round j that is not thin, and every block a: at most (1+θ/3)n_j/m nodes of round j choose b(c) = a, and at most that many have their parent in a.*

For a function f ≥ 0 on the nodes at depth i of the pieces, with f ≤ h, let |f| be its sum and G(f) the largest weight in one block (final blocks). Let f′ be the function at depth i−1 that adds up f over the children that have no tail; f_T the part of f on nodes with tail. Then |f| = |f′| + |f_T|. Let u_i be the number of left-overs at depth i. If the
round is not thin, then whp

  G(f) ≤ μ + C(√(hμL) + hL),  where μ = G(f′)(1 + |E|/m) + |f_T|/m + h·u_i/m.  (3)

Indeed a block b lies in the window of at most w blocks a ∉ E, each giving weight at most G(f′)/w in the mean; the nodes with parent in E carry at most |E|G(f′), those with tail |f_T|, the left-overs at most hu_i, and all these are spread uniformly. **Which nodes are left over is decided by the matching, in a way we do not control, but their new blocks are chosen
afterwards.** Then Bernstein, with terms ≤ h. For a thin round, and for depth 0 (rounds H and 0 together), the same with μ = |f|/m + hu_i/m.

Start with f = 1 on round j (or, for the parents, f(u) = number of children of u in round j that have no tail; for nodes chosen in round H or 0 separately, f = the indicator, which is one step of independent uniform choices), and go up. All functions met count descendants in one piece, so f ≤ h, and |f| ≤ n_j.
There are at most h² of them, fixed in advance. After at most h steps, as long as the bracket stays below 2n_j/m,

  G ≤ (1+|E|/m)^h · [ n_j/m + h·Σu_i/m + h·C(√(h·n_jL/m) + hL) ].

Relative to n_j/m, with n_j ≥ n^(1−7c), the excess is at most C times

  hw/m + h·n^(7c)·(Σu_i)/n + h^(3/2)(mn^(7c)L/n)^(1/2) + h²mn^(7c)L/n.  (4)

By the first part of the lemma's hypotheses for earlier rounds (induction on the rounds) Σu_i ≤ Cλ*n + u_H, where λ* bounds the λ of §3: **the room θ makes Γ = 1**, since (1+1/w)(1+θ/3) ≤ 1+θ. So the overload of a round is not passed on to its left-overs. For rounds that are not thin q ≥ n^(−7c)/2, κ ≤ h for j ≥ 1, and κ ≤ C k*/m for j = 0. Exponents of n (all with c = 1/130; logarithms are absorbed by the strict inequalities):

| quantity | exponent | needed |
|---|---|---|
| (L/(q³B))^(1/4) in λ* | −(1−30.5c)/4 = −24.9c | < −11.5c |
| (h/(q²B))^(1/3) | −(1−27c)/3 = −34.3c | < −11.5c |
| (k*/(m𝒟))^(1/3) | −(0.39−14c)/3 = −12.2c | < −11.5c |
| u_H/n: m\|H\|g/n | 9.5c + 0.78 + 1.5c − 1 = −17.6c | < −11.5c |
| u_H/n: √(m\|H\|/n) | (9.5c − 0.61)/2 = −34.9c | < −11.5c |
| hw/m | 3.5c − 4.75c = −1.25c | < −c |
| third term of (4) | 5.25c + (16.5c−1)/2 = −51.5c | < −c |
| fourth term of (4) | 23.5c − 1 | < −c |
| 1/w, and Z_H/g | −4.75c, −1.5c | < −c |

As h·n^(7c) = n^(10.5c), "< −11.5c" makes the second term of (4) smaller than θ. So (4) is below θ/3 for large n: the claim holds, the lemma applies with Γ = 1, and (1) without its first term. ✓

**(ii) The reserve.** Let U be the number of nodes placed in reserve. Thin rounds: at most h·n^(1−7c) = n^(1−3.5c). Tails: |S| ≤ 3n^(1−3.5c). Parents in E: at most C(w/m)n = Cn^(1−4.75c) (thin rounds are already counted). Left-overs: n^(1−11.5c). So **U ≤ Cn^(1−3.5c), far below ρ³n = n^(1−3c)**.

*Supply.* Whp for every block b and all y ≠ y′ in [0, Z+M): at least ρ³B/4 numbers x ∈ Res∩b have |x−y|, |x−y′| ∈ ResD. (Mean at least ρ³(B − CZ_H): if d = |x−y| and x are linked, i.e. π(d) = x, or if π(d) = π(d′), the events "not in X_H" coincide, which only raises the probability. Each random bit serves a constant number
of terms. Bernstein, as ρ³B ≥ n^(0.8).) This includes y = the number of a high hub.

*Demand.* New blocks are uniform and chosen after everything before. So whp each block receives at most C(U/m + L) nodes. For an interval W of at most B lengths, a placed node uses a length in W for a given one of its at most two edges only if b′ meets y+W or y−W: at most 4 blocks, probability at most 4/m. So whp at most C(U/m + L)
reserve lengths in W are used. When a node is placed in b′, the lengths |x−y|, x ∈ b′, fill at most two such intervals, each used length excludes at most two x, the same for y′, and |x−y| = |x−y′| excludes one. In all C(U/m+L) + 1 < ρ³B/4 numbers are excluded, because U/m is far below ρ³M/m = ρ³B. A number is left. ✓

All n−1 edges have different lengths, all numbers are different and below n + Cn^(1−c). ∎

## 6. Remarks

* **From Theorem 2 to different lengths with exactly n numbers:** delete Cn^(1−c) leaves one by one, number the rest, put the leaves back on unused numbers (the reduction of Letzter, Pokrovskiy and Williams). Theorem 1 has the better exponent.
* **Copies in a complete graph (Classical, Rosa 1967):** a numbering with N+1 numbers and all lengths different turns into 2N+1 edge-disjoint copies of T in K_{2N+1}. With Theorem 2: every tree on n nodes, N = n + Cn^(1−c).
* **What limits the rate.** In Theorem 1 with bounded degree: pieces of h nodes cost n/h edges, and rounds of density 1/h need (L/B)^(1/4)h^(3/4) ≤ 1/h. F3 and F4 are used with absolute values; a bound on the largest eigenvalue of the random matrix D(|x−y|)−q should replace the exponent 1/4 by 1/2 (**not checked**).
* **Why this cannot reach n − O(1) as it stands.** A system of triples of degree 𝒟 leaves about 𝒟^(−1/2) at best by such methods, and the last n^(1−c) edges have no choice left. To absorb them one would keep part of the tree flexible until the end (as Montgomery, Pokrovskiy and Sudakov do for Ringel's conjecture; not read here).
  Here is a concrete first question: *leave ρn leaves out, and show that the leaves can use exactly the numbers and lengths left over.*

## 7. Runs

[`distinct.cpp`](distinct.cpp) carries out the recipe on real trees, with greedy matching in place of the cited theorem, and recounts numbers and lengths from the tree at the end. [`distinct_count.py`](distinct_count.py) checks the counting step for R(d). **No step of the proof rests on them.** The sizes are far below those at which
the estimates of §5 begin to say anything; the runs test the structure (one tail per piece, π one-to-one, the high round, windows), not the exponents. (The program draws the lengths between high hubs from HubD too, uses a zone of 5|S|/ρ numbers, and removes the restriction "at least Z_H".)

*served* = edges with a length from the rounds (what Theorem 1 counts); *numbers* = numbers used, divided by n.

| tree | n | served | numbers | all different? |
|---|---|---|---|---|
| random binary | 10⁵ / 10⁶ / 4·10⁶ | 71.1 / 81.5 / 86.8 % | 2.81 / 2.28 / 1.94 | yes, all three |
| random recursive | same | 76.6 / 85.4 / 89.6 % | 2.62 / 2.11 / 1.80 | yes |
| five big hubs with small branches | same | 80.1 / 85.6 / 89.8 % | 2.38 / 1.88 / 1.64 | yes |
| preferential attachment | same | 81.8 / 88.4 / 91.7 % | 2.55 / 1.99 / 1.71 | yes |
| star | same | 100 % | 2.36 / 1.87 / 1.59 | yes |
| path | same | 0 / 42.7 / 43.4 % | 2.73 / 2.21 / 1.88 | **no**: the reserve ran out |

The path fails at these sizes as the estimates say: 41 to 101 rounds leave about q²B = 4 choices per node, and with shorter pieces (h = 8 or 12) the tails outnumber ρ³n; 98.9 % and 98.5 % of the lengths were then different. (A path is graceful anyway.)
Leaving the high round out on the five hubs (n = 60,000) doubles the left-overs, 7.3 → 16.0 %. The counting step: 35,721 cases (m ≤ 45, K ≤ 6, all d), no exception, bound attained in 15,723.
A first version put lengths between hubs into ResD, where they could crowd one interval; HubD is there for that reason.

Commands: `g++ -O2 -o distinct distinct.cpp`; `./distinct FAMILY 100000 40 60 3 800 .15 .25 3000 1`, `… 1000000 60 150 6 5000 .1 .2 15000 1`, `… 4000000 100 250 7 15000 .08 .16 30000 1` with FAMILY = rbinary, recursive, hubs, pref, star, path; `python3 distinct_count.py`.

## 8. For the referee: where to press

1. (F3), (F4) hold for *all* y, y′ at once, so the parents' numbers may depend on the dealing in any way. That is the hinge of the proof.
2. (★) and the independence of the length classes when there is a high round.
3. (3): left-overs are chosen by the matching, their blocks afterwards; and Γ = 1, so that the overload of a round does not feed the next.
4. The citation of Molloy and Reed was taken from two later papers that quote it, not from the original.

## Words

| word | plain meaning | example |
|---|---|---|
| hub, piece, tail | a removed node; a connected part left over; the edge from a piece down to a hub | random binary tree, 10⁶ nodes, h = 60: 19,404 hubs |
| round | all nodes at the same depth in their pieces | in the figure: root, child, two grandchildren, three below |
| block, window | B consecutive numbers; the 2K+1 blocks opposite the parent's | B = 11,986, K = 6 |
| dealing | each number and each length is given to a round at random, before the start | |
| served, left over | got a number and a length of its round; did not | 81.5 % and 9.3 % of the nodes |
| reserve | numbers and lengths kept back for nodes that are not served | |
| strip | g consecutive numbers whose nodes all hang at one high hub | |
| triple | child, number, length that fit together | |

## Prior work

| source | what it has | how read |
|---|---|---|
| [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) | (1−ε)n different lengths for every large tree; removes hubs, groups *equal* pieces, random matchings | introduction, §§3, 5 in part; [our notes](../../notes/papers_read_8.md) |
| [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) | all lengths different, (1+ε)n numbers, degree ≤ ηn/ln n; one node at a time, in mirrored intervals | our notes |
| Rosa, Širáň 1995 | at least 5(n−1)/7 different lengths for every tree | our notes |
| Molloy, Reed 2000 | the matching theorem used | quoted in [Kang and others](https://arxiv.org/abs/2106.13733) and Gould–Kelly |

The method (random rounds and an almost perfect matching in a system of triples, the "nibble") is that of this literature. Different here: pieces need not be equal, which is what costs a rate if one waits for equal ones (there are about Cʰ shapes, so h ≤ C ln n);
only counts per block are carried from round to round. A web search found no rate and no version of Theorem 2.
