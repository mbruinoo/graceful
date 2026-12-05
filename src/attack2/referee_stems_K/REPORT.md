<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE K — src/attack2/explore/unequal/REPORT.md (unequal-hub bananas B(M_1..M_J) and the (J,B,M) part)

VERDICTS
1. Lemma U0 (offset at a seam is J − q): no gap found. Growth is not used, so the lemma holds for any graceful labelling with the centre at 0.
2. Lemma U1 (block insertion): no gap found. The hypothesis is the right one: the hubs must be ≤ p (part of the seam definition) and each inserted hub's mid must be > p. Repeated hubs need nothing extra. The "Seams" part was only asserted in the report; it is written out below and holds.
3. Lemma U2 (the bases' seams): no gap found. This includes the hooked Family 3, where hub J has no first leaf and hub J+1 has two. Two wording fixes are needed (see W1 and W2).
4. Lemma U3 (explicit σ, π): no gap found, for every r.
5. Theorem A: no gap found in the construction. It proves exactly the item-1 conditions, with J ≥ 3 added. The statement and its follow-up sentence need wording fixes W3 to W6. I found no eligible vector where it fails. The only case the item-1 wording wrongly covers is J = 1, which has no base. (B(M) with J = 1 does have a trivial placement: mid m, hub 1, leaves 2..m−1.)
6. Proposition A0: no gap found. Proposition B1: no gap found. Proposition N2: no gap in the arithmetic, but a hypothesis is missing (see W8). Proposition B2: wrong as worded. Counterexample: (J,B,M) = (2,2,2), K = 4 > J. Centre 0; mid 13 with hubs 1 and 2; mid 14 with hubs 4 and 7; leaves 1:{3,9}, 2:{5,11}, 4:{8,10}, 7:{6,12}. This is a centre-0 growth placement (checked from the definition, b2_example.py). Labels 1..8 are the four hubs plus one leaf per hub, and those leaves have lengths 1,2,3,4, which is exactly B2's hypothesis. The proof silently uses ΣH = K²; here ΣH = 14. The repair is under B2 below.

MACHINE CHECKS
All code is my own, in /home/user/graceful/src/attack2/referee_stems_K/. I wrote the checker from the definition: labels 0..m once, lengths 1..m once, and taken longest first each bracket has exactly one foot on a used vertex. The checker also asserts that the Theorem 7 test agrees with the definition every time. I typed the bases from README §20: Th 20.3 for J = 3, 6, 7; Th 20.6 with Families 1 and 2; Th 20.7 with Family 3. Block insertion, U3 and Theorem A are typed from the report text. I did not read anything in unequal/ or allJ/. Everything runs with python3 -B; nothing is committed and no caches are left.

- test_bases.py, for every J ≤ 79 that has a base and every M ≤ 7:
  - every base is valid;
  - the stated seam is present: (2J,J), or (5,2) for J = 3 and (10,4) for J = 6;
  - the hub shifts h − J are exactly the claimed full or punctured interval;
  - U0 holds on all 2,745 seams of these bases.
  Other results from the same script:
  - Th 20.3 with J = 7 has no seam except the trivial (m,m), for M ≤ 29.
  - Family 4's hub set is not the punctured interval, for J = 10..398. By formula: k−1 ∈ H has shift −(J/2+1).
  - (6,3) is a seam for J = 3 only when M ≥ 2. (12,6) is never a seam for J = 6.
- test_u1.py: I enumerated all centre-0 growth placements of 17 small bananas, 7,477 placements with 11,742 seams. U0 holds on every seam. I then did every insertion with k ≤ 3 hubs, repeats allowed, mids > p, and every valid (σ, π): 37,799 insertions. Every result is a growth placement. (p,τ) and (p+k,τ+k) are always seams. Every old seam survives, unshifted below p and shifted by k above p. In all 117 cases with a hub whose mid is ≤ p, the insertion breaks growth, so that hypothesis is needed.
- test_props.py:
  - U3: bijective with π − σ = t for r = 0..999 (full) and r = 1..999 (punctured).
  - A0: the B(2,1,1) example passes. The A0 identity holds on all 94 layered growth placements found among 9 small vectors.
  - N2: the parity identity holds on the 8 all-odd-hub seams found (a thin sample; the algebra below is the real check).
  - B1: the formulas for ΣH and 2D are exact for J ≤ 11, B ≤ 7, M ≤ 7.
  - B2 (CP-SAT, with and without growth, with "one low leaf per hub" and with "any K low leaves"): solutions exist for (2,2,2), (2,2,3), (3,2,2), (2,3,2). (3,2,2) with one leaf per hub hit the time limit. Adding ΣH = K² makes (2,2,2), (2,2,3) and (2,3,2) infeasible.
- test_theorem_a.py:
  - My eligibility count in the report's ranges is 878, matching the report, and all 878 pass.
  - Larger exhaustive ranges all pass: J=3 sizes ≤ 25 (625 vectors), J=4 ≤ 14, J=5 ≤ 11, J=6 ≤ 10, J=7 ≤ 8, J=8 ≤ 7, J=9 ≤ 6, J=12 and 13 ≤ 4, J=16 and 17 ≤ 3.
  - Random eligible vectors all pass: 3,000 with J ≤ 61 and sizes ≤ 40, and 2,000 with J ≤ 201, sizes ≤ 80 and up to 10 distinct sizes.
  - The offset-J seam survives in every exhaustive case.
  - "Parity condition ⇔ the U_j nest" is confirmed on every multiset in the report's ranges.

WRITTEN-OUT ARGUMENTS (for the README)

U0. Let (p,τ) be a seam. Edges with both ends ≤ p are exactly the edges with upper end ≤ p, so by the seam property they are the τ edges of length ≤ τ. Consider the subgraph induced on [0,p], which is a forest.
- Every hub is ≤ p, so every leaf ≤ p lies in its hub's component.
- A mid ≤ p joins the centre to its hub.
- A hub whose mid is > p has no other non-leaf neighbour, so it heads its own component.
So there are 1 + (J−q) components, and forest edges = vertices − components gives τ = (p+1) − (1 + J − q). Hence c = p − τ = J − q.

U1, labels and lengths. Every edge has an end ≤ p: the centre 0 or a hub. So an edge with upper end > p has lower end ≤ p and gains exactly k. New leaf i has length p + π(i) − b_i = (p − c) + σ(i) = τ + σ(i).

U1, seams. Write ℓ' for new lengths. All hubs keep their labels, which are ≤ p.
(a) (p,τ). Old edges with upper end ≤ p are unchanged and have ℓ ≤ τ. Old edges with upper end > p now have ℓ' > τ+k > τ. A new leaf has upper end p+π > p and ℓ' = τ+σ > τ.
(b) (p+k, τ+k). Old edges with upper end ≤ p keep upper ≤ p+k and ℓ ≤ τ+k. Old edges with upper end > p now have upper > p+k and ℓ' > τ+k. New leaves have upper ≤ p+k and ℓ' ≤ τ+k.
(c) Old seam (p',τ') with p' < p. Here τ' ≤ τ, since τ' counts the edges with upper end ≤ p'. Labels ≤ p' are unchanged and all hubs are ≤ p' already. Old edges with upper ≤ p' are unchanged, with ℓ ≤ τ'. Old edges with upper > p' have ℓ > τ' and only grow. New leaves have upper > p > p' and ℓ' > τ ≥ τ'. So (p',τ') is still a seam.
(d) Old seam (p',τ') with p' > p. Here τ' ≥ τ. Take an old edge with upper end u.
- u ≤ p: unchanged, ℓ ≤ τ ≤ τ'+k, and upper ≤ p+k.
- p < u ≤ p': new upper u+k ≤ p'+k, and ℓ' = ℓ+k ≤ τ'+k.
- u > p': new upper > p'+k, and ℓ' > τ'+k.
New leaves have upper ≤ p+k ≤ p'+k and ℓ' ≤ τ+k ≤ τ'+k. So (p'+k, τ'+k) is a seam.
(e) p' = p forces τ' = τ, which is case (a).

U1, growth and the role of "mid > p". If a mid is ≤ p, its mid–hub edge has length ≤ τ, which is less than every new leaf length; that is why the hypothesis is needed. Repeated hubs need nothing extra: the new labels p+π(i) are distinct and the new lengths τ+σ(i) are distinct.

U2.
- Th 20.6 and 20.7: [1,2J] = H ⊔ (first leaves), with first-leaf lengths 1..J. This holds in the hooked case too, because there are still J first leaves, two on hub J+1 and none on hub J. Dealt leaves are ≥ 2J+1. Mids are JM+e ≥ 2J+1 in 20.6, and ≥ JM+J ≥ 3J in 20.7 because M ≥ 2. So (2J,J) is a seam, with q = 0.
- J = 3 (5,2) and J = 6 (10,4): checked against §20's formulas exactly as the report says. Mids are ≥ 6 and ≥ 12 respectively, for every M ≥ 1.

U3.
- Full interval: t ∈ [0,r] gives σ = t+1 ∈ [1,r+1] and π = the odd numbers 1..2r+1. t ∈ [−r,−1] gives σ ∈ [r+2,2r+1] and π = the even numbers 2..2r.
- Punctured interval: t ∈ [1,r] gives σ ∈ [1,r] and π = the even numbers 2..2r. t ∈ [−r,−1] gives σ ∈ [r+1,2r] and π = the odd numbers 1..2r−1.
- In both cases π − σ = t.

Theorem A.
- Hub shifts against Theorem 20.8:
  - Families 1 and 3: H = [k+1,3k+1] with J = 2k+1, so the shifts are [−k,k].
  - Family 2: H = [k,3k]∖{2k} with J = 2k, so the shifts are [−k,k]∖{0}.
  - J = 3: hubs {2,3,4}, shifts [−1,1]. J = 6: hubs {3,4,5,7,8,9}, shifts [−3,3]∖{0}.
  - Family 4 is not an interval, so J ≡ 2 (mod 4), J ≥ 10 is rightly excluded.
- Nesting:
  - punctured radius a ⊂ punctured radius b, and full a ⊂ full b, when a ≤ b;
  - punctured N/2 ⊂ full (N'−1)/2 when N < N';
  - a full interval contains 0, so it never sits inside a punctured one.
  So the U_j nest exactly when the parity of N_j never goes from odd back to even. That is "at most one n_j odd" (exactly one when J is odd, since Σn_j = J), and "all n_j even" when J is even.
- Each insertion leaves (p,τ) a seam of offset J (U1 (a)), and every mid is still > p, so U1 can be applied again.
- Telescoping: a hub with shift in U_j∖U_{j−1} gets v_r + Σ_{i≥j}(v_i − v_{i+1}) = v_j leaves, and there are |U_j| − |U_{j−1}| = n_j such hubs.

A0. Centre–mid lengths are S+J+1..m, so ΣH = J², and 2D = Σ_h M_h h − JS + J(J−1)/2. This is the report's identity, and the parity follows.

B1. ΣH = BΣmids − Σ_{k≤K}(KM+k) = K(K+J)/2. Then 2D = (K/2)[(J−1) − MJ(B−1)] < 0 for B ≥ 2.

B2 (repair). Assume one low leaf per hub. Comparing sums above 2K then gives K(3K+1)/2 = BΣmids − MΣH. With ΣH = K², and using Σmids ≤ J(m − (J−1)/2) where m = J + K(M+1), this contradicts K > J. Without ΣH = K², the identities only give ΣH = K(3K+1)/4 + D, and the bound fails (counterexample above). So B2 needs the hypothesis "the hubs have a §20-type slot pairing (forcing ΣH = K²) and one low leaf per hub". The hooked case, with one hub having no low leaf and another two, is not covered and needs its own computation.

N2. The arithmetic is correct. A full row at a seam of offset a gives Σ(alive hubs) = Σ(label − length) = a·a. Successive differences then force the hub that dies at step a to be 2a−1. But this forces hubs {1,3,…,2J−1} only if hubs die one at a time and a full-row seam exists at every a. With all hubs odd, the parity count ⌊p/2⌋ + q_odd = ⌈(p−J+q)/2⌉ gives q ≥ J−2, i.e. a ≤ 2.

WORDING FIXES BEFORE "Proved"
W1. Theorem A, Construction says "insert … at the seam (2J, J)". It should say "at the base's offset-J seam: (2J,J), or (5,2) for J = 3 and (10,4) for J = 6". (6,3) fails at J = 3, M = 1, and (12,6) is never a seam at J = 6.
W2. U2: "Theorem 20.3's J = 7 formula has no seam" should read "has no seam other than the trivial (m,m)".
W3. Theorem A's "Statement" never states the conclusion. Write it out: Let J ≥ 3, with distinct sizes v_1 > … > v_r and multiplicities n_j. Then B(M_1..M_J) has a centre-0 growth placement in either of two cases:
   (a) J is odd, exactly one n_j is odd, and v_r ≥ 2 if J ≡ 3 (mod 4) and J ≥ 7;
   (b) J ≡ 0 (mod 4) or J = 6, and every n_j is even.
W4. Item 1 and the hub-shift list say "J odd" and "J ≡ 1 (mod 4)". Add J ≥ 3, and J ≥ 5 for J ≡ 1 (mod 4); J = 1 has no base. The Range paragraph should also list J = 2 as not covered.
W5. "For odd J this covers every vector with at most two distinct sizes", and "almost equal … fully covered", are both overstated: for J ≡ 3 (mod 4), J ≥ 7 they need minimum size ≥ 2. For example, {1,2} at J = 7 is not covered.
W6. Mention that Theorem A needs, and gets, U_r = the base's full hub-shift set.
W7. B2: add the missing hypothesis (ΣH = K², e.g. from a slot pairing, and one low leaf per hub) or mark it Fails with the (2,2,2) counterexample. The sentence "So the top must bend, and so must the bottom" should go until B2 is repaired.
W8. N2: state the hypotheses (hubs die one at a time, a full-row seam at every a, dead mids below). Then present it as "all hubs odd ⇒ every seam has q ≥ J−2".
W9. Lemma U1, Lengths: "every edge has its lower end ≤ p" uses the centre at 0 as well as the hubs; say so.
W10. Novelty: the report says it is unchecked against the literature. Any README entry must keep that, and keep the classical credit for the gracefulness of bananas (Sethuraman–Jesintha).

FILES
/home/user/graceful/src/attack2/referee_stems_K/:
- core.py: checker, bases, insertion, U3, Theorem A
- test_bases.py
- test_u1.py
- test_theorem_a.py
- test_props.py (pass any argument to run the CP-SAT part for B2; about 7 minutes)
- b2_example.py
