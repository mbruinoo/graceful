<!-- Helper hand-back, saved verbatim by the coordinator. -->

I wrote the proof document `/home/user/graceful/src/attack2/explore/why44/PROOF.md`. I found no mathematical gap. Two steps in the sources were wrong and are replaced, and the hand-proof threshold changes to m ≥ 479 (L ≥ 476). Everything below that threshold is covered by exhaustive search from two programs whose per-L deal counts agree exactly. The status line reads as you specified: "Status: complete argument modulo the finite computations listed in §5; awaiting referees."

**Steps in the sources that were wrong or changed** (listed prominently at the top of the document):
1. **Threshold.** The helper's "m ≥ 520 / L ≥ 517" does not fit its own "a or b ≤ 65", which would need m ≥ 543. With the shadow bound 5D+2 (not 5D+1), K = 57, and Claim K holds for m ≥ 8K+23 = 479. EE's 480 is the same argument with one unit of slack.
2. **Sub-case D = 2 with `a` the interior label.** The helper says this case "forces a or b ≤ 65". That is false: here a ≈ m/2. I solved the two shadow equations in all four side/matching cases and got m ≤ 66, 78, 40 and 28, so the case is impossible for m > 78.
3. **Mirror case.** The helper's "5D < m+11, 3D ≥ m−3" is not derived anywhere. It is replaced by EE's argument (σ(hi+1) = D+1 and σ(q) = 3D−4), which works for every m.
4. **Smaller wording fixes:**
   - The window lemma's "off the long leg" should be "not among p_0..p_k".
   - lo+hi−m lies in [−3, 4].
   - Exact step count: L−k = D+s−4.
   - Core holes satisfy 2h−m ∈ [−2, 3], not |2h−m| ≤ 5.
5. **`mstar.py`** is not a valid stabilisation argument (as EE found). It is replaced by EE's `cert.py` and a new independent certificate, `cert2.py`.
6. **Alternation range.** The helper's "computer for 33 ≤ L ≤ 1000" had no file behind it; it is now covered (see the runs below).
7. **EE's `rows.py 500 3000` prints "PROBLEM".** This is a parameter artefact (p ≤ 500 only reaches L ≈ 1500), not a failing row.

**What PROOF.md contains:**
- **§0:** statement, notation, the equivalence with the 12 residue classes by hand (period 45045, 2112 failures per period), and the picture paragraph.
- **§1:** the window lemma with full proof: partial shadows, the bijection onto S∩(D,m], the location of lo+hi−m, the defect formulas, and the step count.
- **§2, every case written out:**
  - D ≥ 12 turning at lo, and the mirror case turning at hi; both hold for all m.
  - D ≤ 11: location bound, shadow bound 5D+2 ≤ 57, Claim K with proof, then D = 4, 3, 2 with sub-cases (α), (β), (γ).
  - The threshold is stated as M0 = 479 in m.
- **§3:**
  - Alternating long leg = spiral.
  - Bounded-defect lemma with proof and a count criterion for which side of the middle a hole is on.
  - 324 linear systems giving finitely many affine candidates (a,b,c) = Pm+Q.
  - Stabilisation lemma, with what is argued and what is computed kept separate.
  - Classification theorem, and a table of the 22 surviving types mapped to the rows.
- **§4:** the 12 rows, each with holes, sides (with the inequality at the smallest p), counts, facing labels and shadows for general p, including the core-hole cases at p = 0 for the mod-11 (≡5) and mod-13 (≡4) rows.
- **§5:** the list of computations, each with statement, range, command, programs and result.
- **§6:** what remains computer-only.

**Computations run** (summaries in `why44/results/`):
- **All deals, two programs.** `alldeals 3 600 2 1` checked by a new reader script `alt_check.py`: 1777 deals, 58 non-alternating (last at L = 32, D ≤ 7), 26 failures, matching the formula. Its per-L deal counts are identical to FF's mode-1 file for every 3 ≤ L ≤ 600; FF's file covers 3..1081 with no non-alternating deal for L ≥ 33.
- **Third program.** EE's `exh 3 150` agrees with both.
- **Certificates.**

  | Program | Candidates | Threshold | Types / classes | Mismatches over a full period |
  |---|---|---|---|---|
  | `cert.py` (EE, rerun) | 170,923 | m > 288 | 22 / 44 | 0 |
  | `cert2.py` (new, tight box, no shared code) | 19,790 | m > 88 | same 22 / 44 | 0 |

- **Small-m spiral checks:**
  - `cert.py --concrete 36 400`: 0 mismatches for L ≥ 33.
  - `cert2.py --concrete 4 500`: 0 mismatches for every L.
  - `spiral21 3 5000`: L with no spiral deal match the formula, and 0 walk-check failures.
- **Rows.**
  - `rows_check.py 300` (new) confirms every table entry in §4 and every deal: all OK.
  - `leading21.py` reproduces the 27 tent-map solutions.

**Still missing or computer-only:**
- Theorem W for 3 ≤ L ≤ 475, including L = 44, and alternation for 33 ≤ L ≤ 475, are exhaustive search only.
- Which candidate classes survive, and the threshold value, come from the two certificate programs. The method is argued; the run is not.
- The 324 determinants were not done by hand.
- That no surviving class meets the failing set is checked only by enumeration over one period. The other direction has the hand rows.
- EE's `exh` was not run past L = 150; at about 5 hours it was too slow.

**Not done:** README.md is not edited. Its §13 still says "hand proof for L ≥ 517"; that should become L ≥ 476 when Theorem W is promoted.

Binaries were compiled into /tmp and deleted. There is no `__pycache__`. Only my own processes ran, at most two CPU-heavy at a time.

Files are in `/home/user/graceful/src/attack2/explore/why44/`:
- PROOF.md
- cert2.py
- alt_check.py
- rows_check.py
- results/alldeals_21_3_600.txt
- results/exh_21_3_150.txt
- results/certificates.txt
- results/spiral21_21_3_5000.txt
