# Referee A: `src/blurred/BELOW_HALF.md` (31 Dec 2026)

**Verdict: stands, small repairs.** No gap found that breaks Theorem 1 or Theorem 2.
`TIGHTER_CONSTANT.md` is not refereed here: the acting helm moved it to another referee.

## Repairs (the first one comes first in the text; none changes 1/320)

1. **Section 5, result (2): "light mass begun is v·M_ℓ up to KX" is too strong.** v is the share of *steps*. Steinitz gives
   steps = k·(average) up to 3X and light mass = k·(average) up to 3X, so light = r·steps up to **KX(1+r)**, r = M_ℓ/S ≤ R.
   The uses survive: (4)(i) needs XR ≪ ωS (1/2 + 6a against 1 − 78a); (4)(iii) becomes y·r + KXR ≤ KyR for y ≥ X, as stated there;
   (7) needs only low minus high (direct from the signs, ≤ 9X) and mass in a window of KωS steps (≤ KωRS + KXR ≤ Kωn).
2. **(4)(i): "all ≤ Kω/w" should read KωR/w** (mass in a time window, and item 1). δ̄ = KθR log n still contains it.
3. **(7), variation of g: the reason given is not right for the actual lengths.** "The lengths go up and down only as time passes the two ends"
   holds for model time, not for T(φv) − T(v) with uneven z. The bound is right: for each window partner φ is increasing, and on the set of v whose
   box contains step i, T(v) and T(φv) each increase by at most the maximal length, so the variation of the length is at most twice that maximum.
   For the end partner φ(v) is decreasing and the length is monotone. Then var(1/length) ≤ 2·max/min², as used.
4. Lemma 5, Y ≤ 2w(1+r): needs ∫₀^w (1 − t/w) = w/2. Bounding that term by 1 gives only about w(2 + 3.3r). Say so in the proof.

## The places pushed

* **(4)(iii).** Holds (with item 1). Rest-boxes before the last X steps are solo boxes of length ≥ y at distance y; θR per doubling.
* **(6).** Holds. Rate at i* ≥ 1 − 2/Z; change over τS steps ≤ K(τ+ω)R/w + KθR log n ≤ 2ζ; ψ ≥ 1/(16ζR); Lemma 2 is applied in the right
  direction (maximum z, comparison z⁰). Result w³ ≤ KωR⁹ log n: exponents −27 against −28. K absorbs, for huge n only.
* **(7).** Holds (with item 3). g is the same function for low and high hubs once each hub at share v is put at the step of share v;
  this uses that π is symmetric with uniform marginals, which I checked from section 6 (half-weight window hubs at t < w match the ones arriving at t + w).
  Moving hubs back costs KωR/w twice (lengths, and which boxes contain i).
* **Lemma 3.** Holds. The slot cells use planned hub numbers, which are fixed data before rounding, so nothing is circular; the actual hub number
  is within Kρ of planned by the node rows, which Lemma 4 absorbs. Column sum (M+1)(2h+2), fewer than f rows, prefix error as stated.
* **Order of constants.** No circle. K in (7), (8) uses (6) only as z ≤ 1000R, and ρ̄ ≪ θ for large n whatever K₃ is; then K₃, K₀, K₁, K₂, n.
* **Continuity of the map.** Holds. Boxes are fixed sets of steps; π depends on r and w only, not on (ρ, ℓ). g_i > 0, so z is continuous (Lemma 1);
  κ = weight/Z_J with Z_J > 0; B_i ≥ g_i/z_i > 0 at every point of the set; D, P, Q are continuous. Monotonicity of P, Q is not needed for
  continuity, and follows anyway from (6), (7). At a fixed point the ρ terms make the total length consistent with every contact used once.
* **(8), (9), (10), section 9, Theorem 2.** No gap found. (10)'s Cauchy–Schwarz bound closes on itself (A² ≤ ε(2 + 2A)).

## The cited theorems

Used: (i) vectors of norm ≤ 1 in d dimensions with sum 0 can be ordered with partial sums ≤ d (any norm), d = 3; (ii) signs with all partial sums
≤ 2d − 1, d = 5, so 9. Both statements agree with a web search summary ([Ambrus, Bárány, Grinberg](https://arxiv.org/abs/1502.04027),
[a note on the Steinitz lemma](https://arxiv.org/abs/2505.09465)); the 1980 and 1981 originals were not read. The hypotheses are met: each coordinate
divided by its maximum (rich pieces removed gives contacts ≤ ωC; v − average stays within norm 1), and all five signed quantities change sign when a piece is turned round.
Ordering does not depend on the sides, so (i) then (ii) is allowed.

## Programs (`work_half/`; mechanism at small parameters, nothing about the theorem's bound)

`row.py`, `big.py`, `control.py`, written from the text, w = 0.06, θ = 0.08; a greedy balance stands in for (i) and (ii).

* Lemma 5 for w, rw ≤ 1/8: v_m(1+r)/β ≥ 0.86, v/((1+r)v_m) ≤ 1.16, v ≥ v_m, V′ ≥ 0.86.
* Rows where the map converges (N = 200, L = 14; N = L = 60 and 100, even order): contacts used once to 4·10⁻⁹, p, q ≥ 0, slot law = tag law to 2·10⁻⁸ contacts.
  **Control:** high hubs' contacts spread in P instead of Q: gap 0.67 contacts.
* Real trees rounded and numbered, error for row plan / steady filling / contacts at the hub: n = 6,049: 18 / 71 / 5; 6,478: 24 / 24 / 13; 17,905 (√n = 134): 15 / 52 / 22.
  At these sizes the clumps are mild, so "at the hub" is often as good; this does not separate the row plan from the naive one.
* **Did not converge:** N = 60, L = 12 (residual 0.8, both orders) and uneven order at N = L = 60, 100 (0.03, 1). These are outside the proof's range of parameters
  (θ, w are not small powers), and the program clips ℓ at 0 and ρ at −0.5, which the proof's map does not. `big.py` hit the time limit after N = 100; `row.py` after N = 200.
* Lemma 3's rounding was not implemented (stratified random rounding was used).
