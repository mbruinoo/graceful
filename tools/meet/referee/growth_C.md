# Referee growth_C: both arguments that no fixed cycle bound holds are complete

**No false step and no open gap in either argument.** Two small repairs are written out below, and several constants can be improved.
Argument (B) is the stronger one: argument (A) §2 follows from it in every case, so "a multiple of log log n" can be replaced by "a multiple of log n".
The linear-program NOs are sound. I rebuilt the ones at 148 and 149 nodes with my own program, and closed the sizes left open: **every path on 329 or more nodes fails bound 5, for every position of v.**

Under review: [cycle_B](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/cycle_B.md) §2 and §4, [cycle_A](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/cycle_A.md) §2 to §4. Setting: [README §30](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), [WRITEUP §1](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdstep/WRITEUP.md). Own code: [`work_growth_C/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C).

Notation: nodes on slots 0..N, n = N + 1, v on slot 0, ℓ = number of leaves, K = longest cycle of π, Q_k = number of points on cycles of length at most k of the folding map y → |2y − N| (2, 4, 10, 22, 52, 106 for k = 1..6).

## Verdicts

| step | claim | verdict |
|---|---|---|
| **B1** | the identity | **NO GAP FOUND**. It needs only the lengths 1..N once each, not a tree |
| B1' | right side at most N(N+1)/2 + (ℓ−2)N²/2 | **NO GAP FOUND** |
| **B2** | π(c) = \|2c − N − e_c\| with e_c = c + p(c) − N; Σδ² ≤ Σe² | **NO GAP FOUND**. "Close" means on average (root mean square at most √((N+1)/2) on a path), not slot by slot. Σδ² = Σe² does occur |
| **B3** | at most Q_k < 2^(k+1) points; N² ≤ Q_k²(6(ℓ−1)N + 7) | **NO GAP FOUND** |
| **B4** | K ≥ ½ log₂(n/ℓ) − 2.3 | **GAP REPAIRED**: the step from N to n and the small sizes were not argued (§1). It holds with ℓ−1 in place of ℓ |
| B5 | by hand, bound 5: paths from 16,233 nodes, three legs from 32,465 | true, not sharp: the inequality gives 16,227 and 32,450 |
| **B6** | zigzag: K is the least r with 2^r ≡ ±1 mod 2N−1; "at N = 2^m it is m + 1" | **GAP REPAIRED**: true for m ≥ 2. At N = 2 (3 nodes) K is 1, not 2. The upper bound is not affected |
| **A1 to A5** | §2: if H(J) > (5/9)4^k C then K > k | **NO GAP FOUND** in any of the five steps |
| A6 | consequences: long paths, brooms, spiders with a fixed number of legs; at least a multiple of log log n | **NO GAP FOUND**; superseded by B4 |
| A7 | a leaf on slot N+1 gives the path on 2^s + 2 nodes, v next to its end, K ≤ s + 1 | **NO GAP FOUND** |
| **A8** | a NO from the relaxation means no such line | **NO GAP FOUND** |
| **A9** | 148 nodes, 149 nodes, bound 5 | **confirmed** by my own certificates and by listing all closed walks |
| **A10** | leaf rule: all cycles at most 5 forces at least .0041 n − 4.7 leaves; likewise 2, 3, 4 | **NO GAP FOUND**, and −4.7 can be replaced by −2.74 (§3) |

Both arguments have now been read by one referee each (this report). Under the notebook's rule a result needs two before it is called **Proved**, so one more reader is needed.

## The strongest statement after this reading

**Theorem (argument B, as repaired).** Let T be a tree with n = N + 1 ≥ 2 nodes and ℓ leaves, on a graceful line with v on slot 0, and let K be the longest cycle of π. Then

> N² ≤ Q_K² · (6(ℓ−1)N + 7), and so **K ≥ ½ log₂( n/(ℓ−1) ) − 2.3.**

Nothing is assumed about v except its slot. So no fixed bound holds on any family of trees with o(n) leaves, for any degree of v.

**For paths** (ℓ = 2): K ≥ ½ log₂ n − 2.3 for every line. On the other side a line with K ≤ log₂(n−1) + 1 exists at n = 2^s + 1 with v at the end, and one with K ≤ log₂(n−2) + 1 at n = 2^s + 2 with v next to the end.
At those sizes the least possible K is between ½ log₂ n − 2.3 and log₂ n + 1. A logarithmic upper bound at *every* size is still open.

**For small fixed bounds** (argument A's certificates, exact whole numbers) the constants are far better:

| all cycles at most | leaves at least | no path (2 leaves) from | no tree with ≤ 3 leaves from | with ≤ 10 leaves from |
|---|---|---|---|---|
| 2 | .1640 n − 2.23 | 10 nodes | 16 | 57 |
| 3 | .0585 n − 2.26 | 20 | 38 | 162 |
| 4 | .0150 n − 2.69 | 51 | 150 | 644 |
| 5 | .0041 n − 2.74 | **329** | **645** | 2,252 |

The path column holds for every larger size too (§3). cycle_A had 41, 120, 508 and 1,867 in the "3 leaves" column. The sizes are where this method starts to say NO, not the smallest counterexamples.

---

## 1. Argument (B), line by line

```
 bracket {u,w} balanced:  u + w = N               s = 2u - N  is the signed distance from the middle (times 2)
 0        u            N/2            w        N
 |--------|-------------|-------------|--------|   s_u + s_w = 2(u + w - N),     s_w - s_u = 2 * length
```

**B1.** For each bracket (s_u + s_w)² = 2s_u² + 2s_w² − (s_u − s_w)². Sum over brackets: 4Σ(u+w−N)² = 2Σ(deg u)s_u² − 4(1² + … + N²).
Write deg u = 2 + (deg u − 2) and use Σs_u² = N(N+1)(N+2)/3. The constant part is (2/3)N(N+1)[(2N+4) − (2N+1)] = 2N(N+1). Divide by 4. ∎
Nodes with deg ≥ 3 have Σ(deg − 2) = ℓ − 2 and s² ≤ N²; leaves contribute at most 0. That is B1'.

**B2.** With p = p(c): c − p = 2c − N − e_c, by definition of e. With the sign σ of c − p, a cycle reads c_{i+1} = σ_i(2c_i − N − e_i), that is c_i = (N + e_i + σ_i c_{i+1})/2.
Without the e_i, going round once is a map with slope ±2^(−j), so it has exactly one closed orbit x. That orbit lies in (0, N]: if M is the largest |x_i| then M ≤ (N + M)/2, so M ≤ N, so x_i ≥ 0; and x_i = 0 would need x_{i+1} = N and then every later point is N, which never returns to 0. So x is a true orbit of the folding map.
The differences obey δ_i = (e_i + σ_i δ_{i+1})/2, so δ_i² ≤ (e_i² + δ_{i+1}²)/2. Sum round the cycle. ∎ (cycle_B does not mention that x lies in 0..N. It is not needed for the count below.)

**B3.** A cycle of length j has one of 2^j sign words, and word and starting place fix x. So all cycles of length at most k use at most 2 + 4 + … + 2^k = 2^(k+1) − 2 points.
If m different whole numbers go to one point, their squared distances add to at least m(m²−1)/12. The m's add to N over at most Q points, so Σm³ ≥ N³/Q², and the total is at least (N³/Q² − N)/12. With B1' and B2:
(N³/Q² − N)/12 ≤ N(N+1)/2 + (ℓ−2)N²/2, which is N² ≤ Q²(6(ℓ−1)N + 7). ∎

**B4, the repair.** Put a = ℓ − 1 ≥ 1. Since Q_K < 2^(K+1), K > ½ log₂( N²/(6aN + 7) ) − 1.

* *N ≥ 208.* This is at least ½ log₂(n/a) − 2.3 as soon as 2^2.6 · N² ≥ (N+1)(6N + 7/a). Since 2^2.6 > 6.0628 it is enough that .0628N² ≥ 13N + 7, true from N = 208.
* *N ≤ 207.* The claimed bound is at most ½ log₂ 208 − 2.3 < 1.56, so K ≥ 2 is enough. If K = 1, B3 with Q = 2 gives N ≤ 24a + 28/N, so n/a ≤ 24 + 28 + 1 = 53 < 2^6.6, and the claimed bound is below 1. ∎

ℓ ≥ ℓ − 1 gives the form in cycle_B; ℓ = 2 gives its "½ log₂ n − 2.3 always" for paths.
In the leaf form: ℓ ≥ 1 + (N/Q_K² − 7/N)/6, so cycle_B's "about N/(6Q²) leaves" holds without "about" for N ≥ 2.

**B6.** On the zigzag a right slot c hangs on N − c with length 2c − N; a left slot c ≥ 1 hangs on N + 1 − c with length N + 1 − 2c. In both cases 2π(c) − 1 ≡ ±2(2c − 1) mod M = 2N − 1.
The odd numbers 1, 3, …, 2N − 1 meet every class ±t mod M exactly once, so π *is* doubling on these classes. The class of 1 has cycle length r, the least with 2^r ≡ ±1; the class of t has the same least number for a divisor of M, and that divides r. For N = 2^m, M = 2^(m+1) − 1 and r = m + 1 if m ≥ 2. For m = 1, M = 3 and r = 1. ∎
cycle_B's Observation on the bent zigzag (longest cycle 2m + 1 at N = 4^m + 1) needs no separate argument as a bound: A7 with s = 2m gives the same size and the same value, for every s.

## 2. Argument (A) §2, line by line

"Long" means length N − j with 1 ≤ j ≤ J = ⌊(N−1)/2⌋; its feet are x and N − y with x + y = j. H(q) = 1 + … + 1/q.

* **A1, supply and demand.** J < N − J, so the 2J slots are different. Bracket j weighs 4/j + e_j with e_j ≥ 0 if x, y ≥ 1, and 1/j if x = 0 or y = 0. The bracket 0–N (j = 0) uses one place at slot 0 and one at slot N, so at most d − 1 and d_N − 1 brackets have x = 0 or y = 0, at different j.
  Total weight = 4H(J) + Σe_j − 3Σ(1/j over those). Also total weight = Σ max(2, deg)/i − missing ≤ 4H(J) + m − missing. So missing + Σe_j ≤ m + 3H(d−1) + 3H(d_N−1) = C. ∎ Equality occurs from 4 nodes on.
* **A2.** A bad slot of the first kind misses at least one long bracket, so these weigh at most C. "Hangs on v" is a long bracket with x = 0: at most d − 1 of them, weight at most H(d−1) ≤ C/3. ∎
* **A3.** If i is not bad, the own bracket of N − i is long. N − i > J, so it is the right foot; the parent is x = F(i) − i ≥ 1, and π(N − i) = N − F(i). Different slots own different lengths, so F takes no value twice. ∎
* **A4.** 1/i ≤ 1/x + 1/i = e_j + 4/j at j = F(i). Sum over the different j. ∎
* **A5.** Let B_t be the i whose t-th image is the first bad one. Then B_0 weighs at most (4/3)C and B_{t+1} at most C + 4·(weight of B_t), so B_t weighs at most (5/3)4^t C. Add t = 0..k−1: less than (5/9)4^k C. ∎
  The slots N − i, N − F(i), …, N − F^k(i) are k + 1 different slots of one cycle, so K ≥ k + 1. ∎
* **A6.** For a path C ≤ 6; for a spider with v at its centre, or a broom, m = 0 and d_N ≤ 2, so C ≤ 3H(d−1) + 3. C does not depend on n and H(J) grows without limit. ∎

**The two arguments agree, and (B) contains (A).** Both say: few leaves, long cycles. Whenever A's condition H(J) > (5/9)4^k C holds, B3 already gives K > k. *Why.*

1. ℓ − 1 = m + max(d−1, 1), counting leaves by Σ(deg − 2) = −2.
2. d − 1 ≤ e^(H(d−1)) − 1 ≤ e^((C−m)/3) − 1 for d ≥ 2, and m ≤ C − 3. The bound m + e^((C−m)/3) − 1 is convex in m, so its largest value is at m = 0 or m = C − 3. Both are at most (3/e)e^(C/3) < 1.11 e^(C/3), since C ≥ 3. For d = 1, ℓ − 1 = m + 1 ≤ C − 2, smaller still.
3. H(J) ≤ 1 + ln J, so N ≥ 2J + 1 > 2·exp((5/9)4^k C − 1). B3 forbids K ≤ k once N > 6Q_k²(ℓ−1) + 2, and Q_k² < 4·4^k.
4. So it is enough that 2·exp((5/9)4^k C − 1) ≥ 26.7 · 4^k · e^(C/3) + 2. At k = 1, C = 3 the left side is above 576 and the right side below 293. The left side grows faster in both k and C. ∎

What A adds is the picture (near the ends i goes to about 2i, always inwards) and, separately, the certificates.

## 3. The linear-program certificates

**Why a NO is a NO (A8).** A certificate is a weight a on each slot 1..N and a weight b ≤ 0, b ≥ −S, on each slot 0..N, such that *every closed walk* of at most k slots, with *any* allowed parents c ± (next slot), has Σ(a[c] + b[parent]) ≤ 0.

1. On a line with all cycles at most k, π cuts 1..N into such walks. So Σa + Σ_x ch(x)·b[x] ≤ 0, where ch(x) is the number of children of slot x.
2. Allow one child at each slot x ≥ 1 and two at slot 0. As −S ≤ b ≤ 0, Σ ch(x)b[x] ≥ 2b[0] + Σ_{x≥1} b[x] − S·(children too many).
3. "Children too many" is Σ over all nodes of max(0, deg − 2), and that is exactly ℓ − 2, whatever the degree of v.
4. So ℓ − 2 ≥ (Σa + 2b[0] + Σ_{x≥1}b[x])/S. A positive right side excludes every path and every v on slot 0. ∎

Solver, floating point and connectedness play no part: only the whole-number test of the walks matters. cycle_B's files are the same thing with the signs turned round (its g ≥ 0 is −b), and with r children allowed at slot 0.

**All sizes from one certificate (A10).** Cut 1..N into B equal blocks, slot x in block ⌈xB/N⌉. If c is in block i and the length in block j, then c + length is in block i+j−1 or i+j, and c − length in block i−j or i−j+1 (tested for every N ≤ 40 and seven values of B). Slot 0 as parent occurs only for i = j and is booked in block i−j+1 = 1.
The children of slot 0 cost at most S each, so Σ_x g(block of x) ≤ S(ℓ − 2 − max(0, d−2) + d) ≤ S·ℓ, with g = a + b. The left side differs from (N/B)Σg by less than the sum of the steps |g(i+1) − g(i)| over i = 1..B−1, because the rounding error at each block edge is below 1 and is 0 at both ends.
That gives the leaf rule. cycle_A also counted the two ends |g(1)| and |g(B)|, which is where its larger constants come from. ∎

**Re-checks.**

| what | how | result |
|---|---|---|
| cycle_A's file at 148 nodes, cycle_B's at 149 and 151, and its bounds 2 to 4 | [`brute5.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/brute5.cpp): plain nested loops over all closed walks, 10¹⁰ of them at 148 nodes | all correct |
| 148 and 149 nodes from nothing | [`ownlp.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/ownlp.py), my own program, gives [`k5_n148`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/cert/k5_n148.txt), [`k5_n149`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/cert/k5_n149.txt); then `brute5` | **NO** at both; children too many at least .00254 and .01049 (floating-point optimum .00262, .01056) |
| 147 nodes | `ownlp.py`, floating point | the relaxation is feasible: this method says nothing there |
| every path size from 20 to 23 (bound 3), 51 to 130 (bound 4), 148 to 271 (sizes up to 328 still running) (bound 5) | [`sweep.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/sweep.py): own certificate for each size, tested in whole numbers by separate code | **NO** at every one |
| larger sizes: from 11, 24, 131, 329 nodes for bounds 2, 3, 4, 5 | cycle_A's four block certificates, [`allsizes.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/allsizes.py), exact | correct |
| bound 6 at 513 nodes; three legs, v the centre: bound 3 at 33, bound 4 at 101 nodes | [`extra.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/extra.py), exact | correct |
| the relaxation against the truth | least leaves over all graceful lines on 5 to 11 nodes, bounds 1, 2, 3 | relaxation never above the truth; equal for bound 1 |

## 4. Numerical tests of every step

[`lines.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/lines.cpp) tests, line by line from the definition: B1 (whole numbers), B1', B2 (exact fractions for cycles up to length 20, floating point beyond), the number of points, B3, B4, A1 to A5. **0 violations.**

| lines | number |
|---|---|
| every graceful line on 3 to 11 nodes | 184,202 (155,632 at 11) |
| random, 61, 301 and 2,001 nodes | 2,000, 200 and 5 |
| random, pushed towards few leaves (as few as 7 at 61 nodes, 25 at 201) | 200 and 40 |
| zigzags on 3 to 5,001 nodes | 7 |

* The tests can fail: Σδ² = Σe² and equality in A1 both occur, and the conclusion of (A) is tested with its condition met only for k = 1 (zigzags from 1,001 nodes; for k = 2 the condition needs astronomically long paths).
* The identity and the algebra of B3 were also checked symbolically, B4 on a grid of (n, ℓ) (the closest it comes is −2.208 against −2.3), and "A follows from B" on a grid: [`symbolic.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/symbolic.py).
* B6 and A7: [`zig.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_growth_C/zig.py), N = 1 to 1,199, and N = 2^s to 65,536.

**Not refereed here:** the exact searches for small paths, spiders, brooms and combs in both reports, and the cycle lemma (their Job 1). I made no literature search on the identity.

## 5. Suggested wording for README §30

* Replace the log log n and ".0041 n − 4.7" lines by the theorem above and the table under it.
* C5 fails on **every** path with 329 or more nodes, and on every tree with at most 3 leaves from 645 nodes on.
* "π(c) stays close to |2c − N|" should read "on average".

## 6. Commands

```sh
cd tools/meet/referee/work_growth_C; pip install highspy sympy numpy; O=/tmp; mkdir -p $O/c $O/sw
g++ -O2 -w -o $O/lines lines.cpp; g++ -O3 -march=native -fopenmp -o $O/brute5 brute5.cpp
for n in 3 4 5 6 7 8 9 10 11; do $O/lines all $n; done; $O/lines rnd 60 2000 1; $O/lines rnd 300 200 2; $O/lines rnd 2000 5 3
$O/lines thin 60 100 4; $O/lines thin 200 20 5; for z in 2 3 4 64 1000 4096 5000; do $O/lines zig $z; done
python3 symbolic.py; python3 zig.py; python3 allsizes.py; python3 extra.py $O/lines
python3 conv.py $O/c; $O/brute5 $O/c/A_k5_n148.txt $O/c/B_k*.txt cert/*.txt
python3 ownlp.py 5 147 cert/k5_n148.txt; python3 ownlp.py 5 148 cert/k5_n149.txt; python3 ownlp.py 5 146 -       # N = nodes - 1
python3 sweep.py 3 20 23 1 $O/sw; python3 sweep.py 4 51 130 1 $O/sw; python3 sweep.py 5 150 328 1 $O/sw           # about an hour on one core
```
