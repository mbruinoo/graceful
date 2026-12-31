# Referee A: the matching lemma, section 3 of notes/proofs/distinct_B_31dec.md (31 Dec 2026)

**Verdict: small repairs.** The lemma is correct and what Theorems 1 and 2 feed it satisfies its hypotheses,
with one ln n as stated. No gap in the argument's substance was found. Scope: the matching lemma and its use
in the round lemma; (F1)-(F4), the loads, the reserve and the rest of both theorems were not refereed.

## Repairs, in order (the first gap first)

1. **Delta need not be an integer.** The proof uses t = 1, ..., Delta - deg(v) and "every point is in exactly
   Delta triples", and the round lemma calls it with Delta = Gamma*D(1 + C*lambda), which is not an integer.
   Fix: replace Delta by floor(Delta) first. Degrees are integers, so the hypothesis survives;
   1 - deg/floor(Delta) <= 1 - deg/Delta, so the conclusion only gets stronger; eta changes by a constant.
2. **Failure probability against eta.** "+ n^(-9) <= C*eta" needs eta >= n^(-9), but Delta <= n^C allows
   eta ~ n^(-C/3). Fix: take failure n^(-K), K large in terms of C (Freedman allows it). Harmless here, Delta <= n.
3. **Say what happens when a degree bound fails:** stop the bites. The estimates are then on the event that
   the bounds held up to bite i, and "no triple is favoured" needs no extra error term.

## Checked line by line, no gap

* Trivial case eta > 1/C: all deg <= Delta, so the right side is at least |A|.
* Regularisation: (z, t) is determined by any two of the three new points (r odd, 1 <= t <= Delta < r); new
  pairs differ from old ones; every degree is Delta; codegree <= P since P >= 1. Point set stays polynomial.
* Survival is exactly s_i: escape probability lies in [s_i, s_i + 2*eps*delta_i + eps^2], so the coin is
  at most C*eps*(eps + delta_i).
* Degrees: Z uses no choice that decides whether v survives, so conditioning on survival is free. Mean
  s_i^2 D_i (1 +- delta_i)(1 +- C*eps*P/D_i). Lipschitz 3P, sum c_f <= C D_i^2, variance C*P*eps*D_i for
  selections and coins. eps*D_i >= P*L follows from p_i > A0 (P/Delta)^(1/3).
* Accumulation: (1 +- delta)(1 +- e) is relative to s_i^2 D_i = D_(i+1), so errors add. Sum of 1/p_l <=
  C/(eps*p_i); sqrt(P L/(eps*Delta)) = (P/Delta)^(1/3) exactly. C does not depend on A0, so A0 can be chosen last.
* Missed points: p_T + sum p_i C eps(eps + delta_i) <= C*eta, using eps*p_i <= p_i - p_(i+1), eps*T <= C L
  (this is where the one logarithm enters).
* Favoured triples: union bound of degrees minus three codegrees; sum eps*P/D_i <= C*P/D_T. Correct.
* End: matched in the copy by any triple minus matched by a new one, at most (Delta - deg)(1 + C eta)/Delta.

## Use in the round lemma and the theorems

* Three disjoint classes of points (nodes, numbers, lengths), polynomially many; Delta <= n^C; P = 2*kappa >= 1.
* Two points fix at most one triple for (node, number) and (node, length); at most 2*kappa for (number, length).
* eta = (2 kappa/Delta)^(1/3) ln n <= C (kappa/D)^(1/3) ln n, which is the first term of lambda.
* Degrees after removal are at most Delta at all three classes; the uncovered count comes out as
  C((Gamma - 1) + lambda) qM.
* kappa <= h for j >= 1 and C(k*/m + L) for j = 0 (or the degree bound) is what sections 4 and 6 use.
  The tight exponent in section 6, (k*/(m q^2 B))^(1/3) = 12.2c against 11.5c, leaves room for one ln n.

## Program (work_matching/nib.cpp, output nib.out; own code)

The proof's eps = (P/Delta)^(1/3) ln n exceeds 1 at any size that runs, so **the constants and the exponent
1/3 are not tested.** The bites were run with eps = 0.1 and 0.03, stop at p = (P/Delta)^(1/3), and a survival
level estimated from the current degrees rather than the proof's fixed delta_i. Delta up to 729; random
regular, cyclic, node families with common neighbourhoods (P up to 16), disjoint dense blocks, thinned and
half-thinned systems passed through the proof's regularisation (degrees and codegrees confirmed exactly).

* A greedy random matching on every admissible system: uncovered share <= 0.18 (deficiency not even subtracted), always
  below 0.6 (P/Delta)^(1/3).
* The bites: a given triple matched with probability at most 0.70/Delta (lemma: (1 + C eta)/Delta). Uncovered
  minus deficiency was up to 3.9 (P/Delta)^(1/3) at eps = 0.1 and 2.8 at eps = 0.03, within C ln n times it;
  the ratio grows with Delta at fixed eps, as expected when eps is not scaled down.
* **Control** (codegree Delta/2, four pairwise-meeting triples on six points, repeated; a multiset):
  uncovered stays 0.50 with deficiency 0 at Delta = 64 and 256. The codegree hypothesis matters and the
  test sees it fail.
