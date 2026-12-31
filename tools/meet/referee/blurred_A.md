# Referee A: blurred graceful (`src/blurred/WRITEUP.md`, `src/blurred/CONSTANT.md`), 31 Dec 2026

## Verdict

**The headline theorem stands. Small repairs.** I found no gap in the proof of the constant-C theorem in `CONSTANT.md`.
The first gap found is in `WRITEUP.md` §5, last line (the treatment of small n). It is repairable, and `CONSTANT.md`
does not depend on it. This is one referee's pass; it is not yet "Proved" under CLAUDE.md (reader B is still needed).

## The gap: WRITEUP §5, "for the finitely many small n, enlarge K"

The thresholds behind "for large n" depend on K, so enlarging K moves them. The union bound needs h ≤ N/4, which needs n
of order K² ln² n / ln(K ln n). One block needs n at most about K ln n. The range in between is covered by neither, and it
grows with K. Measured with Δ = 4, ε = 0.5 (`work_blurred/gap.py`):

| K | n covered by neither |
|---|---|
| 400 | 4·10^3 .. 8·10^3 |
| 4,000 | 5·10^4 .. 1.3·10^6 |
| 40,000 | 6·10^5 .. 1.6·10^8 |

**Repair** (uniform in n, no separate small case beyond one block). Take h = ⌈εC/(16q)⌉ and K large in Δ, ε.

* n ≤ C+1: one block, exact.
* N < 4h: there are at most qN < 4qh ≤ εC/4 + 4q connecting edges in all, so no random-order argument is needed.
* N ≥ 4h: q ≤ 2Δ ln C and h/(2ew) ≥ √C, so h ln(h/2ew) ≥ εC/(64Δ) ≥ 2 ln n once K ≥ 128Δ/ε. The number of pairs
  (block, r) is (n/C+1)q < n.

Alternatively, drop WRITEUP's own endgame and cite `CONSTANT.md`, which contains the theorem.

## CONSTANT.md, step by step (all checked by reading)

* **Statement, short block, small n.** Fine. "M ≤ g" bounds n by a constant independent of C, and every other requirement
  asks only that C be large, so there is no circularity of the kind above.
* **Chunks.** At most ⌊Δ ln s⌋+1 parts, at most q edges to later chunks, at least s−q inside edges, chunk degree at most sΔ. Correct.
* **Pairing.** At most sΔ+1 chunks are left unpaired per colour difference, so the left-over is at most L₀. Units have exactly s low and s high. Correct.
* **Inside edges and y.** The windows (n−1−2as−2s, n−1−2as] and the y-intervals of size ℓ/s+2 are correct.
* **Mean step.** The joint density after dealing is at most 1/(P(P−1)); the factor P/(P−1) is right.
* **Windows.** |R| ≤ η(8G+λ) ≤ 9ηG and the passage from average to pointwise (18ηG^(−1/8)) are correct.
* **Concentration.** Azuma on revealing the subgroups of the units at ends of R, with the swap coupling within one
  group. Step size 8sΔλ/G′ and exponent ηG′²G^(−5/4)/(2304 s²Δ²) are correct. The hypotheses hold: the dealings are
  uniform with fixed sizes, and independent across groups.
* **Local lemma.** Variables are the dealings, one per group; d = O(ηG³) against exp(−cG^(1/4)). Symmetric form, correctly applied.
* **Iteration.** G_j grows doubly exponentially upward from g, so Σ G_j^(−1/8) → 0 as g → ∞. The product is below 5/4 for
  g depending only on s, Δ. The errors do not depend on the number of levels, so C does not depend on n.
* **Bottom.** Count ≤ 10q(ℓ/s+2+8g). Correct. No balanced-pair or length-range case is missing.

## Small repairs in CONSTANT.md (wording)

1. Say ε ≤ 1 (used for s ≥ q).
2. Windows must partition [0, ∞) for the "same" type: the folded density is Lipschitz there, not across y = 0.
3. State the induction η_j ≤ 5q before "g large depending on s, Δ", since d grows with η.
4. "G_j ≥ G_{j+1}^{4/3} (up to rounding)": the exact facts are (G_{j+1}−1)^{4/3} < G_j ≤ G_{j+1}^{4/3}.

## Own programs (`work_blurred/`; written before reading `units.py` and `chunks.py`)

* `run.py`: chunks, pairing, layout, bijection, inside windows, y formulas and the §3 lower and upper bounds, all asserted.
  Random trees (Δ = 3, 4, 6), complete ternary and binary, comb, spider, path, up to n = 100,000. All pass.
* `run2.py`: exact connecting-edge densities level by level, up to n = 400,000, with one random dealing per level and
  no local lemma. The supremum grows by a factor of about 1.4 to 2, and the final counting inequality holds. Cut order
  in place of random dealing behaves much the same on these trees, so this is no evidence that randomness is needed.
  The mean step over 300 dealings agrees with P/(P−1) within sampling noise.
* `run3.py`: controls. Unbalanced units and a broken two-colouring are rejected. A breadth-first order exceeds the bound
  computed from the dealt levels at C = 400 (790 against 658), so that bound is not vacuous. One swap changed Σp_e by at
  most 0.59 (60 samples; allowed 41). WRITEUP's layout, its windows W_k and the bound |S(m)| ≤ w pass.
* **Not testable:** the local-lemma step at the constants of the proof (g is at least about 10^16).
* The writer's `units.py` (n = 100,000, Δ = 4) and one row of `chunks.py` ran and agree. `search.cpp` was not checked;
  nothing in the theorem rests on it.

## Cited results and prior work

Azuma–Hoeffding and the symmetric local lemma say what is used. Three web searches (search summaries and snippets only),
and a keyword pass over `LITERATURE.md` and `notes/public_work_survey_26dec.md`, showed **no statement of this theorem**.
Nearest: Adamaszek, Allen, Grosu, Hladký ([arXiv 1608.01577](https://arxiv.org/abs/1608.01577), snippet: distinct lengths,
numbers up to (1+γ)n); Letzter, Pokrovskiy, Williams ([arXiv 2511.11331](https://arxiv.org/abs/2511.11331), writer's
abstract reading: (1−ε)n distinct lengths with n numbers). Neither gives **every** block by itself. Cahit's k-equitable
trees and the k-cordial results are a different condition (snippets). I did not reread either paper.
