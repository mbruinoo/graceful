import TwoStars.Seven
import TwoStars.Glue
import TwoStars.Strip

/-!
# The interface between chance and exactness, and what the tests give
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- **The interface.**  A labelling of the rest (with the corner leaves) whose left-overs are `Y0 + Z` and `D0 + Z`
and have enough candidates can be completed to a graceful one. -/
theorem graceful_of_ready {M N : ℤ} {Z C Y0 D0 : Finset ℤ} {α β : ℕ} {W : Finset V} {p : V → V} {f0 : V → ℤ}
    (P : Partial G W p f0) (R : Ready M N Z C Y0 D0 α β)
    (hn : (freeNums W f0).val = Y0.val + Z.val) (hl : (freeLens G W f0).val = D0.val + Z.val)
    (hp : W.val.map (fun w => f0 (p w)) = Multiset.replicate α 0 + Multiset.replicate β M + C.val + C.val) :
    ∃ f : V → ℕ, IsGraceful G f := by
  obtain ⟨F, a, b, c⟩ := finish_of_ready R
  exact graceful_of_finish G P F (by rw [a, hn]) (by rw [b, hl]) (by rw [c, hp])

/-! ## What the tests say about the left-overs -/

/-- the test `R`: the number of left-over numbers -/
theorem left_nums (Y : Finset ℤ) (h A e : ℤ → ℝ) {n' s δ ρ : ℝ} (n0 : 0 < n') (s0 : 0 < s) (ρ1 : ρ < 1)
    (hpos : ∀ y ∈ Y, 0 < h y) (hA : ∀ y ∈ Y, A y = h y * s * (1 + e y)) (he : ∀ y ∈ Y, |e y| ≤ ρ)
    (test : |∑ y ∈ Y, h y / n' / A y - 1| ≤ δ) (ρ0 : 0 ≤ ρ) :
    (1 - δ) * (1 - ρ) * (n' * s) ≤ Y.card ∧ (Y.card : ℝ) ≤ (1 + δ) * (1 + ρ) * (n' * s) := by
  have ns : 0 < n' * s := mul_pos n0 s0
  have term : ∀ y ∈ Y, h y / n' / A y = 1 / (n' * s * (1 + e y)) := by
    intro y hy
    have := (hpos y hy).ne'
    have : 1 + e y ≠ 0 := by
      have := (abs_le.1 (he y hy)).1
      linarith
    rw [hA y hy]
    field_simp
  have lo : (Y.card : ℝ) * (1 / (n' * s * (1 + ρ))) ≤ ∑ y ∈ Y, h y / n' / A y := by
    rw [← nsmul_eq_mul]
    refine card_nsmul_le_sum _ _ _ fun y hy => ?_
    obtain ⟨a, b⟩ := abs_le.1 (he y hy)
    rw [term y hy]
    refine one_div_le_one_div_of_le (mul_pos ns (by linarith)) (mul_le_mul_of_nonneg_left (by linarith) ns.le)
  have hi : ∑ y ∈ Y, h y / n' / A y ≤ (Y.card : ℝ) * (1 / (n' * s * (1 - ρ))) := by
    rw [← nsmul_eq_mul]
    refine sum_le_card_nsmul _ _ _ fun y hy => ?_
    obtain ⟨a, b⟩ := abs_le.1 (he y hy)
    rw [term y hy]
    refine one_div_le_one_div_of_le (mul_pos ns (by linarith)) (mul_le_mul_of_nonneg_left (by linarith) ns.le)
  obtain ⟨t1, t2⟩ := abs_le.1 test
  have p1 : 0 < n' * s * (1 + ρ) := mul_pos ns (by linarith)
  have m1 : 0 < n' * s * (1 - ρ) := mul_pos ns (by linarith)
  rw [mul_one_div] at lo hi
  constructor
  · have : 1 - δ ≤ (Y.card : ℝ) / (n' * s * (1 - ρ)) := by linarith
    rw [le_div_iff₀ m1] at this
    linarith
  · have : (Y.card : ℝ) / (n' * s * (1 + ρ)) ≤ 1 + δ := by linarith
    rw [div_le_iff₀ p1] at this
    linarith

/-- the test `D_z`: the number of left-over lengths within `z` of `M` -/
theorem left_lens {M w z₀ : ℤ} (R : Room M w z₀) (S : Finset ℤ) {z : ℤ} (z0 : 0 ≤ z) {n' s τ : ℝ} (n0 : 0 < n')
    (s0 : 0 < s) (hS : ∀ d ∈ S, 0 < b M w z₀ d)
    (test : |∑ d ∈ S, b M w z₀ d / n' / (b M w z₀ d * s)
      - ∑ l ∈ (X M).filter (fun l => M - l ≤ z), b M w z₀ l / n'| ≤ τ) :
    (S.card : ℝ) ≤ s * z + n' * s * τ := by
  have ns : 0 < n' * s := mul_pos n0 s0
  have e : ∑ d ∈ S, b M w z₀ d / n' / (b M w z₀ d * s) = (S.card : ℝ) / (n' * s) := by
    rw [sum_congr rfl (g := fun _ => 1 / (n' * s)) fun d hd => ?_, sum_const, nsmul_eq_mul, mul_one_div]
    have := (hS d hd).ne'
    field_simp
  have few : ∑ l ∈ (X M).filter (fun l => M - l ≤ z), b M w z₀ l ≤ z := by
    refine (sum_le_card_nsmul _ _ 1 fun l hl => ?_).trans ?_
    · have := (mem_filter.1 hl).1
      unfold X at this
      exact b_le_one R (mem_Ioo.1 this).1
    · rw [nsmul_eq_mul, mul_one]
      have : ((X M).filter fun l => M - l ≤ z) ⊆ Ico (M - z) M := by
        intro l hl
        obtain ⟨a, c⟩ := mem_filter.1 hl
        unfold X at a
        rw [mem_Ioo] at a
        rw [mem_Ico]; omega
      have := card_le_card this
      rw [Int.card_Ico] at this
      exact_mod_cast (show ((((X M).filter fun l => M - l ≤ z).card : ℕ) : ℤ) ≤ z by omega)
  have t := (abs_le.1 test).2
  rw [e, ← sum_div] at t
  have : (S.card : ℝ) / (n' * s) ≤ z / n' + τ := by
    have := div_le_div_of_nonneg_right few n0.le
    linarith
  rw [div_le_iff₀ ns] at this
  refine this.trans (le_of_eq ?_)
  field_simp

/-- **Compare** (§7): the good `t` outnumber the spoiled ones.  `E` is the page's `n^(1-γ/2)`. -/
theorem compare {ε z E G cnt : ℝ} (ε0 : 0 < ε) (ε1 : ε ≤ 1 / 2000) (z0 : 0 ≤ z)
    (hc : cnt ≤ 3 * ε ^ 12 * z + E + 1) (hG : ε ^ 10 * z / 2000 - E ≤ G)
    (big : 201 * E + 300 < ε ^ 10 * z / 4000) : 200 * cnt + 100 < G := by
  have e2 : ε ^ 2 ≤ 1 / 4000000 := by
    have := pow_le_pow_left₀ ε0.le ε1 2
    refine this.trans (le_of_eq (by norm_num))
  have a : ε ^ 12 * z ≤ ε ^ 10 * z * (1 / 4000000) := by
    have : ε ^ 12 * z = ε ^ 10 * z * ε ^ 2 := by ring
    rw [this]
    exact mul_le_mul_of_nonneg_left e2 (mul_nonneg (by positivity) z0)
  have : 0 ≤ ε ^ 10 * z := mul_nonneg (by positivity) z0
  linarith

/-- `L` of §7 counted: from the bound on the left-over lengths and the floor of a repair test, enough candidates -/
theorem enough (D0 : Finset ℤ) (M d0 : ℤ) (dM : d0 < M) {ε E : ℝ} {G : ℕ} (ε0 : 0 < ε) (ε1 : ε ≤ 1 / 2000)
    (lens : ((D0.filter (d0 ≤ ·)).card : ℝ) ≤ 3 * ε ^ 12 * ((M - d0 : ℤ) : ℝ) + E + 1)
    (test : ε ^ 10 * ((M - d0 : ℤ) : ℝ) / 2000 - E ≤ G)
    (big : 201 * E + 300 < ε ^ 10 * ((M - d0 : ℤ) : ℝ) / 4000) :
    200 * (D0.filter (d0 ≤ ·)).card + 100 < G := by
  have z0 : (0:ℝ) ≤ ((M - d0 : ℤ) : ℝ) := by exact_mod_cast (show 0 ≤ M - d0 by omega)
  exact_mod_cast compare ε0 ε1 z0 lens test big

/-- the left-overs of the parity (★) are those of the finish: the zone counts twice -/
theorem parity_of_star {W : Finset V} {f0 : V → ℤ} {Y0 D0 Z : Finset ℤ}
    (hn : (freeNums W f0).val = Y0.val + Z.val) (hl : (freeLens G W f0).val = D0.val + Z.val)
    (even : ((∑ y ∈ freeNums W f0, y + ∑ d ∈ freeLens G W f0, d : ℤ) : ZMod 2) = 0) :
    2 ∣ (∑ y ∈ Y0, y) + ∑ d ∈ D0, d := by
  have a : ∑ y ∈ freeNums W f0, y = ∑ y ∈ Y0, y + ∑ z ∈ Z, z := by
    simp only [sum_eq_multiset_sum, Multiset.map_id', hn, Multiset.sum_add]
  have b : ∑ d ∈ freeLens G W f0, d = ∑ d ∈ D0, d + ∑ z ∈ Z, z := by
    simp only [sum_eq_multiset_sum, Multiset.map_id', hl, Multiset.sum_add]
  rw [a, b, ZMod.intCast_zmod_eq_zero_iff_dvd] at even
  push_cast at even
  omega

end TwoStars
