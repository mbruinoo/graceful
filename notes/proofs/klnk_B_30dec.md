# Order k·ln k: a smallest tree that is not cordial (reader B, 30 Dec 2026)

Let A be an abelian group with k ≥ 2 elements. Put

**L = ln(32k⁴),  W = ⌈4·10⁵·L⌉.**

A tree is **good** if it is A-cordial (for A = Z_k also: k-gracious; each statement below holds for either property).

**Theorem 3.** Let t_r be the number of leaves at the inner node r. If **Σ_r min(t_r, k) ≥ 5Wk**, the tree is good.

**Corollary 1.** Every tree with at most k leaves at each node and at least 6Wk nodes is good.

**Corollary 2.** **A smallest tree that is not good has fewer than 6Wk nodes.** So for each A, "every tree is good" is decided by the trees with fewer than 6Wk nodes.

**The order of 6Wk is k·ln k, the same for every abelian group of order k.** Before, the repository had k²·ln k for a smallest tree that is not good.

(This uses the Theorem 1 with no term for the number g of cyclic factors. With [`smaller_B`](smaller_B_30dec.md)'s Theorem 1, whose W is max(4·10⁵L, 400g·ln(16gk⁴)), everything below holds word for word with that W, but over all groups the order is then only k·ln² k, as g can be log₂ k.)

**What is not claimed.**
* **Not** that every tree with at least 6Wk nodes is good. A tree with huge bunches of leaves on few nodes is not covered (section 4). "All trees from about k² ln k nodes on" stays as in Theorem 2 of the draft cited below.
* **Not** a gain at small k. The constants are large. 6Wk is below Theorem 2's (Wk + 4)k from k = 6 on, but [`alltrees_B`](alltrees_B_30dec.md)'s (2k + 2)K edges is smaller still, for cyclic A, up to k = 39. **For cyclic A, 6Wk is the smallest of the three from k = 40** (checked for k < 20000; [`sizes.py`](check_klnk_B/sizes.py)). For k ≤ 5 the new case of Theorem 3 (fewer than Wk inner nodes) is empty.
* Nothing about graceful labellings, which need k above the size of the tree.

| k (cyclic) | 8 | 16 | 40 | 100 | 1000 | 10000 |
|---|---|---|---|---|---|---|
| **6Wk** | 2.3·10⁸ | 5.6·10⁸ | 1.7·10⁹ | 5.3·10⁹ | 7.5·10¹⁰ | 9.7·10¹¹ |
| (Wk + 4)k | 3.0·10⁸ | 1.5·10⁹ | 1.1·10¹⁰ | 8.8·10¹⁰ | 1.2·10¹³ | 1.6·10¹⁵ |
| (2k + 2)K | 5.5·10⁷ | 2.5·10⁸ | 1.8·10⁹ | 1.3·10¹⁰ | 9.2·10¹² | 1.2·10¹⁶ |

**What it rests on.** Theorem 1 as in [§§2–4 of the cordial draft](../../paper/cordial/draft.md) (the gadget section 4; [referee A](../../tools/meet/referee/section4_gadget_A.md), [second reader B](../../tools/meet/referee/section4_gadget_B.md); README 46.0, Proved): every tree with at least Wk inner nodes is good. Classical: Hall (Proc. AMS 3 (1952) 584), Erdős–Ginzburg–Ziv, Bernstein's and Hoeffding's inequalities, the expander mixing lemma.

**Method and prior work.** The frame (a random numbering of most of the tree, the excess placed on leaves, blocks of k for the rest) is that of [`smaller_B`](smaller_B_30dec.md). New here is the way the excess is placed: pairs are built by augmenting paths in a Cayley graph whose connection set, the patterns of the random numbering, expands (as random Cayley graphs do: Alon and Roichman). Putting k leaves back on a good tree is Hovey's leaf step. A finite check of order k was already known to **suffice** for sums mod k: if all trees and rooted forests with k nodes are k-cordial then all trees are (Hovey 1991, as quoted in [Driscoll, Krop and Nguyen](https://arxiv.org/abs/1604.02105), Theorem 2.9). That is far smaller than 6Wk, but it is a sufficient test only; it does not say that a smallest tree that fails is small. The other regime, many labels for trees of bounded degree, is [Müyesser and Pokrovskiy](https://arxiv.org/abs/2509.05280). A bound of order k·ln k on a smallest counterexample was not found in what we have read ([`LITERATURE.md`](../../LITERATURE.md); Hovey 1991 itself is unread).

First version: [`KLNK.md`](../../src/alltrees/KLNK.md); referee A: [`klnk_A.md`](../../tools/meet/referee/klnk_A.md).

![a stuck choice of leaf numbers in Z7, and the same after swapping along an augmenting path](../../figures/klnk_B.png)

*The one new move: when the last number and value do not fit any free leaf, re-pair along a chain* ([script](../../src/figs/klnk_B.py)).

## Words
| word | meaning | example |
|---|---|---|
| value | what an edge gets: sum, or (differences) top minus bottom in a two-colouring | |
| inner node | a node that is not a leaf | a path of 5 nodes has 3 |
| bearer | an inner node with a leaf | |
| pattern z | a free leaf numbered y beside z makes the value y − z (sums: z is minus the neighbour's number) | picture: patterns 1, 2, 2 |
| capped weight w_r | min(t_r, k) | k = 8: a node with 3 leaves weighs 3, with 100 leaves 8 |
| excess a, b | how often each number, each value is still wanted beyond a flat part left to blocks | picture: numbers 4, 5; values 3, 2 |
| open pattern | one with room for λ more leaves | |
| augmenting path | a chain that places one more number and value by re-pairing earlier ones | 5 → 3 → 4 → 2 |

## 0. The attack
Done before writing the clean text. **No break found.** Two things in the first version needed more than a wording repair and are marked *supplied*.

| tried | outcome |
|---|---|
| The lemma's two growth claims, from the mixing inequality | Right. Also tested on random and interval sets (section 6). |
| Path length against the slack λ: both searches, the meeting point, a walk that repeats itself | At most 2⌈log₅(Mk)⌉ joins, inside λ. A walk shortens to a path without adding joins. |
| Can a pattern be over-used by one path? A closed pattern of small capacity c(z) < λ? | A join is used only while its pattern is open, and one path adds at most λ. Closed patterns carry at most Q/100 of the weight. |
| λ ≤ Δ, needed for supply | Asserted only. *Supplied* (section 2). |
| Differences: can a set-aside bottom leaf sit on a bearer of S? even k? | No: the leaves of one colour of bearers all have the other colour. Parity of k plays no part. |
| Are (C1), (C2) really without constant term, so that they hold with probability 1/k²? | Yes: σ(N\*) = σ(M\*), and β copies of the group's sum cancel. |
| "O(k ln k)" for every group (referee A's repair 1) | Right for the first version's W. Sections 2 and 3 use only W ≥ 4·10⁵L, so with the g-free Theorem 1 it holds for every group. |
| "The gain starts at k = 6" (referee A) | Only against (Wk + 4)k. *Supplied:* against all our sizes, k = 40. |
| One node holding almost all leaves | Not covered. Its pattern is a single one, and its weight is capped at k. |

## 1. The matching lemma
Let G be an abelian group of k elements. Given: integers M ≥ 1; demands a_y (for numbers y) and b_l (for values l), all in [M, 2M], with Σa = Σb = d; for each pattern z a weight w(z) ≥ 0 and an integer capacity c(z) ≥ w(z). Let Q = Σw(z) and **λ = 2⌈log₅(Mk)⌉ + 4**. Suppose
1. **spread:** |Σ_z w(z)χ(z)| ≤ Q/100 for every character χ ≠ 1 of G;
2. **supply:** Q ≥ 100·(d + λk).

**Then there are d pairs (y, l) using each y exactly a_y times and each l exactly b_l times, with y − l = z at most c(z) times for each z** (none where c(z) = 0).

*Proof.* Think of a_y copies of each y and b_l copies of each l. We keep a set P of disjoint pairs of copies that respects the capacities, and show that it can be enlarged while |P| < d.

**Open patterns.** Call z open if w(z) > 0 and P uses it at most c(z) − λ times. A pattern that is not open has w(z) = 0 or c(z) < (its use) + λ; so the weight of these is at most (|P| + λk) ≤ d + λk ≤ Q/100. Let ν be w restricted to open patterns and scaled to total 1. Then |ν̂(χ)| ≤ (Q/100 + Q/100)/(99Q/100) ≤ 1/40 =: θ.

**Mixing.** The k × k matrix ν(y − l) has all row and column sums 1 and its other singular values are the |ν̂(χ)|. Hence for any sets S, U ⊆ G: |Σ_{y∈S, l∈U} ν(y − l) − |S||U|/k| ≤ θ·√(|S||U|).

**Search.** Join a y-copy to an l-copy if y − l is open. There are free copies y₀ and l₀. Let A₀ = {y₀}. If the set N(A_j) of l-copies joined to A_j contains a free one, stop: there is a path. Otherwise all of N(A_j) is paired; let A_{j+1} = {y₀} ∪ (partners of N(A_j)). Then A_j ⊆ A_{j+1} and |A_{j+1}| = |N(A_j)| + 1.
Let S ⊆ G be the elements occurring in A_j, and T = S − supp ν those they reach; N(A_j) is all copies of elements of T. Note |A_j| ≤ 2M|S|.
* **|S| ≤ k/100.** All the ν-mass from S lands in T, so |S| ≤ |S||T|/k + θ√(|S||T|). If |T| < 10|S| the right side is below (0.1 + 0.08)|S|. So |T| ≥ 10|S|, and |N(A_j)| ≥ M|T| ≥ 10M|S| ≥ 5|A_j|.
* **|S| > k/100.** With U = G − T no mass lies between S and U, so |U| ≤ θ²k²/|S| ≤ k/16. So |N(A_j)| ≥ d − 2M|U| ≥ d − Mk/8 ≥ 7d/8, as d ≥ Mk.

While |S| ≤ k/100 we have |A_j| ≥ 5^j and |A_j| ≤ Mk/50. So some J ≤ ⌈log₅(Mk)⌉ − 2 (or J = 0) has |N(A_J)| > d/2, unless a free l-copy was met first. A free l-copy is reached with at most J + 1 joins.

**Two searches.** Do the same from l₀ backwards: B₀ = {l₀}, N(B_j) the y-copies joined to B_j, B_{j+1} = {l₀} ∪ partners(N(B_j)). Either a free y-copy is met (a path, as above) or some K with the same bound has |N(B_K)| > d/2, all paired. Then B_{K+1} has more than d/2 l-copies, and so meets N(A_J) in some l\*. Going y₀ → … → l\* by the first search and l\* → … → l₀ by the second gives a walk that alternates *join* (y to l) and *pair* (l to its partner). It uses at most (J + 1) + (K + 1) joins. Each of J, K is 0 or at most ⌈log₅(Mk)⌉ − 2, so this is at most λ.

**Augment.** A directed walk from y₀ to l₀ contains a simple directed path, with no more joins. Make its joins into pairs and drop the pairs it passed through. P has one more pair; the pairs are still disjoint; every copy used before is still used. A pattern gains at most λ, only if it was open, so it stays within c(z). ∎

## 2. Proof of Theorem 3
Let i be the number of inner nodes and R the tree they form. If i ≥ Wk, this is Theorem 1. Let i < Wk. Colour the tree in two colours.

**Colours.** *Differences* (A = Z_k): of the two colour classes of bearers let S be the one with the larger Σ min(t_r, k), and call **top** the colour of the leaves at S. The top leaves are exactly the leaves at S. *Sums:* S is all bearers and every leaf counts as top. In both cases **Q := Σ_{r∈S} min(t_r, k) ≥ 5Wk/2.**

**Numbering.** Let E be a set of bottom leaves of size (number of bottom leaves mod k); for sums E is empty. Number R ∪ E independently and uniformly. All other leaves are **free**. The free bottom leaves, βk of them, will be cut into β blocks, each getting every number once and every value once.

**Counts.** Let n be the number of nodes, m = n − 1, and N\*, M\* the node and value counts aimed at. Sums: N\*_a is n/k rounded up or down, with total n and N\*₀ rounded up. Differences: the counts of 0, …, m mod k. In both, M\* is N\* with 1 taken off at 0; so N\*_a, M\*_a are within 1 of n/k, m/k and σ(N\*) = σ(M\*), where σ(N) = Σ_a N_a·a. Let ν, μ be the counts on R ∪ E and N = N\* − ν − β, M = M\* − μ − β, entrywise. Both add to q, the number of free top leaves; q ≥ Q.

**Two conditions.** (C1) the patterns of the free bottom leaves add to 0. (C2) the patterns of the top leaves add to σ(N) − σ(M) = σ(μ) − σ(ν). Both are linear in the numbers on R ∪ E with no constant term, so **they hold together with probability at least 1/k².**

**Flatness.** R ∪ E is a tree with at most (W + 1)k nodes, so node numbers and edge values on it are each independent and uniform. Each ν_a, μ_a has variance at most W + 1. Let Δ = ⌈√(3(W+1)L)⌉. By Bernstein, all N_a and M_a are within Δ + 2 of q/k except with probability at most 4k·e^{−L} = 1/(8k³).

**Spread.** For r ∈ S the z_r = ±x(r) are independent and uniform; w_r = min(t_r, k), so Σw_r = Q and Σw_r² ≤ kQ. Fix χ ≠ 1. If |Σ_r w_r χ(z_r)| ≥ Q/100 then the real or the imaginary part is at least Q/(100√2); each is a sum of independent terms of mean 0 and size at most w_r. By Hoeffding the probability is at most 4·exp(−Q/(40000k)) ≤ 4e^{−12L}, as Q ≥ 5Wk/2 and W ≥ 4·10⁵L.

4k·e^{−L} + 4k·e^{−12L} < 1/k². **So some numbering has (C1), (C2), flat counts and spread patterns.** Fix it.

**The excess.** M₀ = 4(Δ + 2), s = (least of all N_a, M_a) − M₀, a = N − s, b = M − s. Each a_y, b_l lies in [M₀, M₀ + 2Δ + 4] ⊆ [M₀, 2M₀]; Σa = Σb = q − ks =: d; and s > 0, as q/k ≥ 5W/2 is larger than 5(Δ + 2).

**Supply.** Set w(z) = Σ_{r∈S, z_r=z} w_r and c(z) = number of leaves at S with pattern z, so c ≥ w and Σw = Q. Two facts:
* **Δ + 2 ≤ W/360:** Δ ≤ √(3(W+1)L) + 1 and L ≤ W/(4·10⁵), so Δ + 2 ≤ 0.00274(W + 1) + 3 ≤ W/360 (W > 2·10⁶).
* **λ ≤ Δ:** λ ≤ 2 log₅(M₀k) + 6 = 2 log₅(4Δ + 8) + 2 log₅ k + 6. Here Δ ≥ √(3WL) > 1000·L. So 2 log₅(4Δ + 8) ≤ Δ/2, and 2 log₅ k + 6 ≤ 0.32L + 6 ≤ Δ/2.

Now d ≤ 2M₀k = 8(Δ + 2)k, so 100(d + λk) ≤ 900(Δ + 2)k ≤ 5Wk/2 ≤ Q.

**Finish.** The lemma gives d pairs. Give each pair (y, l) its own leaf at S with pattern y − l and number it y: its value is l. The top leaves left number q − d = ks. Their patterns add to (all top patterns) − σ(a) + σ(b) = (all top patterns) − σ(N) + σ(M) = 0, by (C2) (the term s·Σ_{g∈A} g cancels). By Erdős–Ginzburg–Ziv they can be cut into s blocks of k with pattern sum 0 (take one out while at least 2k − 1 remain; the last k then add to 0 too). By Hall each block can be numbered with every element once and every value once; for a bottom block the value is −(y − z), still each element once. So can the free bottom leaves, by (C1). Node counts are now ν + β + s + a = N\*, value counts μ + β + s + b = M\*. ∎

## 3. The corollaries
**Put k leaves back.** Let T have k leaves at a node v and let T′ be T without them. If T′ is good, so is T: give the k leaves every element once. Every node count goes up by 1, and the k new values are x(v) + y or ±(y − x(v)) with y running through A, so every value count goes up by 1. ∎

**Corollary 1.** With at most k leaves at each node, Σ min(t_r, k) is the number of leaves. If there are at least Wk inner nodes, use Theorem 1. If not, a tree with at least 6Wk nodes has more than 5Wk leaves: Theorem 3. ∎

**Corollary 2.** A smallest tree that is not good has, by the leaf step, at most k − 1 leaves at each node. By Corollary 1 it has fewer than 6Wk nodes. ∎

## 4. What is left
A tree with at least 6Wk nodes that this file does not show to be good has fewer than Wk inner nodes, fewer than 5W nodes with k or more leaves, and large bunches on some of them. Taking leaves off k at a time from such bunches reaches a tree that the leaf step would lift back, but it has fewer than 6Wk nodes, so only the finite check is missing. The lemma cannot do it directly: **a node with a huge bunch offers one pattern**, and its weight is capped at k, so supply fails when too few other nodes carry leaves. No such tree is known to be bad.

## 5. By hand and by machine
The proof of Theorem 3 and its corollaries is by hand, for every k and A. **No computation is used**, and Theorem 1 is by hand too. Only the remark that 6Wk is the smallest of the three sizes from k = 40 to 20000 is machine-checked arithmetic.

## 6. Check
`sh notes/proofs/check_klnk_B/run.sh` (about three minutes, one thread, under 2 GB; g++ and python3) prints ALL PASSED. The programs are my own, written without reading the writer's or the referee's.

| program | what it does | result |
|---|---|---|
| [`whole.cpp`](check_klnk_B/whole.cpp) | section 2 on whole trees: numbering, the lemma's search, blocks, Hall; every node and value recounted from the definition | **11 trees at the theorem's size** (k = 6 to 16, sums and differences, one group Z₂³; 1.5·10⁸ to 5·10⁸ nodes), with flatness, spread, supply, λ ≤ Δ all asserted; 5 trees at 1/100 of it, groups up to 27 elements |
| [`lemma.cpp`](check_klnk_B/lemma.cpp) | the lemma alone at its own constants, k = 65536 (Z₂¹⁶), 100003, 1000003; spread computed exactly; some patterns closed from the start | 4 of 4 complete, paths of at most 2 joins; the growth claims hold on every set tried |
| [`sizes.py`](check_klnk_B/sizes.py) | the numerical conditions; the table of sizes | all k < 3000 and powers of 2 and 10 up to 2⁴⁰, 10¹² |

**Controls, which fail as they must:** without (C1); without (C2), sums and differences; identity order in place of Hall (twice); capacities too small (two groups); patterns in a subgroup of index 2 with demands that need the other coset; 4·10⁴ in place of 4·10⁵.

**What the runs do not show.** In the whole trees every augmenting path is a single join: for small k each pattern is plentiful. In the lemma runs paths of 2 joins are rare and none is longer. Long paths rest on the written argument. The probability bounds are not measured.
