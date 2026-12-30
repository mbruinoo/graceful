# Referee A on `src/gracious/BOUND.md` (10^7 k^2 ln(16k) edges; Sonnet, 30 Dec 2026)

**Verdict: stands.** No gap found in sections 2 to 5, and every constant checks. One wording repair is suggested (below).

## Re-derived by hand
- **§2, q >= n/18.** Not-good nodes are at most 6L < 2n/3; the commoner colour has more than n/6 good nodes; each excludes at most 3, itself included. The new I has degree 2, so step B §4 (leaves lie in R) still applies.
- **§3.** Chernoff, Hoeffding (4k e^{-q/(16k)}), McDiarmid and both "Consequences" hold. In McDiarmid the independent variables of the length block are the lengths of the forest inside R. P(x on R fails) < 1/k. Tilt: |lambda| <= 1/(4 sqrt 5) gives Gamma >= e^{-1/2} q/(2k), and the threshold is q/(58.99k).
- **§4.** The Fourier identity, the split of Delta, the matching of characters and the lift to H all hold. The proof in fact gives |eta|^2 <= k Delta/4 when Delta <= 1/8; 4k Delta is only needed for Delta > 1/8, where |eta|^2 <= k/2. Then |f| <= exp(-q Delta/(4e)) <= exp(-q|eta|^2/(44k)) on all of C.
- **Smaller q, far region.** For delta = 1 not every pattern need occur, so Y might live on a smaller lattice. mu <= 1/2 excludes this: the product bound gives |f| < 1 wherever Delta > 0. No extra peaks.
- **§5.** Both Gaussian moment bounds, (a), (b), M1, M2 (L^4 norm, Gaussian concentration, the 9/64 threshold), M3 (ln 3/2 = 0.5493 < 0.55) and the outer ratio (880 pi^2)^{k-1} hold.
- **Step B's unchanged parts.** The colouring, the lattice, (C), Fourier inversion, Lambda* against H, and |zeta| >= 0.22 (now against 2 rho_0 = 0.101) do not use the size of q. The exact formula behind |zeta| >= 0.22 is about the lattice over all patterns, so it survives patterns that are missing from I.

## Constants at the bound (worst case q = n/18)
| k | edges | D / (tilt limit), must be < 1 | M2 | M3 | outer ratio |
|---|---|---|---|---|---|
| 2 | 1.39e8 | 0.730 | 3e-9 | 0.0067 | 6e-45 |
| 8 | 3.11e9 | 0.690 | 1e-21 | 0.0067 | 1e-242 |
| 9 | 4.03e9 | 0.688 | 4e-23 | 0.0067 | 7e-280 |
| 11 | 6.26e9 | 0.684 | 4e-26 | 0.0067 | < 1e-300 |

All conditions hold for every k from 2 to 20000 and at sampled k up to 1e15. The smallest constant that passes is about 4e6 to 5e6, so 1e7 has about a factor 2 to spare; 1e5 fails.

## Numerical attacks (own programs, `work_bound_A/`)
- `lemma.py`: hill-climbing, delta = 1, 2, k up to 16: largest |eta|^2/(k Delta) is 0.16 (allowed 4).
- `point.py`: k = 2, 8, 9, 11 at the theorem's q, even and skewed patterns, target at distance D: the tilt has |lambda| <= 0.02; f e(-eta t)/g averages 1.000000 over 400 Gaussian draws.
- `pieces.py`: the two averages, computed exactly on few skewed free nodes, reach at most 0.81 and 0.98 of their bounds; (a), (b) and the delta = 1 inequalities hold; on 3000 trees min q/n = 1/18 (attained, not beaten).
- `consts.py`: the table above.
- Afterwards the author's `check_bound.py` was run (not read): ALL PASSED.

Not checked: the measurements in §7, the Halasz remarks in §1, the cited outside work.

## Suggested repair (wording only)
"Its sections 1, 3, 4 and the frame of sections 7 and 8 are used unchanged" leaves out the end of step B §2 (choose the colouring so that I is top; patterns; V = V_R + sum; Y and t), which the new text relies on. Name it in that sentence.
