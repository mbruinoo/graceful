# Referee A: DEPTH_LOG.md, every fixed depth, a power of log n (31 Dec 2026)

**Verdict: stands, with small repairs. No fatal gap found.** First gap met: section 4, "Times", can divide 0 by 0 (repair 1). I wrote none of the material. No status is set here.

## Attacks, in the brief's order

1. **(7)(b), the clock: holds.** Three levels with a lane that skips (parents of height 2, leaves of height 0; chain A, k, l, and A to l directly).
   * For an interval I of level i-1, lanes of level >= i are inside S. Lanes of level < i have stretches containing I, so they are even over I: that is Q. A skipping lane is one of the two, by the level of its *parent* family, whatever its height drop. So all mass below F in I is in S+Q.
   * Before a moment t_j of F the old mass below F is exactly 2Π(t_j)(mass). The new one is Σ_{q<j} 2x_q(mass), which is exactly 2P_{s'}(t_j)(mass), s' the end of g_{j-1}. So they differ by at most 2E units. My program asserts the second equality.
   * S+Q is never near 0 compared with δ₀: mass in I >= |F|μ_F|I|/(2n') >= μ_F·M_F/4 or so, while δ₀ = K r E L μ_F. Both scale with μ_F, and M_F >= Λ^(2D+5).
   * New moments of level ℓ (no old sub-intervals, S = 0) are covered by the same formula with Q = everything.
2. **(7)(a): holds.** The error comes into F only through the parents' errors and the length changes, and a parent has larger height, so at most D-1 compoundings, however far apart the two families are in the list. The last stretch is "total minus the rest", and Π_i(n') is exactly half the total, so its error is that of the integral over the last stretch alone, not of all earlier time. (c) is applied to moments from the step of F on, which covers the ends of an earlier family's stretches (they are in T_ℓ).
3. **(3), (2): hold.** τ_G <= 2 M_F Λ^(-2) L n'/|F| < τ_F for a child family G of height >= 1, also for equal-τ families (the inequality is strict, so they are never parent and child). Height 0 goes last.
4. **Lemma 1: holds.** V of height h refers only to families of smaller height; Z nodes of lower height are left out of their parents' V, their children are counted in lanes from U. The determinant argument is right in dimension r (det(Σ-vvᵀ) = detΣ·(1-leverage); a rank drop does not raise the determinant of the new lattice). No circle: r, L, R do not depend on N₀.
5. **Last stretch: holds.** T of a family contains the moments of all its parent families, so no child leaves the closed stretch of its parent, also when nested; no child comes before its parent. All parents of the last stretch stand at one moment, so the lone-stretch law and the split into "parent's end / other end" agree, also for lanes from U.
6. **Shares: holds.** Γ uses both intervals (each >= τ_F/2), so Γ >= M_F/2; b is in [1/5, 4/5]; g₀ needs no share.
7. **Constants: no circle.** r, R, L, then ρ, E, then Λ, then M, N₀. ρ does not see M.
8. **Unnamed cases.** D = 1: no steps, lone stretches only. |U| near n, everything in Z: the bound is trivial. A family with no children in families: repair 1.

## Repairs (all small)

1. **Zero totals.** "Divided ... in proportion to C_ℓ" is 0/0 when F_ℓ has no children in families (μ_F = 0; all its children in Z, say): every new sub-interval of I has C = 0. Say: then keep the equal cuts. "(If μ_F = 0 nothing moves)" assumes this. When μ_F > 0, every interval gets a positive amount by (a).
2. **Ties** in "within each kind the slot does not fall with T": two children at the same boundary moment from neighbouring stretches must be ordered by draft stretch.
3. **Extra nodes' children:** the lane rule under "Step ℓ" names only parents in a group. Add θ = 1, last stretch (it is said only under "Groups").
4. The remark on D growing with n: κ <= K^D is right in outline; that every "n is large" is uniform in D I did not check.

## Own program

[`work_depth_log/build.py`](work_depth_log/build.py), written from section 4: families A, B (height 2), k, m (height 1), l (height 0), with lanes A to l, U to k and U to l that skip; V with every route and product; order by τ; nested moments; the clock recursion; shares by the formula b + uᵀΓ⁻¹w (no linear program). The choice lemma is replaced by greedy balancing (measured, not proved). It does not test Lemma 1. `python3 build.py text SEED SIZE M`.

It asserts: parents before children; planned amount before y is y; interval lengths in [τ/2, 2τ]; shares in [0,1]; mass linear in V; new amount before t_j = 2P_{s'}(t_j); each moment moves no more than the (b) bound with the measured δ₀; no child leaves its parent's stretch; each number used once; error counted from the edges.

| n | M | error | √n | moved, in nodes of F, largest (bound) |
|---|---|---|---|---|
| 34,352 | 30 | 170 | 185 | 16 (485) |
| 34,326 | 30 | 277 | 185 | 11 (353) |
| 67,752 | 30 | 170 | 260 | 9 (332) |
| 67,475 | 60 | 340 | 259 | 8 (305) |

* At M = 12 one run stops on a share of 1.06 (n = 66,877): groups too small, as the proof allows.
* **Control that bites:** never setting the clock again (equal cuts) breaks "amount before y is y", by 106.
* **Control that does not bite:** all shares ½ gives 176 to 202 where the rule gives 170 to 277. At these sizes the error is about the sum of the group sizes, so these runs say nothing about the need for balance.
* The writer's `merged.py` does not assert (6) or (b); section 6 is evidence about the error only.
