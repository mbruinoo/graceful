# Referee A: src/blurred/EVERY_TREE.md (31 Dec 2026)

**Verdict: small repairs.** The theorem and the proof stand; I found no gap in the argument. The first unsupported
claim is "built in linear time". The framing against Letzter, Pokrovskiy and Williams needs one sentence.
(The file gained the Rosa–Siran sentence while I was reading it; this covers the version with it.)

## Statement checked
For every tree on n nodes there is a bijection f from the nodes to {0..n−1} such that, if l_1 ≤ … ≤ l_{n−1} are the
values |f(a)−f(b)| over the edges, |l_k − k| ≤ 17·sqrt(n) + 22 for all k. In fact ≤ 22h + 3σ, h = ceil(sqrt(n)/3).

## The proof, line by line
* **Cutting: possible for every tree, any degrees.** "More than h left below" puts the node in S. Every child subtree
  left has at most h nodes, so the pieces (components of T − S) have at most h. A star gives S = the centre and n−1
  one-node pieces. Each node of S removes at least h+1 nodes, so σ ≤ n/(h+1); σ ≥ 1 for n > h.
* **Left-over edges:** (n−1) − (M−k) − k = σ − 1, with M = n − σ (S–S edges and second links of a piece to S).
  Their lengths are never used.
* **Steinitz:** vectors have max-norm at most h, sum zero; constant = dimension = 2 for any norm. Partial sums ≤ 2h.
* **Numbering:** S takes 0..σ−1; block j takes exactly p_j + q_(k+1−j) consecutive integers; sizes add to M. So it is
  one-to-one and onto with no rounding. B_j within 4h of jm: correct. Odd k, middle block holds a whole piece: fine.
* **Kind 1:** length within (k+1−2i)m ± (8h + m) ≤ ± 9h. w within 1 of u/m for both parities and at the clip w = k.
  The four partial sums give 8h; the w-rounding adds less than h. Both clips (t < 9h, t − 9h > M) give ≤ 18h + σ.
* **Kind 2:** 4h + σ + 1, including both clips. **Kind 3:** 0..σ−1. Sum 22h + 3σ.
* 22(sqrt(n)/3 + 1) + 9·sqrt(n) = 16.34·sqrt(n) + 22 < 17·sqrt(n) + 22.
* e(t) = t − L(t), and |e| ≤ E' (integer) does give |l_k − k| ≤ E' (take t = k+E' and t = k−E'−1).

## My program (tools/meet/referee/work_every/, written from the text before reading every.py)
* `refA.py small`: 57589 trees, n ≤ 60, h forced to several values: no failure of the bijection, any per-edge
  interval, any per-kind count or the total. Largest error / (22h+3σ) = 0.21.
* `refA.py 1000000` (`main.out`): 225 trees, n = 336..10^6, 25 families (path, star, double star, spiders, brooms,
  caterpillars, random recursive, preferential, uniform, k-ary up to sqrt n, one node with many branches), random
  root and random r_i. Every numbering one-to-one, every error within bound; largest 3.31·sqrt(n) (spider, legs h+1).
* **4 failures, all of my ordering, not of the theorem:** my max-norm greedy let the drift pass 2h on preferential
  trees (smallest: n = 10000, h = 34, drift 151 > 68; error still 177 ≤ 1129). `steinitz.py` implements the
  Grinberg–Sevastyanov elimination; rerun on preferential (to 10^5) and five other families: drift ≤ 1.46h, all
  checks pass. It did not finish preferential n = 10^6 in 175 s.
* **Controls:** no mirroring gives error about n (path 98131 against 1028 at n = 10^5); sorted piece order breaks
  the drift (464 against 105 on the two-class stars); a planted collision is caught.
* The writer's every.py (Euclidean greedy) matches its output file; I did not rerun it. Not checked: flat.cpp
  results, the spider lower bound in BOUNDED_ERROR.md.

## Vacuity
|l_k − k| ≤ n − 2 holds for any numbering, so the headline bound says nothing for **n ≤ 335**. The file's "E ≥ n
there is nothing to prove" is right but should give this number.

## Repairs
1. **"Linear time" is not shown.** Grinberg–Sevastyanov is polynomial (repeated linear systems), not linear, and the
   greedy in every.py has no proof of the 2h drift. Say "polynomial time", or prove a linear ordering.
2. **State the implication from LPW.** Their Theorem 1.3 (at least (1−ε)n distinct lengths, numbers 1..n) already
   gives this even counting with error o(n): if D lengths are distinct then |l_k − k| ≤ n−1−D, since L(t) is at
   least t − (n−1−D) and at most t + (n−1−D). So the qualitative statement is theirs; what is new here, if anything,
   is the rate O(sqrt n), all n, and a one-page construction. It gives no distinct lengths and does not recover
   theirs.
3. Say n ≤ 335 is vacuous.

## Prior work
| source | relation | read |
|---|---|---|
| Letzter, Pokrovskiy, Williams, arXiv:2511.11331v2 | implies the statement with o(n) error; no explicit rate seen | passages (abstract, §1; grep for rate words and constants) |
| Adamaszek, Allen, Grosu, Hladky, arXiv:1608.01577 | distinct lengths, numbers to (1+γ)n, max degree o(n/log n) | snippet, and LPW's statement of it |
| Rosa, Siran 1995 | 5n/7 distinct by bipartite labellings | snippet, and LITERATURE.md (read in full there) |
| Barrientos, Krop, arXiv:1402.0196 | relaxed labellings, lobsters; different measure | snippet |

Two web searches for the exact statement (bijective, all trees, error O(sqrt n) or better) and one for Steinitz in
tree labelling turned up none. notes/public_work_survey_26dec.md had no matching line for my search terms.
This is a short search, not a proof of novelty.
