# Fresh reading of "Every tree: every length right up to an arbitrarily small power of n" (31 Dec 2026)

Page read: [`small_power_B_31dec.md`](small_power_B_31dec.md), at commit 5e61756, from the page alone.

**Verdict: stands, with small repairs in wording. No gap found.** Theorems 1, 2 and 3 follow from what is written, with the stated exponents. I re-derived every displayed formula in sections 1 to 7 by hand and tested the separate steps with small programs of my own. No status is set here.

## Small repairs

None changes a statement or a constant.

1. **Drafts need finitely many options** (section 5). The choice lemma is for finitely many options, but the drafts are "even over" a stretch of time. Say: an option is a cell and an orientation, its chance is the even chance of that cell, and the draft stands at the middle of the cell. Then "no draft is itself a moment" is automatic too, as the cells are cut at the moments.
2. **(5) inside a cell** (section 5). "A cell expects at most about one set and does no harm" needs its reason. (5) is used for functions with signs only at moments, which are cell borders. At other times it is used only for a ≥ 0, where the sum lies between its values at the two borders; these expect a difference of at most about max a ≤ Lā.
3. **The letter u** has three uses: nodes in U\*, the coordinate vector of a set, and a coordinate in (5). In section 7, "x + u + δ" stands a few lines from "E units", which are defined through the other u. Rename one. Likewise S (largest set), S_C (a cut) and S_I (a sum in the clock).
4. **(0), first condition** has R where the use, "ΛS/(K(R+1))", needs R+1. Harmless, as R+1 ≤ 2R and K may change; one word would do.
5. **(b), positive sums.** The remark in brackets covers intervals of levels below ℓ. For level ℓ itself add: C_ℓ of a stretch is 2x_j(m), positive by (7) and (a), as M_F is far above √(rL)·E.

## What was checked, step by step

| step | result |
|---|---|
| Counting lemma, both stretch lemmas | Hold |
| Choice lemma | Holds. Fewer than f/2 rows and at most f/2 items for f open options; error 2b per row, one row per level |
| Lemma 1 (cutting) | Holds. At most k−1 marks by size, at most k+1 with Q and the root, at most 2k+1 after closing. Q_P has at most two nodes, so the next cut may start |
| Edges only to the parent set; identity (1); at most D layers | Hold. The last from k^D ≥ n |
| Theorem 2 from Theorem 3 | Holds: c = s = 1, e = 0, so (1) reads 0 = 0 |
| Lemma 2 (sorting) | Holds. Size of the entries, factor 1−t, the case t = 1 (the determinant falls by q² ≥ 1), at most half thrown out, at most λ+1 families per height |
| Constants, (0), Λ ≤ (KDλ)^(2^(D+2)+1) | Hold, with K absolute. The powers of r, λ and 2^D match on both sides of each condition |
| Given-up edges, (2) | Hold: exactly Σ_Z(c−1) − Σ(c−1) over child sets of U\*, at most z\* |
| Parents before children, (4) | Hold |
| Groups and telescoping, (6), (7), last stretch with x\* | Hold. The total of a family is exactly 2(x₀ + … + x_(J−2)) + 2x\*, which the clock needs |
| Both orientations expect the same, (8) | Holds |
| Clock, (9) | Holds. Every node in a family counts once, also below a set in Z |
| (a) rates | Hold. The loss multiplies along heights only, at most D−1 times: this is what makes the long list of families harmless |
| (b), (c) moments move little | Hold. Signs, the split into the two kinds of old mass, and the lower bound for S_I + Q_I are right |
| "Lengths" | Holds. An interval that was not cut at a step was not made there, so the bound comes from the step that made it |
| Order of the induction | Not circular: (a) at ℓ uses (a) for parents and (c) for earlier steps; (b) at ℓ uses (a) at ℓ and "Lengths" |
| Shares in [0, 1] | Hold. The leading terms cancel; Γ ≥ M_F/2 |
| (10) | Holds, with half of each colour amount at each end |
| (11), Step 1 | Holds, signs included: e + c − s = (c−1) − b; the two large sums cancel at the moments and leave only −2Π(z), between −z\* and 0; U\* gives between 0 and u |
| (11), Step 2 | Holds. In each lane, for a fixed orientation and relative orientation, parent time and child time are both monotone along the drafts, so the edges counted differently lie in one piece of time |
| Real numbers, final count, 2u + z\* + 3δ + 2 | Hold; the ranges for one node in U\* and for two nodes at one end are right |
| ε form and rate n^((1+ε)/log₂ log₂ n) | Hold (for ε < 1; larger ε follow) |

## Own programs

Written from the page only and not committed, as I was asked for one file.

* **Cutting:** 3,000 random runs (paths, stars, random, deep and mixed trees, n ≤ 3,000, D ≤ 12). Every claim of Lemma 1, identity (1) and the number of layers held.
* **Choice lemma,** by its own proof: 200 random systems, largest error 0.45 of the allowed 2b.
* **Sorting:** 30 random tables with rare large entries; the number of steps stayed within the bound.
* **Constants:** the conditions (0) for D ≤ 39 and λ from 1 to 10⁹. Without K₀ and K they miss by at most a factor 2^4.5, so an absolute K₀ is enough on this range; by hand, for all D and λ.
* **Sections 5 to 7** on planted trees: three layers, six given families, sets of 1 to 6 nodes, 27% of the sets joined by two edges.

| n | M | error | #(slots < x) − x |
|---|---|---|---|
| 204,322 | 200 | 1,728 | −1,791 to 1,801 |
| 405,984 | 200 | 1,717 | −1,625 to 1,808 |
| 814,791 | 200 | 2,053 | −1,541 to 2,007 |
| 678,332 | 250 | 2,127 | −2,065 to 2,021 |
| 678,332 | 1,000 and 800 | 6,937 | −6,563 to 6,757 |
| 677,755 | 1,500 | 13,599 | −12,412 to 12,640 |

M is the number of sets per group and orientation. The error follows M times the set size and hardly changes when n grows fourfold, as the proof says. *Control:* giving child sets the orientation opposite to their parent's raises the error from 6,937 to 309,647.

**Limits of these runs.** The families are given, not found by Lemma 2, and are not all regular: a quantity that sits on a few sets could not be balanced in some groups. At small M the formula for θ left [0, 1] for up to 12% of the sets (5 of 299,050 at M = 1,500). The drafts use even rounding, not the choice lemma. With all shares ½ the error did not rise (978 against 1,108 in one run), so the runs do not show that the shares are needed.

## What I could not check

* **The theorem at its own constants.** Λ is far too large for any run, so the bound rests on the written argument alone.
* **Novelty and credit.** I made no literature search and opened none of the linked pages, programs or outputs. Sections 8, 9 and 11 were read but not verified.
* **The comparison with 6/13** in the opening, which is another page's result.
