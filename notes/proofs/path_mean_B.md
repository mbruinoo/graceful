# On average the path gives the fewest different lengths, the star the most (reader B, 1 January 2027 UTC)

**Status (helm, 1 Jan 2027): Proved**: Theorems A, B and C. By hand; reader B's own check passes. §6 is new since [referee A](../../tools/meet/referee/path_mean_A.md) and passed [a fresh reader](../../tools/meet/referee/path_mean_sec6.md). All readers are AI models.

Put the numbers 0, …, n−1 on the nodes of a tree at random, each once. An edge has *length* |difference of its two numbers|. A *shift* takes two nodes x, y joined by a path Q whose inner nodes have degree 2, each of x, y with further neighbours, and moves everything that hangs at y (outside Q) to x.

> **Theorem A.** For n ≥ 4 every shift strictly raises the average number of different edge lengths. So the average is smallest on the path and on no other tree, and largest on the star and on no other tree.
>
> **Theorem B.** Let d = 1 or d ≥ n/4. No shift raises the chance that no edge has length d. So for these d the path has the highest chance of missing d, and the star the lowest.
>
> **Theorem C.** For n ≥ 4 the number of numberings in which both lengths n−1 and n−2 occur is smallest on the path and on no other tree.

![one step of the argument on a real pair of trees with 9 nodes, and the chance of missing each length on 12 nodes](../../figures/path_mean.png)

**Method.** The shift and the order of trees it gives, with the path lowest and the star highest, are Csikvári's (*generalized tree shift*, *On a poset of trees*, 2010; not read by us). Numberings are compared by reversing a stretch of places.

**Prior work.** For d ≥ n/2 the chance of missing d is the number of (n−d)-edge matchings in the complement of the tree, divided by that number in the complete graph. Wu, Yan and Zhang ([arXiv:1411.7458](https://arxiv.org/abs/1411.7458)) proved Theorem B in this range for Q a single edge (their Theorem 3.4, by their identity (19)) and for their leg moves (Theorems 3.1–3.3), hence also that the path is highest: **Classical**. Reid 1976 and Zhou 1988 ask for the most cycles in the complement of a tree, which is near d = 1; named, unread. Nothing was found on the average (referee A's search).

## Words

| word | plain meaning | example |
|---|---|---|
| strand | the places s, s+d, s+2d, … | n = 9, d = 2: 0 2 4 6 8 and 1 3 5 7 |
| beside | next to each other on a strand, so at distance d | 2 and 4 above |
| misses d | no edge has its two ends beside each other | path numbered 0 1 2 3 misses 2 and 3 |
| U, V | the neighbours of x outside Q; the neighbours of y outside Q. Both together: *bundle nodes* | path a x y b: U = {a}, V = {b} |
| fine | no edge outside {edges at x or y} has its ends beside each other | |
| P, R | the two places that hold x and y, without saying which holds which | |
| full | a place with a U-node on one side and a V-node on the other | strand … a x b …: the place of x |
| weight w | of the two ways to put x and y on P and R, how many keep the edges of Q from having length d: 0, 1 or 2 | |
| blocked | two strand ends about to come together are joined by an edge | |

## 1. What a shift changes

On one set of nodes take four trees: U at x and V at y; V at x and U at y; all at x; all at y. They share all edges inside the bundles and on Q. The first two are copies of T (turn Q round), the last two copies of the shifted tree T′.

Fix d. In a numbering let a_x = 1 if some node of U is beside x, else 0; likewise a_y, and b_x, b_y for V. Only numberings in which all shared edges miss d count for any of the four trees. Such a numbering counts

(1−a_x)(1−b_y) + (1−a_y)(1−b_x) − (1−a_x)(1−b_x) − (1−a_y)(1−b_y) = **f := −(a_x−a_y)(b_x−b_y)**

times for (copies of T) − (copies of T′). Write m_d(T) for the number of numberings of T that miss d. Then

> **2·(m_d(T) − m_d(T′)) = Σ f.** (0)

f does not change when x and y swap places. So let an *arrangement* be a choice of the two places P, R and of the places of all other nodes, and count it with its weight w: Σ f = Σ over fine arrangements of w·f. There is

* f = −1 (**minus**): one of P, R is full, the other has no bundle node beside it;
* f = +1 (**plus**): a U-node but no V-node beside one of them, a V-node but no U-node beside the other.

*The weight.* Let x′, y′ be the neighbours of x, y on Q. The edges of Q that do not touch x or y are in "fine". With N(P), N(R) the nodes beside P and R, x on P and y on R is allowed if x′ ∉ N(P) and y′ ∉ N(R); the other way round if y′ ∉ N(P) and x′ ∉ N(R). (If Q is one edge, x′ = y and y′ = x, and what matters is that P and R are not beside each other.)

## 2. Lengths d ≥ n/2: an exact formula

Put m = n−d and N = n−4. There are m strands of 2 places, all others have 1 place. No place is full, so there is no minus. In a plus, x has one u ∈ U beside it and y one v ∈ V, or x has v and y has u. Given u and v, that is 2 · 2m · 2(m−1) ways to place x, y, u, v. These four then have no other neighbours beside them, so what is left is that the forest T_uv := T without x, y, u, v misses the other m−2 strands of 2 places. Let A(T_uv, k) be the chance that a random placement of T_uv on its N places has no edge on k given disjoint pairs of places. By (0),

> **m_d(T) − m_d(T′) = 4m(m−1)·N!·Σ_{u∈U, v∈V} A(T_uv, m−2) ≥ 0.** (1)

## 3. The step

From now on d < n/2, so every strand has at least 2 places. Take a minus arrangement with P full. Let S be the set of nodes beside R; none is a bundle node. P and R are not beside each other, since P has a bundle node on both sides.

**Same strand.** The stretch strictly between P and R starts, at P, with a bundle node and ends, at R, with a node of S; so it has at least 2 places. Reverse it. Inside, the same pairs are beside each other. P now has a node of S in place of one of its bundle nodes, and R has that bundle node: a plus.

**Different strands.** Let X be one of the two sides of P (the places from P outwards to the end of its strand) and Y a non-empty side of R. Write the nodes of X outwards and then those of Y inwards in one row, and put them back in reversed order. All pairs that are beside each other now were so before, except possibly one: the two far end nodes of X and Y. Call (X, Y) *blocked* if these two are joined by an edge. If not blocked, the new arrangement is fine, P has got a node of S, R has got a bundle node, and P keeps its other bundle node: a plus.

**The weight does not drop.** N(P) had no node of Q and N(R) ∩ Q ⊆ S. So before the step w = [x′ ∉ S] + [y′ ∉ S]. After it S is spread over P and R, each node of S beside one of them.
* S contains neither x′ nor y′: w = 2 before and after.
* S contains exactly one of them and x′ ≠ y′: w = 1 before. Say x′ ∈ S. It is now beside P or R, and putting x on the other of the two places is allowed: w ≥ 1 after.
* Otherwise w = 0 before.

(Q one edge: w = 2 before and after, as P and R are still not beside each other.)

**How often a plus is reached.** The step keeps P and R, and done twice with the same X, Y it gives back the start. Given a plus that was reached, and given which of the two places was full before, the move is determined: on different strands X is the side of the full place without a bundle node and Y is the side of R with one; on the same strand it is the stretch between. So the plus arrangements reached fall into three **disjoint** classes, according to P and R:

| class | pairs (X, Y) per minus | each plus reached at most | 
|---|---|---|
| same strand | 1, never blocked | once |
| different strands, R at a strand end | 2 | once (only P can have been full) |
| different strands, both inside | 4 | twice |

(On the same strand the move is the same stretch whichever place was full, so once.) Let v be the number of unblocked pairs (X, Y) of a minus. Summing weights, class by class:

> (weight of all plus reached) − (weight of all minus) ≥ 0, resp. ≥ Σ (v−1)·w, resp. ≥ Σ (v/2 − 1)·w, the sums over the minus arrangements. (2)

**When can there be a loss?** Let e₁, e₂ be the end nodes of the strand of P; they differ, as P is inside. The blocked pairs are edges between {e₁, e₂} and the far end nodes of the non-empty sides of R.
* R at an end: a loss, of 1·w, only if v = 0: the one far end f is joined to e₁ and e₂.
* R inside, far ends f₁ ≠ f₂: four blocked pairs would be a cycle, so v ≥ 1, and a loss, of ½·w, only if v = 1. Three of the four pairs are then edges, so f₁ or f₂ is joined to both e₁ and e₂.

> **(3) A loss needs a far end f of the strand of R that is joined to both ends e₁, e₂ of the strand of P.**

No node in (3) is x or y. If the strand of P has 3 places, then e₁, e₂ are its U-node and its V-node, and the path e₁ f e₂ would join them in T without x and y. They lie in different bundles, so this is impossible. **Hence no loss for d ≥ n/3 (strands of at most 3 places), and none for d = 1 (one strand).** With §2 this is Theorem B except for n/4 ≤ d < n/3, which is §6.

## 4. Theorem A

Let 2 ≤ d < n/3; then n ≥ 7, N = n−4 ≥ 3, and every strand has at least 3 places.

**The loss at d.** A minus with P full has exactly one U-node u and one V-node v beside P. Fix u, v and the places of P, R, u, v, with R on another strand than P. The other N nodes are in random order on the other N places. Count in numberings, so fix also which of x, y is on P: by (3) a numbering loses 1 (R at an end) or ½ (R inside), or nothing. *Claim: the expected loss is at most 1/N.*

It is enough that a given far end f is joined to both e₁ and e₂ with chance at most 1/N: for R at an end there is one f and the loss is 1, for R inside there are two and the loss is ½. Now f is one of the N random nodes, since u and v are on the strand of P.
* *e₁, e₂ both random.* In a forest two nodes have at most one common neighbour, and at most C(N,2) − (N−1) = C(N−1, 2) pairs have one: in a tree N−1 pairs are joined and so have none, and adding edges to a forest loses no such pair. So at most (N−1)(N−2) of the N(N−1)(N−2) ordered triples (e₁, e₂, f) are good: chance ≤ 1/N.
* *One is u or v, say e₁ = u, and e₂ is random.* Given e₂, at most one f is good. And e₂ = z is good for some f only if z is at distance 2 from u; if there is such a z, the node between is not one. So at most N−1 of the N(N−1) pairs (e₂, f) are good: chance ≤ 1/N.
* *e₁, e₂ are u and v:* impossible, as in §3.

Now count places. Which of x, y is on the full place: 2. The full place: n−2d, all but the two ends of each strand. Which side u is on: 2. The other place, on another strand: at most n−3. Each time N! orders. With the factor ½ from (0):

> **m_d(T′) − m_d(T) ≤ |U||V|·N!·2(n−3)(n−2d)/N** for 2 ≤ d < n/3. (4)

Let D = ⌊(n−1)/3⌋ be the largest such d. Since Σ_{d=2}^{D} (n−2d) = (D−1)(n−D−2), D−1 ≤ N/3 and D ≥ (n−3)/3, all losses together are at most |U||V|·N! times

2(n−3)(D−1)(n−D−2)/N ≤ (2/3)(n−3)(n−D−2) ≤ **(2/9)(n−3)(2n−3)**.

**The gain at d ≥ n/2.** T_uv has at most N−1 edges, and each falls on one of k given disjoint pairs with chance 2k/(N(N−1)). So A(T_uv, k) ≥ 1 − 2k/N, which is ≥ 0 for 2k ≤ N. Let M = ⌊n/2⌋; then 2(M−2) ≤ N. With Σ m(m−1) = (M+1)M(M−1)/3 and Σ m(m−1)(m−2) = (M+1)M(M−1)(M−2)/4, formula (1) gives a total gain of at least |U||V|·N! times

Σ_{m=2}^{M} 4m(m−1)(1 − 2(m−2)/N) = (M+1)M(M−1)·(4/3 − 2(M−2)/N) ≥ (M+1)M(M−1)/3 ≥ **(n−3)(n²−1)/24**,

the last step by M ≥ (n−1)/2. For odd n, 2(M−2) < N and the first "≥" is strict; for even n, M > (n−1)/2 and the second is. So the gain is always strictly more than (n−3)(n²−1)/24.

**Comparison.** (n−3)(n²−1)/24 ≥ (2/9)(n−3)(2n−3) says 3n² − 32n + 45 ≥ 0, that is (3n−5)(n−9) ≥ 0: true for n ≥ 9. For n = 7, 8 only d = 2 occurs, where the loss factor in (4) is 2(n−3) = 8, 10, and (n−3)(n²−1)/24 = 8, 13⅛. So for every n ≥ 7 the gains are strictly larger than all losses. All other d (d = 1 and n/3 ≤ d < n/2) lose nothing by §3.

For n = 4, 5, 6 no d has 2 ≤ d < n/3, so nothing is lost, and the term m = 2 of (1) is positive (k = 0, so A = 1).

The average number of different lengths is n−1 minus the sum over d of the chance that d is missed. So every shift strictly raises it. ∎

## 5. From shifts to all trees

*Down to the path.* Let T be a tree that is not a path. Walk from a leaf ℓ to the first node x with at least 3 neighbours. Split the other branches at x (at least 2) into two non-empty bundles and hang one at ℓ instead. The shift along the path from x to ℓ leads from this new tree back to T, and the new tree has one leaf less. Repeating this ends at the path.

*Up to the star.* A tree that is not a star has two joined nodes that are not leaves. The shift along this edge makes one leaf more. Repeating this ends at the star.

So every other tree lies strictly above the path and strictly below the star. This completes Theorem A, and, once §6 is added, Theorem B. ∎

## 6. Strands of 4 places: Theorem B for n/4 ≤ d < n/3

Now all strands have 3 or 4 places. By §3 a loss needs P inside a strand of 4, R on another strand of b = 3 or 4 places. **For each such loss we name a plus that the step of §3 never reaches, with all nodes off these two strands left alone.** That pays for the loss.

*Names.* Read the strand of P so that it is **u P v e**, where u is the bundle node at the end and v the other one (either may be the U-node). By (3) some end f of the strand of R is joined to u and to e. Let C be the part of T without x and y that contains u; so u–f–e lies in C. C is a whole branch, so it contains no other bundle node and no node of Q; v is not in C. Write a ~ b for "joined". Nodes of C are never joined to v, and T has no cycle.

*R at an end.* The strand of R is R s f or R s t f. The loss is w.

*R inside.* One far end is f, and, three of the four pairs being edges, the other far end g has g ~ u or g ~ e. So g is in C. The strand of R is f R g or g R f; with 4 places f R t g or g R t f, t the other node beside R (or all this read from the other end) (a strand of 3 places with R in the middle is read in one fixed direction, say by increasing numbers). The loss is ½w. If b = 4, not both ends can be joined to both u and e, so f and g are told apart.

| case | when | new plus (strand of P, strand of R) | why it is fine | why the step never reaches it |
|---|---|---|---|---|
| E3.1 | R s f, s ≁ e | u P s e, R v f | v ∉ C | e ~ f |
| E3.2 | R s f, s ~ e | v P s f, R u e | s, f were beside; u, e both ~ f | f ~ e |
| E4.1 | R s t f, s ≁ e, v ≁ t | u P s e, R v t f | | e ~ f |
| E4.2 | R s t f, s ≁ e, v ~ t | v P s e, R u t f | t ∉ C | e ~ f |
| E4.3 | R s t f, s ~ e, t ≁ e, t ≁ u | v P s f, R u t e | s, f both ~ e | f ~ e |
| E4.4 | R s t f, s ~ e, t ~ u | u P s f, R v t e | t ∈ C; e, t ~ e would close a cycle | f ~ e |
| E4.5 | R s t f, s ~ e, t ~ e | e P v t, R u s f | s, t, f all ~ e; u ≁ s by u–f–e–s | e ~ f |
| I3.1 | g ~ u | P u e g, R v f | u, e both ~ f; e ≁ g by g–u–f–e | both at ends |
| I3.2 | g ~ e | P u g f, R v e | u ≁ g, g ≁ f by u–f–e–g | both at ends |
| I4.1 | g ~ u, t ≁ f | P u e g, R v f t | as I3.1 | both at ends |
| I4.2 | g ~ u, t ~ f | P u e t, R v g f | e, t both ~ f; g, f both ~ u | both at ends |
| I4.3 | g ~ e, t ≁ e | P u g f, R v e t | as I3.2 | both at ends |
| I4.4 | g ~ e, t ~ e | e P v f, R u g t | g, t both ~ e; u ≁ g | e ~ t |

(Two nodes with a common neighbour are not joined. In E4 the pair t, f was beside before. If the strand of R was read from its other end, the new one is read so too; the same for the strand of P.)

**Each is a plus.** One of u, v is beside P, the other beside R, and no second bundle node is beside either: the remaining neighbours of P and R are s (not a bundle node, as the start was a minus) or e (in C).

**Never reached by the step.** With P and R both at strand ends neither place could have been full. In the other cases only P can have been full, and the move would use the side of P without a bundle node and the whole strand of R. Their far ends are joined (last column), so the pair is blocked.

**Weight.** In E3.1 to E4.4 the only node of S was s, and now s is beside P: the weight does not drop, by §3. In the other cases no node of Q is beside P or R (e ∈ C), and the weight is 2, as large as it can be.

**No plus is used too often.** One case and one new plus give back all letters, so an E case is the only user of its plus (loss w, weight at least w). An I case has two starts, f and g exchanged (loss ½w ≤ 1 each, weight 2). It remains to see that two cases never give the same plus. Suppose they do, for the same nodes and the same tree.
* *Which strand held the full place?* With b = 3, the one of 4 places. With b = 4, the one where P is now inside, or if both are at ends (I4.1–3): the bundle node in that strand lies in a branch C with f, e and g too. If either strand would do, there would be two such branches, 8 different nodes, but the strands hold only 6.
* *New plus α P a b, R β c (d)*, α and β the bundle nodes. The cases force these edges: E3.1 α–c–b; E3.2 β–b–c–a. E4.1 α–d–b; E4.2 β–d–b and α–c; E4.3 β–b–d–a; E4.4 α–b–d–a and α–c. Any two of the same b together join α to β without x, y, or close a cycle (4.1 with 4.4: α d b; 4.2 with 4.3: β d b; all others join α to β).
* *New plus a P α b, R β c d* (bundle node on the inner side of P, so none of the above): E4.5 has β–d and a ~ b, c, d; I4.4 has β–b and a ~ b, c, d. Together the cycle β d a b.
* *New plus P α a b, R β c (d)*: I3.1 α–b, α–c–a; I3.2 α–b–c–a: cycle α b c. I4.1 α–b, α–c–a; I4.2 α–c, α–d–a, d–b; I4.3 α–b–c–a. 1 with 2: cycle α c a d; 1 with 3: α b c; 2 with 3: α c b d.

So for every d ≥ n/4 the weight of plus is at least that of minus, and Σ f ≥ 0. ∎

## 7. Theorem C

Length n−1 occurs exactly when 0 and n−1 are on joined nodes. Then n−2 occurs when 0 is joined to n−2 or n−1 to 1. Numberings with the first: choose the node of 0 and, in order, two neighbours: (n−3)!·Σ deg(deg−1). The same for the second. Both at once: n−2, 0, n−1, 1 along a path of 4 nodes (four different numbers as n ≥ 4), 2p·(n−4)! ways, p the number of paths of 4 nodes. So the number is

L₂ = 2(n−3)!·Σ deg(deg−1) − 2(n−4)!·p.

Put S = Σ (deg−1)(deg−2). As Σ(deg−1) = n−2, Σ deg(deg−1) = S + 2(n−2). The path has S = 0 and p = n−3. So another tree has strictly larger L₂ exactly when p < (n−3)(1+S). Let its largest degree be k+1 ≥ 3; then S ≥ k(k−1). Hang it from a node r that is not a leaf. Then p = Σ over edges (deg−1 of the upper end)(number of children of the lower end) ≤ k·(n−1−deg r) ≤ k(n−3), and k < 1 + k(k−1) since (k−1)² > 0. ∎

## 8. Worked example: n = 4

The path a–x–y–b (Q one edge, U = {a}, V = {b}) is shifted to the star with centre x.

| lengths that occur | path, numbers read along it; each also backwards | numberings |
|---|---|---|
| 1 | 0123 | 2 |
| 1, 2 | 0132, 0213, 0231, 1023, 2013 | 10 |
| 1, 3 | 0321, 1032, 2103 | 6 |
| 2, 3 | 1302 | 2 |
| 1, 2, 3 | 0312, 1203 | 4 |

Average (2·1 + 18·2 + 4·3)/24 = 50/24 = **25/12**. Star: centre 0 or 3 gives 1, 2, 3 (12 numberings), centre 1 or 2 gives 1, 2 (12 numberings): average **5/2**.

| d | path misses d | star misses d | by the formulas |
|---|---|---|---|
| 1 | 2 | 0 | Σ f = 4: the fine plus arrangements are "P a b R" and its mirror image, each of weight 2; no minus |
| 2 | 8 | 0 | (1) with m = 2: 4·2·1 = 8 |
| 3 | 12 | 12 | (1) with m = 1: 0 |

Together 10 of 24, and 25/12 + 10/24 = 5/2. Theorem C: both of 3 and 2 occur 6 times on the path, 12 times on the star.

## 9. What is open, and a lead

Theorem B for 2 ≤ d < n/4 is open (**Observation**: all shifts on 4 to 14 nodes, [referee A](../../tools/meet/referee/path_mean_A.md)). §6 suggests that only two strands matter at a time:

> **Two-strand inequality (Conjecture).** Let P lie on a strand of a places and R on one of b places, a, b ≥ 3, and fix the m = a+b−2 other nodes on them. Over all orders of these nodes and all places of P and R, the weight of plus is at least that of minus.

For all a, b it would give Theorem B for every d (for d < n/3 all strands have at least 3 places). §3 and §6 prove it for a, b ≤ 4. With a strand of 2 places it **Fails**: smallest found (a, b) = (5, 2), ratio 3/4; strands of 5 and 2 never occur together for one d. One program finds it right for (5, 4) and (5, 5) as well, for every forest and every position of the bundle and Q-nodes in it. So **B holds also for n/5 ≤ d < n/4, by computation: one program so far**, and not part of Theorem B above. In the five cases (3,3), (4,3), (4,4), (5,4), (5,5) the least ratio plus : minus is exactly 2m/(m+2), that is 4/3, 10/7, 3/2, 14/9, 8/5. It is reached when one bundle node is joined to all other nodes but the second bundle node. The ratio grows with m: a proof for all lengths has room.

## 10. Check, and what was changed

**Own check passes:** [`check_path_mean_B/run.sh`](check_path_mean_B/run.sh), about 10 seconds (with the argument `five`, for (5,5), under 2 minutes). The theorems rest on none of it.
* A, B and (1), exactly, for every shift on 4 to 8 nodes.
* The step of §3 on every minus arrangement for every shift on 6 and 7 nodes: fine, weight, number of times reached, (3), and (4).
* §6 on every typed forest for strands of 4 and 3 (147 forests) and of 4 and 4 (510): each new plus is fine, of enough weight, not reached by the step, not overused. Spoiling an entry of the table makes the check fail.
* The comparison in §4 for n = 7 to 399; C and its formula for all trees on 4 to 8 nodes; the example.

**Changed or added since referee A.**
1. Referee A's repairs are in: weights in (2), disjoint classes, units in (4), credit.
2. **Shorter loss estimate.** Only (3) is used, so the count of paths of 4 nodes and the separate treatment of ends are gone. One comparison, (3n−5)(n−9) ≥ 0, replaces the table for n = 7, 8, 9, 11.
3. **New: §6**, Theorem B from n/3 down to n/4, by hand. A [fresh reader](../../tools/meet/referee/path_mean_sec6.md) passed it; Theorem A does not use it.
4. New: the two-strand inequality (§9).

**Literature opened for this page:** Wu, Yan, Zhang, arXiv:1411.7458: read, introduction to Theorem 3.4 with its proof (pages 1–8); the rest skimmed for statements. Csikvári, Reid, Zhou: not opened.
