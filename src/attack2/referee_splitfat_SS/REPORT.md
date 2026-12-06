<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT: Theorem A, B1-B3, prime obstruction, and the TB implication (spiderMix/REPORT.md)

Verdicts
- Theorem A (split fattening) and its proof: no gap found.
- B1: no gap found.
- B2: no gap found.
- B3 (and its consequence about copy counts): no gap found. The Size-4 text is terse (see note).
- Prime obstruction: no gap found, with one degenerate edge case (m = 0) that the text should exclude.
- Implication "Conjecture TB => every leaf-free spider with at least 2L+3 legs has a valid deal": no gap found as written for leaf-free spiders. The summary sentence in item 3 drops "leaf-free" and is wrong without it. TB1 itself is correct. The implication has no data in its own range.

Valid deal (README section 13, as I used it): the centre is at label 0, and the labels 0..M each occur once. The edge numbers M..1 each occur once. Numbers strictly decrease outward on every leg, and the first move of each leg is up.

1. Line-by-line reading of Theorem A

Setup: S has a deal on m edges, k = 2m+1, W = [-m, m]. W is split into blocks I_t that are symmetric and self-similar (a permutation psi_t of I_t whose jumps psi(x)-x run over I_t, each once). Each T_t is a deal on the same n edges. A leg of T_t with labels l_1, l_2, ... is copied, for each i in I_t, to labels k*l_j + psi_t^{j-1}(i).

- Labels. A vertex of T_t at depth j with label l has copies at k*l + psi_t^{j-1}(I_t) = k*l + I_t. This follows, because psi_t is a permutation of I_t. Every T_t has exactly one vertex with label l, for each l = 1..n, because all T_t have n edges. So over all blocks the copies of l are exactly k*l + W = [kl-m, kl+m]. These windows tile [m+1, m+kn], since k = 2m+1 and the first window starts at k-m = m+1. S fills [0, m]. This follows.
- Numbers, non-root edge (depth j >= 2). The parent's copy has offset E = psi^{j-2}(i), and the child's copy has offset psi(E). Edge length = |k*s*c + psi(E) - E| = kc + s*(psi(E) - E), because kc >= k > 2m >= |psi(E) - E|. The same inequality keeps the direction s. E runs over I_t as i does, so the jumps run over I_t. Multiplying by s keeps I_t by symmetry. This follows.
- Numbers, root edge. The copy goes from 0 to k*c + i, which is up because the number kc exceeds m. As i runs over I_t this gives kc + I_t. This follows, and the first move stays up.
- Totals. For each c in 1..n, the copies of the c-edge over all t carry exactly kc + W. These windows tile [m+1, m+kn], and S carries 1..m. Every number is used once. This follows.
- Decreasing. Consecutive numbers on a copy are kc+u and kc'+u' with c >= c'+1, so they differ by at least k - 2m = 1. This follows. S's legs are separate legs, so no cross-comparison is needed.
- Not stated in the text but true: the proof uses the same n for all T_t only through the label tiling. It never uses that T_t is a spider.
- Minor: "S on [1, m]" in the numbers paragraph means numbers 1..m. This is a typo, not a gap.

2. Independent program (src/attack2/referee_splitfat_SS/ref.py, ref2.py, ref3.py, ref4.py; written from the statement only, no helper code, no binaries)

- Brute-force enumeration of all valid deals by DFS over numbers M..1, up to leg order:

| edges | deals |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 4 | 7 |
| 5 | 13 |
| 6 | 28 |
| 7 | 65 |

  Total on 1..7 edges: 119. Each one passes the definition checker.
- For each m = 3..8 I enumerated every symmetric subset of [-m, m], and found all psi by backtracking. I then enumerated all partitions of [-m, m] into self-similar symmetric blocks.
- Block-size patterns, ignoring the trivial single block:

| m | patterns |
|---|---|
| 3 | (1,6) |
| 4 | (1,8), (3,6) |
| 5 | (1,10), (3,8) |
| 6 | (1,12), (3,10) |
| 7 | (1,14), (3,6,6), (3,12), (6,9) |
| 8 | (1,6,10), (1,16), (3,14), (5,6,6), (5,12), (6,11), (7,10) |

  These match the REPORT table exactly for every m = 3..8.
- Gluing, checked from the definition (labels 0..M each once, numbers 1..M each once, strictly decreasing outward on each leg, first move up):
  - Random runs with a random S, random T_t (n = 1..6) and random psi per block, over every partition: 11,014 glued deals, 0 failures. This includes runs that vary psi over up to 300 combinations per partition.
  - Exhaustive for m = 3, 4 and n = 1..3: every S on m edges and every tuple of deals T_t, one psi per block: 396 glued deals, 0 failures.
  - Negative control: with a random non-self-similar psi on the full window, the glued result was invalid in 194 of 297 cases. The checker is therefore sensitive.
- Top-block sanity (ref4.py): a brute-force top block at offset m exists for k legs of length 2 in the cases (m, k) = (2,5), (2,6), (2,7), (3,8). This agrees with the REPORT's "exactly k >= 2m+1".

3. B1, B2, B3

- B1 (unions). A union of self-similar sets is self-similar, by taking the union of the permutations. Jump sets are unions of disjoint sets, so the combined jumps run over the union once each. Symmetry is preserved. This follows.
- B2 (building blocks).
  - {0} with psi = id: jump 0 only. This follows.
  - d*[-h, h] with psi = d*delta_h: the jumps are -d*tau, where tau takes each value of [-h, h] once. I checked this: tau(x) = 2x+h for x <= 0 and 2x-h-1 for x > 0, which gives the two parities. This follows.
  - Triples {±a, ±b, ±(a+b)} with 0 < a < b: I recomputed the 6-cycle a -> a+b -> b -> -a -> -(a+b) -> -b -> a. The jumps are b, -a, -(a+b), -b, a, a+b, which is exactly the set. This follows.
- B3, structure.
  - Exactly one block contains 0 (partition), and it has odd size because it is symmetric. Every other block is symmetric without 0, so its size is even. This follows.
  - Size 2: block {a, -a}. All jumps lie in {±a}. From -a the jump is ±a and lands on 0 or -2a, neither in the block. This is valid.
  - Size 4: block {±a, ±b}, a < b. A jump +b can only be -a -> b-a, so b = 2a and -a maps to a. The jump -b = -2a can only be a -> -a. The remaining elements ±b = ±2a can then only permute among themselves, with jumps 0 or ±4a, never ±a. The REPORT's phrase "-2a has no image" is shorthand for this. It is correct but terse, because "no image" should be "no image that gives a jump in {±a}".
- B3, consequence "a type never gets exactly 2, 4, 2m-1 or 2m-3 copies". A type's count is the sum of the sizes of its blocks. An odd count needs the 0-block, and an even count with no 0-block needs blocks of size >= 6.
  - Counts 2 and 4 are impossible, since 2 and 4 cannot be written as 0-block plus even blocks >= 6 or as even blocks >= 6.
  - 2m-1 and 2m-3 are impossible. The type must contain the 0-block, and the remaining 2 or 4 elements would have to be even blocks >= 6.
  - This holds only within Theorem A, which is the claim as written.
- Exhaustive check for m <= 8 (ref3.py, all symmetric subsets of [-m, m]):
  - Self-similar symmetric subsets of size 2: 0 for every m <= 8.
  - Self-similar symmetric subsets of size 4: 0 for every m <= 8.
  - Odd-size subsets without 0, and even-size subsets with 0: none.
  - Sizes that do occur: odd with 0 (1, 3, 5, ...), and even >= 6 without 0.
  - Counts a single type can receive (unions of blocks of the same partition), for example m = 8: {1, 3, 5, 6, 7, 10, 11, 12, 14, 16, 17}. The missing counts include 2, 4, 13 (= 2m-3) and 15 (= 2m-1).
  - For m = 3..7 this also gives the missing counts {2,3,4,5}, {2,4,5,7}, {2,4,5,6,7,9}, and so on. So the claim 2, 4, 2m-1, 2m-3 is correct but not the full list of impossible counts.

4. Prime obstruction

- Arithmetic: 2M+1 = 2m+1 + 2(2m+1)n = (2m+1)(2n+1). Correct.
- Leaf-free: S and the copies have no legs of length 1, so m >= 2 and n >= 2, and both factors are >= 5. Correct. A 3*prime value of 2M+1 is therefore also unreachable, since 3 < 5.
- Examples: (2,2,2) has M = 6 and 2M+1 = 13. (3,3,2) has M = 8 and 17. (3,2,2) has M = 7 and 15 = 3*5. All correct.
- Dirichlet: within a family {p^a, q^b}, 2M+1 = 2ap + 2bq + 1 is an arithmetic progression in b that needs gcd(q, 2ap+1) = 1. The statement is true for the family because some a works, for example a = q. It is not true for every fixed (a, p, q), so the phrase "infinitely many spiders" is only valid across the family.
- Degenerate case: m = 0 (S empty, k = 1) is the identity gluing and has factor 1. The text should say m >= 1. It is not a real gap, because the claim concerns the first nontrivial window step.
- The claim is only about gluings whose last step is a window gluing, as the REPORT says. It does not say anything about other rules. This is correct.

5. TB1 and the implication

- Definition: a top block at offset m is a deal of some legs on labels and numbers m+1..m+N (first move up, numbers strictly decreasing). It uses nothing from S, so it sits on top of any deal S on m edges: label windows [0, m] and [m+1, m+N] are disjoint, and so are the number windows [1, m] and [m+1, m+N].
- TB1 (stacking). X in TB(m) and Y in TB(m+|X|) give X+Y in TB(m), with the labels and numbers of X on m+1..m+|X| and of Y on the next |Y|. This follows.
- Implication, leaf-free spider with L = shortest leg and at least 2L+3 legs: the path {L} (zigzag 0, L, 1, L-1, ...) has a valid deal on m = L edges. The remaining legs number at least 2L+2 = 2m+2, and all have length >= L >= 2. By Conjecture TB they form a top block at offset L, so the whole spider has a deal. The deduction itself follows.
- Wording issue: the summary at item 3 and the line under "Conjecture TB" say "every spider with at least 2L+3 legs". For a spider with leaves, L = 1 and the legs of length 1 are not covered by TB, which needs lengths >= 2. Lemma 6 only adds leaves to a spider that already has a deal. It would need the leaf-free core to satisfy the 2L'+3 count. So "every spider" is wrong, and "leaf-free" must stay in the statement. The text in "What was found" item 3 does say p < q and a+b >= 2p+3 for the two-length case, which is fine.
- Evidence scope: Conjecture TB was checked for m = 1..6 and N <= 26..32. Applying the implication with m = L needs at least 2L+2 legs of length >= L. For L = 6 that is more than 14 legs, so more than 84 edges, far outside the checked range. The implication is a conditional with no data in its own range.

6. Status words (CLAUDE.md)

The REPORT labels Theorem A, B1-B3, the prime obstruction and the TB implication "Proved by me". Under CLAUDE.md, "Proved" requires a complete argument in the README or in a file the README cites, plus two independent referees for multi-agent results. This is one referee with no gap found, so the coordinator decides whether a second referee is needed before the word is used. The B4 certificate claims and the top-block form of Theorem A (pass 3, "Remarks") were not part of my task and I did not check them.

Files: /home/user/graceful/src/attack2/referee_splitfat_SS/ref.py (deal enumeration, self-similar blocks, gluing, checker), ref2.py (random and exhaustive gluing runs, table comparison, negative control), ref3.py (B3 exhaustive), ref4.py (top-block sanity). No binaries. I did not edit README.md, CLAUDE.md, INTUITION.md, LOG.md or any of the helper's files.
