<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT (UU) on src/attack2/explore/bp5/REPORT.md

Verdicts: item 1 no gap found; item 2 no gap found, with two cosmetic remarks; item 3 no gap found; item 4 the argument has a small gap as written, repaired here by my own run. The claim itself survives every check.

Scripts, all in /home/user/graceful/src/attack2/referee_bp5_UU/: verify_uu.py, f2_check.py, cert_uu.py. There are no binaries and no __pycache__. I edited nothing else. Run them with `python3 -I`.

ITEM 1: independent end-to-end build and verification. No gap found.

verify_uu.py shares no code with bp5. It reads only the json tables (K0, D, blocks, kind) and builds the labelled tree through these steps:
- It writes Theorem 20.8 Family 3 and Family 4 again from the README tables and checks the Theorem 20.7 hypotheses literally.
- It builds the frame (README 22.26 for kind J3, REPORT §2 frame E for kind J2) and expands the blocks into dominoes. Each part gets a shift, and no shift may be used twice.
- It checks that the shifts equal H−J, that the parts partition [1, 2J], and that part sizes are 3−(number of top first leaves) at each hub J+t.
- It applies Lemma B (bp3, written again) to every part minimum and checks that s and w are bijections onto [1,J−1]∪{J+1} and [0,J−1].
- It checks BP_J literally: {b−w} ∪ {b+h′} ∪ {ℓ+h′} = [1,3J].
- It builds the Lemma 22.22 core and the Lemma 22.1 labelling. Top coordinate c becomes label m−c, bottom coordinate c becomes label c, with m = J(3+M) and dealt leaves at c3+δ+Jt.
- It then checks the definition of the tree from the edge list alone:
  - exactly m edges and exactly the labels 0..m;
  - edge lengths are exactly 1..m;
  - a traversal from vertex 0 gives centre degree J, J stems of three edges, each ending in a hub of degree M+1 carrying M leaves, and no other vertices;
  - growth: edges added longest first, each new edge has exactly one endpoint in the built part, and the first edge contains label 0.

Results:
- Every J in the claimed range from 14 to 399, M = 2..5: 193 values (96 with J≡3 mod 4, 97 with J≡2 mod 4). All pass. That covers all four residues mod 8 and all 11 single files. None unbuildable.
- Every J in the range from 400 to 1000, M = 2 only: 300 values, all pass.
- Every J in the range from 1000 to 1100, M = 2..4: 50 values, all pass.
- J = 2002, 2003, 2006, 2007, 4002, 4003, 4006, 4007, 5002, 5003, 10002, 10003, 12006, 12007, M = 2..5: all pass.
- Negative controls: moving one block target by 1 is rejected ("shift reused") at J = 39, 43, 38, 42. Swapping two labels in a built tree is rejected ("edge lengths 1..m once").

Reproduce with `python3 -I verify_uu.py 2:400 2 5`.

ITEM 2: Lemma F2 (frame E). No gap found.

Line by line, with k = 2K+1 ≥ 7:
- Top: H = {k−1} ∪ [k+1,2k−2] ∪ [2k,3k], so T = H−J as stated, and |T∖{0,1}| = 1+(k−2)+(k−1) = 2k−2. This follows.
- Lemma B for J = 2k: I checked that the s-values {1,2,3} ∪ odd[5,2k+1] ∪ even[4,2k−2] equal [1,2k−1]∪{2k+1}. I also checked that the w-values equal [0,2k−1]. The braces mean odd values only, which is a notational shortcut. B0 is covered, since 4m+3 gives m = 1..k−1 and 4m+1 gives m = 2..k−1. This follows.
- Step 1 (cells): the domino cell runs are exactly {1,2}, [9,k+3], [k+6,4k−6], [4k−3,4k]. They start at odd cells and have lengths 2, k−5, 3k−11 and 4, all even because k is odd. The count is 2k−5 dominoes. This follows.
- Step 2 (minima): the set of part minima equals B0 exactly. The text says the frame minima "6, 7 and k+4 (odd)", but 6 is even; this is a harmless slip, because B0 contains 6. This follows.
- Step 3 (shifts): −6, k−3 and −(k−2) lie in T∖{0,1}. They are distinct for odd k ≥ 7. The text says "k ≥ 7"; at k = 8 the shifts −6 and −(k−2) would coincide, but k is odd, so it is cosmetic. 2k−5 shifts remain. This follows.
- Step 4 (images): the ten frame/P/Q images are distinct, and M′ is exactly the five stated runs. Their lengths are k−3, k−3, k−5, k−3 and 4, all even. A run of even length has exactly one domino tiling, so the targets are forced. The index form (U, V_o, V_e, D_o, D_e) agrees with the REPORT table, and |U| = 4K−3 = |D_o|+|D_e|. This follows.

f2_check.py recomputes all of this by brute force, from my own code, for every odd k = 7..401 (K = 3..200). All asserts hold. The step "if the domino images are exactly the target dominoes then (I) holds" is exactly the index problem, which is what the blocks solve (item 4).

ITEM 3: coverage. No gap found.
- J≡3 mod 4, J≥19:
  - Singles K = 4..8 give J = 19, 23, 27, 31, 35.
  - Family A (K odd ≥ 9) gives J = 39, 47, … (J≡7 mod 8).
  - Family B (K even ≥ 10) gives J = 43, 51, … (J≡3 mod 8).
  - Together these hit every J≡3 mod 4 from 19 up; for example K = 4, 6, 8 are the J≡3 mod 8 values 19, 27, 35 and K = 5, 7 are 23, 31.
- J≡2 mod 4, J≥14:
  - Singles K = 3..8 give J = 14, 18, 22, 26, 30, 34.
  - Family C (K odd ≥ 9) gives J = 38, 46, … (J≡6 mod 8).
  - Family D (K even ≥ 10) gives J = 42, 50, … (J≡2 mod 8).
  - Together these hit every J≡2 mod 4 from 14 up.
- The J = 4K+3 and J = 4K+2 arithmetic matches the K0 and D values in the files. verify_uu.py's selector found a table for every J in the range up to 1100, with none missing.

ITEM 4: is cert5.py's finite check sound? The argument has a small gap as written, and the claim is still true. I could repair it.

What cert5 assumes:
1. Its five index sets (written by hand) equal the true sets from the frame. I compared them to my own brute-force sets from the frame cells (U, V_o, V_e, D_o, D_e). They agree for K = 5..299 (J3) and K = 3..299 (J2).
2. The set end points are linear in i. cert5 reads them off at i = 2..5 and checks linearity at those four points only. The formulas are explicit, so this is acceptable. I re-derived them at i = 3..6 and found the same fit.
3. After the largest crossing I0, the order pattern of all end points is fixed, parities have period 2, and tiling depends only on these.

The gap: tiling truth also depends on whether the gap between two consecutive end points is 1 or at least 2, because a length-1 gap contains only one parity class. That gap size is not fixed by the order pattern alone for end points of different slope. It stabilises only about i ≥ I0+2. A period-2 argument then needs two consecutive stable i values, so the finite check should reach at least ceil(I0)+3 or so. cert5 stops at floor(I0)+2. The set-end-point functions are shifted by e = −2..3, so those comparisons are covered. Block-end versus block-end comparisons are not.

Repair, in cert_uu.py:
- It computes I0 with an offset closure of ±3. The result is 13, 12, 10 and 11 for A, B, C and D. The plain I0 matches cert5's 7, 6, 4 and 5.
- It checks exact tiling against my brute-force sets for every i = 0..150, which is K up to about 310, not just up to ceil(I0)+4. All four families give bad = []. That is well beyond the repaired bound of 13+4 = 17.
- Under the same argument with the closure, i ≤ 17 suffices, and all of 0..150 were checked.

Items 1 and 4 together mean the claim has no counterexample in the checked ranges and the certificate bound is sound once repaired. This is stated for the claim as written and does not depend on cert5's wording.

Other remarks (not gaps): for the families, all trees were built directly rather than only through certificates, up to J = 12007. The REPORT status "argument written, not refereed" can be changed to refereed for Lemma F2, Lemma C5 (with the repaired bound) and the construction chain, as far as UU is concerned. The literature search for novelty is still open, as the REPORT already says.
