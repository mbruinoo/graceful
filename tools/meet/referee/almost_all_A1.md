# Referee A1: "Almost every tree is graceful", sections 1 and 2 (31 Dec 2026)

Page: [`ALMOST_ALL.md`](../../../src/blurred/ALMOST_ALL.md). Programs, mine only: [`work_almost_A1/`](work_almost_A1/). Sections 3 to 5 were not refereed here.

## Verdict

**Stands after repairs.** Lemma 1 stands. The proof of Lemma 2 (§2.4) as written is wrong in two places:

* **R1, more than bookkeeping:** in the middle of the line the law does not have the totals claimed. The error is of constant size and does not shrink with ε. One new ingredient (a second far law) mends it.
* **R2, small:** one free number, N−6, gets no edges from the law, so c(N−6) is about −2/3.

With both repairs Lemma 2 holds as stated, and nothing that §§3–4 quote from it changes. R3 to R5 are corrections of wording.

I built the law, with both repairs, as real numbers for five pairs (K, N), N from 9,007 to 108,017. (L1) and (L2) hold to 10⁻⁹ in all five. In the three with U ≥ 27 every entry on partner cells is positive.

## R1. The middle of the line (§2.4, "F" and "c")

**The false sentence:** "for x < y it is a function of x+y−N. (Across the middle this makes sense for every pair x < y.)"

The table's far law depends on i−j and on the triangle, so on where x and N−y lie inside their cells, not only on x+y−N. The two triangles differ a lot (largest difference of density 0.70). Away from the middle this is harmless. Within about 50 cells of N/2, a number x is the low end of some pairs and the high end of others. Its total D(x) is a tail of one triangle's row plus the opposite tail of the other's, and these do not add up to 2.

*Measured in the limit of large U* (`quick.py`): D near the middle runs from 1.26 to 2.33 (it depends on the fractional part of N/U). *On whole numbers* (`build.cpp`, mode 0):

| K, N | N/U | largest \|c−⅔\|, bulk | largest \|c−⅔\|, middle | residual per number, middle | smallest leaf entry × U after a least-squares repair, middle |
|---|---|---|---|---|---|
| 3, 9007 | 1001 | 0.012 | 0.301 | 0.39 | −0.0051 |
| 3, 36013 | 4001 | 0.003 | 0.233 | 0.29 | −0.0036 |
| 4, 27011 | 1000 | 0.012 | 0.294 | 0.36 | −0.0040 |

The bulk column shrinks with ε; the middle column does not. Three claims fail as written:

1. "in the bulk D(x) = 2 − 2H + …";
2. "the new c is in the set again" (the set asks |c−⅔| ≤ C(ε+10⁻⁴) above 120U), so Brouwer does not apply;
3. "F₁ and F₂ both have the share λ/2+O(ε) there", hence small residuals and a repair within the margin.

I tried one repair (the least change on partner pairs), and it gave negative entries. That does not show that no repair exists.

**Repair.** Take a second far law that really depends on x+y−N only:

> G(x, y) = 1/(50U) if |x+y−N| < 50U, otherwise 0.

It has density 1 on every place (up to O(1/U), normalised away), it is centred, and it gives every number, in the middle too, the total 2+O(1/U). For places above 120U replace the three parts by

> φ(z)·(table's far part) + (1−φ(z))·s·G, with s = 1−λ, λ/2, λ/2 for F_I, F₁, F₂,

with the φ of the page, z = place. Then:

* *Places* are exact after the same normalisation.
* *Slow change.* φ changes by O(ε) over 100 cells, since H ≤ Cε. So D = 2+O(ε) in the bulk.
* *Middle.* There 1−φ = 1−O(ε): only hook edges shorter than about 100U are still missing. So D = 2+O(ε), F₁ and F₂ have the shares λ/2, and J has residual O(ε). The fixed point goes through.
* *Flux.* Both laws are centred, so S_L and S_H still equal the number of non-hook edges of place ≤ 2X up to O(ε). F₁ carries 4.5φ+0. The page's count then works word for word.
* *Margin.* On partner cells s·G ≥ 1/300 = 0.0033 per unit, above 0.00215.
* *Long lengths.* For lengths above 0.52N, φ = 1, so (L3) and (L4) are untouched.
* *Continuity in c* is unchanged.

*Measured with the repair* (mode 1): the largest |c−⅔| in the middle is 0.041 at N/U = 1000 and 0.010 at N/U = 4000; the smallest middle entry is +0.0022 to +0.0031. It goes down like ε, as it should.

The page's "φ goes down to O(1/U) in the middle" should read O(ε).

## R2. The free number N−6 (§1, §2.4)

The front uses high 0, …, 5 and, from the levels, exactly high 7, …, 21U−1. **High 6 is free.** §1 says "[0, 21U) up to O(1) numbers", but §2.4 never deals with the exception. The table has nothing on high cells below 21, so D(N−6) = O(η) and c(N−6) ≈ −2/3. (L1) and (L3) are claimed for every free number. (The program found this: c = −0.6667 at that number, and no repair is possible because it has no partner.)

**Repair (bookkeeping).** Give it a row by hand: density 1/U to the numbers x in cells 45 and 46, with shares ⅔, ⅙, ⅙. Its total is 2. Every place and every other number changes by O(1/U), which the normalisation and the repair absorb. Count these pairs as partners.

## R3 to R5. Wording

* **R3.** "each x has partner cells of place > 39U" (end of §2.4) is false for thin numbers in cells 0 and 1: they have no partner cell with |i−j| ≤ 35 and i+j ≥ 39. It is not needed. Thin numbers are repaired through places 50 to 81, and the κ₀n pairs of each parity asked by (L4) come from the wide edges W.
* **R4.** Lemma 1 says Σ(i−j)F = 0; the table gives 1.1·10⁻⁵ on one triangle. Harmless: S_L−S_H is then off by a constant of that size, which does not grow along the strip. Say "up to 2·10⁻⁵".
* **R5.** In the final bound "O(ε+…)" the constant is large, because it contains squares of widths of 50 to 100 cells. The missing flux in the bulk was 0.65 units at N/U = 1000 and 0.19 at 4000 (U = 27, with R1). So ε has to be below an absolute constant, perhaps 10⁻⁵ or less, as well as below δ/200. The order of choice (ε, then η, then n) allows this.

## What was checked and holds

**Section 1** (`build.cpp`, the front written from its theorem, K = 3, 4, 5):
* used numbers and used lengths exactly as described, apart from N−6; thin set exactly 3U numbers; of these 14 of 27, 41 of 81, 122 of 243 are odd;
* hooks = 4.5U−1.5; free lengths = h₀+m+m_L exactly;
* by hand: no two hooks are neighbours, and enough leaves remain after the front.

**Lemma 1** (`lemma1.py`: fractions, from the statement; the thin set as a union of intervals to depth 16; totals at random points, not cell ends):
* the finite system does give what is claimed inside every cell. For a low number i+a the total is (1−a)·T₀+a·T₁. For a high number j+b there is in addition the thin part, whose cell average is the rational number used and whose oscillation has average 0;
* low residuals at most 4.9·10⁻⁶; high residuals at most 6.1·10⁻³, which is the oscillation e(y), treated separately on the page; places right to 2.5·10⁻⁶;
* ψ ends at place 84, so the rows left out by both programs (cells above 89) are exactly periodic; this had to be checked and is not said on the page;
* smallest entry 0.002151; at least 19 common partners.

*What the table proves:* the totals up to 5·10⁻⁶ plus e(y), and the places up to 2.7·10⁻⁶. Exactness comes from the repair by hand.

**Repair of §2.2.** Steps (i) to (iii) keep parents' totals, and the signs are right. Each part changes by at most (a + e + 2·flux)/19, and J_I by the sum for F₁ and F₂. This is below the page's 4·(sum)/19 + e-part = 0.62 of the margin. The flux really missing is only 1.1·10⁻⁴ per part, against 1.8·10⁻³ allowed. J_I keeps its sign, since its own margin is also 0.00215.

**Do the table's errors add up over 1/ε units? No.** I looked hardest here. After normalising, every place is exact, so S_L and S_H are fixed by counting edges. In the periodic strip S_L minus the number of edges of place ≤ 2X is a constant, and by the parity classes (each has mass exactly 1) and the centring it is 0 up to 10⁻⁵. The arithmetic 2X−37.5−2(X−21) = 4.5 is right, for F₂ as well. W adds at most 2ηN/U = O(η/ε).

**Hook law, sums, continuity.** Σc = m exactly; q lies in [0,1]; all hook edges have free lengths; H = O(ε); both kinds of hook place are hit evenly; the map is continuous.

## The built law, with R1 and R2

| K | N | N/U | c between | smallest entry × U, ends: leaves / inner | bulk | middle |
|---|---|---|---|---|---|---|
| 3 | 9,007 | 1001 | 0.279, 0.970 | −0.0003 / 0.0001 | 0.0015 / 0.0019 | 0.0022 / 0.0103 |
| 3 | 36,013 | 4001 | 0.279, 0.970 | −0.0003 / 0.0001 | 0.0020 / 0.0020 | 0.0030 / 0.0125 |
| 4 | 27,011 | 1000 | 0.256, 0.946 | 0.0014 / 0.0015 | 0.0015 / 0.0021 | 0.0023 / 0.0104 |
| 4 | 108,017 | 4001 | 0.256, 0.946 | 0.0013 / 0.0015 | 0.0020 / 0.0021 | 0.0031 / 0.0126 |
| 5 | 81,013 | 1000 | 0.248, 0.937 | 0.0019 / 0.0019 | 0.0015 / 0.0021 | 0.0023 / 0.0104 |

All totals recomputed from the entries: (L1) to 4·10⁻¹⁰, (L2) to 3·10⁻¹³. At U = 9 the ends fail by a hair; that is the O(1/U) error (|places−1| is 0.11 there, 0.037 at U = 27, 0.012 at U = 81), and it is gone at U = 27.

Limits of this test: the repair used is the least-squares one on the same partner pairs, not the chain of the page; η was 10⁻⁶ to 10⁻⁸; positivity was tested on partner pairs only. The tests support the repaired argument at these sizes; the proof for all large n is the argument above.
