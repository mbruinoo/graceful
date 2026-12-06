<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE S: S(J,4,M), even J, three-family construction

VERDICT
- Layer 1 (Lemma 22.1): no gap found. I did not re-referee it. I used its exact hypotheses (T),(B),(S),(K),(P),(O) with q=2, T=2J, s=2J, B=K=4J, all leaves at the bottom on the hub's side.
- Layer 2 (a4even skeleton ⇒ core from any P(k) solution): no gap found. The reduction holds for every even J=2k ≥ 8 and both parities of k. The report's written argument is incomplete, though: for (B), (S) and "every hub gets exactly 2 leaves" it says only "checked by hand". Below I supply the bookkeeping, which closes it.
- Layer 3 (pk tables): no gap found. All three families are correct for every k in their classes; I checked each by hand with k written as 4n, 12n+2/12n+6, 16n+1/16n+9. There are some wrong sentences in the prose and one lower bound that is not sharp (below).

LAYER 2: WHAT I VERIFIED BY HAND (general k)
- r is a permutation. b2 = {2J−1, J−1} ∪ evens[2, 2J−4].
- w is a permutation (values k, k−1, k+1 at positions k−2, k−1, k). b4 = odds[J+1, 3J−1] ∖ {2J−1, 2J+3} ∪ {2J, 2J+2}.
- (T) u1 and u3 fill [0, 2J−1].
- (K) The co-lengths are c, J+r, 2J+r, 3J+w, which fill [0, 4J−1].
- (P) δ fills [2J+1, 3J], and b4+δ = 4J+1+w(c) fills [4J+1, 5J].
- (O) u3−u1 = J, and b4−b2 = J+w−r ≥ 1. There are no opposite leaves.
- (B) b2 ∪ b4 ∪ F = [1, 4J]. F has 2J cells: k−1 + 1 + k + 1 + (2k−1).
- Cross leaves:
  - The k−1 leaves 2h+2 on lower hubs are ≡ 0 mod 4 and lie in [2J+4, 4J−4].
  - The k−2 leaves 2h−2J on upper hubs are ≡ 2 mod 4 and lie in [2J+10, 4J−2].
  - That leaves exactly 2J+6, 4J and 2J−2 among the even leaves.
- Special hubs:
  - k even: hub 2J−3 has its cross leaf plus 2J−2.
  - k odd: hub 2J+7 has its cross leaf plus 2J+6. This needs 2J+7 ≤ 3J−1, i.e. J ≥ 8.
  - 2J and 2J+2 get two special leaves each.
- After removing these, the remaining hubs, leaves and lengths, halved by t ↦ 2t−1, are exactly the P(k) stated in a4even/REPORT.md, for both parities:
  - Odd lengths: 1, 3, J+1, 5..J−1 and J+3..2J−1, i.e. all of them.
  - Even lengths already used: {6, 2J−2} for k even, {2, 2J−2} for k odd.
- Every hub ends with exactly 2 leaves.
- The report's P(k) equals resP.data, and construct.py implements the report. My own implementation of the skeleton agrees with construct.core for all 320 values of k checked.

GAPS AND IMPRECISIONS (all repairable; none affects correctness)
1. a4even/REPORT.md, "Leaves": (B), (S) and the two-leaves-per-hub count are asserted, not shown. The report also never says that the special hubs 2J−3 (k even) and 2J+7 (k odd) are the hubs dropped from P(k)'s hub list. Repair: add the bookkeeping above. It is short.
2. pk/REPORT.md, Family I: the bound k ≥ 8 is not sharp. The table also solves P(4) (J=8). There C's hub 5k/2−1 equals 2k+1, so hub 2k+1 is used in F and C, not F and H. With that, "k ≡ 0 mod 4, k ≥ 4" holds, and J=8 becomes explicit. I checked the tree at k=4 for M=2..20 and 30.
3. Family III, "How the pieces interlock":
   - (a) "The other holes are filled by E (k)" is wrong. The hole k is left by E's hub (5k+5)/2, but it is filled by F (hub q, length k). E's own length is (k−3)/2.
   - (b) "J's hub q−8−4t takes the leaf … and the length (3k+7)/2+8(t+1) that H leaves out at hub q−4t" is wrong for the length. J takes the leaf H omits at hub q−4t, but the length H omits at hub q−4(t+1).
   - (c) The end cases are not stated. With k=16n+1, H omits hubs q−4t for t=0..n−2, and J's last length 2k−5 lies above H's range (H stops at 2k−7). With k=16n+9, H omits t=0..n−1, J covers t=0..n−2, and the last omitted leaf 4k−2 goes to K.
   - (d) At small k the hubs of class q mod 4 below L are taken by F or G rather than J:
     - k=17: G = 2k+1 and F = 2k+5, with J empty.
     - k=25: G = 2k+3.
     - k=33: G = 2k+5.
     The report says this only for G = 2k+1.
   - I checked every case by hand for all n ≥ 1, and the table is correct. Only the prose is off.
4. Family III's H and J rows give no range for t. Implied ranges: H omits t=0..n−2 (k≡1) or 0..n−1 (k≡9); J has t=0..n−2. Repair: state them.

LOWER BOUNDS (are they sharp?)
- Family I: not sharp. k=4 works; k ≤ 3 is not in the class.
- Family II: sharp. The only smaller class member is k=6, and P(6) has no solution (my own exhaustive backtracking), so no table can cover it.
- Family III: sharp for these formulas, not for P(k).
  - k=9 fails: G's hub q−4 = 17 collides with A's hub 2k−1 = 17.
  - But P(9) is solvable by brute force.
  - Brute force of P(k): no solution at k = 3, 5, 6; solutions at k = 4, 7, 8, 9, 10. This agrees with a4even's "J = 6, 10, 12 not reached".

NUMERICAL CHECKS (my own code: /home/user/graceful/src/attack2/referee_stems_S/ref.py and neg.py)
- How the code works:
  - The tables were written from the REPORT text, not imported from pk.py or resP.
  - The tree is built from S(J,4,M) through Lemma 22.1's coordinate-to-label rule (top u ↦ m−u, dealt leaves at b4+δ+Jt).
  - The tree checker tests:
    - labels 0..m once each;
    - lengths 1..m once each;
    - shape from adjacency alone: centre degree J, three internal vertices of degree 2 per stem, hub degree M+1, leaves of degree 1, connectivity;
    - the growth placement as in the Definition before Lemma 5: longest edge contains 0, and each later edge (longest first) has exactly one used endpoint.
  - The Lemma 22.1 hypotheses are also checked directly on each core.
- P(k) table check: every class k in [1, 3000], 1620 values, no failures. Below-bound values: the formula works at k=4 and fails at k=1, 2, 6, 9.
- Trees, 1358 in all, no failures; the hypotheses hold for every core:
  - every class k ≤ 160 plus k=4, at M = 2, 3, 4, 7 (332 trees);
  - class k in [161, 700] with k ≡ 0, 1 mod 5, at M = 2, 5 (232 trees);
  - every class k ≤ 600 plus k=4, at M = 2, 3 (642 trees);
  - k ∈ {4, 8, 14, 17, 18, 25, 33} (the smallest member of every residue class), at M = 2..20 and 30 (140 trees);
  - k ∈ {2000, 2001, 2004, 2006, 2009, 2010}, at M = 2, 3 (12 trees; J up to 4020).
- Negative controls: 560 perturbations (swapped leaves between pairs, swapped offsets). 558 were rejected. The 2 accepted were swaps of the two leaves of the doubled hub 2k+1 at k=4, which give the identical pairing.
- Cross-check: my tables equal pk.pairs, and my skeleton equals construct.core, for every class k ≤ 600.

STRONGER THAN ARGUED
- a4even/REPORT.md: "B and S follow from any solution of P(k)" and "I checked by hand…" were assertions. They are true; the argument is now supplied above.
- pk/REPORT.md, Family III prose: items 3(a) and 3(b) above are misstatements, not overstatements of the result.
- The pk report correctly labels its checks as an Observation, and its density figures are correct: 13/24 ≈ 54% of all k, 5/6 of even k.
- The CLAIM as posed to me (every M ≥ 2 and k in the three classes) is fully supported. With item 2 it extends to k=4.

No files outside src/attack2/referee_stems_S/ were edited; nothing was committed.
