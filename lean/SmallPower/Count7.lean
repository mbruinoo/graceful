import Mathlib
import SmallPower.Place

/-!
# What has been drafted before a moment, and what the lanes would do with everything even
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-- the part of the set `w`, spread evenly over the stretches of its parent, that is before `y` -/
noncomputable def mu (X : Data W) (S : St W) (ℓ : ℕ) (w : W) (y : ℝ) : ℝ :=
  ∑ a ∈ range (S.J (X.cls w)), betaP X S w a * (ov S ℓ (X.cls w) a y / Len S ℓ (X.cls w) a)

theorem pie_mu (S : St W) (ℓ i : ℕ) (χ : W → ℝ) (y : ℝ) :
    pie X S ℓ i χ y = (∑ w ∈ X.F i, χ w * mu X S ℓ w y) / 2 := by
  unfold pie mu
  refine congrArg (· / 2) (sum_congr rfl fun w _ => ?_)
  refine congrArg (χ w * ·) (sum_congr rfl fun a _ => by rw [mul_div_assoc])

/-- the counted quantities of a set -/
def val (X : Data W) (k : Fin 4) (w : W) : ℝ := ![(X.s0 w : ℝ), (X.s1 w : ℝ), (X.e w : ℝ), (X.c w : ℝ)] k

/-- what they are divided by in the rows -/
def scl (P : Par) (k : Fin 4) : ℝ := ![P.S, P.S, P.S, 2] k

theorem scl_pos (H : Hyp X P D Q r h) (k : Fin 4) : 0 < scl P k := by
  have : (0:ℝ) < P.S := by linarith [H.S1]
  fin_cases k <;> simp [scl, this]

theorem chi_val (w : W) (d : ℕ) (k : Fin 4) : chi X P.S P.L d w (.inr (.inr k)) = val X k w / scl P k := by
  fin_cases k <;> simp [chi, val, scl]

theorem val_nonneg (k : Fin 4) (w : W) : 0 ≤ val X k w := by
  fin_cases k <;> simp [val]

theorem test_val (i : ℕ) (k : Fin 4) : Test X i (val X k) := by
  fin_cases k
  · exact Test.s0
  · exact Test.s1
  · exact Test.e
  · exact Test.c

theorem scl_le (H : Hyp X P D Q r h) (k : Fin 4) : scl P k ≤ 2 * P.S := by
  have := H.S1
  fin_cases k <;> simp [scl] <;> linarith

/-- one lane, one orientation: the drafts before a moment against their expectation -/
theorem lane_row (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (k : Fin 4) (σ sm : Bool) (j : ℕ)
    (hj : j < i) (t : ℝ) :
    |(∑ w ∈ (lane X (baseSt X P i) i j σ sm).filter
            (fun w => (chs X P i w).1 = σ ∧ dtime X P (baseSt X P i) i (chs X P i) w < t), val X k w)
        - ∑ w ∈ lane X (baseSt X P i) i j σ sm, val X k w *
            ∑ a ∈ range ((clk X P i).J j), kid X (baseSt X P i) w σ a
              * (ov (clk X P i) i j a t / Len (clk X P i) i j a)|
      ≤ scl P k * (chooseErr P.N P.A r + 1) := by
  have C := clockOK H i1 im
  have s0 := scl_pos H k
  have := row_at H i1 im (baseSt X P i) (clk X P i) C.K (chs X P i) C.G C.lev C.c0 C.AN C.start
    (.inr (.inr k)) σ sm j hj t
  simp only [chi_val] at this
  have e : ∀ w, val X k w = scl P k * (val X k w / scl P k) := fun w => by field_simp
  rw [sum_congr rfl fun w _ => e w]
  conv_lhs => arg 1; arg 2; arg 2; ext w; rw [e w, mul_assoc]
  rw [← mul_sum, ← mul_sum, ← mul_sub, abs_mul, abs_of_pos s0]
  refine mul_le_mul_of_nonneg_left (this.trans ?_) s0.le
  have := chooseErr_mono P.N P.A (H.dr i i1 im)
  linarith

/-- **(5)**: what of one orientation is drafted before a moment is half of what is there -/
theorem draft_est (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (k : Fin 4) (σ : Bool) (t : ℝ) :
    |(∑ w ∈ (X.F i).filter (fun w => (chs X P i w).1 = σ ∧ dtime X P (baseSt X P i) i (chs X P i) w < t),
            val X k w) - (∑ w ∈ X.F i, val X k w * mu X (clk X P i) i w t) / 2|
      ≤ 2 * i * (scl P k * (chooseErr P.N P.A r + 1)) := by
  have C := clockOK H i1 im
  set base := baseSt X P i with hb
  set S := clk X P i with hS
  set ch := chs X P i with hch
  have clsi : ∀ w ∈ X.F i, X.cls w < i := fun w hw => by
    have := X.cls_lt w
    rwa [(mem_filter.1 hw).2] at this
  -- split into lanes
  have split : ∀ f : W → ℝ, ∑ w ∈ X.F i, f w
      = ∑ j ∈ range i, ∑ sm : Bool, ∑ w ∈ lane X base i j σ sm, f w := by
    intro f
    rw [← sum_fiberwise_of_maps_to (g := X.cls) (t := range i) (s := X.F i)
      (fun w hw => mem_range.2 (clsi w hw))]
    refine sum_congr rfl fun j _ => ?_
    rw [← sum_fiberwise ((X.F i).filter fun w => X.cls w = j) (fun w => (σ == psig X base w))]
    refine sum_congr rfl fun sm _ => sum_congr ?_ fun _ _ => rfl
    unfold lane
    rw [filter_filter]
  have actual : (∑ w ∈ (X.F i).filter (fun w => (ch w).1 = σ ∧ dtime X P base i ch w < t), val X k w)
      = ∑ j ∈ range i, ∑ sm : Bool, ∑ w ∈ (lane X base i j σ sm).filter
          (fun w => (ch w).1 = σ ∧ dtime X P base i ch w < t), val X k w := by
    rw [sum_filter, split]
    exact sum_congr rfl fun j _ => sum_congr rfl fun sm _ => by rw [sum_filter]
  have expect : (∑ w ∈ X.F i, val X k w * mu X S i w t) / 2
      = ∑ j ∈ range i, ∑ sm : Bool, ∑ w ∈ lane X base i j σ sm, val X k w *
          ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a) := by
    rw [← sum_fiberwise_of_maps_to (g := X.cls) (t := range i) (s := X.F i)
      (fun w hw => mem_range.2 (clsi w hw)), sum_div]
    refine sum_congr rfl fun j hj => ?_
    have hj' := mem_range.1 hj
    have back : ∑ sm : Bool, ∑ w ∈ lane X base i j σ sm, val X k w *
          ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a)
        = ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), val X k w *
          ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a) := by
      rw [← sum_fiberwise ((X.F i).filter fun w => X.cls w = j) (fun w => (σ == psig X base w))]
      refine sum_congr rfl fun sm _ => sum_congr ?_ fun _ _ => rfl
      unfold lane
      rw [filter_filter]
    rw [back]
    have left : ∀ w ∈ (X.F i).filter (fun w => X.cls w = j), val X k w * mu X S i w t
        = ∑ a ∈ range (S.J j), betaP X base w a * val X k w * (ov S i j a t / Len S i j a) := by
      intro w hw
      obtain ⟨wF, e⟩ := mem_filter.1 hw
      unfold mu
      rw [e, mul_sum]
      refine sum_congr rfl fun a _ => ?_
      rw [C.same w wF a]; ring
    have right : ∀ w ∈ (X.F i).filter (fun w => X.cls w = j), val X k w *
          ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a)
        = ∑ a ∈ range (S.J j), val X k w * kid X base w σ a * (ov S i j a t / Len S i j a) := by
      intro w _
      rw [mul_sum]
      exact sum_congr rfl fun a _ => by ring
    rw [sum_congr rfl left, sum_congr rfl right, sum_comm, sum_div]
    conv_rhs => rw [sum_comm]
    refine sum_congr rfl fun a _ => ?_
    rw [← sum_mul, ← sum_mul, lanes_half H i1 im _ (test_val i k) σ j hj' a]
    ring
  rw [actual, expect, ← sum_sub_distrib]
  have bound : ∀ j ∈ range i, |(∑ sm : Bool, ∑ w ∈ (lane X base i j σ sm).filter
            (fun w => (ch w).1 = σ ∧ dtime X P base i ch w < t), val X k w)
        - ∑ sm : Bool, ∑ w ∈ lane X base i j σ sm, val X k w *
          ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a)|
      ≤ 2 * (scl P k * (chooseErr P.N P.A r + 1)) := by
    intro j hj
    rw [← sum_sub_distrib, Fintype.sum_bool, two_mul]
    exact (abs_add_le _ _).trans (add_le_add (lane_row H i1 im k σ true j (mem_range.1 hj) t)
      (lane_row H i1 im k σ false j (mem_range.1 hj) t))
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum bound).trans (le_of_eq ?_))
  rw [sum_const, card_range, nsmul_eq_mul]
  ring

end SmallPower.Plan
