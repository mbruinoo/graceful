# Which trees are not A-cordial? Small groups that are not cyclic (30 Dec 2026)

**Found (Observation, bounds below).** For every group tried, every failing tree has **|A| − 1, |A| or |A| + 1 nodes**; no tree with |A| + 2 nodes or more failed up to the sizes checked. The failures at |A| − 1 (only for Z2³ and Z2⁴) are all **two stars joined through one node**. That shape, and two stars joined directly, have written arguments below (T2 for every finite abelian group, T3 for Z2^m), which passed a referee.

A tree is **A-cordial** if its nodes can be numbered by A so that each element is used on nodes as evenly as possible, and the edge sums f(u) + f(v) are spread as evenly as possible too.

![two stars](fig_exceptions.png)

The helm expected failures only at |A| and |A| + 1, all explained by degrees modulo the exponent. Both parts were wrong: |A| − 1 occurs, and the plain sum argument (below) explains none of the failures.

## Table
All trees on n nodes, every n from 2 to the bound. "Two stars" counts the failures covered by T1–T3.

| group | \|A\| | checked n ≤ | failures at \|A\|−1 (two stars) | at \|A\| (two stars) | at \|A\|+1 (two stars) |
|---|---|---|---|---|---|
| Z2² | 4 | 14 | 0 | 1 (1) | 1 (1) |
| Z2³ | 8 | 23 | 1 (1) | 18 (2) | 22 (2) |
| Z4×Z2 | 8 | 23 | 0 | 3 (1) | 1 (1) |
| Z3² | 9 | 23 | 0 | 7 (1) | 1 (1) |
| Z6×Z2 | 12 | 22 | 0 | 3 (1) | 1 (1) |
| Z2⁴ | 16 | 22 | 3 (3) | 3470 (4) | 926 (4) |
| Z4×Z4 | 16 | 22 | 0 | 13 (2) | 2 (2) |
| Z4×Z2² | 16 | 22 | 0 | 15 (2) | 2 (2) |
| Z8×Z2 | 16 | 22 | 0 | 3 (1) | 1 (1) |
| Z8, Z9 (controls) | 8, 9 | 18 | 0 | 0 | 0 |

No other n has a failure. The path is among the failures for Z2^m, m = 2, 3, 4, at |A| and |A| + 1.

So: **for the non-elementary groups tried, the only failure at |A| + 1 is the two-star one.** For Z2³, Z2⁴ there are many more at |A| + 1, and for every group there can be more at |A|; those are not explained here.

First failure outside what was expected: Z2³, 7 nodes, parents (of nodes 1..6) `0 1 1 1 0 5` (left picture).

## The sum argument, and what it explains
With flat counts (q = ⌊n/|A|⌋ of each element on nodes plus a set S; q′ on edges plus a set R), adding all edge sums gives
Σ (deg v − 1) f(v) = (q′ − q) σ(A) + σ(R) − σ(S), σ = sum of a set.
`check_exc.py` asks whether *any* node numbering with flat node counts satisfies this for some R. **For every failing tree in the table one does**, so this alone explains none of them. In every failing tree the numbers deg − 1 and the exponent have no common factor, so degrees modulo the exponent do not explain them by themselves. What works is this sum **together with where the edge sums land** (T1–T3).

## Three two-star arguments (T2 and T3 passed a [referee](../../tools/meet/referee/exceptions_T23.md); no reader B)
x, y are the star centres, with d1, d2 edges; w is the middle node; k = |A|, e the exponent. a = f(x), b = f(y), w also stands for f(w). L, M are the numbers on the leaves of x and of y.

**T1 (joined directly, n = k, e divides d1 and d2: fails).** Jamison and Kinnersley (Theorem 1.3 as quoted in [Cichacz, Krupińska, Woźniak 2025](https://arxiv.org/abs/2507.15083)); not ours. All node numbers differ; the k − 1 edge sums miss one z. So σ − z = Σ deg·f = σ − a − b, hence z = a + b. But a + b is the sum on the edge xy.

**T2 (joined through w, n = k + 1, e divides d1 and d2: fails).** Each element is on one node, one element s on two; each element is on exactly one edge. The sum gives s = a + b − w. Put c = b − a. If c = 0, then s = a and w = a: a is used three times. So a ≠ b, and w ∉ {a, b} (else two elements are doubled). The edge sums a+L, b+M, a+w, b+w fill A, and L, M, a, b, w are A plus s. Subtracting a and comparing gives, with 1 for indicator,
1_{M+c} − 1_M = δ_a + δ_b − δ_{w+c} − δ_s, and M has no repeats.
Each coset of ⟨c⟩ has total 0 on the left, so w and s lie in a + ⟨c⟩: w = a + tc with t ≠ 0, 1. So r = ord c ≥ 3. Walk round that coset, g(i) = 1 if a + ic ∈ M: g(i−1) − g(i) is +1 at i = 0 and 1, −1 at i = t+1 and 1−t. As g is 0 or 1, the +1 and −1 must alternate, so a −1 has to cancel one of the +1s: t = −1. Then g(0) − g(1) = 1, so a ∈ M. But a is on x, and s = a + 2c ≠ a. Contradiction. ∎

**T3 (A = Z2^m, joined through w, n = k − 1, d1 and d2 even: fails).** Node numbers differ and miss u; the k − 2 edge sums are nonzero, differ, and miss one v ≠ 0. The sum gives v = u + a + b + w. Put c = a + b. From the edges, L, M+c, w, w+c are A without a, a+v; from the nodes, L, M, a, b, w are A without u. So
1_{M+c} − 1_M = δ_b + δ_u − δ_{a+v} − δ_{w+c}.
So {b, u} and {a+v, w+c} meet each coset of ⟨c⟩ = {0, c} equally often. The coset of b is {a, b}, which does not hold w + c; so it holds a + v, and then u and w + c share a coset. u ≠ w, so u = w + c. Then v = u + a + b + w = 0. Contradiction. ∎

So for Z2^m two stars with both centres even fail at k − 1, k and k + 1 (m ≥ 3 for k − 1).

## Lead: bigger trees (Observation)
`family.py`, output of the run described:
* **Two stars**, groups of order 4–27: at |A| (direct) and |A| + 1 (middle) the decided failures are exactly the pairs with e | d1, d2; at |A| − 1 (middle) the decided failures are only the Z2^m ones of T3; at the other shapes and sizes tried (up to 2|A| + 1) no decided case fails. **Not tried there, and it fails too:** joined through the middle on exactly |A| nodes, if and only if e divides d1 or d2 (one is enough). For e > 2 this is Jamison and Kinnersley's, as quoted in the Cichacz preprint, Theorem 1.3; for e = 2 the failure is by T2's argument ([referee](../../tools/meet/referee/exceptions_T23.md)). So several failures at |A| that the table leaves unexplained are of this kind. Many trees at 2|A| and above timed out for |A| ≥ 16; they are undecided.
* **Random trees** (random attachment, long and thin, three hubs, path), groups of order 4–64, sizes |A|+2, 2|A|, 3|A|: every tree finished was cordial, no "no". For Z2⁶ some were not decided, and for |A| = 64 not all 40 trees were reached in the time limit.

## Related work
Paths: [Patrias and Pechenik](https://arxiv.org/abs/2006.13764) study which groups make all paths cordial; [2106.05685](https://arxiv.org/abs/2106.05685) says all but finitely many paths are (both seen only as search summaries). T2 and T3 were not found in what we read (the Cichacz preprint; its trees have exactly |A| nodes; its Theorem 1.3, from Jamison and Kinnersley, covers T1 and the tree through a middle node on |A| nodes).

## Checks
* `cordial_exc.cpp` decides each tree (complete search when it says no). Symmetry used: translation, one element per automorphism class on the second node, sibling leaves in order, and for Z2^m a new independent number is the next basis element.
* `check_exc.cpp` (second program, own search order, no automorphism classes) agrees on **every** failure in the table. Success answers were not re-checked by it.

```sh
cd src/alltrees
g++ -O3 -march=native -pthread -o cordial_exc cordial_exc.cpp
mkdir -p OUT/2x2x2; sh run.sh OUT/2x2x2 2 23 2 2 2     # one folder per group, named as in table.py
python3 check_exc.py OUT/2x2x2 2 2 2                   # second program and sum argument
python3 table.py OUT
python3 family.py                                      # the lead
python3 fig_exceptions.py
```
