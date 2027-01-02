# Trees with many leaves and many other nodes: 0 on every node that is no leaf (reader B, 2 January 2027 UTC)

## 1. In ten minutes

> **Theorem M.** *For every η > 0 there is n₀(η) such that in every tree with n ≥ n₀(η) nodes, at least ηn leaves and at least ηn nodes that are no leaves, **every node that is no leaf can carry 0** in some graceful labelling.*

> **Leaves.** *A leaf v is the end of a bare path that starts at a node p with three or more neighbours (a path has too few leaves to occur here). Let T′ be the tree without that path. v can carry 0 in T exactly when p can in T′ ([leaf peel, README §15](../../README.md)), and p is no leaf of T′. So v can if T′ has at least ηn/2 nodes that are no leaves (use the theorem with η/3). If T′ has fewer, the answer can be no:* two stars with a, b ≥ 1 leaves, a middle node joined to both centres, a+b+2 a prime, a bare path at the middle node. Its far end never carries 0. Smallest: a = 2, b = 1.

**Beside [Theorem N](theoremN_B.md)** (few leaves, Proved): N covers every tree with at most η₀n leaves, η₀ = 10^−8832. So M, used with min(η, η₀), gives

> ***for every η > 0 there is n₀ such that in every tree with n ≥ n₀ nodes, at least ηn of them no leaves, every node that is no leaf can carry 0.***

This is Van Bussel's conjecture (2004) for the nodes that are no leaves, for all large trees but those with few non-leaves.

**My own check passes. No step is machine-only** (§9). **Status: Proved, 2 Jan 2027.** A [fresh reader](theoremM_fresh.md) passed it; the nine small repairs of that report are put in below, marked **[F]**. All readers are AI.

![a tree where v can not carry 0; a tree with a start, and its linear diagram](../../figures/zero_middle_case.png)

**The idea.** The [middle case](middle_case_B.md) places the longest lengths first, around busy nodes. Here the very first lengths go to edges around v, with v on 0 ("the start"). Two things need care. *Parity:* the numbers at the nodes of even degree must have an even sum, and all of these nodes may lie beside v. *High neighbours:* some neighbour of v stands near N, and it may have very many neighbours.

**Method and credit.** The theorem changed here, and its method, follow F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§13 to 16, in the form of our [opening](opening_B.md), [supplies](supplies_B.md) and [middle case](middle_case_B.md). The question, and the two-star exceptions, are Van Bussel's. **Prior work.** Dumas (Theorem 8.1, our [reading](../papers_read_7.md)) has a named node for trees with many nodes of degree 8 or more. For this class a named node was not found in what the notebook has read; nothing was fetched for this page. **From our own pages:** [the argument](../zero_middle_case.md), [the repair](../zero_middle_repair.md) (free shift), [referee A](../../tools/meet/referee/theoremM_A.md). New here are the places marked **[B]**, above all the list of starts by hand (§4), which replaces a table made by a program.

## 2. Words

| word | meaning | example |
|---|---|---|
| left i, right j; place | the number i; the number N−j; an edge between them has length N−(i+j), its place is i+j | left 1 and right 2: place 3 |
| site, mobile, contact, feeder, slot, centre, spare, usable, jump, filler, ball, offer, local number, X, Y, S, M, H | as in the [opening](opening_B.md) and the [middle case](middle_case_B.md) | |
| start; start site | the nodes placed first; *low* on the left, *high* on the right | |
| ordinary site | every other site | |
| offset a | a low start site on left X−a, or a high one on right Y−a: it lies a outside 0..M | |
| W | the nodes of even degree, *in the even lists*. There all of W is in E, and every other node has odd degree | |
| small | of degree at most D\* (n is far above every power of D\*) | |
| **bad** | the degrees of its small neighbours that are no leaves add up to at least µn, µ = δ/100 | n/40 neighbours with 10 leaves each |
| prepaid place | a place paid by an edge between an ordinary site and a high start site | |
| f | the first feeder; left X, local number 0 | |
| towards f | the neighbour on the way to f | |

*Two facts on bad nodes.* A small node is not bad: its sum is at most D\*² < µn. A bad node z has at least µn/D\* small neighbours that are no leaves. If |W| ≤ 11, each node of W other than z is, or is next to, at most one of them; so all but 11 have odd degree ≥ 3 and no neighbour in W but z. I call these the **good children** of z, always taking ones that do not lead to v or f.

**Free-shift lemma.** *Let q₀q₁… be a path, q₀ no leaf, and put q_k on number ⌊k/2⌋ of its end, the ends in turn (q₀ on left 0, or on right 0). Let all of W lie on q₀, …, q_m, and let the sum over W be odd. Then there is k, 1 ≤ k ≤ m, such that q_(k−1) has a neighbour r off the path and the number of nodes of W among q_k, q_(k+2), … is odd. Put r on the place meant for q_k and go on with the path. Then the sum is even, and the same ends are filled and the same places paid, one more of them.*

*Proof.* Let c_k ∈ {0, 1} be the parity of the number of nodes of W among q_k, q_(k+2), …. *The move.* r is joined to q_(k−1), so it pays the place meant for q_k, which is k−1. Each later edge pays one place more; q_k, q_(k+2), … move by one number, the others stay. r is not in W. So the sum changes by c_k. *Allowed k:* k = 1, since q₀ is no leaf; and each k with q_(k−1) of degree ≥ 3.

Suppose c_k = 0 for every allowed k. Then **c₁ = 0**. *First use: N drops out.* If q₀ is on the left, N occurs once for each node of W with odd index, an even number of times. If q₀ is on the right **[B]**, N occurs once for each node of W with even index; their number is ≡ |W| ≡ N+1 (a tree has an even number of nodes of odd degree), and N(N+1) is even. So the sum is ≡ Σ⌊k/2⌋ over q_k ∈ W, and q_k is counted ⌊k/2⌋ times in c₂+c₃+…+c_m. So this sum is odd. *Second use: the left end of the list.* Take k ≥ 2 with c_k = 1. It is not allowed, so q_(k−1) has degree 2 and is in W; hence c_(k−1) ≠ c_(k+1). So in c₁ = 0, c₂, …, c_m, c_(m+1) = 0 each 1 has exactly one 1 beside it. The ones come in pairs, and c₂+…+c_m is even. Contradiction. ∎

*Pressed:* without c₁ = 0 a single pair (c₁, c₂) could leave one 1 in the sum; and k = 1 must always be allowed, which is "q₀ is no leaf".

## 3. The new opening

> **Lemma O2′.** *Lemma O2 holds for every node v that is no leaf, with v on left 0 or right 0, with these changes:*
>
> * *there are start sites: at most 12 in routes A, B, at most 5ℓ in route C. No high one is bad. In A, B a low one is on left 0, …, X−1 with X ≤ 3, or inside at a local number ≤ 2L;*
> * *(2) edges between an ordinary site and a high start site are among the S paid ones. All other edges that join placed sites join low ones;*
> * *(3) also: **every** interval of r free local numbers contains at most 2δr+C used ones, C = 12;*
> * *(5), (6) speak of ordinary sites; in routes A, B the site on local 0 is f;*
> * *(7′) if E contains all nodes of even degree, their numbers have an even sum;*
> * *(1), (4), (8), and "one feeder on local 0", as they stand.*

(If v is on N, replace each a by N−a at the very end.)

### 3.1 The order of all choices

1. η, the list, the pass, g, the route, all constants; E.
2. *A, B:* centres, usable neighbours, feeders with **40S** usable neighbours in all (or one with 3S); f; if needed Lemma F (§4.4), which changes the feeders. *C:* Q, t.
3. **The start with all its numbers**, from §4 (C: §5). In route B also the nodes y, x₁ or u₁ of §3.3, *and v₁ with them*, since x₁'s number is v₁+X−j₀. In C also the spares that pay places below 12ℓ.
4. Feeders in the start, other than f, are dropped. At most 11, each of fewer than 3S usable neighbours, so more than 3S remain. Components with a start site are not fed: each feeder loses at most 12 usable neighbours.
5. Closure: first the start, then feeder, node of E, feeder, … in turn, forced nodes at once. Start sites count as members of E wherever the opening keeps a distance from E or from sites.
6. Numbers of the ordinary sites; with them the prepaid places; the parity (3.2, last point).
7. Slots from left to right (C: the paths), with jumps, fresh slots, fillers.

Nothing in 1 to 6 looks at a later line.

### 3.2 Sites

* **Count, A and B.** The start without f is connected (§4), and y, x₁, u₁ hang at it or at f. So start and f are at most two components of the forest of sites. Each chosen node adds at most one component, each forced one removes one. Before the r-th feeder, r ≥ 2, at most 2r−3 further nodes are chosen and 2r−2 forced; with f that is at most 4(r−1) ordinary sites. Before the j-th node of E: at most 4j−2. With i earlier sites at most 5i−3 multiples are excluded, so the bounds 20(r−1)Λ′ and 20jΛ′ stand.
* **Lengths, A and B.** A start site has local number o with −3 ≤ o ≤ 1.3L; ordinary sites have multiples of Λ′ = 30L. Lengths at start sites are (multiple)−o. Two of them agree only if both parts agree; they agree with a multiple only if o = 0, and that is f, which is counted as ordinary. At most one edge joins two low start nodes (at f; §4): its length is at most 4, or, if the spare x₁ is next to f, v₁−j₀ ≤ 1.25L **[F]**. All other lengths are at least 28L, so it is different from them.
* **Route C: [B]** *the remainders do not help here*, as offsets go up to X and high numbers up to 12ℓ. Count instead. The start is connected, so each ordinary site is next to at most one start site, and i ordinary sites have at most (i−1)+i edges downwards. A new site has at most two earlier neighbours. At most i+4(2i−1)+1 = 9i−2 multiples are used or would repeat a length or a prepaid place. Before the j-th node of E at most 2j−2 ordinary sites are there. So its number is at most (18j−19)Λ′.
* **Local number 0 in route C. [B]** Without a feeder someone must stand there, also if E lies in the start. Add to E one node outside the start and outside E (so it is not the node of W that sets the parity) **[F]**, put it first. It gets 0. This shifts j by one: at most 18jΛ′ ≤ 20jΛ′.
* **Prepaid places.** In A, B the site on left a beside right j pays a+j, j ≤ 1.3L+3: different by remainders. In C by choice. All are at least X, and below S.
* **(7′).** Even lists. If a node of W is no start site, it is an ordinary site; if the sum needs it, one such node takes (multiple)+κ, **κ = 10L+1** (odd, as 4 | L) **[B]**. *The lengths stay different in A, B:* its lengths have remainder κ−o ∈ [8.7L, 10L+4] to start sites, κ to lower and Λ′−κ = 20L−1 to higher ordinary sites; the others have −o. These ranges are disjoint, but for o = 0. (The earlier choice Λ′/2+1 fails for o = 2: then κ−o = Λ′−κ.) In C the count above covers it; take a node other than the one on 0. If all of W is in the start, §4 and §5 give an even sum.

### 3.3 Routes A and B

The start fills left 0..X−1 and right 0..Y₀−1, puts f on left X, and pays places 0, …, X+Y₀−1. So f's next slot Y₀ pays X+Y₀, the next open place. From there the opening goes on, p(y) = X for the first feeder.

* **Prepaid places.** When a slot would pay a prepaid place, put a filler there. When a jump meets one, skip it. Places and slots keep their order, so the ends of the two lists are as before. There are at most as many as ordinary sites, at most about 161S/g in B and a little over 80S/ρ in A **[F]**, for which g₀ and ρ have ample room; there are fillers enough. They are far apart (remainders), so a window for a fresh slot meets at most two.
* **Route A.** Numbers of jumps are chosen at distance ≥ Λ from each other. Each earlier one excludes 2Λ: at most 2Λ·20Λ′y/ρ ≤ 80c₀δ²y/10³, far below the y/2 on offer.
* **Item 3.** In A: r/Λ′+2 sites and r/Λ+1 jump numbers. In B: sites; at most 4(r/L+2) numbers xᵢ (four for each window of L); r/L+1 jump numbers. Start nodes: a few. The terms add to 5.03r/L+14. For r ≥ L/2 that is below 2δr+12; for r < L/2 an interval meets at most 11 used numbers **[F]**.
* **The first fresh slot (route B)** was paid by the spare of the node on right 1 of the old start. Now:
  * *f has a neighbour y away from v that is neither a leaf nor bad (**case B1**).* Put y in slot Y₀ or Y₀+1; it has a further neighbour x₁. Then y is the node "v₀" on right j₀.
  * *a high start site has a spare x₁ ≠ f (**high spare**).* It is v₀, on right j₀ ≤ 4. In both cases x₁ goes on left v₁+X−j₀ and is a start site. It is low, so it may be anything: bad, busy, a node of E.
  * **[B]** *a low start site on left a, a < X, has a spare u₁ ≠ f that is not bad, and left 2X−a is free (**low spare**).* Put u₁ on **right v₁+X−a**. It pays v₁+X, the place of slot v₁. Its own slot y′ = v₁+X−a ∈ (v₁, v₁+3] has the place y′+X. This is paid by the kept spare of the first centre, on left y′+X−v₁ = 2X−a ∈ (X, 2X]. That centre then is no offer and serves no jump: one fewer in counts of order y/L. Here u₁ must not be next to f, or the edge f–u₁ would pay the same place. This holds in each start with a low spare: f already has its one neighbour in the start (v in 2b, w in 4, u in π1) **[F]**.
  * *Parity.* If y, x₁ or u₁ is in W and no other node of W is free, the slot of y, or v₁, is chosen of the right parity. The windows have L/4 ≥ 16 values.
* **Items.** Every start node is a site, so a placed node that is no site is fed, a filler, a centre or a centre's spare. It lies in a fed component or a ball, and these have no site in them (step 5 of 3.1). Item 8 follows, with no ball at the start. The bounds of item 5 hold: about 8 times more feeders against a g₀ with far more room (§7).

## 4. The starts, by hand **[B]**

> **Lemma S.** *Let v be no leaf, and f ≠ v a busy node. There is a start with v on left 0 or right 0 and f on left X ≤ 3: it fills left 0..X, right 0..Y₀−1, pays places 0..X+Y₀−1 once each (some by leaves or usable neighbours of f), has at most one more edge (between f and a low node), and has no bad node on the right. In the even lists, either some node of W is outside it, or the sum over W is even. If T_v, the component of T−f with v, has more than 100 nodes that are no leaves, the start can be taken with a high or a low spare.*

(If f = v: left 0 is v, X = 0, no edge. The sum is 0.)

**How to read a start.** {left | right}, numbers in order. "·" is filled by a usable neighbour of f, "–" is a left number not used yet. *Example:* {v, f, u | w, t} has v on left 0, f on left 1, u on left 2, w on right 0, t on right 1. Edges v–w, v–t, w–u pay 0, 1, 2. f's next slot, right 2, pays 3.

**How to check one:** each line names the edges in the order of the places they pay. σ is the sum over W modulo 2; [x] = 1 if x ∈ W. A left number i counts i, a right number j counts N−j. N ≡ |W|+1.

**Convention.** A start is *free* if some node of W is outside it. Then parity asks nothing. If |W| ≥ 12 every start is free (it has at most 10 nodes), and in each case the first start named serves, always with the spare stated; the same in the saved-node lists. So let |W| ≤ 11. Every node outside W is a leaf or has degree ≥ 3. Let d be the distance from v to f. c, c′, t, t′ next to a bad node are good children; r, r′ are children (neighbours away from v) of the node named in the edge.

### 4.1 v bad, or v next to f or to a bad node

**Case 1: v bad.** w, t good children of v.

| start | edges by place | σ |
|---|---|---|
| 1a {v, f, u \| w, t} | v–w, v–t, w–u | [f] |
| 1b {v, y, f, –, b \| w, ·, t} | v–w, w–y, v–t, f–·, w–b | 0 |

1b serves if f ∈ W (w has degree ≥ 3, so it has y, b). Spare: a child of t, high.

**Case 2: v not bad, d = 1.**

| start | edges | σ |
|---|---|---|
| 2a {f \| v} | none paid but v–f (0) | N[v] |
| 2b {s, f \| v} | v–s, v–f | N[v]+[f] |
| 2c {v, b, f, r \| s, c, c′} | v–s, s–b, b–c, b–c′, c–r | 0 |

2a, unless W = {v, f}: if W = {v}, N is even. If W = {v, f}, N is odd; v has another neighbour s, and 2b has σ = 0. *Spare.* 2a: s, high. 2b: another neighbour of v, high; else s has a child that is not bad: low, a = 0, X = 1, left 2 is free. Else v has degree 2, s is no leaf (T_v is large) and all children of s are bad; then s is not bad (a bad node has small children), and 2c serves, b a child of s; its spare is a child of c′, high **[F]**.

**Case 3: v not bad, d ≥ 2, v has a bad neighbour z.** u another neighbour of v, t, t′ good children of z.

| start | edges | σ |
|---|---|---|
| 3a {z, f, u \| v, t} | v–z, z–t, v–u | N[v]+[f] |
| 3b {z, r, f, u \| v, t} | v–z, z–t, t–r, v–u | N[v]+[u] (r ∉ W) |
| 3c {u, z, f, r \| v, t, t′} | v–u, v–z, z–t, z–t′, t–r | N[v]+[z] |
| 3d {u, z, r′, f, r \| v, t, t′} | v–u, v–z, z–t, z–t′, t′–r′, t–r | N[v]+[z]+[f] |

f ∈ W: 3c and 3d differ by 1, so one is even. f ∉ W and N[v] even: 3a. Otherwise v ∈ W and N is odd, so |W| is even. If a node of W is outside {v, z, u}, 3a is free. Else exactly one of z, u is in W, and 3c or 3b is even. Spare: a child of t or t′, high.

### 4.2 d = 2, and neither v nor a neighbour of v is bad

The way is v–w–f. **Case 4.**

| start | edges | σ |
|---|---|---|
| 4a {v, f \| w} | v–w, w–f | [f]+N[w] |
| 4b {v, f \| t, w} | v–t, v–w, w–f | [f]+(N−1)[w] |
| 4c {v, r, f \| w} | v–w, w–r, w–f | 0 |

t another neighbour of v, no leaf if there is one. w ∈ W: 4a or 4b (if t ∈ W, 4a is free, so σ for 4b leaves t out **[F]**). w ∉ W: 4a if f ∉ W or a node of W is outside it; else 4c, as w has degree ≥ 3, where r ∉ W. *Spare.* 4a: t, low, a = 0, X = 1. 4c: t, low, a = 0, X = 2, left 4 is free. 4b: a further neighbour of w or a child of t, high; or a third neighbour of v, low. If none exists, T_v is {t, v, w}.

### 4.3 d ≥ 3, and neither v nor a neighbour of v is bad

w is the neighbour of v towards f.

**Case 5A: v has a second neighbour t that is no leaf.**

| start | edges | σ |
|---|---|---|
| U(w, t, u) {v, f, u \| w, t} | v–w, v–t, w–u | [f]+N[w]+(N−1)[t] |
| 5Ab {v, y, f, –, b \| w, ·, t} | v–w, w–y, v–t, f–·, w–b | 0 |
| M {w, f, t \| v, u} | v–w, w–u, v–t | N[v]+[f]+(N−1)[u] |
| 5Aa {v, u, f, r \| w, ·, t, c} | v–w, w–u, v–t, f–·, u–c, t–r | N[w]+N[t]+[u] |
| 5Ap {w, f \| v, u} | v–w, w–u, u–f | t is outside |

* *Exactly one of w, t in W:* U(w, t, ·) and U(t, w, ·) differ by 1.
* *Both in W, f ∈ W:* U gives 1+1 = 0. *Neither, f ∉ W:* U gives 0.
* *Neither, f ∈ W:* w has two children y, b. If a node of W is outside {v, f, y, b}, U is free. If y ∈ W or b ∈ W: U(w, t, ·) with the other one is free. Else 5Ab.
* *Both in W, f ∉ W.* If a further node x ≠ v of W exists, one of U(w, t, ·), U(t, w, ·) is free: x is not a child of both. Else W = {w, t} or {v, w, t}; then N[v] is even. Let u be the next node towards f, a child of w. u bad: 5Aa, c a good child of u; σ = 0 (u ∉ W; r ∉ W, as W is {w, t} or {v, w, t} **[F]**). u not bad and next to f: 5Ap. Else M, σ = N[v] = 0.

*Spares.* U, 5Ab: a child of t, high (t ≠ f has one, in U(t, w, ·) a child of w). M: a child of u, high, as u is no leaf and not next to f. 5Aa: a child of c. 5Ap: t itself, high at v.

**Case 5B: all neighbours of v but w are leaves, and w has degree ≥ 3.** t is a leaf at v, so t ∉ W.

| start | edges | σ |
|---|---|---|
| β1 {v, b, f, r \| w, c, c′} | v–w, w–b, b–c, b–c′, c–r | N[w]+[b] |
| β2 {v, b, f, r \| t, w, c, c′} | v–t, v–w, w–b, b–c, b–c′, c–r | (N−1)[w]+[b] |
| π0 {w, f \| v, u} | v–w, w–u, u–f | N[v]+[f]+(N−1)[u] |
| π1 {t, w, f \| v, u} | v–t, v–w, w–u, u–f | free shift, k = 1 |
| π2 {w, f \| v, r, u} | v–w, w–r, w–u, u–f | k = 2 |
| π3 {w, r, f \| v, u} | v–w, w–u, u–r, u–f | k = 3 |
| δ1 {w, r, f, t \| v, u} | v–w, w–u, u–r, v–t | N[v]+(N−1)[u]+[r] |
| δ4 {t, w, f, r \| v, u, u′} | v–t, v–w, w–u, w–u′, u–r | N[v]+[w] (u, u′ ∉ W) |

* *w has a bad child b.* w ∈ W: β1 or β2. w ∉ W: β1 if b ∉ W; if b ∈ W, U(w, t, u) with u ≠ b is free. Spare: a child of c, high; for U the node b at w, high (x₁ is low, so it may be bad).
* *No bad child, d = 3.* The way is v, w, u, f. If W is not on it, π0 is free. Else the free-shift lemma (v on right 0) gives one of π0 to π3 with σ = 0. f does not move the wrong way: it stays on the left. Spare: t, high at v; for π1 a second child of w, low: a = 1, X = 2, left 3 is free.
* *No bad child, d ≥ 4.* u is the child of w towards f: no leaf, not bad, not next to f. If W has a node outside {v, w, f}, U(w, t, ·) can leave it out. U itself has σ = [f]+N[w]. What is left:

  | W | N | start | σ |
  |---|---|---|---|
  | {f} | even | δ1 | 0 |
  | {v, f} | odd | M | 1+1 |
  | {v, w, f} | even | δ1 | 0 |
  | {v, w} | odd | δ4, u′ another child of w | 1+1 |

  Spares: U: another child of w. The others: a child of u other than r and f; u ∉ W has degree ≥ 3.

**Case 5C: all neighbours of v but w are leaves, and w has degree 2.** So w ∈ W. u is its other neighbour; u ≠ f is no leaf.

* *u bad:* β1, β2 with b = u.
* *u not bad, d = 3:* as in 5B; k = 2 is not allowed. Spare: t at v; for π1 a third neighbour of v or of u, high (else T_v is {t, v, w, u}).
* *u not bad, d ≥ 4.* M; spare a child of u, high. M is free or even unless W is one of the following (W ∋ w).

  | W | N | start | σ |
  |---|---|---|---|
  | {w, f} | odd | δ1 | 0 |
  | {w, v, f} | even | δ1 | 0 |
  | {w, v} | odd | below | |
  | {w, v, u} | even | below | |

  In δ1 u has degree ≥ 3, so there is a spare besides r. For the last two rows f ∉ W, and every other node has odd degree:

| start | when | edges | σ |
|---|---|---|---|
| ε1 {t, w, f, t′ \| v, u} | v has two leaves | v–t, v–w, w–u, v–t′ | N+1+(N−1)[u] |
| ε2 {t, w, b, f, r \| v, u, c, c′} | u has a bad child b | v–t, v–w, w–u, u–b, b–c, b–c′, c–r | the same |
| ε3 {v, u, f \| t, w, s} | d = 4; way v, w, u, s, f | v–t, v–w, w–u, u–s, s–f | N−1+[u] |
| ε4 {v, u, f, r \| t, w, s, s′} | d ≥ 5, u has degree ≥ 3; s towards f, s′ another child of u | v–t, v–w, w–u, u–s, u–s′, s–r | the same |
| ε6 {v, u, b, f, r \| t, w, s, c, c′} | d ≥ 5, u has degree 2, s has a bad child b | v–t, v–w, w–u, u–s, s–b, b–c, b–c′, c–r | the same |
| ε7 {t, w, s, f \| v, u, g} | d = 5, u has degree 2; way v, w, u, s, g, f | v–t, v–w, w–u, u–s, s–g, g–f | N+1+(N−1)[u] |
| ε8 {t, w, s, f, r \| v, u, g, g′} | d ≥ 6, u has degree 2; g towards f, g′ another child of s | v–t, v–w, w–u, u–s, s–g, s–g′, g–r | the same |

  Take the first line that fits. For {w, v}, N is odd and both sums are even; for {w, v, u}, N is even and both are even. After line ε2 no child of u is bad, after ε6 no child of s. s and g are no leaves and not in W, so they have degree ≥ 3. Spares, all high: a child of u (ε1), of c′ (ε2, ε6), of s other than f or r (ε3, ε4), of g (ε7, ε8). ∎

*What was used each time:* a high node is never next to f unless the table lists that edge. Good children do not lead to f; w, t have distance 1 and d ≥ 3; u has distance 2 and d ≥ 4; s has distance 3 and d ≥ 5; g has distance 4 and d ≥ 6; s′, g′, u′ do not lie towards f. Since a start without f is connected, f has at most one neighbour in it, so there is at most one edge between low nodes. All edges of the start go between left and right.

### 4.4 Which f, in route B

Route A, and case B1, need no spare. In route B let f be a feeder that is not in case B1.

* *All neighbours of f away from v are leaves* (f ≠ v, as T is no star). All other nodes that are no leaves are in T_v: it is large, and Lemma S gives a spare.
* *Otherwise f has a bad neighbour z away from v.* If T_v has more than 100 nodes that are no leaves, Lemma S again. If not, or if f = v, let P be f with the nodes of T_v that are no leaves, |P| ≤ 101.

> **Lemma F.** *Then z has 3S usable neighbours, or there are feeders with 40S usable neighbours in all, none in P ∪ {z} and none next to a node of P other than z.*

*If z can feed:* take f := z alone. It has small neighbours that are no leaves, away from v: case B1. *If not:* let f′ be one of the new feeders. It is not in T_v. The component of T−f′ with v contains f, z and all neighbours of z but one: more than 100 nodes that are no leaves. So f′ is in case B1, or Lemma S gives a spare.

*Proof of Lemma F.* Edges from busy nodes to neighbours that are not usable number at most 4|B|+(1/K₁+θ)n+4S ≤ µn/100, as |B| ≤ 2n/g and g ≥ 10⁶/µ. Let x run over the small neighbours of z that are no leaves. A node of P other than z is next to at most one x, and is at most one x (no cycle in T). Leave out these at most 202.

(i) *The busy x have degrees adding to at least µn/2.* What remains has at least 0.49µn. Those with fewer than half their neighbours usable have at most µn/50. So at least 0.2µn > 43S usable neighbours are there, fewer than 3S at each x.

(ii) *Else* the others have. Each has degree at most g, so there are at least 0.49µn/g, after the 202 left out **[F]**, each in its own component of F. If half of them are good, at most (1/K₁+θ)n+4S ≤ µn/(16g) of these are lost (K₁, θ, α come after g, µ), and z has at least µn/(8g) > 3S usable neighbours. If not, at least µn/(4g) components have an edge to another busy node. These busy nodes are different for different x, and each node of P other than z is, or is next to, at most one (a cycle through z otherwise). So their degrees add to at least µn/5; go on as in (i). (If one new feeder has 3S usable neighbours, take it alone **[F]**.) ∎

*One-hub pass:* f = h has at least βn/2 small neighbours that are no leaves. At most one leads to v. So h = v or not, it is case B1.

## 5. Route C

Busy nodes have total degree below s′n. **No node is bad:** at most (g+1)s′n edges lie behind the neighbours of a busy node, at most g² behind those of another.

**The way Q.** Some node is at distance ≥ 2ℓ−1 from v. Otherwise each of the at most s′n+1 components of F has at most 2g^(2ℓ−2) nodes, in all at most 3ηn/g², and with the busy nodes fewer than n. So there is Q = q₀…q_(2ℓ−1), q₀ = v, and t is a neighbour of v off Q.

**The start.**

| | when | start sites |
|---|---|---|
| *out* | some node of W is not among q₀, …, q_(ℓ−1), t; or E does not contain all even nodes | q₀, …, q_(ℓ−1), t |
| *in* | all of W is among them | Q; the node r of a free shift; the spares of Q-nodes that pay places below 12ℓ. Not t if t ∈ W |

q_k goes to number ⌊k/2⌋ of its end, v on left 0. In the case *in*, if t ∉ W and the sum is odd, make a free shift. If t ∈ W, t is an ordinary site and sets the parity.

**Placement,** as in the opening, §6, with the first path so begun, and with these changes. X = λt is fixed first, as there, and the last path is cut short by the fillers on the left; so prepaid places and fillers do not depend on each other **[F]**.

* *Separately* means: by a spare of a branch node on left u ≤ **0.3h**.
* *Prepaid:* if the place in turn is prepaid, put a filler on the number in turn, or nothing if that number is used. Fillers are nodes at distance ≥ 10 from all else; each has its own ball.

*The free shift and the prepaid places never meet.* The shift is over at place 2ℓ. Places below 12ℓ depend on Q and on counts only, so their spares are known before the closure. Prepaid places are at least X, and X > 12ℓ.

**Count.** *U(h) ≤ 4h/ℓ separate payments come before h ≥ ℓ.* The number Π of prepaid places is at most the number of ordinary sites, at most 3θn, and they begin at X. By the choice of θ, Π ≤ 10⁻³h/ℓ for h ≥ X. New paths: at most 1.01h/ℓ. When right y is found used, y ≤ (1+4/ℓ)h/2+Π+1 ≤ 0.505h. It came from a separate payment at h′ with y ≥ 0.7h′, so h′ < 0.73h. So U(h) ≤ 1.01h/ℓ+4·0.73h/ℓ < 4h/ℓ. ∎

**There is always a spare.**

* *Out.* Place ℓ−1 is paid by v with t on right ℓ−1. The next separate payment is at 2ℓ−2, where right ℓ−1 is met. Count paths from 0; path i ≥ 1 has its 64Λ branch nodes at or below (i+1/20)ℓ/2, up to a shift of at most Π. With τ = h/ℓ, at least ⌊0.6τ−0.05−small⌋ of them have all these at or below 0.3h. This is ≥ τ/4: for 2−2/ℓ ≤ τ < 3 it is ≥ 1, for τ ≥ 3 it is ≥ 0.6τ−1.06.
* *In.* Q pays all places below 2ℓ−1, or 2ℓ after a shift, with no number ahead and nothing separate. Let q_m be the last node of W on Q, m < ℓ. The q_i with i even, m < i < 2ℓ−1 have odd degree ≥ 3, so each has a spare; none of them gave r, as r hangs at q_(k−1), k ≤ m. They are on left i/2 or i/2+1. So for h ≥ 2ℓ−1 at least 0.1ℓ−3 of them are at or below 0.3h. Up to 12ℓ at most 48 payments were made; each excludes 2Λ. And 0.1ℓ−3 > 96Λ, as ℓ ≥ 40·128Λ. From 12ℓ on the paths i ≥ 2 serve: at least 0.6τ−2.06 ≥ τ/4.
* These are 16Λh/ℓ nodes, and at most 2Λ·4h/ℓ are excluded. The number h−u ≥ 0.7h is above y.

**Items.** (1), (2): at the stop each place below S is paid once. S/X is 2 up to O(1/ℓ), so αn/2 ≤ S ≤ αn. (3) The start fills its ends. (4) Far paths only, as before, two fewer. (5), (6): §3.2; at most 2θn+5ℓ+2 sites, numbers ≤ 20θnΛ′. (7′): out: by a node of W that is an ordinary site, or nothing is asked. In: above; a sum over W = ∅ is 0. (8) Paths, fillers: balls. All start nodes are sites. ∎

## 6. The later steps

Everything in [middle_case_B](middle_case_B.md) §§3 to 8 that is not named here was read again with Lemma O2′ in place of O2, and stands. First the quotations that looked innocent.

| quoted | its hypotheses | why they hold here |
|---|---|---|
| [Lemma 1](supplies_B.md) (supplies) | nodes above D\* are sites; no mobile node has two sites beside it; losses ≤ ηn/200 | E; the closure begins with the start; 12 or 5ℓ more sites |
| Lemma 2, §3.4 | sites at 0; a changed edge has its other end at a site or at 1 minus the old number | row 1 |
| middle case §3, addition 1 | ωH sites, numbers ≤ δωH | §7, constants |
| Fact 1 (the middle is free) | placed nodes that are no sites lie less than S from an end | the same payments; x₁, u₁ are sites |
| (1) | the S paid edges are not regular | a prepaid edge joins two sites |
| [Lemma P](reserve_B.md), L1 to L4 | one contact for each node; a contact length fixes its node | z+a, M+a−z: one value of z |
| [Lemma Q](contacts_B.md) | b, κ | row 7 |
| [Lemma R](reserve_B.md) | reserve only | no opening in it |
| §7 (a), (b), (c) | a node that is no site has one site beside it; a placed node of a ball has all neighbours in the ball | O2′ (5), (8) |

A start site has an offset a: a contact with number z has length **z+a** (low) or **M+a−z** (high). a ≤ S ≤ αn; low ones in A, B have a ≤ 3, or stand inside like ordinary sites.

| | place | change | why it is enough |
|---|---|---|---|
| 1 | §4.1, even totals | high sites stand at 1, not 0. *Type III:* an x with its contact at a high site makes its moves reflected (u → v becomes 1−u → 1−v), and so does the share of the partner leaves. *Type II:* leaves at high sites move reflected, and so does their share at each x. *Type I, windows:* nothing | at a mobile neighbour, which stays at u instead of 1−u, the new length is \|(1−v)−u\| = \|v−(1−u)\|; the contact has length 1−(1−u) = u, then v. So every length is as before. Both roles of a move are reflected with equal mass, so numbers balance. Rounding: M−⌊Hz⌋ and H(1−z) differ by less than 1; the shift enters as e₀−e_v, which has the same law |
| 2 | (3) | moving a start site from its end to its offset changes each length by at most δ in all; lengths up to S+R may lose | inside (0, 1) the law of a node is continuous with slope ≤ 8: its pieces have slope at most 32, 8, 32/9, 2 in the four laws of each move, each end at density 0 or at the border, and its mass is ≤ 1/8. So a contact changes at each length by ≤ (8a+20)/H². Times H contacts: 8.5α+20/H ≤ δ. Long lengths M−j, j ≥ R, keep their value: M−j−a is inside. Lower bounds are used for lengths above 0.8M only |
| 3 | §4.3 | new cause of a change: the contact would be longer than M | z > M−a, or z < a: chance ≤ 2(a+1)/H ≤ 3α ≤ 3δ³. The old sum is 4δ+36ω ≤ 4.9δ; so ≤ 5δ stands. A new number in the middle third is always legal here |
| 4 | (6), edges lost behind a changed node | a node x beside a start site *always* changes when its number is in the zone of row 3. Its other long edges are lost | *High, A, B:* not bad, so < µn such edges behind each, 11 sites, chance ≤ 3/H each: ≤ 0.35δ at each length. *Low, A, B:* the zone has ≤ 3 numbers, so over all lengths together ≤ Σ deg(x)·6/H ≤ 13 edges. *C:* ≤ ((g+1)s′n+5ℓg²)·3/H ≤ 0.1δ at each length. The contact of x itself: if its length is ≤ M, x is not in the zone |
| 5 | (6), hits of used numbers | a contact of length M−j has its number at a+j from an end, not at j | item 3 for every interval; and a contact has one mobile end, where two were counted |
| | so | (6) reads r−218δr−80ωH; T(j) ≤ 300δj stands. In (5) the load grows by 84δ, and 200δ·½ covers it | 215+1+0.35+…; 8C+1 = 97 ≤ 4ωH |
| 6 | (6), second claim; windows | no window has its parent at a start site, but at h | many hubs: listed and start sites together have ≤ (1/λ_I+12)βn < ηn/1900 window parents, with β = ηλ_I/40000. C: ≤ s′n+5ℓg. One hub: all windows are at h = f, local 0 |
| 7 | Lemma C, listed sites | pairs (number, length) are (y, y−cᵢ), (y, y+a), (y, M+a−y). Blocks carried to each other by y → C₀−y, C₀ = M+Y, and in C by y → y+X, form one *class*; draw **one** uniform number for each class | below |
| 8 | Lemma C, sites not listed | number and length determine the site up to two: one low, one high | C₂ doubled |
| 9 | §7, lists 3 | a start site is a given number < 0.1H outside 0..M | in the statement of list 3; the distances to the middle fifth are in [0.4M, 0.7M] |
| 10 | §8 | evenness is used only for the sum over W, in original numbers | (7′) |
| 11 | §7, step 5 | each node sees the one before it, one site, one node of D₀ or a ball; in a fed component one placed spare or filler | the start, y, x₁, u₁ and route C's spares are sites, so they are in no third group |

**Row 7 in full.** *The grid.* On a circle of length X (route C), or on the line (A, B), cut blocks of between W₀ and 2W₀ numbers so that the grid is carried to itself by y → C₀−y; in C unroll it. So blocks go to blocks. A class has 2 blocks in A, B. In C at most 2(M/X+2) ≤ 20/α, as X ≥ αn/4.4. *Width* **[B]**: a low start site has a = X−i, a high one a = Y−j. So apart from the reflection and the translation, number and length differ by at most 80Λ′/λ (ordinary listed sites) or 13ℓ (start sites). The second is *not* covered by the old W = ⌈320Λ′/(λν)⌉ when λ = λ₀: ℓ is far larger than Λ′. Take **W₀ = ⌈1000ℓΛ′/(λν)⌉**. Then the proposals with number and length in different classes weigh at most νH and are dropped. *Nothing twice.* All pairs with the number y, and all pairs with the length y, look at the draw of the class of y, and the intervals of different sites are disjoint. So two available pairs never share a number or a length, and "load ≤ chance" follows as before; a_i ≥ 1−4ξ needs only the two single chances. *How much a test looks at.* At most b = 10⁶b₀ℓΛ′/(αλ²ν) choices, and conversely. Number and contact length of one node may now look at one draw, also at sites not listed; Lemma Q drops such rows, and its cost N·b²κ is in κ. So κ(λ) = c₁λ^(K+6), c₁ = cα²ν²/(10¹²b₀²ℓ²Λ′²C₂), C₂ = 6/τ. All of this is fixed before λ.

With these rows the middle case runs to its end, and v carries 0 or N. **This proves Theorem M.** ∎

*Why "bad" can not be dropped.* Let w be high with n/40 neighbours x of 30 leaves each. A length M−j, j < S, needs one end below j. If x is that end, the edge w–x would have a used length. So these long lengths come only from x near N, and half of what is needed is missing.

## 7. Where a stated number comes from (own lead) **[B]**

Take the [recipe for N(η)](middle_case_B.md#9-the-recipe-for-nη) and change:

| constant | there | here |
|---|---|---|
| µ | | δ/100, right after δ |
| g₀ | ⌈(10⁶L²/(c₀δ³ηβ))³⌉ | the same. It is above 10⁶/µ = 10⁸/δ, and g₀^(2/3) has room for 8 times more feeders |
| β₁, β₂ | ηλ_I/2000 | ηλ_I/40000 |
| α, ω, θ, D\*, K₀ | | the same. θ ≤ ω/(10⁶Λ′) gives 20θnΛ′ ≤ δωH, and θ ≤ α/(10⁶g^ℓ) gives the bound on Π |
| C; C₂; c₁; b | 5; 3/τ; … | 12; 6/τ; row 7 |

*The conditions on n.* New wishes: D\*² < µn/2; µn/D\* and µn/(4g) above 1000; X > 24ℓ; 5ℓg² small against δH; 13 ≤ ωH. With D\* = 6/θ and λ\* < θ⁴ each is inside row 2 or row 4. Rows 5 to 8 use the new b and κ\*.

> **Claim.** *With these changes the table gives a number N_M(η) for Theorem M, again at most 16 exponentials, one on top of the other, over a fixed power of 1/η.*

*Why the height is the same.* α enters c₁ as a square and ℓ as an inverse square. In each list α has height one below c, and ℓ lower still. So c₁, λ_I and all later entries keep their heights. Then for the joined statement n₀(η) = N_M(min(η, 10^−8832)). As in [one written size](one_size.md) this is about 17 tens over a number of four or five digits. I followed the table by hand; no program has run the recipe in this form. So this section is a **lead**, apart from the theorem, which needs no number.

## 8. Tests

[Folder](check_theoremM_B/), [`run.sh`](check_theoremM_B/run.sh), one thread. **Observation**, no step of the proof cites them. Smallest cases first.

| program | what it does | result |
|---|---|---|
| [`lemma.py`](check_theoremM_B/lemma.py) | the free-shift lemma, v on either end, all degrees 2, 3, 4, m ≤ 10 | 354,292 patterns, 177,876 odd sums: a shift exists, and every shift of the lemma gives an even sum |
| [`starts_hand.py`](check_theoremM_B/starts_hand.py) | carries out §4 line by line, without any search, on real trees; the test sees only the tree and the numbers | 1,117,744 cases and no failure: every core with up to 7 nodes, every v, f, at most two bad nodes, a large part anywhere; then long ways and random trees. In 104,567 all of W is in the start. Each line of §4 occurs (the rarest, ε7, 38 times). A low spare is needed 14,351 times. *Control:* the usual start alone fails in 1,890 of 3,000 trees |
| [`tables.py`](check_theoremM_B/tables.py) | reads the 32 starts as printed in §4 | the edges pay 0, 1, 2, … in the printed order, both ends are filled |
| [`route_c.py`](check_theoremM_B/route_c.py) | §5 on whole trees of about 126,000 nodes: **free shift and prepaid places together** | 150 trees: m from 0 on, then up to ℓ−1; 47 with a shift; about 80 prepaid places in each; all pass; at most 113 separate payments |
| [`route_b.py`](check_theoremM_B/route_b.py) | §3.3 on whole trees of about 390,000 nodes: a start of §4 with its spare, prepaid places, two jumps, all fresh slots | 40 trees, 13 different starts; high spare 26, low spare 4, y 10; all pass |

*What they do not show.* Constants are toys (ℓ = 1280, L = 32); "bad" is a mark on a node with 24 small neighbours. The random selection and the finish were not run. No graceful labelling was made here. I did not open `starts.py` or `parity_second.py`, and §4 does not use them; the starts 1a, 1b, 2a and M stand as examples in the page's §2, the rest of the list and its order are new.

## 9. My check

**Verdict: Theorem M holds**, given the pages marked Proved that it changes (opening, supplies, contacts, reserve, middle case) and the leaf peel of README §15. I found no step that cannot be mended.

| asked | answer |
|---|---|
| every "word for word" | §6, first table; §3 for Lemma O2 |
| x₁'s number with v₁, and one order of all choices | §3.1 |
| the free shift with prepaid places | argued in §5 (they never meet), and run |
| the table by hand | done: §4. Lemma S has no machine step left, parity included |
| c₁ = 0, twice | §2; it holds also with v on right 0 |
| finish, steps 2 to 5; item 8 | §6, rows 9 and 11; they rest on "all start nodes are sites" |

**What I changed or added,** for the fresh reader. In bold what to press first.

| | change | where |
|---|---|---|
| **B1** | **the list of starts by hand, with parity and spares** | §4.1 to 4.3 |
| **B2** | **the low spare: u₁ on right v₁+X−a, and the first centre pays behind it** | §3.3 |
| **B3** | **when a spare must exist (T_v large), and Lemma F used only if T_v is small; P up to 101 nodes** | §4.4 |
| **B4** | **width of the blocks: ℓ must be in W₀. The page's "a few times larger" fails for λ = λ₀ in route C** | §6, row 7 |
| B5 | κ = 10L+1 in place of Λ′/2+1, which repeats a length when a start node is on local 2 | §3.2 |
| B6 | route C: lengths and prepaid places are kept apart by a count, not by remainders; numbers ≤ 18jΛ′ | §3.2 |
| B7 | route C: a node on local 0 even if E lies in the start | §3.2 |
| B8 | the free-shift lemma with v on right 0 | §2 |
| B9 | C = 12; X ≤ 3; at most 12 start sites in A, B; no far centre in a start | §3 |
| B10 | the recipe | §7, a lead |

B4 to B7 are corrections of the page; none touches the statement.
