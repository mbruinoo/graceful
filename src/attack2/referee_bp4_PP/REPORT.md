<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee PP: bp4 (J ≡ 7 mod 16) and bp3 Lemmas A and B

I found no gap in any lemma. The result holds: for every J ≡ 7 (mod 16) with J ≥ 55 and every M ≥ 2, S(J,3,M) has a centre-0 growth placement. There is one factual slip in bp4's prose and two wording repairs.

The harness refused to write `REPORT.md`, so this message is the report. My programs and logs are in `/home/user/graceful/src/attack2/referee_bp4_PP/`. I edited no other file and did not read referee QQ's report.

**Verdicts**
- **bp3 Lemma A: no gap found.** This is the second referee after LL. I checked the direction that is used, (I)+(II) ⇒ BP_J, against the README's statement of BP_J with the Family 3 hubs [k+1, 3k+1].
- **bp3 Lemma B: no gap found.** Re-derived by hand for both parities of J. My own recoding (`lemmaB_pp.py`) holds for every J = 5..3000.
- **Lemma F (frame): no gap found.** Every count, parity, distinctness and image step checks for odd k ≥ 11.
- **Index reduction (§3): no gap found.** I re-derived U, V_o, V_e, D_o and D_e by hand from Lemma F, including the holes 1 and 2−K for D_o and 0, −3 and K−2 for D_e. `certify_pp.py` also recomputes them by brute force from Lemma F's cells for i = 0..39.
- **Lemma C: no gap found.**
  - **Is `prove.py` sound?** Yes, and identity of linear functions is enough. Piece lengths are n + a_n·i with n ≥ 1 and a_n ∈ {0,2}, so they are ≥ 1 for all i ≥ 0. A walk that overshoots can never report success. The hole and interval encodings match §3. The parity split is valid because D = 4 is even.
  - **Checks it leaves implicit:** it does not check the lengths, the disjointness of the set's intervals, or that the holes are interior. All three hold.
  - **My own certificate uses a different method.** It checks that every pair of end points keeps its order for all i ≥ 0 and that all slopes are even. It then checks the identity by brute force at i = 0 and at one large i where every gap that can open is at least 3 wide. All five sets pass.
  - The table I typed by hand from the report equals `fam_K1mod4.json`.
- **Theorem and chain: no gap found.** The chain is Lemmas F, C and B, then Lemma A, then BP_J with the Family 3 top, then Lemma 22.22, then Lemma 22.1 for M ≥ 2.
  - `core_pp.py` builds everything from the README definitions with no bp3 or bp4 code. It checks the Theorem 20.7 hypotheses, the BP_J sums, (T)/(B)/(S)/(K)/(P)/(O), and the tree itself: spider shape, labels 0..m, lengths 1..m, centre at 0, and the longest-first growth order.
  - Every case passes: J = 55, 71, 87, 103, 119 and 215 at M = 2..12; J = 1015, 2007 and 4103 at M = 2..8; every J = 55+16i up to 1655 at M = 2..5; and J = 55, 71 at M = 2..60.
  - As negative controls, both checks rejected all 793 perturbed cores.

**Repairs needed in bp4's report**
1. §4 says "lengthening 10 of the blocks"; the true number is **8**. This fits |U| growing by 16 per step.
2. The Theorem's sentence "via Lemma 22.1 and Theorem 20.8" should also cite **Lemma 22.22**. LL raised the same point for bp3.
3. §5's parity and flow lemmas are not used by the Theorem and I did not referee them.

**README impact:** §22's "Result" says there is no A = 3 formula yet, and the "Open: a formula for BP_J" line says the same. Both need updating, because a formula now exists for J ≡ 7 (mod 16), J ≥ 55.

Files are in `/home/user/graceful/src/attack2/referee_bp4_PP/`:
- `table.py`
- `core_pp.py`
- `certify_pp.py`
- `lemmaB_pp.py`
- `negctl_pp.py`
- logs: `core_*.log`, `certify.log`, `lemmaB.log`, `negctl.log`
