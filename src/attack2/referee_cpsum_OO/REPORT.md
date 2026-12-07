<!-- Helper hand-back, saved verbatim by the coordinator. -->

No gap found. The claimed rules (identity, R7, slide) pass every check I ran. This is an Observation (computed to the bounds below) plus symbolic identities. Under CLAUDE.md, "Proved" needs two independent referees, and this is one of them.

My code is in /home/user/graceful/src/attack2/referee_cpsum_OO/. cpref.py is the shared implementation, run*.py are the checks, and out*.txt are their outputs. It does not import cpsum.py or slide.py, and I did not open slide.py. The report prints the G and T(t) piece lists in full, so I took nothing from the docstring. I left no __pycache__ or binaries, killed no processes, and edited nothing outside that folder.

**1. All (h,s) with h ≤ 500 (out1.txt)**
- I checked all 126,250 instances (1 ≤ h ≤ 500, 0 ≤ s ≤ h+1) from the definition: σ is a permutation of [1,n] and its sums equal exactly [c−h,c+h] minus {c−s+1, …, c+s−1}.
- Rule selection:
  - Identity when q ≤ 1.
  - R7 with the default L when 3s ≤ h+1 (q even) or 3s ≤ h+4 (q odd).
  - Otherwise the slide, taking the (patch, t) with the smallest J1+J2 in the right residue class mod p, and m = (n−J1−J2)/p.
- Rules used: identity 1,000, R7 42,582, slide 82,668. There were 0 failures and 0 uncovered cases.
- I also checked that the (h,s) conditions for R7 are exactly n ≤ 5Q−1+4e, with no mismatches.
- Slide coverage needs n ≥ p+r, which holds for every non-R7 case. I checked the residue claim "J1+J2−p−r takes every value in [0,p]" for Q < 60 and both e (out3b.txt).

**2. Parameter ranges (out2a, out2b, out2c)**
- **R7, q = 2..199, all L, n from 2q−1 to 5Q+12.**
  - All 343,349 admissible (q,n,L) in the claimed range 2q−1 ≤ n ≤ 5Q−1+4e work, with 0 failures. "Admissible" means all seven piece lengths ≥ 0.
  - Every (q,n) in the claimed range has at least one admissible L.
  - The admissible L are exactly the integers in [max(0, ⌈(n−3Q)/2⌉, n−4Q+1−2e), min(n−3Q, ⌊(n−2Q)/2⌋, n+1−2e−3Q)]. There were 0 mismatches, and no L with a negative piece length ever works.
  - Beyond the claimed range, every admissible L still works (0 failures). The largest n with an admissible L is 6Q−2+4e for every q, matching the report's extension remark.
- **Slide, n ≤ 150.**
  - I checked every admissible combination: F(u) with u = 0..Q, or G, with t = −1..Q−1 and every m ≥ 0. That is 22,430 combinations, with 0 failures. The count matches the report's 22,430.
  - Outside the stated ranges, I tried u in [−2, Q+3] and t in [−3, Q+2] with m ≤ 2, Q ≤ 11, both e. All 6,243 combinations fail, so the stated ranges look exact.

**3. Symbolic checks with sympy (run3_sym.py, run3b_glue_neg.py)**
- Symbols are Q, n, L, u, t, m, with e = 0 and e = 1 treated separately. All identities hold.
- **R7 (both e):**
  - The domains chain from 1 to n.
  - The images chain in the order P5, P3, P2, P6, P1, P4, P0, covering [1,n].
  - The mids chain in the order P3, P1, P0, P6, covering [Q+1, n−Q].
  - The odd sums of P2 and P5 chain into W, and P4 gives W̄ = 2n+2−W.
  - The shift parities and the P4 length Q hold.
- **F(u) (both e), G for e = 0 and e = 1, T(t) (both e):** The domain, image, mid and odd-sum chains and the shift parities all hold.
- **Slide period:** The domains, images and mids chain, with the U_{k−1} and D_k images joining.
- **Gluing:** The seven-part image tiling, the mid tiling and the reflected top patch images all chain symbolically in J1, J2, m, Q.

**4. Negative controls (run3b, run4_neg.py, out4.txt)**
- **Symbolic:** I perturbed the lo, hi or d of every piece in every patch by ±1 or ±2. All 528 perturbations were rejected.
- **Numeric:**
  - I perturbed 2,312 instances (R7 across q, and slide across Q ≤ 8, both e, all patches and t, m ∈ {0,1,3}) in three ways: shifts by ±1 and ±2, internal boundaries, and one-sided endpoints.
  - All 157,014 perturbations were rejected.
  - Two boundary moves between neighbouring pieces with equal shifts leave σ unchanged. I excluded these as non-perturbations.

**5. Frame (src/attack2/explore/topblock3/REPORT.md) (run5_frame.py, out5.txt)**
- I implemented the lower and upper frames from the report's text, with a validity checker written from the definition: labels = [m+1, m+2k], d = |v−u|, the set of d's = the set of outer labels, and d < u.
- For every m ≤ 150, the lower frame with s = 1..m+1 (k = 2m+1+s) and the upper frame with s = 0..m (k = 4m+2−s), fed with my rule-selected CP solutions, gave 22,950 blocks. All were valid, and every k in [2m+2, 4m+2] was covered.
- Control: I swapped adjacent entries of the core for m ∈ {3,10,40} and pushed the 2,587 non-CP results through the lower frame. All were rejected (run5b_neg.py).

**Caveat.** The report's "Proved" status is still missing its second referee, which is not me alone. The proof for the patches F, G and T rests on the identities I verified symbolically. The constraints I used are the ones I read from the report. My h ≤ 500, q < 200 and n ≤ 150 ranges are finite checks. The symbolic identities cover all parameters, but only under the piece lengths being ≥ 0 and the slide residue argument for general Q, which I checked numerically for Q < 60 only. I did not verify that argument symbolically.
