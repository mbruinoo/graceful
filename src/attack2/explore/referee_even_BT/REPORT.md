<!-- Helper hand-back, saved verbatim by the coordinator. -->

Verdict: no gap found. For every beta >= 1, s >= 1 and even k = 2p >= 2, the proposed placement is graceful, is a placement of F(beta,s,k) with c at 0, and is buildable. I wrote the full argument myself in /home/user/graceful/src/attack2/explore/referee_even_BT/PROOF_even.txt and checked it with my own code, /home/user/graceful/src/attack2/explore/referee_even_BT/check_even.py. I used §1 of PROOF.txt (band lemma) plus Lemma LR and Lemma IC from the README, and nothing from other directories. Nothing was edited elsewhere and nothing was committed.

**Argument, step by step**
- **Labels:** c at 0, B_b at b (b = 1..p), centre leaf at m−p, T_τ at m−p+τ (τ = 1..p), m = (s+1)k+1. The band p+1..m−q has q = p+1 and sk positions.
- **Word:** each copy j reads T_p … T_1 B_p … B_1. So position p+jk+t holds a leaf of T_{p+1−t} for t ≤ p and of B_{k+1−t} for t > p.
- **Edge lengths:** with λ = length − p, a T-leaf has λ = (s−j)k + 2 − 2t and a B-leaf has λ = (j−1)k + 2t − 1.
  - T-leaves take exactly the even values of J_{s−1−j}, and B-leaves take exactly the odd values of J_j.
  - J_0 … J_{s−1} partition 1..sk, so the band lengths are p+1..p+sk.
  - The c-edge lengths are 1..p and m−p..m, so the placement is graceful.
- **Band conditions:** (i) B-lengths increase with position and (ii) T-lengths decrease with position. I re-derived both directly.
- **Chain condition:**
  - For a B-leaf in copy j, A = (j+1)p and L = (s−1−j)p + c with 0 ≤ c ≤ p.
  - Then A−L = ep − c with e = 2j+2−s, and the interval centre is (sp+c)/2.
  - The nested-interval inequality |c1−c2| ≤ |D1−D2| holds in every case: same j, different j with e1 ≡ e2 (mod 2), and e1 ≥ 1 ≥ e2 with e1+e2 equal to 0, ≥ 2 or ≤ −2.
  - The argument is the odd-k one with w = p. Parity of k only enters in the labelling, not the chain.
  - I also re-derived the removal order from the chain and the pair rules.
- **β > 1:** insert a new label at gap m+1. No bracket crosses it, so Lemma IC gives r = m+1, hung on old label 0. This is a top insertion that shifts no label, so c stays at 0 and the result is buildable. Theorem G is not needed.
- **Centre leaf:** it is a top-block vertex with no leaf of its own. The band lemma never needs every block vertex to have leaves, so this is fine.

**Computation (own code, from the definitions)**
- **Sweep:** β = 1..3, s = 1..6, even k = 2..30 gives 270 cases. All are graceful, have shape F(β,s,k), have c at 0, and are buildable. Buildability was checked by greedy peeling with Lemma LR evaluated from its definition on the shrinking placement.
- **Chain replay:** for all 90 (s,k) pairs at β = 1, the code checks (i), (ii), the A and L formulas with 0 ≤ c ≤ p, and the chain of I(v). It also replays the explicit removal order with LR checked at every step, ending in a nested star at 0. All pass.
- **Large cases:** (β,s,k) = (1,1,60), (1,3,50), (2,2,40), (1,8,20), (3,1,80), (1,5,36) all pass, up to m = 217.
- **Control:** with the centre leaf moved to label m, the placement is not graceful in all 9 cases tried (k = 2, 4, 6; s = 1, 2, 3), so the checker does fail wrong placements.

**Not covered**
- β > 3 was not run; the argument is uniform in β.
- The referee_arms_BR claim that this layout is the only band layout of its form was not re-run, and nothing relies on it.
- Cosmetic only: the letter c is used both for the centre vertex and for the count in L, as in PROOF.txt.
- Status: this is one referee's finding. The claim is Proved only once a second referee also finds no gap.

Files are in /home/user/graceful/src/attack2/explore/referee_even_BT/:
- PROOF_even.txt
- check_even.py
