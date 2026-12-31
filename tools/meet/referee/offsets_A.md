# Referee A: the offset identity and the cone law (31 Dec 2026)

Object: [`BEYOND.md`](../../../src/blurred/BEYOND.md), sections 1 and 2 (and the matching lines of section 0). Sections 3 and 4 were not refereed. Brief: [offsets check](../../../notes/briefs/2026-12-31_offsets_check.md). Own programs: [`work_offsets/id9.py`](work_offsets/id9.py), [`work_offsets/cone.py`](work_offsets/cone.py).

**Verdict.** Theorem 1, Theorem 2 and Proposition 3 stand. The corollary and two sentences around it need small repairs. Nothing fails. Reader B can start.

## Per statement

| statement | verdict |
|---|---|
| Theorem 1 (identity) | **stands** |
| Theorem 2 (S ≤ L·N²/2 − N(N−1)/2) | **stands** |
| Paths: S ≤ N(N+1)/2, mean at most (N+1)/2; at most L·N²/(2t²) edges with offset > t; L = o(n) gives almost all offsets o(n) | **stands** ("typical offset about √(N/2)" is a root-mean-square bound; say so) |
| Corollary (no spread-out plan) | **small repairs** (R1–R3) |
| §0 item 1, "no such plan exists"; "a law that does not depend on the share cannot exist" | **small repair**: true only for plans in the corollary's sense (R2) |
| "What the obstacle does not exclude" | stands as a remark; the window size √N is a heuristic, and nothing shows that a path can use a strip that wide |
| Proposition 3 (shares, totals, averages, signs, all λ in (0, ½]) | **stands** |
| "k can never be larger than a constant times √λ" | **stands**, for trees with about λn leaves: the law has S ≈ 4k²N³/9, so k ≤ 1.07·√λ |
| §0 item 2 (the cone law "has the right totals ... away from the front and from the middle") | **small repair** (R4) |

## Theorems 1 and 2

Redone by hand: with a = f − N/2, Σ_v(2−deg)(N²/4 − a²) = N²/2 − 2Σa² + Σ_edges(a_x²+a_y²), Σa² = N(N+1)(N+2)/12, and a_x²+a_y² = (length² + offset²)/2. The result is N(N−1)/4 + S/2. Theorem 2: only leaves have a positive factor, and f(N−f) ≤ N²/4.

Own program, own tree generator, all trees with 2 to 10 nodes: no failure of the identity or of the bound. 9 nodes: 47 trees, 117,048 labellings. 2 to 8 nodes: 17,746, as stated. Path of 10 nodes: 296 labellings, largest S = 44 against 45, as stated. Control: of 19,877 non-graceful numberings of 9-node trees, the identity breaks on 19,865 and the bound on 5,264, so the test can fail.

## The corollary

The constants are right. With t = 2√(LN), at most N/8 edges have offset above t; (7/8)(7N/8) = 49N/64 > N/2. Pairs near the ends cause no trouble: each number x has at most 2t+1 partners y with |x+y−N| ≤ t, so there are at most (2t+1)(N+1) such pairs, anywhere on the line (in fact about half that). Probability 7/8 is enough.

* **R1.** Say what is random: a random labelling of a given tree with N edges and L leaves (n = N+1).
* **R1, the last step is missing.** For N ≥ 4C: 4√(LN)+1 ≥ N/(2C) gives L ≥ N/(256·C²). For N < 4C use L ≥ 2 and shrink c.
* **R2.** "Spread-out" means: every pair has probability at most C/n. A plan using a constant share of all pairs, but with most of its weight in a narrow strip, is not excluded. So §0 should say this instead of "spreads edges over a constant share of all pairs".
* **R3.** The method for almost every tree does not satisfy the hypothesis as written: its front edges are fixed pairs (probability 1). The stronger form that covers it costs nothing: allow up to N/4 exceptional edges placed anyhow, and require the C/n bound only for the others. Then at least 5N/8 other edges have offset ≤ t, and (7/8)(5N/8) = 35N/64 > N/2. Same conclusion, same constant. This also covers the cone law near place 0, where a pair has probability about 1/(2kz).

## Proposition 3

Redone by hand. Low number x receives a kind with share q(θ) at density E(q(θ)/θ); the high end is the mirror image by θ → 1−θ. E(p/θ) = (a+½)D − 1 = λ(D−1). E(p(θ)/(1−θ)) = aD + 1 − D/2 = 1 − c. Inner edges give c parent ends and c child ends. Signs: D = artanh(2k)/k; (D−2)/k² at k = 1/5 is 2.956 < 3; a = (λ − (D−2)(½−λ))/D ≥ 0.415·λ > k; a ≤ λ/2; c < 1. A grid of 50,000 values of λ agrees. A separate count on whole numbers (N = 4000, places one by one) reproduces D, 1−c and λ(D−1) below the middle for λ = 0.5, 0.3, 0.1, 0.02.

**R4. Two things the reader should be told; neither touches Proposition 3.**

1. "The middle" is not small. It is the window of numbers from (½−k)N to (½+k)N, a share 4λ/5 of all numbers: 40% at λ = ½. In it the law is well off. At λ = ½, number N/2 gets 1.68 edges instead of 2.12, and the leaf edges leaving it are 0.24 instead of 0.56.
2. The count of leaf edges is short overall. The law makes a share 2a of all edges leaf edges, and λ − 2a = (D−2)(1−λ)/D > 0 (0.472 against 0.5 at λ = ½; 0.098 against 0.1 at λ = 0.1). A tree with share λ of waiting leaves needs λ. So the repair at the middle cannot only move edges around: it must also change the mix of the three kinds at some places. The gap is of order λ², and this is not an obstruction, but it belongs in "Not shown" and in item 1 of section 4.

## Literature (one quick search, result titles and summary only)

Searched for the identity (the degree-weighted sum of label × (N − label) against squared endpoint sums, for graceful trees). Nothing stating it turned up. No page was opened, so this is weak evidence. The algebra is the parallelogram law plus a degree count, so it may well be folklore.

Links returned, none read: [arXiv:1811.07614](https://arxiv.org/abs/1811.07614), [arXiv:1402.0196](https://arxiv.org/abs/1402.0196), [Wikipedia: graph labeling](https://en.wikipedia.org/wiki/Graph_labeling).
