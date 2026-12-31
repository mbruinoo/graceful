# Beyond random trees: few leaves force every edge close to the middle line (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_beyond_random.md) · programs [`beyond_check.py`](beyond_check.py), [`beyond_sweep.py`](beyond_sweep.py) ([output](beyond_check.out)), [`beyond.py`](../figs/beyond.py) · builds on [`almost_all_B`](../../notes/proofs/almost_all_B_31dec.md)

*After refereeing (31 Dec 2026): §§1, 2 stand with the repairs of [referee A](../../tools/meet/referee/offsets_A.md); the clean version is [`offsets_B`](../../notes/proofs/offsets_B_31dec.md). In short: "spread-out plan" means that every pair has probability at most C/n, apart from a fixed part of the edges such as a front; a plan with most of its weight in a narrow strip is not excluded. The middle, where the cone law is off, is a share 4λ/5 of all numbers, and the law makes slightly too few leaf edges (short by about λ²), so a repair there must also change the mix of the three kinds. [`LEAFY.md`](LEAFY.md) does not use the cone law.*

## 0. What was found

1. **An obstacle, with a short proof (§1; unrefereed).** Call |x+y−N| the *offset* of an edge x–y. In every graceful labelling of a tree with L leaves the squares of the offsets add up to at most (L−1)N²/2 + N/2. So a tree with few leaves, L = o(n), has almost all its edges within o(n) of offset 0, in **every** graceful labelling. The method for almost every tree spreads edges over a constant share of all pairs of numbers. **For trees with o(n) leaves no such plan exists.** Path-like trees are the example.
2. **Every constant share of leaves passes this test, and a plan can be written by hand (§2; unrefereed).** For each share λ of waiting leaves with 0 < λ ≤ ½ (a tree with more leaves can treat some of them as ordinary nodes) there is an explicit law with constant positive densities that has the right totals at every number and every length, away from the front and from the middle. No table, no computer.
3. **Fronts exist without busy nodes, in runs (§3; Observation).** With nodes of 1 or 3 neighbours only, a simple sweep produced exactly the 6,000 longest lengths, in 157 to 188 separate pieces, not a zigzag. It fails in some runs. For 4 neighbours it failed in all 12 runs.

No theorem for a larger class of trees is claimed. The target splits in two: **a constant share of leaves** (same method, §4 says what is missing) and **few leaves** (another method is needed).

![left: a graceful path of 10 nodes with the offset of each edge; right: the 1000 longest edges of a sweep](../../figures/beyond.png)

*Left: a real tree. Its squared offsets add up to 44; the bound is 45. Right: one point for each of the 1000 longest edges in a sweep. With many leaves, the edges may fan out.*

### 0.1 Words

| handle | plain meaning | example |
|---|---|---|
| offset of an edge x–y | \|x+y−N\|: how far its midpoint is from the middle of the line, doubled | N = 9: edge 5–9 has offset 5 |
| place | N − length | N = 9: edge 5–9 has place 5 |
| low x, high y | number x; number N−y. An edge from low x to high y has place x+y and offset \|x−y\| | |
| cone law | the plan of §2: at place z, the low end is at θz with θ near ½ | |
| waiting leaf | a leaf kept for the finish | |
| front | the first part of the tree, which uses exactly the longest lengths | |

## 1. The identity and the obstacle

**Theorem 1.** *Let f be a graceful labelling, with 0, …, N, of a tree with N edges. Then*

> Σ_v (2 − deg v)·f(v)(N − f(v)) = N(N−1)/4 + ½·Σ_{edges xy} (f(x)+f(y)−N)².

*Proof.* Put a_v = f(v) − N/2. Then f(N−f) = N²/4 − a². For an edge xy, a_x²+a_y² = ½(a_x−a_y)² + ½(a_x+a_y)², that is ½·length² + ½·offset². Sum over the edges: Σ deg(v)·a_v² = ½·Σ_{l=1}^{N} l² + ½S, where S is the sum of the squared offsets. Also Σ(2−deg v) = 2, and Σa_v² = N(N+1)(N+2)/12. So the left side is

N²/2 − N(N+1)(N+2)/6 + N(N+1)(2N+1)/12 + ½S = N²/2 − N(N+1)/4 + ½S = N(N−1)/4 + ½S. ∎

Checked by program on all 17,746 graceful labellings of all trees with 2 to 8 nodes.

**Theorem 2.** *With L leaves: S ≤ L·N²/2 − N(N−1)/2.*

*Proof.* On the left only leaves have a positive factor, which is 1, and f(N−f) ≤ N²/4. ∎

* **Paths:** L = 2, so S ≤ N(N+1)/2: the mean squared offset is at most (N+1)/2. A typical edge of a graceful path has offset at most about √(N/2). For 10 nodes the largest S is 44, against the bound 45 (all 296 labellings, counted with both directions).
* **Any tree:** at most L·N²/(2t²) edges have offset more than t.

**Corollary (no spread-out plan).** *Suppose edges are placed at random so that every pair of numbers is an edge with probability at most C/n, and the result is graceful with probability at least 7/8. Then L ≥ c·n, where c > 0 depends on C only.*

*Proof.* Take t = 2√(LN). If the labelling is graceful, at most N/8 edges have offset more than t, so at least 7N/8 have offset at most t. The expected number of edges with offset at most t is therefore at least (7/8)(7N/8) > N/2. But there are at most (2t+1)(N+1) such pairs, so that number is at most (2t+1)(N+1)C/n = (2t+1)C. So 2t+1 ≥ N/(2C). ∎

**What the obstacle does not exclude:** a narrow plan. Within a strip of width w, each number still has about w partners. For a path w may grow almost like √N, which is still unbounded. So a random method *inside a narrow strip* is not ruled out; but the fluctuations have to be controlled in windows of about √N numbers, not n. The switches of the finish also have to stay in that strip.

**Correction to the brief, item 3.** "A law that does not depend on the share" cannot exist down to share 0.

## 2. The cone law: a plan by hand for every constant share of leaves

Let λ be the share of waiting leaves, 0 < λ ≤ ½. Let θ be uniform on [½−k, ½+k], k = 2λ/5. At each place z put one edge from low θz to high (1−θ)z. Let E be the mean over θ and

> D = E(1/θ) = (1/2k)·ln((½+k)/(½−k)), a = (1+(2λ−1)(D−1))/(2D), p(θ) = a + ½ − θ.

An edge whose two ends are at θz and (1−θ)z is of one of three kinds: with share p(θ) a leaf edge with its *inner* end at θz; with share p(1−θ) a leaf edge with its inner end at (1−θ)z; with share 1−2a an edge between two inner nodes, in either direction equally often. (The shares add to 1, since p(θ)+p(1−θ) = 2a.)

**Proposition 3.** *All shares are positive, and at every number, away from front and middle:*

* *the number of edges is D on average, D slightly more than 2;*
* *the share of the numbers that carry leaves is 1−c, and that of inner nodes c = (1−λ)(D−1) < 1;*
* *each inner node has on average λ/(1−λ) leaf edges and 1 edge to an inner child. This is the average in the tree.*

*Proof.* Low x gets the edges of places x/θ; so a kind with share q(θ) at the end θ has density E(q(θ)/θ) at x. (The high end is the mirror image.)
*Leaf edges leaving x:* E(p/θ) = (a+½)D − 1 = λ(D−1), by the choice of a. *Leaves on x:* E(p(θ)/(1−θ)) = aD + E((½−θ)/(1−θ)) = aD + 1 − D/2 = 1 − (1−λ)(D−1) = 1−c. *Inner edges* are symmetric: each end gets half of what is left, (D − λ(D−1) − 1 + c)/2 = c. So numbers with inner nodes, a share c, receive one parent edge each, send c = 1·c edges to inner children and λ(D−1) = c·λ/(1−λ) to leaves.
*Signs.* D − 2 = 2·Σ_{j≥1}(2k)^{2j}/(2j+1), so (D−2)/k² grows with k; at k = 1/5 it is less than 3. So D−2 ≤ 3k² ≤ 0.48λ². Then a = (λ − (D−2)(½−λ))/D ≥ (λ − 0.24λ²)/2.12 ≥ 0.415λ > k, so p ≥ a−k > 0. As a ≤ λ/2 ≤ ¼, 1−2a ≥ ½. And c ≤ (1−λ)(1+0.48λ²) < 1. ∎

(Numbers for λ = ½, 1/10, 1/100 in the [output](beyond_check.out).) By Theorem 2, k can never be larger than a constant times √λ. The cone law has k of order λ. I do not know which is the truth.

**Not shown:** the law at the middle of the line, on whole numbers, and the passage from a given front to it.

## 3. Fronts without busy nodes: two extreme trees

**Inner nodes with 2 neighbours (path-like).** The sweep (place 0, 1, 2, … in turn; every number finished by a deadline) fell back to the zigzag in all 12 runs: oldest unfinished number z/2. This agrees with §1. A zigzag, like any caterpillar piece, is a front with nothing half-finished behind it: what is left is the same problem on fewer numbers.

**Every node with 1 or 3 neighbours.** The sweep takes the most urgent unfinished number first, otherwise a random edge in the cone.

| half-width allowed | reached 6,000 places | oldest unfinished number, divided by z (zigzag: 0.5) |
|---|---|---|
| 0.05 | 0 of 4 runs | |
| 0.10 | 2 of 4 | 0.43 |
| 0.15 | 4 of 4 (one of them a zigzag) | 0.418 to 0.439 |

Every run is checked from the definition: places 0, …, 5999 once each, no cycle, all numbers up to the oldest unfinished one have 1 or 3 edges. Half of the nodes are leaves, as in the whole tree. With 4 neighbours all 12 runs stopped before place 250. I did not try to improve the rule.

**Limits.** The sweep chooses the *shapes* of the pieces itself. A given tree need not contain them. No tree without a front was found, and none was looked for beyond these runs.

## 4. What is needed, in order of difficulty

**Constant share of leaves, degrees ≤ n^c:**
1. *The cone law on whole numbers and through the middle.* Expected: the fixed point and the repair of [`almost_all_B`](../../notes/proofs/almost_all_B_31dec.md) §3, with the cone law in place of the far law.
2. *From the star front to the cone law when λ < 1/3.* At a number the law needs c = (1−λ)(D−1) ≤ 1, and behind the star front D goes up to 2.4. So near the front the leaf share must be locally higher than in the whole tree. Natural try: use further stars with 12 leaves there. This would replace "(1/3+δ)n leaves" by "δn leaves".
3. *A front made of pieces that a given tree has.* By counting, a tree with bounded degree and δn leaves has linearly many disjoint copies of some small piece containing a leaf. Which pieces suffice is open. A front of n^(1−γ) lengths might be enough, if the errors grow only by a power n^(O(γ)) from there on.

**Few leaves, L = o(n):**

4. *A plan and a finish inside a narrow strip,* with bare paths in place of leaves. Every step has to respect Theorem 2. This is the real gap between "almost every" and "every".

## 5. For the referee

§1 is short and by hand; the corollary's constants are not optimised. §2: check the bookkeeping of the three kinds of edges. §3 is runs only. A short web search for the identity and for bounds on x+y−N found nothing nearer than [our balance inequality](../../notes/proofs/no_stars_front_B_31dec.md); that inequality is the same idea with a cut-off.
