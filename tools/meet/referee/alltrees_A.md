# Referee A: all but finitely many trees are A-cordial (30 Dec 2026)

**Verdict: stands with small repairs.** I found no gap in [`ALLTREES.md`](../../../src/alltrees/ALLTREES.md), given (S) from
[`short_B_30dec.md`](../../../notes/proofs/short_B_30dec.md). The repairs concern credit and one claim in print, not the argument.

**Scope.** I read ALLTREES, the statement of short_B, and every place its proof uses c. I did not re-referee the rest of short_B
(in particular section 6, steps 3 and 4 with several cyclic factors, which its author says only they have read).

## Attacks

1. **(S) for every c, including c ≥ k.** It holds. The statement puts no bound on c. In the proof, c enters only section 5, step 1:
   n_z is a sum of independent terms c_p·[pattern z], c_p ≤ c, with mean q/k and squares of mean at most cq/k. So (T3) gives
   exp(−q/(8ck)), and q ≥ n/18 ≥ 8ck·ln(8k²) follows from m ≥ 144ck·ln(8k²). Steps 2 to 5 and section 6 do not use c.
   Exact binomial tail in the worst case (every parent carries exactly c leaves; k = 2, 3, 8, 64, 512): far below 1/(8k²).
   In ALLTREES one may take c = ⌊m_j/C⌋; then C·c ≤ m_j, and m_j > K covers the other two terms.
2. **Inner nodes (section 3).** Correct. A node inner in T and absent from the last tree was a leaf when removed, so earlier at least
   one of its neighbours had been removed as a leaf at it: it is a chosen v_j. A node chosen twice only lowers the count. Stars and a
   last tree of one node are harmless (one node is good, and section 1 then gives a contradiction at once). Each round removes more than
   m_j/C − k ≥ m_j/(2C) edges, using m_j/C > 2k, which is what the term 2kC in K is for.
3. **Lemma for differences.** Correct. The room on the bottom leaves is at least (k−1)s − 1 (2s for k = 3), at least n/2 when n ≥ 6k.
   Even k uses k/2 in twos. k = 2 is the sums case. Sums: N₀ ≥ ⌊n/k⌋ ≥ i + 3.
4. **Constants.** (2k+2)K = 1.248·10⁷ (k = 4) and 5.49·10⁷ (k = 8), as quoted. t − ln t ≥ k + 5k/K holds at t = 2k+2 with 5k/K < 1.
   Also checked numerically for all k < 3000 at five sizes each.
5. **Definition.** It matches [Erickson and others](https://arxiv.org/abs/2211.10044): Definition 2.2 (sums on edges, both counts differ
   by at most 1), Definition 6.2 (all but finitely many), Conjecture 6.3 (any abelian group). The greedy sentence for infinite A is right.

## Own program

[`work_alltrees/attack.py`](work_alltrees/attack.py), log [`attack.log`](work_alltrees/attack.log) (35 s, standard library). Trees grown by
hanging bunches in many rounds, C = 3, 5, 8, 10, 25 by hand, 17 groups (skipped where the tree would be too large), seven growth modes
including a new inner node every round. In every run that reached size K: inner nodes of T lie in the last tree or are chosen nodes;
the worst ratio i/(n/k − 3) was 0.52; section 2's numbering was built and recounted and was right (sums 928 of 928, differences 443 of 443).
Controls: with K = 2k (far below 2kC) the bound i ≤ n/k − 3 broke 34 of 34 times; with t too small it broke 31 of 34; one broken ± pair
failed wherever there are bottom leaves. Inner nodes on 1 is a weak control: it sometimes still passes (stars, for one).
The theorem's own size was not run.

## Repairs

1. **A 2025 preprint says Conjecture 6.3 is false. ALLTREES must answer it.** [Cichacz, Krupińska and Woźniak](https://arxiv.org/abs/2507.15083)
   (their Conjecture 1.5) argue from caterpillars C(a, b), a ≡ −1 (mod m²), with no rainbow labelling. Their Theorem 1.3, which they use,
   requires the tree to have exactly |A| nodes. For a fixed A that is finitely many trees, so it does not contradict "all but finitely
   many". The same shapes at larger sizes are A-cordial: for A = Z₉×Z₃, my program numbers C(80, 80), C(908, 17) and C(8, 548) with 0 on the
   two inner nodes. Their reading would hold only if the family ranged over all A at once, which Definition 6.2 does not say.
2. **Credit section 1.** Adding leaves to a cordial tree is the standard reduction here (Hovey 1991; Erickson and others, Lemma 4.1, one leaf
   at a time, and Lemma 4.3 for Z₂×Z₂). Say so.
3. **Z₇** is [Driscoll alone](https://arxiv.org/abs/1909.12351); Driscoll, Krop and Nguyen did Z₆.
4. Cite Müyesser and Pokrovskiy (below) as the other regime.

## Literature (about 3 minutes; not exhaustive)

| item | what it says | how read |
|---|---|---|
| [Erickson and others 2022](https://arxiv.org/abs/2211.10044) | Conjecture 6.3; "seems far off"; Z₂×Z₂ done | passages (definitions, §4, §6, closing) |
| [Cichacz, Krupińska, Woźniak 2025](https://arxiv.org/abs/2507.15083) | says 6.3 is not true (see repair 1) | passages (abstract, introduction) |
| [Müyesser and Pokrovskiy 2025](https://arxiv.org/abs/2509.05280) | their methods "can confirm Hovey's conjecture for k ≫ Δ" and bounded degree; no details given. That is many labels, not fixed k and large trees | abstract, passages (concluding remarks) |
| Cichacz, "On A-cordial caterpillars", Gdańsk 2024; and a 2024 talk "On A-cordial trees" | a search summary says the conference abstract reports the conjecture true for paths but not in general | snippet only; the host is blocked here |
| [Driscoll 2019](https://arxiv.org/abs/1909.12351) | Z₇; the general case open | snippet |

"Weakly A-cordial" and Erickson-citing searches showed no proof of 6.3. I did not get a list of citing papers.
