<!-- Helper hand-back, saved verbatim by the coordinator. -->

I did not find a closed-form core for even J. What I found is an explicit q = 2 core skeleton for every even J = 2k ≥ 8. It fixes all path coordinates, the offsets, the hub set, the bottom set, J+2 of the 2J leaves and the overall shape of the leaf structure. That reduces Lemma 22.1 to one halved pairing problem, P(k), of the §20 kind (one hub carries two leaves). I have no formula for P(k); CP-SAT solves it for each k. The result is a computer-found core for every even J in [8, 152] except J = 10 and 12. Each was checked against the tree definition for M = 2..20, so Lemma 22.1 gives S(J,4,M) a centre-0 growth placement for every M ≥ 2 at those J. This extends the stored cores, which stop at J = 26, to J = 28..152 even. Status: the reduction is argument written, not refereed. The range is checked for even J ≤ 152 only.

**Identities, derived first** (they hold for any q = 2 core with both leaves at the bottom, not only layered ones)
- P forces Σb4 = Σ[4J+1, 5J] − Σ[2J+1, 3J] = 2J². K and T then force Σb2 = J².
- Every hub lies in [J+1, 3J−1], because b4 = slot − δ. For even J that range holds only J−1 even cells, so at least 2 hubs are odd, and the number of odd hubs is even.
- If all hubs are odd, a parity count forces B2 to be all even, which the sum Σb2 = J² rules out.
- In the layered framework (co-lengths in four full layers), taking δ = J+1+u3 makes P automatic. I checked this: δ runs over [2J+1, 3J], and b4 + δ = J+1+co4 runs over [4J+1, 5J].
- In the same framework b4 > b2 is automatic, since b4 − b2 = J + w − r ≥ 1.
- The path part is then exactly two permutations r, w of [0, J−1] with distinct displacements (call these DDPs). Any pair works with a common stem index, giving b2 = J + r(c) − c and b4 = 2J + w(c) − c.
- Leaf identity: total upward leaf length is (3J²+3J)/2 and total downward length is (J²−J)/2.

**The skeleton** (J = 2k ≥ 8, stem c = 0..J−1, both core leaves at the bottom)
- u1 = c, u3 = J + c, δ = 2J + 1 + c.
- r = (J−1, 0, J−2, J−3, …, 1), so b2 = 2J−1, J−1, then 2J−2c for c ≥ 2. This makes B2 = evens[2, 2J−4] ∪ {J−1, 2J−1}.
- w(c) = J−1−c (reversal), except at p = k−2, k−1, k, where it takes the values k, k−1, k+1. This makes H = odds[J+1, 3J−1] ∖ {2J−1, 2J+3} ∪ {2J, 2J+2}. These are the hub cells 2J+2, 2J, 2J+1 on stems k−2, k−1, k.
- Arguments written, not refereed:
  - T: u1 fills [0, J−1] and u3 fills [J, 2J−1].
  - K: the co-lengths are c, J + r(c), 2J + r(c), 3J + w(c), four full layers.
  - P: as above.
  - O: u3 − u1 = J, and b4 − b2 ≥ 1.

**Leaves (cells)**
- Leaf set: F = odds[1, J−3] ∪ {2J+3} ∪ odds[3J+1, 4J−1] ∪ {2J−2} ∪ evens[2J+4, 4J].
- Cross edges:
  - Lower odd hubs h = J+1, …, 2J−3 get leaf 2h+2. These leaves are ≡ 0 mod 4; the lengths are h+2, i.e. J+3..2J−1.
  - Upper odd hubs h = 2J+5, …, 3J−1 get leaf 2h−2J. These leaves are ≡ 2 mod 4; the lengths are 5..J−1.
  - Given these B2 and H, this cross rule is the only one of its affine shape found feasible: a scan over shifts gave only (c1, c2) = (2, 0) at J = 12, 16, 20.
- Special hubs:
  - k even: 2J gets 2J+3 and 2J+6; 2J+2 gets 3J+3 and 4J; 2J−3 gets 2J−2.
  - k odd: 2J gets 2J−2 and 2J+3; 2J+2 gets 3J+3 and 4J; 2J+7 gets 2J+6.
- What remains is all odd-to-odd, with even lengths. Halve by cell 2t−1 ↦ t; this is P(k):
  - Hubs, one leaf each:
    - k even: [k+1, 2k−2] and [2k+3, 3k].
    - k odd: [k+1, 2k−1], 2k+3 and [2k+5, 3k].
  - Hub 2k+1 gets two leaves.
  - Leaves: [1, k−1] ∪ {3k+1} ∪ [3k+3, 4k].
  - Halved lengths: [1, 2k] minus {3, 2k−1} for k even, minus {1, 2k−1} for k odd, each used once.
- B and S follow from any solution of P(k). I checked by hand that the cross, special and residual pieces partition F, and that their lengths partition [1, 2J]. That check is argument written, not refereed.
- P(k) has no solution for k = 3, 5, 6, so this skeleton does not reach J = 6, 10, 12. The full layered model does solve J = 6, 10 and 12.

**Checks**
- `treecheck.py` is my own checker of the hypotheses and of the tree definition: labels 0..m once, lengths 1..m once, the shape S(J,4,M), strictly decreasing lengths away from label 0, and connectivity.
- Every even J in [8, 152] except 10 and 12 passes, for M = 2..20.
  - J = 132 and 150 needed a second random seed because the solver timed out on the first.
  - The run covering J > 152 hit the 10-minute limit at about J ≈ 152; the solver needs up to about 110 s per J near J ≈ 150.
- At J = 8, 14, 16, 22 and 30 the older `a4family/check.py` agrees on both hypotheses and trees.
- Negative controls: 150 perturbed cores (swapped leaves, offsets, b2 values); the tree check accepted none.
- Example, J = 8, stems as (u1, b2, u3, b4; leaves; δ): (0,15,8,23;25,30;17) (1,7,9,21;26,31;18) (2,12,10,18;27,32;19) (3,10,11,16;19,22;20) (4,8,12,17;1,29;21) (5,6,13,13;14,28;22) (6,4,14,11;3,24;23) (7,2,15,9;5,20;24).

**Dead ends, with reasons**
- **One leaf on top, one at the bottom (q = 2).** The path part, top leaf and P are all automatic; δ = u3+1 and uf = 2J+c. But the bottom pairing is infeasible for every J checked from 6 to 17 except J = 7 (feasible only at J = 4, 5, 7). The forced identity "total upward length = J" is what makes it so tight.
- **Making b4 − b2 constant.** b4 = b2 + J, the odd-J trick, is impossible for even J: B2 must then hit each residue mod J once, and the sum forces (J−1)/2 lifted values. The variant b4 = b2 + J ± 1 runs out of even hub cells.
- **"Doubling" a §20 family into the hubs.** Family 2 doubled needs hubs J and 3J, which lie outside [J+1, 3J−1]. The ρ-shifted versions fail at cell bookkeeping. No 2J-element hub set inside [k+1, 3k] in halved coordinates can have the required sum unless every hub is odd.
- **Multiplier DDPs mod J+1** (i ↦ mi). They give explicit displacement sets, for example [−k, k] ∖ {0}, but every pair I tried had B2 and H overlapping.
- **Hub set odd minus two plus two evens, with a doubling cross rule** (scanD). All 353 shift and drop choices at J = 12 are infeasible.
- **Copying Family 2 (or Family 1 shifted) into the odd class.**
  - J ≡ 2 mod 4: Family 1 for J−1, shifted, minus one hub: infeasible at J = 10, 14, 18.
  - J ≡ 0 mod 4: Family 2 kept on all hubs at distance 2 or 3 from the block boundaries: no completion at J = 48.
  - Direct hand surgery on Family 2: the bookkeeping fails.
- **Explicit P(k).** Two- and three-block reflection templates, with offsets relative to multiples of k/2, were fitted from solver optima and tested across k. The best solver solutions (for example at k = 24) are nearly block-regular, but each depends on a numerical coincidence at that k. Single reflections cannot leave a gap in the middle of the length range. Fixing the upper block forces one downward length to be 3k/2, which is infeasible for k ≥ 16. I believe P(k) needs a Theorem 20.8-style table with about 6–8 blocks.
- **Stem-wise integer model maximising second-difference regularity.** Too slow: nothing found at J = 14 in 100 s.
- **Previous helper's hub set** (B2 = odd, H = evens + {2J+1, 2J+3} etc.). Solvable, and block-structured under a regularity objective, but no consistent pattern across J.

**Next step:** an explicit block table for P(k), one for k even and one for k odd. Its size and shape are like Theorem 20.8's families, so it looks within reach. The solver optima in `halfP.py` (k = 8..24) are the starting data.

Files are in /home/user/graceful/src/attack2/explore/a4even/:
- `construct.py`: the skeleton plus the residual.
- `resP.py`: P(k).
- `treecheck.py`: the independent checker.
- `verify.py`: rerun with `python3 -B verify.py 8 130 20`.
- `lay.py` and `lay1.py`: models of the two frameworks.
- Exploration scripts: ex1–7, hb, hbreg, scanX, resid, halfP, tmpl, tmpl2, ptmpl, surgery, scanD, scan_eo, mult, reg, stemreg, stemreg2.

Nothing outside a4even was edited, nothing was committed, and no binaries or logs are left.
