# Referee A on LEAFY.md, sections 1 to 3 and Lemma 2 (31 Dec 2026)

Page: `src/blurred/LEAFY.md`. Model: AI referee (not a human reading). Own programs in `work_leafy/`.
The writer's programs `leafy_law.py` and `leafy_law_check.py` were not read or run.

## Verdicts

| part | verdict |
|---|---|
| 1. Balance at one number | **stands** |
| 2. Lemma 1 (the table) and the equal-stars count | **stands** |
| 3. Proof of Theorem 1, the changes to AA | **stands after repairs** R1 to R3 below, as far as checked; AA section 4 with extra stars was not re-proved |
| 5. Lemma 2 (asked for by the brief) | **false as stated for small trees; stands after repair** R4 |

No gap found in the new idea (stars landing on free numbers).

## Section 1

The count was redone: with m_L = rm+12h1, free numbers m+h1+m_L and free lengths h0+h1+m+m_L, the sum of c = (D-1-11s)/(1+r) is m.
Numerically sum c - m is below 1e-3 in every run of the law.

## Section 2: the table, own checker (`work_leafy/table_A.py`, floating point, from the statement)

| claim | found |
|---|---|
| place totals within 1e-6 | worst 1.7e-7; exact beyond place 160 |
| residual at each number at most 2e-6 | worst 1.8e-6 (cell ends, and thin numbers) |
| sum of residuals with place corrections at most 0.0008 | 0.00031 |
| wobble at most 0.0063+0.0027 | 0.0036+0.0012 (b sampled on a grid of 244 points per cell, U = 729) |
| c >= 0.049, leaf share >= 0.05, c+s <= 0.95 | 0.04999, 0.05000, 0.95000 |
| stars 0.683714U at each end | 0.683714 and 0.683715; s above 1e-5 only up to cell 105 |
| far law: parts 1, 2 total 1/5 per triangle, both parities 1 | yes |
| flux 5.8674 = 4.5+h1/U | 5.867414 and -5.867414; inner part 2e-7 |
| margin 0.0012 (\|i-j\| <= 42, thin part places 50 to 80) | least 0.0012025 |
| 26 common partners | 26 (low end), 35 (high end) |

The thin set was rebuilt from the levels of the front; its measure is 3U.
The formula 4.5+h_L(12-11λ)-h_H(10-11λ) was rederived by hand; it equals 4.5+h_L+h_H exactly when h_L = h_H.

## Section 3: the law built as real numbers (`work_leafy/law_A.cpp`)

Adapted from reader B's `law.cpp` for AA (not from the writer's code): s from the table, scaled to h1/2 at each end;
extra-star edges H_* with the diagonal removed and the symmetric correction solved by iteration; fixed point for c; the chain repair with partners \|i-j\| <= 42.

Run: `python3 -I tab_A.py ../../../../src/blurred/leafy_law_1_5.json > tab.txt; g++ -O3 -fopenmp law_A.cpp -o law_A; ./law_A K N eta < tab.txt`.

| U, N/U | flux at the ends / in the strip (units of U) | least partner entry times U: ends (leaf, inner); further in (leaf, inner) |
|---|---|---|
| 27, 2000 | 0.105 / 0.22 | all negative (-0.0040 at worst) |
| 81, 10000 | 0.030 / 0.051 | -0.0002, 0.0003; 0.0008, 0.0008 |
| 81, 40000 | 0.030 / 0.032 | -0.0002, 0.0003; 0.0008, 0.0009 |
| 243, 2000 | 0.008 / 0.21 | 0.0010, 0.0009; negative (strip too short) |
| 243, 10000 | 0.008 / 0.041 | **0.0010, 0.0009; 0.0007, 0.0009** |

At U = 243, N = 2,430,000 no entry is negative (least -7e-18) and every bound is at least 0.00073 = margin minus 0.39 margin.
The flux at the ends falls by about 3.6 each time U is tripled, as an O(log n / U) term would; the strip flux falls towards it as N/U grows.
Row and length sums, entry by entry, are right to 1e-8 (parents, leaves, inner, free lengths).
The diagonal: largest d(x) is 0.47/U, the solve converges, the total of hook and star edges is h0+h1.

Read by hand and found sound: extra stars cannot be neighbours of hooks or each other; the leaf budget (about 18 εn extra leaves, ε <= δ/200);
the rates m s(y)/h1; q0 stays in [0,1]; E >= r κ0; wanted flux 4.5+h1/U-h(X) against φ times the far flux.

## Repairs

**R1.** Section 3, "Parts of the tree": add "The extra stars, like the other stars and pairs, are not u, v or neighbours of u or v."
(AA 4.1 needs that no hook is a neighbour of u or v. This excludes at most 2n^(c1) nodes.)

**R2.** AA 3.4's fixed-point set does not carry over word for word (it has c >= 0.2, c near 2/3). Write:
"Let C be the set of c on X with sum m, 0.04 <= c <= 0.96, and \|c-4/5\| <= C1 ε at distance at least 115U from the ends."
Near the ends c_new is the table's c, between 0.049 and 0.95, up to small terms; D there runs from about 1.2 to 6.2 (not 1.33 to 2.42).
Σ of c over x <= 0.49N is 0.392N+O(εn) < m/2 = 0.4N-O(εn), and over x < 0.51N it is above m/2.

**R3.** AA 3.7, "What it costs": "parents in transit are within 40 cells" and "residuals of at most 40 cells" become 60 cells (the table now has \|i-j\| <= 60).

**R4.** Lemma 2 is false for small trees. Take δ = 1/2, B = 4, M = 2 and the star with three leaves: b and C depend only on δ, B, M,
so bn < 1 may be assumed and one occurrence would be needed. There is none: the centre has 3 < B legs, has no further neighbour, and there are not M = 2 nodes with legs.
Repair: "Let ... n >= n0(δ, B, M) ...". In the proof, "with b = δ/4" must be "with b small (b <= ηδ and b <= δ/4)", since the forks case gives only about bn/B + 3ηL forks, not (δ/4)n.
Also say that X is *all* nodes with 1 to B-1 short legs, and that a group's members themselves have no long leg.
With these, no counterexample family was found and the third case is complete: a node between two members has two neighbours in the remaining tree, so it is bare, a member, busy, or has only long legs, and the last two are excluded.

## Not checked

* AA sections 4 to 6 with the extra stars: the new core tests, the concentration of σ*, V(x), the parity count and the finish. I read section 3's bullets for them and saw nothing wrong; that is not a proof check.
* AA itself (taken as Proved), and the front theorem except the list of used numbers.
* The table was checked in floating point, not in whole numbers. The claim "s linear in a triangle row" was taken to mean: linear between the cell ends, thin part averaged.
* The law was run at finite sizes only; its s is scaled by a factor (0.999 at U = 243) rather than shifted.
* Lemma M, section 4 and its programs, figures, links.
