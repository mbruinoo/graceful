# The j longest lengths: for each fixed j the path is lowest (reader B's write-up, 1 January 2027 UTC)

**Status.** Both statements: **Proved**. [Referee A](../../tools/meet/referee/longest_lengths_A.md) passed the older argument; a [fresh reader](../../tools/meet/referee/longest_lengths_fresh.md) passed steps 3, 6, 7, 8 and n₀ as written here. All readers are AI models.

Number the nodes of a tree T on n nodes with 0, …, n−1, each once. The *length* of an edge is the difference of its two
numbers. For a set I of positive whole numbers let L_I(T) be the number of numberings in which every length n−i, i in I,
occurs; L_j means I = {1, …, j}. L_(n−1) counts the graceful labellings.

**Statement A.** Let I be a fixed set of k ≥ 2 positive whole numbers with largest member J. If n ≥ (2^14·J)^(2J²) and T
is a tree on n nodes other than the path P, then **L_I(T) > L_I(P)**. In particular, for every fixed j ≥ 2 the path has
the smallest L_j from n₀(j) = (2^14·j)^(2j²) nodes on, and no other tree has as few.

**Statement B.** For j = 3 this holds for **every n ≥ 6**. From 17 nodes the argument is by hand; for 6 to 16 it rests on
computation.

n₀(j) is very crude. It does not reach j a fixed share of n, and so says nothing about graceful labellings.

**Method and credit.** Inclusion and exclusion over the small forests formed by the long edges, and comparison of the
numbers of copies of small trees. The lemma on paths (step 5) strengthens, under the same condition, Lemma 5 of
Czabarka, Székely and Wagner, [Paths vs. stars in the local profile of trees](https://arxiv.org/abs/1512.06526): a tree
with diameter at least 2q has at least n/2 paths of q edges; here at least n−q, by a different pairing.

**Prior work.** Of Czabarka, Székely and Wagner: abstract, Lemmas 4 and 5 and the lines around them read, not the rest.
P. Dankelmann, [On the distance distribution of trees](https://doi.org/10.1016/j.dam.2011.02.010), Discrete Applied
Mathematics (2011): **unread**, abstract included (one attempt to open it; the host did not resolve). It is the likeliest
place for the bound n−q, and should be read before step 5 is presented as new. Counts of numberings in which given long
lengths occur were not found in the searches of [the page](../longest_lengths.md) and of
[referee A](../../tools/meet/referee/longest_lengths_A.md). Csikvári's work is not used in the proof.

## Words

| handle | plain meaning | small example |
|---|---|---|
| low a, high b | the numbers a and n−1−b | n = 6: low 0 is 0, high 0 is 5, high 2 is 3 |
| D_i | the pairs {low a, high b} with a+b = i−1; these are the pairs n−i apart | n = 6: D₂ = {0, 4}, {1, 5} |
| E | a set of such pairs, at least one from each D_i, seen as a graph on the numbers | {0–5, 0–4} is a path with 2 edges |
| piece | a connected part of E | {0–5, 1–4} has two pieces |
| N(E, T) | number of one-to-one maps of the nodes of E into T sending edges to edges | path with 2 edges into the path on 6 nodes: 8 |
| star, broom | a node joined to k others; a node with two single leaves and one leg of k−2 edges | k = 4: broom is the spider with legs 1, 1, 2 |
| branch node; X_q | a node of degree d ≥ 3; the sum of d^q over them | one node of degree 3: X₂ = 9 |
| t, t′ (at a node) | number of nodes at distance 2; of those, the non-leaves | spider 1,1,3, centre: t = t′ = 1 |

## Worked example: 6 nodes

T is the spider with legs 1, 1, 3: centre z, two leaves at z, and a path z–a–b–e.

**j = 2.** D₁ = {0–5}, D₂ = {0–4, 1–5}. The choices for E: {0–5, 0–4} and {0–5, 1–5} (paths with 2 edges), and all
three edges (a path with 3 edges, taken with sign −, as those numberings were counted twice). So
L₂ = 2·N(2 edges)·3! − N(3 edges)·2!.
* In T: degrees 3, 2, 2 give N(2 edges) = 6+2+2 = 10. The middle edge of a 3-edge path is z–a (2·1 ways for the two
  ends) or a–b (1·1): 3 paths, so N = 6. L₂ = 120 − 12 = **108**.
* On the path: N(2 edges) = 8, N(3 edges) = 6, L₂ = 96 − 12 = **84**.

**j = 3**, by the formula of part B below. In T: N(star with 3 edges) = 3·2·1 = 6; paths of 4 nodes 3; paths of 5 nodes
2 (from either leaf at z through to b); N(spider 1,1,2) = (3−1)(3−2)·1 = 2; the two other small trees do not fit. So
L₃/2! = 2·6 + 8·3 − (6·2 + 4·2)/2 = 26 and **L₃ = 52**. On the path L₃/2! = 8·3 − 4 = 20 and **L₃ = 40**.

## Proof of A

P is the path, T another tree, M its largest degree. Put C₂ = (12J)^J. Since n ≥ 4J, low and high numbers are different.

### 1. Expansion

"Some pair of D_i is an edge" is 1 − ∏(1 − [pair is an edge]) over the pairs of D_i, which is a signed sum over the
non-empty subsets of D_i. Multiply over i in I. The numberings in which all pairs of E are edges are counted by placing
the r nodes of E (N(E, T) ways) and then the other n−r numbers. A set E with a cycle cannot be placed. So

> (1) L_I(T) = Σ_E (−1)^(e−k) · N(E, T) · (n−r)!

over forests E with at least one pair from each D_i; e, c, r = e+c are its numbers of edges, pieces and nodes. Put
s = e−k ≥ 0. The nodes of E are among J low and J high numbers, so r ≤ 2J. Hence (n−r)!/(n−k−1)! is one over a product
of r−k−1 = s+c−1 factors, each above n/2, and is at most (2/n)^(s+c−1).

### 2. Two forests

* **Star:** low 0 joined to high i−1 for every i in I. One pair per D_i, sign +, connected, k edges.
* **Broom** (k ≥ 4). Let i₁ < i₂ < … be the members of I. Join low 0 to high i₁−1, i₂−1 and i₃−1. From high i₃−1 go on
  to low i₄−i₃, then to high i₅−i₄+i₃−1, and so on, each time taking the partner required by the next i_t. The new
  number is i_t − 1 minus the one before it, so it exceeds the one two steps back by i_t − i_(t−1) > 0. Hence all nodes
  are different: this is a tree with two single leaves and one leg of k−2 edges. One pair per D_i, sign +.

(For k = 3 the second construction is the star itself, so only the star is used.)

### 3. If there are many stars

On P a piece with q edges has at most 2n maps (none unless it is a path), so N(E, P) ≤ (2n)^c. In (1) take only the
terms with one pair from each D_i; they bound L_I(P) from above (union bound), there are at most J^k of them, c ≤ k, and
(n−r)!/(n−k−1)! ≤ (2/n)^(c−1). So L_I(P) ≤ C₁·n·(n−k−1)! with C₁ = 4^J·J^J.

The numberings containing the star are all different numberings, and there are S·(n−k−1)! of them, where
S = Σ_z d(d−1)…(d−k+1) over the nodes z of T, d the degree. **If S > C₁n then L_I(T) > L_I(P) and we are done.** So
let S ≤ C₁n. A node with d ≥ k has d^k ≤ (k^k/k!)·d(d−1)…(d−k+1); the nodes with d < k add at most (k−1)^k·n to Σd^k.
Since k^k/k! ≤ e^k, **Σ_z d^k ≤ C₂n**, and so M ≤ (C₂n)^(1/k).

### 4. Then T is long

Suppose the diameter of T is at most 2k−1. Then some node w has every node within k steps. Let m_i count the nodes at
distance i from w. By Hölder's inequality

m_(i+1) ≤ (sum of the degrees at distance i) ≤ m_i^(1−1/k) · (C₂n)^(1/k),

so by induction m_i ≤ (C₂n)^(1−(1−1/k)^i). For i ≤ k the exponent is at most 3/4, as (1−1/k)^k ≥ 1/4. Hence
n ≤ (k+1)(C₂n)^(3/4), that is n ≤ (k+1)^4·C₂^3, which is false for our n. So **T has diameter at least 2k.**

### 5. Paths in T

**Lemma.** If T has a path p₀p₁…p_D with D ≥ 2q ≥ 2, at least n−q pairs of nodes are at distance q.

*Proof.* Hang T from p₀. A node v at depth q or more is paired with the node q steps above it. A node v at depth t < q
that is not on the path branches off it at some p_s with s < t; pair it with p_(s+i), where i = q−(t−s) > 0. This node
exists, as s+i = q−t+2s < q+t < 2q ≤ D, and it is q steps from v. Only p₀, …, p_(q−1) get no partner. The pairs are
different: in a pair of the first kind one node is above the other; in one of the second kind neither is, and exactly one
node is off the path, which is v. ∎

So for a path K with q ≤ k edges, N(K, T) ≥ 2(n−q) = N(K, P).

### 6. How far counts can differ

X_q is the sum of d^q over the branch nodes; X_q > 0, as T is not P. Let K be a tree with q ≥ 1 edges, x = max(q−k, 0).

**(i)** N(K, T) ≤ (q+1)·Σ_z d^q. In an image choose the node z of largest degree. Given which node of K goes to z
(q+1 choices), place the others outward one at a time; each has at most d(z) choices.

**(ii)** |N(K, T) − N(K, P)| ≤ 4q·M^x·X_k. Images containing a branch node number at most (q+1)·X_q, as in (i). The
other images contain only nodes of degree 1 or 2, so exist only if K is a path, and lie in the stretches left when the
branch nodes are removed. There are at most X₁ stretches (each uses its own edge to a branch node), and a stretch of ℓ
nodes holds 2·max(ℓ−q, 0) images. So for a path K these number between 2(n − #branch nodes − qX₁) and 2n, against
2(n−q) on P. With #branch nodes ≤ X_q/3^q, X₁ ≤ X_q and X_q ≥ 3 the difference is at most 4qX_q in size. Finally
X_q ≤ M^x·X_k.

**(iii)** From (i) and step 3, N(K, T) ≤ (q+1)·C₂n·M^x; the same bound holds for N(K, P) ≤ 2n.

### 7. Forests as products

Let E have pieces H₁, …, H_c. N(E, T) counts tuples of one-to-one maps g_a of H_a into T whose images are disjoint.
Removing the condition "disjoint" by inclusion and exclusion over graphs G on {1, …, c} (an edge ab of G demands that
the images of H_a and H_b meet), and splitting G into its components, gives

N(E, T) = Σ over set partitions π of the pieces of ∏_(β in π) W_β(T),

where W_β(T) = Σ over connected G on β of (−1)^|G| · (number of tuples on β meeting along G). For one piece,
W_β = N(H). In general, record which nodes of the pieces in β receive the same image. Gluing them gives a graph K, and
the tuple is the same thing as a one-to-one map of K into T; K must be a tree. So W_β(T) is a fixed combination,
independent of T, of numbers N(K, T) with K a tree with at most e_β edges (e_β = number of edges in the pieces of β).
The absolute values of the coefficients add up to at most λ_β = Bell(r_β)·2^(|β|(|β|−1)/2), r_β the number of nodes of
those pieces and Bell the number of set partitions.

Hence, with x_β = max(e_β−k, 0), by (ii) and (iii):

* |W_β(T)| and |W_β(P)| are at most λ_β·(e_β+1)·C₂n·M^(x_β);
* |W_β(T) − W_β(P)| ≤ λ_β·4e_β·M^(x_β)·X_k.

The e_β add up to k+s, so **the x_β add up to at most s**.

### 8. Comparison

Subtract (1) for P from (1) for T, divide by (n−k−1)!, and expand each N(E, ·) as in step 7. Take one E and one π with
c′ ≤ c blocks. Changing the factors of the product one at a time, the difference of the products is at most a constant
times X_k·M^s·n^(c′−1). With the factor (2/n)^(s+c−1) from step 1 it is at most a constant times

X_k · (M/n)^s · n^(c′−c).

* If s ≥ 1 or c′ < c, this is at most a constant times X_k·M/n.
* What is left is **s = 0 and c′ = c**: the full product ∏N(H, T) − ∏N(H, P), with sign +, one pair from each D_i, every
  piece with at most k edges. If all pieces are paths, each factor for T is at least that for P (step 5); if not, the
  product for P is 0. **So each of these differences is ≥ 0.**

Among the non-negative ones are the star and, for k ≥ 4, the broom. They are connected with r = k+1, so their factor is
exactly 1.

* k = 2: the star is the path with 2 edges, and Σd(d−1) − 2(n−2) = Σ(d−1)(d−2), as Σ(d−1) = n−2. This is at least
  (2/9)·X₂.
* k = 3: P has no star, and Σd(d−1)(d−2) ≥ (2/9)·X₃.
* k ≥ 4: the star gives S. For the broom take a branch node z. The diameter is at least 2k (step 4), so a path of at
  least k edges starts at z. Use its first k−2 edges as the leg and any two of the other d−1 neighbours as leaves:
  N(broom, T) ≥ Σ (d−1)(d−2) over branch nodes. A branch node with d ≥ k adds at least (k!/k^k)·d^k to S, and one with
  d < k adds at least 2 ≥ 2d^k/k^k to the broom.

In all cases the non-negative terms add to at least c₀·X_k, with c₀ = 2·m^(−m), m = max(k, 3). All other terms together
are at most A₀·X_k·M/n in size. Since M ≤ (C₂n)^(1/k) ≤ (C₂n)^(1/2),

[L_I(T) − L_I(P)]/(n−k−1)! ≥ X_k·(c₀ − A₀·C₂^(1/2)·n^(−1/2)) > 0 when n > (A₀·C₂^(1/2)/c₀)². ∎

### The size n₀

Crude bounds: at most 2^(J(J+1)/2) forests E; at most J^J partitions π; e ≤ 2J−1 and c ≤ J; the λ_β multiply to at most
(2J)^(2J)·2^(J²/2); the sum of 4e_β is at most 8J; the product of the (e_β+1) is at most 2^(2J); 2^(s+c−1) ≤ 2^(2J);
C₂^(c′−1) ≤ C₂^J. So A₀ = 2^(J(J+1)/2) · J^J · (2J)^(2J) · 2^(J²/2) · 8J · 2^(5J) · C₂^J will do (with room), and
1/c₀ ≤ (3J)^J. Taking logarithms to base 2,

log(A₀·C₂^(1/2)/c₀) ≤ J²(1 + log 12J) + 4J log J + (J/2)·log 12J + 9.6J + 3 + log J ≤ J²·log(2^14·J) for J ≥ 2

(after taking away J²(1+log 12J), the remaining terms divided by J² are below 9.1, and 13 − log 12 > 9.4). So
n ≥ (2^14·J)^(2J²) is enough for step 8, and it is far more than steps 1 and 4 need. ∎

This gives n₀(j) of the form j^(O(j²)), so j of order √(log n / log log n) at best. The page's guess j^(Cj) is not
obtained here; the loss is the factor C₂^J.

## Proof of B (j = 3)

### The formula

D₁ = {0–h₀}, D₂ = {0–h₁, 1–h₀}, D₃ = {0–h₂, 1–h₁, 2–h₀}, writing h_b for high b. Every E contains o = 0–h₀. Call the
other pairs A = 0–h₁, B′ = 1–h₀ (from D₂) and c = 0–h₂, d = 1–h₁, f = 2–h₀ (from D₃). Of the 1·3·7 = 21 choices, four
contain the cycle 0, h₀, 1, h₁ (D₂ both, together with d, cd, df or cdf). The other 17:

| from D₂ | from D₃ | shape of E | sign |
|---|---|---|---|
| A | c | star with 3 edges | + |
| A | d; f | path of 4 nodes | + |
| A | cd; cf | spider 1,1,2 | − |
| A | df | path of 5 nodes | − |
| A | cdf | spider 1,2,2 | + |
| B′ | the same seven with c and f exchanged | the same shapes | the same |
| A and B′ | c; f | spider 1,1,2 | − |
| A and B′ | cf | two joined nodes with two leaves each | + |

(Exchanging low and high swaps A with B′ and c with f.) So the star occurs 2 times, the path of 4 nodes 4, spider 1,1,2
6, the path of 5 nodes 2, spider 1,2,2 2, the double star once. Write S₃, W₁, W₂, Q for the star with 3 edges, spiders
1,1,2 and 1,2,2 and the double star, and p₄, p₅ for the numbers of paths of 4 and 5 nodes (each has 2 maps). By (1), for
n ≥ 6:

> L₃/(n−4)! = 2N(S₃) + 8p₄ − (6N(W₁) + 4p₅)/(n−4) + (2N(W₂) + N(Q))/((n−4)(n−5)).

### Path and star

On the path p₄ = n−3, p₅ = n−4, and no branched shape fits: the right side is **8(n−3) − 4**. The star has p₄ = p₅ = 0,
N(W₁) = 0 and N(S₃) = (n−1)(n−2)(n−3): the right side is 2(n−1)(n−2)(n−3), which is larger for n ≥ 6.

### Other trees

Let T be neither. It has a branch node, at least two non-leaves, and diameter at least 3. Drop the last term, which is
≥ 0. For a node of degree d let t be the number of nodes at distance 2, t′ the number of non-leaves among them,
τ = t/(n−4), τ′ = t′/(n−4). Then τ′ ≤ τ, and t ≤ n−1−d gives **τ ≤ 1 if d = 3, τ < 1 if d ≥ 4**.

1. N(S₃) = Σd(d−1)(d−2), and N(W₁) = Σ(d−1)(d−2)·t.
2. p₄ = Σ(d_a−1)(d_b−1) over the edges ab between non-leaves (the others give 0). Each term is at least d_a+d_b−3,
   since (d_a−2)(d_b−2) ≥ 0. Let there be m non-leaves, and let g_a be the number of non-leaf neighbours of a, at least
   1. The non-leaves form a tree, so the sum of d_a+d_b−3 is Σ_a(d_a−1)g_a + Σg_a − 3(m−1). As Σ_a(d_a−1) = n−2 and
   each d_a−1 ≥ 1, Σ(d_a−1)g_a ≥ (n−2) + Σ(g_a−1) = (n−2) + (m−2); and Σg_a = 2(m−1). So p₄ ≥ n−3. Put
   **p₄ = n−3+δ, δ ≥ 0**.
3. A path of 5 nodes with middle z continues from two neighbours x, y of z: (d_x−1)(d_y−1) of them. Using
   2uv ≤ u²+v² and summing, **p₅ ≤ ½·Σ_x (d_x−1)²·t′_x**.
4. Σ(d−1)·t = 2p₄ (each path of 4 nodes, from each of its two ends). Restricting the far end to non-leaves removes at
   least 2 (take the last 4 nodes at either end of a longest path). So **Σ(d−1)·t′ ≤ 2p₄−2**.

By 3 and 4, with (d−1)² = (d−1) + (d−1)(d−2),

4p₅ ≤ 4p₄ − 4 + 2·Σ(d−1)(d−2)·t′.

Substituting, and using 4p₄−4 = 4(n−4) + 4δ:

> L₃/(n−4)! − (8(n−3) − 4) ≥ δ·(8 − 4/(n−4)) + R,  R = Σ over branch nodes of (d−1)(d−2)·(2d − 6τ − 2τ′).

### R > 0 for n ≥ 17

A term with d ≥ 4 is positive. A term with d = 3 is 2·(6 − 6τ − 2τ′) ≥ 2·(6 − 8τ): positive if τ < 3/4, and never below
−4. Call a node of degree 3 with τ ≥ 3/4 *bad*. If none is bad, R > 0 since there is a branch node.

A bad node z has t ≥ 3(n−4)/4, and t = Σ(d_w−1) over its three neighbours w, so one of them has h = d_w−1 ≥ (n−4)/4,
hence h ≥ 4. Choose such a w for each bad z. The term of w is h(h−1)(2h+2 − 6τ_w − 2τ′_w) > h(h−1)(2h−6) ≥ 24, and w is
not bad. Suppose m bad nodes chose w. Fix one of them, z. The other m−1 each have two neighbours besides w, at distance
3 from z. Counting z, its 3 neighbours, the t nodes at distance 2 and these: 4 + t + 2(m−1) ≤ n. So
m−1 ≤ (n−4−t)/2 ≤ (n−4)/8 ≤ h/2. The m bad terms cost at most 4m ≤ 4+2h, which is less than h(h−1)(2h−6) for h ≥ 4.
Different w have different bad nodes, so R > 0. With δ ≥ 0 this proves the claim for n ≥ 17. ∎

### 6 ≤ n ≤ 16

These are 32,500 trees; no written argument was found short enough to replace the computation. The path alone is lowest
on all of them, by two separate programs: the formula ([`top3.py`](../../src/shiftorder/longest/top3.py), which matches
the writer's count to 11 nodes) and the direct count of
[referee A](../../tools/meet/referee/longest_check) (no formula). Both were run again for this write-up.

## What is by hand and what is machine only

* A: by hand throughout.
* B, n ≥ 17: by hand, including the 17 forests.
* B, 6 ≤ n ≤ 16: **machine only**.

## Check

[`check_longest_lengths_B/run.sh`](check_longest_lengths_B/run.sh) (python3 with networkx, about 40 seconds, one thread).
**It passes.** It verifies: the 17 forests against the degree formula; (1) against a direct count for five sets I, and
the j = 3 formula against the direct count on all trees of 6 to 10 nodes; B on all 32,500 trees of 6 to 16 nodes; the
inequalities of B there and on 1,492 random trees of 17 to 70 nodes (star and path aside); the lemma of step 5, the
bounds (i) and (ii) and the star-plus-broom bound on 258 trees; the arithmetic of n₀ for J below 200; the worked example.
Statement A itself cannot be tested by program, its sizes being too large; step 7 is tested only through (1).

## Changes from the page

* **Referee A's repairs, taken in.** For k = 3 the star is used alone. τ ≤ 1 at degree 3, strict from degree 4. The
  low-degree nodes are added in step 3. Constants depend on I. Step 5 takes q ≥ 1.
* **Added:** an explicit n₀; the expansion of the 17 forests by hand; the remark that the star of K_{1,n−1} is treated
  apart in B (δ ≥ 0 needs two non-leaves).
* **Changed:** step 7 is written as a sum over set partitions with glued trees, which gives the coefficient bound. Step
  8 then has one case for all error terms (at most X_k·M/n), in place of three. The bound in step 6 is 4q·M^x·X_k for
  every q, which covers both ranges of q at once. c₀ is explicit.
