import TwoStars.Start

/-!
# Lemma 4: a test at the random start

A test is a weighted sum of products of `ι(e) = 1[e available]/A(e)`.  Its value moves little when one fold pair is
chosen differently, and its mean is near `Σ κ` when the elements of a term lie in different fold pairs.
-/

open Finset

namespace TwoStars

namespace Start

variable {B : Start} {I : Type}

/-- `ι` at the start -/
noncomputable def ι0 (A : Bool × ℤ → ℝ) (ω : B.Ω) (el : Bool × ℤ) : ℝ := if B.avail ω el then (A el)⁻¹ else 0

/-- the value of a test at the start -/
noncomputable def f0 (A : Bool × ℤ → ℝ) (J : Finset I) (κ : I → ℝ) (F : I → Finset (Bool × ℤ)) (ω : B.Ω) : ℝ :=
  ∑ j ∈ J, κ j * ∏ el ∈ F j, ι0 A ω el

/-- the largest value of a term -/
noncomputable def top (A : Bool × ℤ → ℝ) (κ : I → ℝ) (F : I → Finset (Bool × ℤ)) (j : I) : ℝ :=
  κ j * ∏ el ∈ F j, (A el)⁻¹

variable (A : Bool × ℤ → ℝ) (J : Finset I) (κ : I → ℝ) (F : I → Finset (Bool × ℤ))

theorem term_range (A0 : ∀ j ∈ J, ∀ el ∈ F j, 0 < A el) (κ0 : ∀ j ∈ J, 0 ≤ κ j) (ω : B.Ω) (j : I) (hj : j ∈ J) :
    0 ≤ κ j * ∏ el ∈ F j, ι0 A ω el ∧ κ j * ∏ el ∈ F j, ι0 A ω el ≤ top A κ F j := by
  have nn : ∀ el ∈ F j, 0 ≤ ι0 A ω el := fun el h => by
    unfold ι0; split
    exacts [inv_nonneg.2 (A0 j hj el h).le, le_rfl]
  refine ⟨mul_nonneg (κ0 j hj) (prod_nonneg nn), mul_le_mul_of_nonneg_left (prod_le_prod₀ nn fun el h => ?_) (κ0 j hj)⟩
  unfold ι0; split
  exacts [le_rfl, inv_nonneg.2 (A0 j hj el h).le]

/-- the pair's index of an element -/
def touches (B : Start) (i : ℕ) (j : I) : Prop := ∃ el ∈ F j, (B.fold el.2 - 1).toNat = i

instance (i : ℕ) (j : I) : Decidable (touches F B i j) := by unfold touches; infer_instance

/-- **the difference made by one fold pair** -/
theorem diff_le (O : B.Ok) (A0 : ∀ j ∈ J, ∀ el ∈ F j, 0 < A el) (κ0 : ∀ j ∈ J, 0 ≤ κ j)
    (hF : ∀ j ∈ J, ∀ el ∈ F j, el.2 ∈ B.Xn) (i : Fin B.H) (ω : B.Ω) (a : Fin 4) :
    |f0 A J κ F (Function.update ω i a) - f0 A J κ F ω|
      ≤ ∑ j ∈ J.filter (fun j => touches F B i.1 j), top A κ F j := by
  unfold f0
  rw [← sum_sub_distrib, sum_filter]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j hj => ?_)
  by_cases t : touches F B i.1 j
  · rw [if_pos t]
    have a1 := term_range A J κ F A0 κ0 (Function.update ω i a) j hj
    have a2 := term_range A J κ F A0 κ0 ω j hj
    rw [abs_le]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
  · rw [if_neg t]
    have : ∀ el ∈ F j, ι0 A (Function.update ω i a) el = ι0 A ω el := by
      intro el h
      have idx := (fold_idx O (hF j hj el h)).1
      have ne : (⟨(B.fold el.2 - 1).toNat, idx⟩ : Fin B.H) ≠ i := fun q => t ⟨el, h, congrArg Fin.val q⟩
      have : B.at' (Function.update ω i a) el.2 = B.at' ω el.2 := by
        unfold at'
        rw [dif_pos idx, dif_pos idx, Function.update_of_ne ne]
      exact if_congr (show (el.2 ∈ B.Xn ∧ B.freeAt el (B.at' (Function.update ω i a) el.2) = true)
        ↔ (el.2 ∈ B.Xn ∧ B.freeAt el (B.at' ω el.2) = true) by rw [this]) rfl rfl
    rw [prod_congr rfl this, sub_self, abs_zero]

/-- **McDiarmid for a test**: `τ` bounds the weight of the terms that meet one fold pair -/
theorem test_dev (O : B.Ok) (A0 : ∀ j ∈ J, ∀ el ∈ F j, 0 < A el) (κ0 : ∀ j ∈ J, 0 ≤ κ j)
    (hF : ∀ j ∈ J, ∀ el ∈ F j, el.2 ∈ B.Xn) (card : ∀ j ∈ J, (F j).card ≤ 6) (τ W : ℝ) (τ0 : 0 < τ) (W0 : 0 < W)
    (hτ : ∀ i < B.H, ∑ j ∈ J.filter (fun j => touches F B i j), top A κ F j ≤ τ)
    (hW : ∑ j ∈ J, top A κ F j ≤ W) (t : ℝ) (t0 : 0 ≤ t) :
    ex (indep B.prob) B.H (fun ω => if t ≤ |f0 A J κ F ω - ex (indep B.prob) B.H (f0 A J κ F)| then 1 else 0)
      ≤ 2 * Real.exp (-(t^2 / (2 * (6 * τ * W)))) := by
  set c : Fin B.H → ℝ := fun i => ∑ j ∈ J.filter (fun j => touches F B i.1 j), top A κ F j with hc
  have top0 : ∀ j ∈ J, 0 ≤ top A κ F j := fun j hj =>
    mul_nonneg (κ0 j hj) (prod_nonneg fun el h => inv_nonneg.2 (A0 j hj el h).le)
  have c0 : ∀ i, 0 ≤ c i := fun i => sum_nonneg fun j hj => top0 j (mem_filter.1 hj).1
  have total : ∑ i : Fin B.H, c i ≤ 6 * W := by
    have : ∑ i : Fin B.H, c i = ∑ j ∈ J, top A κ F j * ∑ i : Fin B.H, (if touches F B i.1 j then (1:ℝ) else 0) := by
      simp only [hc, sum_filter, mul_sum, mul_ite, mul_one, mul_zero]
      rw [sum_comm]
    rw [this]
    have each : ∀ j ∈ J, top A κ F j * ∑ i : Fin B.H, (if touches F B i.1 j then (1:ℝ) else 0)
        ≤ 6 * top A κ F j := by
      intro j hj
      have : ∑ i : Fin B.H, (if touches F B i.1 j then (1:ℝ) else 0) ≤ 6 := by
        rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
        have : (univ.filter fun i : Fin B.H => touches F B i.1 j).card ≤ 6 := by
          have sub : (univ.filter fun i : Fin B.H => touches F B i.1 j).image Fin.val
              ⊆ (F j).image fun el => (B.fold el.2 - 1).toNat := by
            intro x hx
            obtain ⟨i, hi, rfl⟩ := mem_image.1 hx
            obtain ⟨el, h, q⟩ := (mem_filter.1 hi).2
            exact mem_image.2 ⟨el, h, q⟩
          have := card_le_card sub
          rw [card_image_of_injective _ Fin.val_injective] at this
          exact this.trans (card_image_le.trans (card j hj))
        exact_mod_cast this
      have := mul_le_mul_of_nonneg_left this (top0 j hj)
      linarith
    refine (sum_le_sum each).trans ?_
    rw [← mul_sum]
    linarith
  have sq : ∑ i, c i ^ 2 ≤ 6 * τ * W := by
    have : ∀ i ∈ (univ : Finset (Fin B.H)), c i ^ 2 ≤ τ * c i := by
      intro i _
      rw [sq]
      exact mul_le_mul_of_nonneg_right (hτ i.1 i.2) (c0 i)
    refine (sum_le_sum this).trans ?_
    rw [← mul_sum]
    have := mul_le_mul_of_nonneg_left total τ0.le
    linarith
  exact mcdiarmid B.prob B.H c (f0 A J κ F) (fun j hj a => prob_nn O j hj a) (fun j _ => prob_one j) c0
    (fun i u a => diff_le A J κ F O A0 κ0 hF i u a) t _ t0 (by positivity) sq

/-- the mean, term by term -/
theorem test_mean_eq (O : B.Ok) :
    ex (indep B.prob) B.H (f0 A J κ F)
      = ∑ j ∈ J, top A κ F j * ex (indep B.prob) B.H (fun ω => if ∀ el ∈ F j, B.avail ω el then 1 else 0) := by
  have : f0 A J κ F
      = fun ω : B.Ω => ∑ j ∈ J, top A κ F j * (if ∀ el ∈ F j, B.avail ω el then 1 else 0) := by
    funext ω
    refine sum_congr rfl fun j _ => ?_
    unfold top ι0
    by_cases h : ∀ el ∈ F j, B.avail ω el
    · rw [if_pos h, mul_one]
      congr 1
      exact prod_congr rfl fun el he => if_pos (h el he)
    · rw [if_neg h, mul_zero]
      push Not at h
      obtain ⟨el, he, na⟩ := h
      exact mul_eq_zero_of_right _ (prod_eq_zero he (if_neg na))
  rw [this, ex_sum]
  exact sum_congr rfl fun j _ => ex_mul_left _ _ _

/-- **the mean of a core test at the start**: the terms in `bad` are the ones with two elements in one fold pair -/
theorem test_mean [DecidableEq I] (O : B.Ok) (A0 : ∀ j ∈ J, ∀ el ∈ F j, 0 < A el) (κ0 : ∀ j ∈ J, 0 ≤ κ j)
    (hF : ∀ j ∈ J, ∀ el ∈ F j, el.2 ∈ B.Xn) (bad : Finset I) (η : ℝ) (η0 : 0 ≤ η)
    (good : ∀ j ∈ J, j ∉ bad → (∀ el ∈ F j, ∀ el' ∈ F j, B.fold el.2 = B.fold el'.2 → el = el')
      ∧ |(∏ el ∈ F j, (A el)⁻¹ * B.pe el) - 1| ≤ η) (τ : ℝ)
    (hbad : ∑ j ∈ J.filter (fun j => j ∈ bad), (top A κ F j + κ j) ≤ τ) :
    |ex (indep B.prob) B.H (f0 A J κ F) - ∑ j ∈ J, κ j| ≤ η * ∑ j ∈ J, κ j + τ := by
  have L := indep_law B.prob B.H (fun j hj a => prob_nn O j hj a) (fun j _ => prob_one j)
  rw [test_mean_eq A J κ F O, ← sum_sub_distrib]
  have each : ∀ j ∈ J, |top A κ F j * ex (indep B.prob) B.H (fun ω => if ∀ el ∈ F j, B.avail ω el then 1 else 0)
        - κ j| ≤ η * κ j + (if j ∈ bad then top A κ F j + κ j else 0) := by
    intro j hj
    have κj := κ0 j hj
    have ηκ := mul_nonneg η0 κj
    have top0 : 0 ≤ top A κ F j := mul_nonneg κj (prod_nonneg fun el h => inv_nonneg.2 (A0 j hj el h).le)
    by_cases jb : j ∈ bad
    · rw [if_pos jb]
      set p := ex (indep B.prob) B.H (fun ω => if ∀ el ∈ F j, B.avail ω el then (1:ℝ) else 0) with hp
      have p0 : 0 ≤ p := ex_nonneg L fun _ => by split <;> norm_num
      have p1 : p ≤ 1 := by
        have := ex_le L (f := fun ω => if ∀ el ∈ F j, B.avail ω el then (1:ℝ) else 0) (g := fun _ => 1)
          fun _ => by split <;> norm_num
        rwa [ex_const L] at this
      have a := mul_le_mul_of_nonneg_left p1 top0
      have b' := mul_nonneg top0 p0
      rw [abs_le]; constructor <;> linarith
    · rw [if_neg jb, add_zero]
      obtain ⟨inj, near⟩ := good j hj jb
      rw [all_free O (F j) (hF j hj) inj]
      have : top A κ F j * ∏ el ∈ F j, B.pe el - κ j = κ j * ((∏ el ∈ F j, (A el)⁻¹ * B.pe el) - 1) := by
        unfold top; rw [prod_mul_distrib]; ring
      rw [this, abs_mul, abs_of_nonneg κj, mul_comm η]
      exact mul_le_mul_of_nonneg_left near κj
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum each).trans ?_)
  rw [sum_add_distrib, ← mul_sum, ← sum_filter]
  linarith

end Start

end TwoStars
