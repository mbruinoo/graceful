# Of every shape, only finitely many trees can lack an α-labelling

31 Dec 2026 · continues [`WEAVE.md`](WEAVE.md) (its §§ are quoted as W§) · programs [`weave_short_auto.py`](weave_short_auto.py) ([output](weave_short_auto.out)), [`weave_short.py`](weave_short.py) ([output](weave_short.out)) · picture [`weave_short_fig.py`](../figs/weave_short_fig.py) · one writer; two referees find that it stands with corrections ([S1](../../tools/meet/referee/weave_short_S1.md): the machine part; [S2](../../tools/meet/referee/weave_short_S2.md): the argument), which are in this text; **unrefereed** until a reader B has checked it; computer-assisted at one place (Lemma 10)

## 0. The result

> **Theorem 9 (unrefereed).** *For every L there is n_L such that every tree with at most L leaves and at least n_L nodes has an α-labelling. So it is graceful.*

**The same statement was public before (found 31 Dec 2026).** Zhang, *A polynomial order bound in the number of leaves for alpha labelings*, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026: every tree with ℓ leaves and N − 1 ≥ (2ℓ − 3)·[2^16·(2ℓ − 1)]^50000 has an α-labelling, short stretches allowed and no bound on the degrees. That contains Theorem 9, with an explicit bound. Its proof is mostly AI-generated, by its own account partly checked by a person; we have read the statement and the related-work section, not checked the proof. Ours was found independently and by another method (rows and strands). Younso, [hexagon 2612.01789v4](https://hexagonmath.org/2612.01789v4), Appendix F, Lemma 5, is reported there to state the graceful version for each fixed shape.

No condition on the stretches is left. Kotzig conjectured in 1973 (*On certain vertex-valuations of finite graphs,* Remark 13, p. 287) that of all trees homeomorphic to a given tree (one *shape*) only finitely many have no α-labelling. Theorem 9 gives this for every shape, with one bound for all shapes with at most L leaves. The exceptions exist: the spider with three legs of 2 edges has no α-labelling.

[Theorem 8](WEAVE.md) did the case that all [stretches](../../GLOSSARY.md#rows-a-tree-built-in-rows) are longer than a bound. New here: **a small piece of tree, with several long stretches leaving it, can be put into two rows** (Lemma 11). It is used in place of a single branch node.

![a tree of 51 nodes: two branch nodes joined by one edge, four legs; in rows; the tree; its linear diagram](../../figures/weave_short.png)

*A small real example. The short stretch is the black edge 42–14. Left: both ends of it lie in neighbouring rows, and the four legs run through the rows. One row has 6 numbers in place of 5.*

**Words** (those of WEAVE.md stay in use: low, high, place, row, position, strand, arc, plain stage, P, q = (w−1)/2, w = 3^k).

| handle | plain meaning | example (picture) |
|---|---|---|
| cluster | special nodes joined by short stretches, with these stretches; every special node lies in exactly one | 42 and 14 with their edge |
| out(D) | number of long stretches leaving the cluster D | 4 |
| up-degree, down-degree of a position | edges to the row before, to the row after | 42: one up, two down |
| base stage | x → θ(x), each digit changed by +1 or −1 mod 3; sums q, …, 3q once each | |
| marked digit | a digit where θ always does +1 | |
| mark of x | its marked digits; mark of an edge (x, y) of a base stage: the mark of x | |
| base edge | an edge (x, y), 0 ≤ x, y < w, with x_j ≠ y_j in every digit and y_j = x_j+1 (mod 3) in every marked digit | |

## 1. From short stretches to clusters

*A scale.* Let m ≤ 2L−3 bound the number of stretches, and let Φ be a function (fixed in §5; it depends on L), Φ(κ) ≥ κ. Put κ₀ = 1, κ_(j+1) = Φ(κ_j). The m+1 intervals (κ_j, κ_(j+1)], j = 0, …, m, cannot all contain the length of a stretch. So for some j ≤ m each stretch is **short** (≤ κ_j) or **long** (> Φ(κ_j)). For n > mκ_(m+1)+1 the longest stretch H is long. Write κ = κ_j; it is bounded in terms of L.

*Clusters.* Take away the inside of the long stretches. What is left are the clusters, at most 2L of them, each a tree with at most 2Lκ edges. In a cluster D, Σ(deg−2) over its nodes (deg in the whole tree) is out(D)−2. *So a cluster counts like a branch node of degree out(D), and like a leaf if out(D) = 1.*

*Cut H* as in W§10. In each of the two parts the clusters and the long stretches between them form a tree, and one more strand leaves (the cut end). So with F the set of clusters of a part,

> Σ_(D in F) (2−out(D)) = 1, that is, Σ(deg−2) = −1 over all nodes of F. (1)

If F is a single leaf, the part is a mirrored fan (or a fan with centre z₁), W§2. If F has no branch node, each of its clusters is a single leaf (two leaves joined by a stretch would be the whole tree), so by (1) F is one leaf. *So from now on F has a branch node, hence at least two leaves.*

## 2. The base stage, and changing it

**Marks.** Let k = 3t+5 and mark the digits 2, 5, …, 3t−1 (digit j has weight 3^j). The five highest digits are not marked.

**Lemma 9.** *Let base edges be given whose marks are pairwise different. Then there is a base stage that contains all of them.*

*Proof.* For each mark choose the direction (+1 or −1) of every unmarked digit, depending on the mark only: for the mark of a given edge as this edge wants, for other marks +1. The map θ is a bijection: the marked digits of x and of y determine each other, and the mark gives the directions. The digit sums x_j+y_j are 1, 2 or 3; marked digits: 0, 1, 2 → 1, 3, 2. So the marked digits of the sum give the mark, then the directions, then all digits of x. Hence the sums q+Σt_j3^j, t_j ∈ {0,1,2}, occur once each. ∎

So in a base stage we may take out edges with different marks and put other edges in; what we have to watch are the ends and the sums. In a base stage **a sum in [q, 3q] also has a mark**: that of its edge. It depends only on the marked digits of (sum − q).

**Lemma 10 (exchange of sums).** *Let a+g = b+h be numbers with q ≤ a < 3q+w/18, b ∈ [5w/9, 13w/9), |a−b| ≤ w/4, and g, h ∈ [2w/3, 4w/3). There are numbers x₁, x₂, y₁, y₂ in [0, w) with*
x₁+y₁ = a, x₂+y₂ = g, x₁+y₂ = b, x₂+y₁ = h,
*and base edges*
(x₁, c), (d, y₂), (u, v) with u+v = b; (x₂, c′), (d′, y₁), (u′, v′) with u′+v′ = h,
*such that taking these six out and putting in*
(d, v), (u, c), (d′, v′), (u′, c′), (x₁, y₁), (x₂, y₂)
*changes no end, and changes the sums exactly by +a, +g, −b, −h.*

*Why the change is right.* Put d = x₁, … aside and look at the first three: with s = x₁+y₂ = b choose u = d+y₂−c, so v = s−u = x₁+c−d. Then d+v = x₁+c and u+c = d+y₂: the two new edges have the same sums as the first two old ones. So −(x₁,c) −(d,y₂) −(u,v) +(d,v) +(u,c) takes out one end x₁, one end y₂ and one sum b, nothing else. The same for (x₂, y₁) and h. Then (x₁,y₁) and (x₂,y₂) give the four ends back, with sums a and g. ∎ (for this half)

*Why such numbers exist: a finite check.* Read the digits of a, b, h from the lowest. At each digit choose the digit of x₁ and the four directions for c, d, c′, d′ (only +1 at a marked digit). The digits of y₂ = b−x₁, y₁ = a−x₁, x₂ = h−y₁, u, v, u′, v′ follow; carried on to the next digit are three borrows and four carries. A choice is allowed if u and v differ in the digit (at a marked digit: v = u+1), and u′, v′ too. At the end the borrows have to fit the numbers a, b, h, and the carries must be 0. Only 192 states (borrows, carries) occur. *The check follows single states; this form is referee S1's.* [`weave_short_auto.py`](weave_short_auto.py) finds sets W₀, W₁, W₂ of 72, 72 and 8 states with:

1. **Whatever the digits of a, b, h are,** from each state of W₀ some choice at a free digit leads into W₁; from each state of W₁ some choice at a free digit leads into W₂; from each state of W₂ some choice at a marked digit leads into W₀. The start is in W₀. (W₂: the states with all four carries 0.) *So one can always go on, for numbers of any length, looking only at the present digit.*
2. From each state of W₀, two free digits reach the wanted end, if the highest digits are as in the lemma (18,864 cases). Of our five free digits the first three lead from W₀ into W₀ (a free digit allows more than a marked one), the last two to the end. ∎

**Separation.** We need more: the marks of the six edges shall differ from each other and from a given list. The marks of (u,v) and (u′,v′) are those of the sums b and h. The other four, those of (x₁,c), (d,y₂), (x₂,c′), (d′,y₁), depend on the choice. Call three digits in a row, the last one marked, a *window,* and a window *good* (this depends on the digits of a, b, h there) if, from each state of W₀, each one of the following can be demanded at its marked digit, and one still ends in W₀:
  * one of the four marks differs from a given value here (4·3 demands);
  * two of the four marks differ here, except the pairs 1, 3 and 2, 4 (4 demands).

For the two pairs left out: x₂−x₁ = h−a, so if h−a (mod w) has the digit 1 at a marked place, x₁ and x₂ differ there (the carry adds 0 or 1). In the same way y₂−y₁ = b−a.

3. *There are good windows with the digits 1, 1, 1 for a* (454 of 729 for the digits of b and h).

So: **if a list of B marks is given, and there are at least 4B+12 good windows, h−a and b−a each have a digit 1 at a marked place, and the marks of b and h are different and not in the list, then in Lemma 10 all six marks can be made different from each other and from the list.** (One good window for each demand.)

## 3. Repairing the sums

*In the next lemma "random" is a way of counting: something that holds with probability > 0 exists. All numbers of changes are bounded by a number B₀ that does not depend on w; t → ∞.*

**Lemma 10′.** *In a base stage let a bounded number of edges with different marks be taken out, and others put in, so that the ends are as we want them. Let a₁, …, a_r be the sums that are now missing, b₁, …, b_r those that are there once too often, with*
  * *Σa_i = Σb_i, all a_i ∈ [q, 3q+w/18), all b_i ∈ [5w/9, 13w/9);*
  * *the marks of the b_i and of the edges taken out are all different.*

*If t is large enough (depending on r and the number of edges only; see the proof for "in general position"), further exchanges give all sums as wanted, with the ends unchanged.*

*Proof.* From each a_i go to b_i in at least two steps, each of size at most w/5, through random intermediate numbers. Steps "from f to f′", in all a bounded number; their total is 0. Put them into an order in which the partial sums of (f−f′) stay between −w/5 and w/5. Start with a random g₁ near w and use Lemma 10 for the steps one after the other, with a = f, g = g_i, b = f′, h = g_(i+1) = g_i+f−f′. Each exchange puts f and g_i in and takes f′ and g_(i+1) out. Intermediate numbers are taken out once and put in once, also g₂, g₃, …; and the last g is g₁, since the total is 0. So the sums change by Σ[a_i]−Σ[b_i].

*The edges that Lemma 10 takes out must be edges of the base stage that are still there:* their marks must all be different (Lemma 9). For the sums f′ and g_i this is a matter of the random numbers, for the rest see "Separation". *The list of marks to be avoided* contains from the start, for every use of Lemma 10, the marks of all b_i, of all intermediate numbers, of all g_i, of all edges taken out and of all edges to be protected (all these numbers are fixed before the first exchange); then it grows by the edges chosen. In each step two of the three numbers (a, b, h) are independent and uniform in all but the c highest digits (c is a fixed number, §4): one intermediate number and g₁. So for t → ∞ the number of good windows goes to infinity in probability if the third number has windows that allow it: *yes* if it is random itself, and *yes* if its digits are 1, 1, 1, … (item 3). The same for the digits 1 in h−a and b−a, and for the marks of f′, g_i, g_j being different.
*One thing to avoid:* g_i−g_j is the total of the steps between; if these were a complete set of steps from some a's to their b's, it would not be random. So between any two steps put small extra pairs: a step from a random e_i to a random e_i′ near it, and later the step back from e_i′ to e_i, and let these pairs overlap: open 1, step, open 2, close 1, step, open 3, close 2, … A run of steps between i and j, not the whole, then always contains one half of some pair or is a single step. ∎

*"In general position"* means in the uses below: each b_i, and each a_i except those of the form 3q+i, is uniform in its digits below the c highest ones, and so are the differences used for "different marks". The places of the nodes give this; see §4.

## 4. Clusters in two rows

**Lemma 11.** *Let F be a set of clusters with (1) that has a branch node; the sides (low, high) of their nodes are given up to exchanging both sides for all. If w = 3^(3t+5) is large enough, depending on F (t large against the number c = c(F) below), then after the fan, starting with its last row, there are three stages after which the row is in balance and has w strands, such that:* the pieces are one for each cluster D of F, containing D with every edge and with one strand for each long stretch, at the node where it leaves; *and arcs. No cycle.*

**The rows.** Row 0: the row before the last of the fan, y = 0, …, w−2, where y and w−2−y belong to one arc (W§2). Row 1: w numbers. Row 2: w+β numbers. Row 3: w numbers.

Let X be the nodes of F on one side, Y those on the other, X not empty and β := Σ_X(deg−2)+1 ≥ 0. *(Take any side that is not empty as X. If Σ_X(deg−2) ≤ −2, then by (1) Σ_Y(deg−2) ≥ 1: so Y is not empty, and we exchange the names.)* The fan starts on the side that puts row 1 on the side of X. We put X into row 1, Y into row 2, and all edges of the clusters between these two rows. Other nodes with special degrees, all of degree 2: T₁ (0 up, 2 down) and U₁ (2 up, 0 down) in row 1, T₂ and U₂ in row 2. For v let dD(v) be its degree inside its cluster and ext(v) the number of long stretches at v. Degrees:

| | up | down |
|---|---|---|
| v in X | 0 | deg(v), of these dD(v) edges of the cluster |
| v in Y | dD(v), all edges of the cluster | ext(v) |
| all others | 1 | 1 |

Numbers: |U₁| = |X|+|T₁|−1, and |T₂|−|U₂| = Σ_Y(dD−1). Then *stage 1* (rows 0–1) has w−1 edges, *stage 2* w+Σ_X(deg−1)+|T₁|−|U₁| = w+β edges, and *stage 3* w+β+Σ_Y(deg−2) = w edges.

**The sums that are needed:** q, …, 3q−1 in stage 1 (as in the fan); q, …, 3q+β in stage 2; q+β, …, 3q+β in stage 3. After that the next row is in balance: after stage 2, F has grown by 2w−1+β, … as in W§3.1 with b = β. The total of the sums is the total of the ends, so three equations are necessary, one for each stage. With the positions called by the names of the nodes they are

* (E1) Σ_X x + ΣT₁ − ΣU₁ = q,
* (E2) Σ_X(deg−1)x + ΣT₁ − ΣU₁ + Σ_Y(dD−1)y + ΣU₂ − ΣT₂ = βq,
* (E) Σ_X(deg−2)(x−q) + Σ_Y(deg−2)y + β(β−1)/2 = 0 (the total of all three; q enters through Σ_X(deg−2) = β−1).

*(With one branch node at x = q and its β leaves of the other side at 0, …, β−1, (E) holds: this is the row W§3.1.)*

**Places, as shares of w.** Up to small changes:
* y = 0.1 for all of Y. Exception: β = 1 and X without leaf (then all of X has degree 2, or X has Σ(deg−2) = 0 without leaves, the same thing): leaves of Y at 0.1·c/(1+c), c = Σ(deg−2) over the branch nodes of Y; c ≥ 1, so these are ≥ 0.05.
* β ≥ 2: x = 0.5+0.1β/(β−1) ≤ 0.7 for all of X. β = 1: x = 0.8, but the leaves of X, if there are l > 0 of them, at 0.8−0.1/l. β = 0: x = 0.8, but the leaves of X at 0.5+0.3c/(1+c), c as above for X.
* T₁ at 0.3, all U₁ at one place, which (E1) gives; it lies between 0.3 and 0.8. T₂ at 0.5+ρ and U₂ at 0.5−ρ; if |U₂| is large enough, (E2) gives a ρ with |ρ| < 0.09.

These satisfy (E1), (E2), (E) up to O(1/w). *(For (E): β ≥ 2: (β−1)·0.1β/(β−1) = 0.1β. β = 1 with leaves in X: 0.3·0+0.1 = 0.1·1. β = 1 without: 0.05-type leaves, c·0.1 = (1+c)·0.1c/(1+c). β = 0: Σ_Y(deg−2) = 0 and 0.3c = (1+c)·0.3c/(1+c).)* All cluster edges have x+y ≥ 0.6w−small > 5w/9 and < w.

Now let all positions vary at random in intervals of length 3^(k−c) around these places, and let three of them, one leaf ℓ of F, one of U₁, one of T₂, be computed from (E), (E1), (E2). In (E) a leaf has the coefficient −1, so this is possible in integers. **c depends on F only:** 3^(−c) times the sum of the absolute values of all coefficients in (E), (E1), (E2), after inserting the computed positions, is to be less than 1/1000. Then the computed positions stay near their places. *(A larger w does not help here: with c = 7 fixed, a branch node of degree 1000 moves the computed leaf out of the row in about a third of all choices. Found by both referees.)* We take |T₁| ≥ β+|X|+5 and |U₂| ≥ |Y|+β+(ends of long stretches)+5.

*General position.* A linear form in at most four of the positions whose coefficients are ±1 is uniform in the lower digits, unless it is, mod 3, a multiple of (E). For (E1) and (E2) contain more than four of the T and U. And (E) has at least three coefficients that are not 0 mod 3: at least two leaves; if exactly two, then one branch node, of degree 3; if more than two, the leaves. 

*Marks of sums.* At a marked digit y = x+1, so x+y−1 = 2x = −x (mod 3). **The mark of a sum s is minus the marked digits of s−q.** So a sum x+y and a base edge at x″ have the same mark only if x+y+x″ fits, with a plus sign; two sums are compared by their difference. The forms that must not be multiples of (E) mod 3:
  * *one position; difference or sum of two* (two edges; the numbers y of row 0 below): at most two coefficients. (E) has at least three.
  * *x+y+x″* (the sum of a cluster edge against an edge at a third position): three coefficients of the same sign. If (E) had exactly three coefficients that are not 0 mod 3, all equal: with two leaves there is one branch node of degree 3 and the signs are mixed; with three leaves there is one branch node of degree 4 (four coefficients) or two of degree 3 (five); with four or more leaves there are at least four. So no. If x″ = x it is 2x+y, two coefficients.
  * *(x+y)−(x′+y′)* for two cluster edges: with a common end it is a difference of two. Otherwise four coefficients, two of each sign. A cluster edge contains at most one leaf (two adjacent leaves would be the whole tree); all leaves would have to be among the four, so there would be two leaves and one branch node of degree 3: three coefficients, not four. So no.
  * *forms with a T or U in them:* sums u+θ(x′) of moved edges, against each other and against positions, also with two θ-values (left-over U₁ and T₂ in stage 2), and those like 2x⁺+x (a moved edge against an edge at one of its own ends). They contain at most four of the T and U and at least one, so they are not multiples of (E1), (E2), or of combinations with them, and (E) contains none. Every moved edge has an end that belongs to a T or U, except those moved to −1, …, −β and to q, where the form is 2p or 2t with p in U₂, t in T₁.

*(Referee S2 has compared all pairs of marks in 2,262 sets F by a program: no bad form.)*

**The three stages** are base stages with changes. We say "*move* a base edge from x to x⁺": take out (x, y), y = θ(x), and put in (x⁺, y). The directions of the five highest digits of y are free for each edge (Lemma 9), and can be chosen so that x⁺+y ∈ [5w/9, 13w/9) if x⁺ has share in [0.29, 0.81], or if x has share in [0.4, 0.6] and x⁺ in [0, 0.9] (item 4 of the program: 243 cases of highest digits). The same with the two rows exchanged.

*Stage 1.* Take out the base edge (q, w−1), sum 3q (mark 1, 1, …, 1; directions +1). Now q needs one edge, X and T₁ lose theirs, U₁ gets a second one. Move: from one of T₁ to q; from each x in X to one of U₁; from the other T₁ to the other U₁. The numbers fit.

*Stage 2.* Put in the cluster edges (x, y). Put in β edges from β of the T₁ to the new positions w, …, w+β−1 of row 2 (sums near 1.3w). Missing sums now: also 3q+1, …, 3q+β. Then: move base edges from x ∈ X with ext(x) = 0 to T₁; from U₁ to x ∈ X with ext(x) ≥ 2, ext(x)−1 times; from U₁ to the rest of T₁. In row 2: move from each y ∈ Y (its own base edge) to one of U₂, and from T₂ to the rest of U₂. Left over are δ of the U₁ and δ of the T₂, δ the number of cluster edges: at such a u take out the base edge (u, y₀) with y₀ of share in [0.1, 0.9], and move a base edge from the T₂ to y₀.

*Stage 3.* Call position p of row 2 now p−β; so −β, …, w−1. Move from β of the U₂ to −1, …, −β; from y ∈ Y with ext(y) = 0 to T₂; from U₂ to y ∈ Y with ext(y) ≥ 2, ext(y)−1 times; from the other U₂ to the other T₂.

In each stage all degrees are now as in the table. The sums of the edges taken out are missing, those of the edges put in are there too often; the totals agree by (E1), (E2), (E). Every one of these sums contains a random position, except the missing 3q+1, …, 3q+β; and these numbers are 1 1 … 1 in base 3 (3q+1 = (3^(k+1)−1)/2) up to the lowest digits. So Lemma 10′ applies, for all large t. In it, let the list of marks to be avoided also contain the marks used in the next paragraph.

**Pieces.** A cluster has no edges upwards except its own, so its piece goes on downwards only. From row 1 to row 3 two pieces can meet only in a U₂, and arcs of the fan only in a U₁ or U₂. The two upper neighbours of u ∈ U₁ in row 0 are θ₁(u) and the y of the moved edge, θ₁(x′). The two upper neighbours of a p ∈ U₂ in row 1 are θ₂^(−1)(p) and the x of the moved edge, θ₂^(−1)(p′). We forbid that the exchanges of Lemma 10′ touch these edges (their marks are on the list), and in stage 1 also the base edges at the upper neighbours of U₂. The upper neighbours of U₂ are random, so none of them is in X, T₁, U₁ or q; each of them goes on with one base edge to row 0. All the numbers y in row 0 found in this way are, two by two, in general position: so no two are equal or have y+y′ = w−2 (in general position the marked digits do not fit, whatever the carry, for large t). *So the nodes of U₁ and U₂ join strands of different arcs of the fan, all different, and nothing else.* No cycle closes, no two clusters meet. The T's begin new arcs. ∎

## 5. The rest is Theorem 8

*Proof of Theorem 9.* L ≥ 3 (paths: **Classical**). Follow W§10 with referee A2's words ([report](../../tools/meet/referee/weave_A2.md)). For a given κ there are only finitely many sets F of clusters; choose one c and one w = 3^(3t+5) ≥ 40m² for all of them (Lemma 11). Cut H. Build for each part an upper part: fan, the three stages of Lemma 11 for all its clusters at once, or the fan alone if F is one leaf; in the first part then the s rows W§3.3, with plain stages between. Turn the second one over. N modulo w fixes s < w, for all other numbers of edges are given.

*Sides.* Inside each part the sides of the clusters are right relative to each other. The second part has an odd number of nodes of odd degree (its degrees add up to twice its edges plus 1), so if all of it were on the wrong side, the number of high nodes of odd degree would have the wrong parity, against N (W§5). So each long stretch joins nodes on the right sides, and its length is right up to an even number.

*Lengths.* Give the strands at each cluster node v to the long stretches at v, one each. From here on a cluster plays the part of a special node: W§10, "Lengths", uses only that each long stretch has one strand at each of its ends, that H takes the rest, and that all else are arcs. All constants there (K of Lemma 2, the number of rows in the upper parts, the bound B for half of every error, distances 3K+2B) depend on w, m and κ. **Φ(κ)** is the bound K_L that comes out, with this w; it depends on L and κ. All long stretches are longer than Φ(κ). So the lengths can be made exact.

The short stretches lie inside the clusters and are right from the start. All places are used once: an α-labelling, as in W§6. ∎

*n_L is explicit in principle and enormous:* m+1 steps of Φ.

## 6. What was checked

* **Lemma 10:** [`weave_short_auto.py`](weave_short_auto.py), all four items, 1 second. This is the one place where the proof rests on a machine: a table with (72+72+8)·27 cells, the ends, and the windows. **Two separate programs agree:** referee S1's and this one (72, 72, 8 states; 18,864 cases; 454 windows). S1 also compared single digits with brute force. *By hand:* the first half of Lemma 10. *What became of the first version:* it followed sets of states and spoke of "54 smallest sets" and "43 windows". The program had counted the start state itself among the smallest sets, which the text did not say; so S1 could not find these numbers again. S1's argument is simpler and gives more room, and replaces it.
* **Lemma 11, the writer's program** [`weave_short.py`](weave_short.py), as in §4, with c chosen from F: random sets F (1 to 4 clusters of up to 9 nodes each, degrees up to 6). Numbers have k digits in base 3; only the changed edges are stored. The final check: each edge taken out belongs to the base stage; ends and sums change exactly as wanted; then the graph is followed from every special node through all three stages and the fan: degrees, no cycle, one cluster in each piece, the right number of strands. **k = 65: 150 of 150; k = 125: 60 of 60; one branch node of degree 100 and of degree 300, k = 95: right;** all at the first attempt. (With c = 7 in place of c(F), k = 32 gave 23 of 40: too few marked digits.)
* **Lemma 11, referee S1's own program:** 48 of 48 at k = 65, with up to 88 cluster nodes and short stretches of 19 to 21 edges; and a branch node of degree 1001, k = 95, both ways right. It contains the small pairs of Lemma 10′; the writer's does not.
* An earlier version with random directions and no marks, at w = 3^7: **Fails** to finish (first test). The marks are what made it work.
* Not programmed: a whole tree from beginning to end with Lemma 11 (w = 3^65 is too large to write out). The [picture](../../figures/weave_short.png) is a whole tree, made with rows of 5 and found by a small search, checked by itself.

## 7. Prior work

* **Kotzig 1973:** Remark 13 is the conjecture; Theorem 6 (one edge replaced by a long enough path) is the case of one long stretch, **Classical**. His Fig. 15 (2h+1 and 2h points, the middle one free, sums 0 to 4h−1) is a relative of two rows of our fan. The paper says nothing on "almost all trees"; the sentence in Gallian's survey is a loose reading.
* At most 4 leaves: graceful, all n: Huang, Kotzig, Rosa 1982 (**Classical**).
* Two web searches on 31 Dec 2026 for a proof of the conjecture, or for trees with a bounded number of leaves, did not find one. The claims for *all* large trees listed in [`LITERATURE.md`](../../LITERATURE.md) say "graceful" and are not checked; an α-labelling is more, and cannot exist for all large trees.

## 8. For reader B

1. The new text on general position (§4): signs, and whether the list of forms is complete.
2. c(F) in place of 7, everywhere.
3. Lemma 10 with single states: the five free digits at the end; a good window for each demand, one after the other.
4. Answered by referee S2: the exchanges in stage 2 do not touch protected edges; W§10 never uses that a special node is a single node; a part whose F is one leaf, and clusters with out(D) = 2, are right.
5. *Machine first, then by hand:* can the table of Lemma 10 be replaced by an argument? In W₂ each demand forbids one of three digits, but S1 found 64 of 216 cells in which only one digit leads on.

## 9. Next

L growing with n. Here n_L comes from applying Φ about 2L times, because of the scale argument in §1. With *all stretches long* much more is possible: [`SORTING.md`](SORTING.md) and [`SPREAD.md`](SPREAD.md) (unrefereed). To meet the [theorem on a vanishing share of leaves](VANISHING.md), short stretches would have to be handled many at a time.
