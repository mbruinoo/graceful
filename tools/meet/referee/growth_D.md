# Referee growth_D: no fixed bound on the loops holds. Both arguments stand; B's is the stronger one

**What is now argued in full, for every tree and every size.** Let T be a tree with n ≥ 3 nodes and ℓ leaves, drawn as a graceful line with any node v on an end slot. If all cycles of π have length at most k, then

> **n ≤ 6 Q_k² (ℓ − 1) + 2**,  with Q_k = 2, 4, 10, 22, 52, 106, … (always Q_k ≤ 2^(k+1) − 2).

So the longest cycle is at least log₂(2 + √((n − 2)/(6(ℓ − 1)))) − 1, which is more than ½ log₂(n/ℓ) − 2.3. For a path it is of true order log n at n = 2^s + 1: between ½ log₂ n − 2.3 and log₂(n − 1) + 1.
**For paths the exact picture is sharper: no path has all cycles at most 2, 3, 4, 5 from 10, 20, 51, 148 nodes on, wherever v is** (every size; whole-number certificates, my own for each size up to referee A's all-sizes ones). C5 is false.

*Status.* This is one referee's reading. By the notebook's rule **Proved** needs a second one.

I read [cycle_B](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/cycle_B.md) and [cycle_A](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/cycle_A.md), and not growth_C. All code is mine, in [`work_growth_D/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_D).

## Verdicts

| # | step | verdict |
|---|---|---|
| **B1** | the identity Σ(u+w−N)² = N(N+1)/2 + ½Σ(deg u−2)(2u−N)² | **NO GAP FOUND.** Special case of the parallelogram law (§1) |
| B1a | with ℓ leaves the right side is at most N(N+1)/2 + (ℓ−2)N²/2 | **NO GAP FOUND** |
| B1b | "on a path π(c) must stay close to \|2c−N\|" | true **on average** (root mean square at most √((N+1)/2)). Read bracket by bracket it is **FALSE** (§2) |
| **B2** | Σδ² ≤ Σe² | **NO GAP FOUND** |
| **B3** | fewer than 2^(k+1) points; N slots do not fit near them | **GAP REPAIRED**: why each perfect orbit stays on the line, and why Q_k counts them all (§2) |
| **B4** | longest cycle at least ½ log₂(n/ℓ) − 2.3 | **GAP REPAIRED**: the step from N to n and to this form was not written (§2). The constants are right |
| B5 | "paths from 16,233, three legs from 32,465 nodes" (k = 5) | true, not sharp: 16,227 and 32,450 from the same formula; 5,369 for paths by a sharper count (§2) |
| **B6** | the zigzag: 2c−1 goes to ±2(2c−1) modulo 2N−1; longest cycle = order of 2 up to sign | **GAP REPAIRED** (one line, §3) |
| B6a | "at N = 2^m it is m + 1" (A says the same) | **FALSE** at N = 2: the path on 3 nodes has longest cycle 1, not 2. True for m = 0 and every m ≥ 2. "At most m + 1" is always true |
| B6b | bent zigzag, 2m+1 at N = 4^m+1 | stays an **Observation**, repeated for m = 1 to 7. Not needed: a simpler line does the job (§3) |
| **A1** | §2 step 1, missing + Σe_j ≤ C | **NO GAP FOUND** |
| A2 | step 2, bad slots weigh at most (4/3)C | **NO GAP FOUND** |
| A3 | step 3, F(i) = i + x, one to one, F(i) > i | **NO GAP FOUND** |
| A4 | step 4, going back costs a factor 4 | **NO GAP FOUND** |
| A5 | step 5, the sum (5/9)·4^k·C | **GAP REPAIRED**: the recurrence was not written (§4) |
| **A6** | for every k all long paths, brooms, spiders with a fixed number of legs fail; at least a multiple of log log n | **NO GAP FOUND** once A5 is filled in. It **follows from B4** (§4) |
| A7 | "closing log log to log: the loss is the factor 4 in step 4" | **FALSE** as a diagnosis: any constant factor above 1 there still gives log log (§4) |
| **A8** | a NO from the linear program implies no line | **NO GAP FOUND** for a single size; **GAP REPAIRED** for the all-sizes version (its rounding rule was only in code, §5) |
| **A9** | the leaf rule, .0041 n − 4.7 for bound 5, and its table | **NO GAP FOUND**; the true constants are better (§5) |
| **A10** | no line at 148 nodes (A) and at 149 (B) | **confirmed twice**: their certificates with my checker, and my own program with my own certificates (§5) |
| A11 | §4 small tables | agree with my full lists wherever they overlap, to 12 nodes (§6) |

---

## 1. The identity, and the simpler fact behind it

Take any graph, any numbers f on its nodes, any number c. For one edge {u, w}, with s = 2f − c:

```
 (s_u + s_w)^2  +  (s_u - s_w)^2  =  2 s_u^2 + 2 s_w^2          the parallelogram law
  = 4 (f_u + f_w - c)^2   = 4 (length)^2
```

Add over all edges; node u is counted deg u times. **For every labeling of every graph:**

> Σ (f_u + f_w − c)² = ½ Σ_u deg(u)·(2f_u − c)² − Σ (f_u − f_w)².

In matrix words: signless Laplacian plus Laplacian equals twice the degree matrix. That is standard, so the identity itself should not be called new.
**All that "graceful" adds is the last sum:** it is 1² + … + N² = N(N+1)(2N+1)/6. With c = N and Σ over slots of (2u−N)² = N(N+1)(N+2)/3, the difference is exactly N(N+1)/2. This gives B's form.

**Graphs that are not trees.** It holds for *any* set of N brackets on slots 0..N with lengths 1..N once each, joined up or not, tree or not, **if the sum on the right runs over all slots**, an empty slot having degree 0. Over the used slots only, the right side needs one more term:

> Σ (u+w−N)² = N(N+1)/2 + ½ Σ_nodes (deg u − 2)(2u − N)² − Σ_empty slots (2x − N)².

Smallest case: the triangle on slots 0, 1, 3 with slot 2 empty. Left side 4 + 0 + 1 = 5; without the last term the right side is 6. A tree has N + 1 nodes, so no slot is empty and the question does not come up.

*Checks* ([`identity.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_D/identity.py), [`enum.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_D/enum.cpp)): symbolic; every graceful line on 3 to 12 nodes (155,632 at 11; 1,112,032 at 12); random lines on 31 (300), 301 (60), 5,001 (8) and 100,001 nodes (1);
every choice of one bracket per length for N ≤ 7, joined up or not; 3,000 random graphs with random labels. 0 bad.

## 2. B, line by line

**B1a.** Σ(deg − 2) over all nodes is −2, and the leaves give −ℓ, so the branching nodes give ℓ − 2. Each (2u−N)² is at most N², and leaves only lower the sum. ∎

**B1b.** The average is what the argument uses, and it is right. A single bracket can be far off: over all lines of paths the largest |u + w − N| at 7 to 12 nodes is 3, 4, 5, 5, 6, 7. At 5 nodes it is already 2, more than the average allowance √2.5. The identity caps one bracket only at about .71 N.

**B2.** The bracket of c gives c − p(c) = 2c − N − e_c, so c_(i+1) = σ_i(2c_i − N − e_i) with σ_i the sign of c − p(c), never 0. The perfect orbit has x_(i+1) = σ_i(2x_i − N). Once round, this multiplies by ±2^j, never by 1, so it has exactly one closed orbit.
Subtract: δ_i = (e_i + σ_i δ_(i+1))/2, so δ_i² ≤ ½e_i² + ½δ_(i+1)². Sum round the cycle. ∎ Nothing about trees is used beyond "one bracket per slot c ≥ 1".

**B3, repair.** Three things to add.

1. *The orbit is on the line.* Read backwards: x_i = (N + σ_i x_(i+1))/2. This halves distances and sends [−N, N] into [0, N], so its closed orbit lies in [0, N]. Hence |2x_i − N| = x_(i+1): the x_i are true periodic points of the folding map.
2. *Counting.* A cycle of length j gives an x fixed by the j-fold folding map. There are 2^j sign strings of length j and one fixed point for each. So at most 2 + 4 + … + 2^k = 2^(k+1) − 2 points in all.
   Without repeats: 2, 4, 10, 22, 52, 106, 232, 472, 976, 1,966 (exact fractions, k to 10).
   Several slots of one cycle, or slots of different cycles, may share a point. That is allowed: the next step only uses that all N slots sit at Q_k points.
3. *No room.* m different whole numbers have squared distances at least (m³ − m)/12 from any point, by the spread of m neighbours. With sizes m₁ + … + m_Q = N, the sum is at least (N³/Q² − N)/12, because m³ bends upwards. Empty groups do no harm. ∎

Steps 1 to 3: (N³/Q² − N)/12 ≤ N(N+1)/2 + (ℓ−2)N²/2, that is **N² ≤ Q²(6(ℓ−1)N + 7)**, as B says.

**B4, repair.** Put A = 6Q²(ℓ−1). From N² ≤ AN + 7Q² follows N ≤ A + 7Q²/A = A + 7/(6(ℓ−1)) < A + 2. N is whole, so N ≤ A + 1 and **n ≤ 6Q_k²(ℓ−1) + 2.** (For ℓ ≥ 3 even A + 1.)
With Q ≤ 2^(k+1) − 2 solve for k: k ≥ log₂(2 + √((n−2)/(6(ℓ−1)))) − 1. For the simple form: 6(2^(k+1) − 2)² ≤ 24·4^k − 24 for k ≥ 1, so n < 24·4^k·ℓ, and k > ½ log₂(n/ℓ) − ½ log₂ 24, with ½ log₂ 24 = 2.292…. For a path, ℓ − 1 = 1 gives n < 24·4^k and k > ½ log₂ n − 2.3. ∎

**A sharper count, same idea.** Do not replace the real points by evenly spread ones: each slot is at least as far from its own point as from the *nearest* one. For a path this gives

| k | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| every path fails bound k from (nodes), B's formula | 27 | 99 | 603 | 2,907 | 16,227 |
| same, nearest point ([`gaps.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_D/gaps.py): scan, then a tail bound) | 17 | 56 | 258 | 1,086 | 5,369 |
| the linear program (§5) | | 10 | 20 | 51 | 148 |

**What B does not need.** It never uses that the picture is joined up, nor that v has large degree. So the bound also holds for any N brackets of lengths 1..N in which each slot c ≥ 1 owns one, with ℓ − 2 read as Σ (deg − 2) over slots of degree above 2.
**What it does not reach.** With ℓ a fixed share of n the bound is a constant. Combs and cubic trees stay open.

## 3. The zigzag

The line 0, N, 1, N−1, …: slot c ≤ N/2 hangs on N+1−c, so π(c) = N+1−2c; slot c > N/2 hangs on N−c, so π(c) = 2c−N. Both checked from the drawing.
Then 2π(c) − 1 is −2(2c−1) + (2N−1) or 2(2c−1) − (2N−1), as claimed.

*Repair (one line).* The numbers 2c−1 for c = 1..N are the odd numbers 1, 3, …, 2N−1. Modulo the odd number 2N−1 they meet each pair {r, −r} exactly once, so π *is* doubling on these pairs. The cycle of c = 1 has the length of the least r with 2^r ≡ ±1, and every other cycle length divides it. ∎
At N = 2^m the modulus is 2^(m+1) − 1. Then r = m+1, unless 2^r = 2^(m+1) − 2, which happens only for m = 1. Compared with the drawing for N = 1 to 1,199, and N = 2^m to m = 14.

**A simpler line for v inside the tree (A's remark, stretched).** Hang r extra leaves of v on slots N+1, …, N+r. The new lengths are N+1, …, N+r, each a cycle of length 1. So **every broom (v with r leaves and one leg) on 2^s + 1 + r nodes has a line with all cycles at most s + 1**, for every r ≥ 0. For r fixed, B4 says ½ log₂ n − O(1) is needed there.
An upper bound at *every* size is still open.

## 4. A's argument by hand

**Step 1.** Slots 1..J and N−J..N−1 are different since J < N/2. The bracket j has feet at distances x + y = j ≤ J, so both feet are at end slots 0, N or among these. Weight offered: at most 4H(J) + m. (m also counts slot N, which offers nothing here; harmless.) Weight used: 4/j + e_j, or 1/j = 4/j − 3/j when a foot is on 0 or N. At most d − 1 and d_N − 1 such j ≥ 1, all different. ∎
**Step 2.** A slot with a bracket that is not long has at most deg − 1 long ones, so at least one of its max(2, deg) places is missing. Those hanging on v number at most d − 1, and H(d−1) ≤ C/3. ∎
**Step 3.** N − i is the right foot, since as a left foot it would have x = N − i > J. ∎ **Step 4.** 1/y ≤ 1/x + 1/y = 4/j + e_j. ∎

**Step 5, repair.** Let U_t be the weight of the i that turn bad within t steps. U_0 ≤ (4/3)C. An i counted in U_(t+1) is bad itself or has F(i) counted in U_t, so by step 4 U_(t+1) ≤ (4/3)C + C + 4U_t. Solving the recurrence, U_t ≤ ((19/9)·4^t − 7/9)·C, which is less than
((20/9)·4^t − 5/9)·C = (5/9)(4^(t+1) − 1)·C, A's sum with k = t + 1. Take t = k − 1. ∎

*Checks:* steps 1 to 4 on every graceful line on 3 to 12 nodes, 0 bad; step 1 is met with equality from 4 nodes on.

**A6 follows from B4.** Here ℓ − 1 is d − 1 + m (or 1 + m if v is a leaf), and C ≥ 3, so ℓ − 1 ≤ e^(C/3) + C. A's condition H(J) > (5/9)·4^k·C gives n ≥ 2e^((5/9)4^k C − 1). B4 needs only n > 24·4^k(ℓ−1) + 2.
At 4^k = 4, C = 3 this reads 578 > 551, and the left side grows faster in both k and C. So whenever A's argument rules out a line, B's does too, and far earlier: for paths and k = 2, from 99 nodes instead of about 10^23.

**A7.** A compares H(J), about ln n, with a constant times 4^k. Replace 4 by any fixed number above 1 and k still comes out as a multiple of log log n. The loss is in counting by total weight, which is only ln n large. B counts squared distances, which add up to a power of n.
What A's picture does add: near the two ends almost every long bracket is balanced, x ≈ y. B's identity does not say this so locally.

## 5. The certificates

**Why a NO is a NO.** Give slot c the price a(c), and each use of slot p as a far end the price b(p), with −1 ≤ b ≤ 0. Suppose every closed walk of at most k brackets costs at most 0.

1. A line with all cycles at most k splits 1..N into such walks, so Σ a(c) + Σ b(p(c)) ≤ 0.
2. Slot p ≥ 1 is a far end deg p − 1 times, slot 0 deg v times. Allow 1 and 2. The surplus over all slots is Σ (deg − 2) over nodes of degree above 2, which is ℓ − 2. Each surplus use costs at least −1.
3. So ℓ − 2 ≥ Σa + Σ_(p≥1) b(p) + 2b(0). If the right side is above 0, no path has such a line, for any v. ∎

The relaxation forgets that the picture is joined up and allows fractions of cycles. Both only make a YES easier, so a NO is safe. A YES says nothing.

**All sizes at once, the rounding written out.** Cut the line of M = n − 1 slots into B blocks, slot c in block ⌈cB/M⌉. If c is in block X and its length in block Y, then c + length is in block X+Y−1 or X+Y, and c − length in block X−Y or X−Y+1. The checker allows all four, and books slot 0 as block 1.
With g = a + b per block, slot 0's children cost at least −deg v ≥ −2 − (surplus). So ℓ ≥ G(M) = Σ_c g(block of c), and G(M) differs from its average M·(Σg)/B by at most the total up-and-down of g. ∎

**Their certificates, my checker** ([`walk.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_D/walk.cpp), [`cert.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_D/cert.py)): all 12 files of A and all 8 of B hold. The leaf rule comes out better than A states:

| all cycles at most | leaves at least | at most 3 leaves: fails from | at most 10 leaves: fails from |
|---|---|---|---|
| 2 | .1640 (n−1) − 2.07 | 32 nodes | 75 |
| 3 | .0585 (n−1) − 2.20 | 90 | 210 |
| 4 | .0150 (n−1) − 2.67 | 379 | 846 |
| 5 | **.00412 (n−1) − 2.73** | **1,388** | 3,083 |

**My own solver and certificates** ([`relax.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_D/relax.py)); the last column is tested in whole numbers, scale 10⁷.

| bound | nodes | least number of children too many | certificate |
|---|---|---|---|
| 5 | 147 | 0 | says nothing |
| 5 | **148** | .00262 | 26,022 above 0: **no path** |
| 5 | **149** | .01056 | 105,484 above 0: **no path** |
| 5 | 150 | .01889 | 188,732 above 0: no path |

**The sizes A left open are closed.** The prices of one size, stretched to the next sizes, still give a NO. This way every single size has its own whole-number certificate: bound 3 at 20 to 24 nodes, bound 4 at 51 to 131, bound 5 at 148 to 330. A's all-sizes certificates take over at 24, 131 and 329. Bound 2: 10 nodes, then from 11 on.
At 9, 19, 50 and 147 nodes the relaxation says nothing (floating point), and from 10, 20, 51, 148 on it says NO at every size. These sizes are not shown to be the smallest failures (for 3, 4: a path with v next to its end already fails at 11, 22).

## 6. Small sizes

My lists of every line to 12 nodes give the same least longest cycles as A's and B's tables at every overlapping entry: paths for every v, v at the very end (2, 3, 3, 5, 6, 4, 4, 9, 6 at 4 to 12 nodes), the two brooms, three equal legs, legs 1, a, 2a, combs, leaf on every third and fifth.
Fewest leaves with bound 2 at 7 to 12 nodes: 2, 3, 3, 3, 3, 3, as A says. The larger entries of these tables I did not repeat.

## 7. Suggested wording for README §30

* The identity is the parallelogram law summed over the brackets; graceful only fixes Σ length².
* Replace "π(c) stays close to |2c − N|" by "is on average within about √(N/2) of".
* One line for the growth: *n ≤ 6 Q_k²(ℓ−1) + 2*. A's log log bound can go; it is a consequence. Keep A's leaf rule, which has much better constants for k ≤ 5.
* "C5 fails on every path with 148 or more nodes", not only at 148 and 149.

## 8. Commands

```sh
cd tools/meet/referee/work_growth_D; pip install numpy sympy highspy
g++ -O2 -march=native -o /tmp/enum enum.cpp; g++ -O3 -march=native -shared -fPIC -pthread -o /tmp/walk.so walk.cpp
python3 identity.py; for n in $(seq 3 12); do /tmp/enum $n; done; python3 misc.py; python3 gaps.py       # seconds each
python3 cert.py ../work_cycle_A/cert/*.json ../work_cycle_B/certs/*.txt                                  # their certificates
python3 relax.py 5 147 148 149 150                                                                       # mine, 40 s each
python3 relax.py fill 3 20 24 f3.json; python3 relax.py fill 4 51 131 f4.json                            # every size
for r in "148 200" "201 330"; do set -- $r; python3 relax.py fill 5 $1 $2 f5_$1.json & done; wait   # 2 to 4 minutes
```
