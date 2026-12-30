# Reader B on the smaller bound: the attack, written first (30 Dec 2026)

The clean proof follows in this file.

## 12. The attack: trying to break it
Written and committed before the clean proof. **No break found.** Section numbers are those of this file. What had to be said more carefully is marked →.

**(1) The split M1, M2, M3 and the outside.**
* *Do the four parts cover the cell once?* Yes: M is the ball |η| ≤ ρ₀, which lies in C; M3 is the part of M with |h|²_Γ > T₀; the rest of M is cut by Q ≤ 1 or Q > 1.
* *Is |f| ≤ g^{2/3} used where it is false?* It needs |X_u| ≤ 1, so it holds on M only; far out it is false (control in `averages.py`). M3 is inside M, and outside M only the bound of section 7 is used.
* *Can e^{Q/6} on M2 beat the tail of Q?* The tail is only exp(−√t/(8√s\*)), weaker than e^{t/6} for large t. It is saved by the cap Q ≤ Σm₂ ≤ T₀, which again needs |X_u| ≤ 1, together with s\*T₀ ≤ 9/64. So T₀ must be of smaller order than q/k: it is of order k, and q/k is of order k at least 5·10⁵ times larger.
* *Can the integrand be negative on M1?* T may be large at some points of M1. The bound Re ≥ 1 − T²/2 − 0.4Q is then negative but still true, and only its average is used.
* *Is the point η = 0 the only peak in C when some patterns are missing (δ = 1)?* If the free nodes missed too much, |f| could be 1 elsewhere in C. The bound μ ≤ 1/2 excludes it: it gives |f| ≤ exp(−qΔ/(4e)), and Δ is defined with *all* patterns, so Δ > 0 off H.
 With one pattern only, the inequality fails (control in `counts.py`), so μ is needed.
* *Is λ allowed to depend on x?* Yes: x on R is fixed before λ, and nothing is averaged over R afterwards.
* *Does the tilt spoil the third moments?* No symmetry of the law is used; T is bounded through s\* only, and λ enters only through the factors e^{±1/2}.
* → `BOUND.md` says that step B's sections 1, 3, 4 and frame are reused; the end of its section 2 (choice of the colouring, patterns, Y and t) is reused too, as referee A noted. Here everything is written out.
* Tested for k = 2, where the cell is flat, by direct integration at the theorem's own size, with uneven patterns and the wanted counts at the largest allowed distance (`regions.py`).

**(2) Does a constant hide a k?**
| constant | where a k could hide | outcome |
|---|---|---|
| 1/18 | none: only degrees are counted | attained by the path of 18 nodes |
| 4kΔ | sums over k characters | only Σa = Σb = 1 and the largest terms are used; the k is the passage from averages to the norm |
| r₁ = 1/(4√5) | was of order k^{3/2}/√q in step B | now fixed; it asks D < q/(59k), which is q of order k² (times the logarithm in D²) |
| s\* | largest over smallest spread of Γ | 33k/q; uses \|Z_u\|² ≤ 10 for every k |
| ET² ≤ s\*r/2, EQ ≤ 3s\*r | dimension r | r = 2k − 2 enters once, so both are at most 200k²/q |
| T₀ = 3.3r + 30 | grows with k | needed: \|h\|²_Γ has mean r. 3^{r/2} is beaten since (ln 3)/2 < 3.3/6 |
| 1/2 in EQ^{1/4} ≤ 1/2 | Q^{1/4} grows with the dimension | its mean is at most (200k²/q)^{1/4} |
| (880π²)^{k−1} | constant to the power k | beaten by e^{−15k}; this is the second place that asks for q of order k² |
| ∫g ≥ (r/(10πq))^{r/2} | determinant of a 2k − 2 by 2k − 2 matrix | arithmetic and geometric mean of the eigenvalues; then r ≥ k |

So q ≥ 5.5·10⁵k² is enough for section 8, for every k at once, and the logarithm is used in section 5 only.
→ `BOUND.md` rests "for all k" on a program up to k = 3000 and a remark. Section 8 below has the bounds by hand for every k ≥ 2.

**(3) The passage to sums.** The smaller bound carries over in full. The proof below treats both versions at once, by letting a pattern hold *minus* the neighbour's number in the version for differences. Only the condition (C) and the choice of the wanted counts differ.
