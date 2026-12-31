import Mathlib
import SmallPower.PlanDefs

/-!
# Levels, stretches, and linear functions of the coordinates
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W]

/-! ## Ancestors and times -/

theorem anc_self (up : ℕ → ℕ → ℕ) (ℓ b : ℕ) : anc up ℓ ℓ b = b := by
  cases ℓ with
  | zero => rfl
  | succ k => rw [anc, if_pos le_rfl]

theorem anc_succ (up : ℕ → ℕ → ℕ) (ℓ i b : ℕ) (h : i ≤ ℓ) : anc up (ℓ + 1) i b = anc up ℓ i (up (ℓ + 1) b) := by
  rw [anc, if_neg (by omega)]

/-- the levels `0, …, ℓ` fit together -/
structure Levels (J : ℕ → ℕ) (up : ℕ → ℕ → ℕ) (ℓ : ℕ) : Prop where
  one : J 0 = 1
  maps : ∀ i < ℓ, ∀ b < J (i + 1), up (i + 1) b < J i
  surj : ∀ i < ℓ, ∀ a < J i, ∃ b < J (i + 1), up (i + 1) b = a
  mono : ∀ i < ℓ, Monotone (up (i + 1))

namespace Levels

variable {J : ℕ → ℕ} {up : ℕ → ℕ → ℕ} {ℓ : ℕ}

theorem anc_lt (h : Levels J up ℓ) : ∀ k ≤ ℓ, ∀ i ≤ k, ∀ b < J k, anc up k i b < J i := by
  intro k
  induction k with
  | zero =>
    intro _ i hi b hb
    obtain rfl : i = 0 := by omega
    simpa [anc] using hb
  | succ k ih =>
    intro hk i hi b hb
    rw [anc]
    split
    · next c =>
      obtain rfl : i = k + 1 := by omega
      exact hb
    · exact ih (by omega) i (by omega) _ (h.maps k (by omega) b hb)

theorem anc_mono (h : Levels J up ℓ) : ∀ k ≤ ℓ, ∀ i, Monotone (anc up k i) := by
  intro k
  induction k with
  | zero => intro _ i a b ab; simpa [anc] using ab
  | succ k ih =>
    intro hk i a b ab
    rw [anc, anc]
    split
    · exact ab
    · exact ih (by omega) i (h.mono k (by omega) ab)

/-- going up two steps -/
theorem anc_anc (h : Levels J up ℓ) : ∀ k ≤ ℓ, ∀ i j, i ≤ j → j ≤ k → ∀ b,
    anc up j i (anc up k j b) = anc up k i b := by
  intro k
  induction k with
  | zero =>
    intro _ i j hij hj b
    obtain rfl : j = 0 := by omega
    rfl
  | succ k ih =>
    intro hk i j hij hj b
    rcases Nat.lt_or_ge j (k + 1) with c | c
    · rw [anc_succ up k j b (by omega), anc_succ up k i b (by omega)]
      exact ih (by omega) i j hij (by omega) _
    · obtain rfl : j = k + 1 := by omega
      rw [anc_self]

theorem anc_surj (h : Levels J up ℓ) : ∀ k ≤ ℓ, ∀ i ≤ k, ∀ a < J i, ∃ b < J k, anc up k i b = a := by
  intro k
  induction k with
  | zero =>
    intro _ i hi a ha
    obtain rfl : i = 0 := by omega
    exact ⟨a, ha, rfl⟩
  | succ k ih =>
    intro hk i hi a ha
    rcases Nat.lt_or_ge i (k + 1) with c | c
    · obtain ⟨b, hb, e⟩ := ih (by omega) i (by omega) a ha
      obtain ⟨b', hb', e'⟩ := h.surj k (by omega) b hb
      exact ⟨b', hb', by rw [anc_succ up k i b' (by omega), e', e]⟩
    · obtain rfl : i = k + 1 := by omega
      exact ⟨a, ha, anc_self _ _ _⟩

end Levels

variable (st : St W)

/-- the start of a stretch is the length of all that lies before it -/
theorem start_eq (ℓ i a : ℕ) :
    Start st ℓ i a = ∑ b ∈ (range (st.J ℓ)).filter (fun b => anc st.up ℓ i b < a), st.c b := by
  unfold Start Len
  rw [← sum_fiberwise_of_maps_to (g := anc st.up ℓ i) (t := range a)
    (s := (range (st.J ℓ)).filter fun b => anc st.up ℓ i b < a)
    (fun b hb => mem_range.2 (mem_filter.1 hb).2)]
  refine sum_congr rfl fun a' ha' => sum_congr ?_ fun _ _ => rfl
  ext b
  rw [mem_filter, mem_filter, mem_filter]
  have := mem_range.1 ha'
  exact ⟨fun h => ⟨⟨h.1, by omega⟩, h.2⟩, fun h => ⟨h.1.1, h.2⟩⟩

theorem start_succ (ℓ i a : ℕ) : Start st ℓ i (a + 1) = Start st ℓ i a + Len st ℓ i a := by
  unfold Start; rw [sum_range_succ]

theorem start_zero (ℓ i : ℕ) : Start st ℓ i 0 = 0 := by simp [Start]

theorem len_nonneg {ℓ : ℕ} (c0 : ∀ b < st.J ℓ, 0 ≤ st.c b) (i a : ℕ) : 0 ≤ Len st ℓ i a :=
  sum_nonneg fun b hb => c0 b (mem_range.1 (mem_filter.1 hb).1)

theorem start_mono {ℓ : ℕ} (c0 : ∀ b < st.J ℓ, 0 ≤ st.c b) (i : ℕ) : Monotone (Start st ℓ i) :=
  monotone_nat_of_le_succ fun a => by
    rw [start_succ]; linarith [len_nonneg st c0 i a]

theorem start_top {ℓ : ℕ} (h : Levels st.J st.up ℓ) (i : ℕ) (hi : i ≤ ℓ) :
    Start st ℓ i (st.J i) = ∑ b ∈ range (st.J ℓ), st.c b := by
  rw [start_eq]
  refine sum_congr ?_ fun _ _ => rfl
  refine filter_true_of_mem fun b hb => ?_
  exact h.anc_lt ℓ le_rfl i hi b (mem_range.1 hb)

/-- the part of the stretch `a` which lies before `t` -/
def ov (ℓ i a : ℕ) (t : ℝ) : ℝ := min t (Start st ℓ i (a + 1)) - min t (Start st ℓ i a)

theorem ov_sum {ℓ : ℕ} (h : Levels st.J st.up ℓ) (i : ℕ) (hi : i ≤ ℓ) (T : ℝ)
    (tot : ∑ b ∈ range (st.J ℓ), st.c b = T) (t : ℝ) (t0 : 0 ≤ t) (tT : t ≤ T) :
    ∑ a ∈ range (st.J i), ov st ℓ i a t = t := by
  unfold ov
  rw [sum_range_sub (fun a => min t (Start st ℓ i a)), start_top st h i hi, tot, start_zero,
    min_eq_left tT, min_eq_right t0, sub_zero]

theorem ov_mono {ℓ : ℕ} (c0 : ∀ b < st.J ℓ, 0 ≤ st.c b) (i a : ℕ) {s t : ℝ} (hst : s ≤ t) :
    ov st ℓ i a s ≤ ov st ℓ i a t := by
  unfold ov
  have l := start_mono st c0 i (Nat.le_succ a)
  set x := Start st ℓ i a
  set y := Start st ℓ i (a + 1)
  have l' : x ≤ y := l
  rcases le_total s x with h1 | h1 <;> rcases le_total s y with h2 | h2 <;>
    rcases le_total t x with h3 | h3 <;> rcases le_total t y with h4 | h4 <;>
    simp only [min_eq_left, min_eq_right, h1, h2, h3, h4] <;> linarith

theorem ov_len (ℓ i a : ℕ) {s t : ℝ} (hs : s ≤ Start st ℓ i a) (ht : Start st ℓ i (a + 1) ≤ t)
    (le : Start st ℓ i a ≤ Start st ℓ i (a + 1)) :
    ov st ℓ i a t - ov st ℓ i a s = Len st ℓ i a := by
  unfold ov
  rw [min_eq_right ht, min_eq_right (le.trans ht), min_eq_left hs, min_eq_left (hs.trans le), start_succ]
  ring

/-! ## Linear functions of the coordinates -/

variable (X : Data W)

/-- `f` is a linear function of the coordinates on family `i` -/
def Lin (i : ℕ) (f : W → ℝ) : Prop := ∃ α : ℕ → ℝ, ∀ w ∈ X.F i, f w = ∑ k ∈ range (X.d i), α k * X.u w k

theorem lin_u (i k : ℕ) (hk : k < X.d i) : Lin X i (fun w => X.u w k) := by
  refine ⟨fun j => if j = k then 1 else 0, fun w _ => ?_⟩
  simp [hk]

theorem lin_add {i : ℕ} {f g : W → ℝ} (hf : Lin X i f) (hg : Lin X i g) : Lin X i (fun w => f w + g w) := by
  obtain ⟨α, a⟩ := hf
  obtain ⟨β, b⟩ := hg
  exact ⟨fun k => α k + β k, fun w hw => by dsimp only; rw [a w hw, b w hw, ← sum_add_distrib]; exact sum_congr rfl fun _ _ => by ring⟩

theorem lin_smul {i : ℕ} {f : W → ℝ} (c : ℝ) (hf : Lin X i f) : Lin X i (fun w => c * f w) := by
  obtain ⟨α, a⟩ := hf
  exact ⟨fun k => c * α k, fun w hw => by dsimp only; rw [a w hw, mul_sum]; exact sum_congr rfl fun _ _ => by ring⟩

theorem lin_sum {i : ℕ} {β : Type} (s : Finset β) (f : β → W → ℝ) (h : ∀ x ∈ s, Lin X i (f x)) :
    Lin X i (fun w => ∑ x ∈ s, f x w) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨fun _ => 0, fun w _ => by simp⟩
  | insert x s hx ih =>
    simp only [sum_insert hx]
    exact lin_add X (h x (mem_insert_self _ _)) (ih fun y hy => h y (mem_insert_of_mem hy))

/-- orthonormal coordinates: the size of the coefficients is the mean square -/
theorem coeff_sq {i : ℕ} (ortho : ∀ k < X.d i, ∀ l < X.d i,
      ∑ w ∈ X.F i, X.u w k * X.u w l = if k = l then ((X.F i).card : ℝ) else 0)
    (f : W → ℝ) (α : ℕ → ℝ) (hf : ∀ w ∈ X.F i, f w = ∑ k ∈ range (X.d i), α k * X.u w k) :
    ∑ w ∈ X.F i, f w ^ 2 = (X.F i).card * ∑ k ∈ range (X.d i), α k ^ 2 := by
  have : ∑ w ∈ X.F i, f w ^ 2
      = ∑ k ∈ range (X.d i), ∑ l ∈ range (X.d i), α k * α l * ∑ w ∈ X.F i, X.u w k * X.u w l := by
    have h1 : ∀ w ∈ X.F i, f w ^ 2
        = ∑ k ∈ range (X.d i), ∑ l ∈ range (X.d i), α k * α l * (X.u w k * X.u w l) := by
      intro w hw
      rw [hf w hw, sq, sum_mul_sum]
      exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
    rw [sum_congr rfl h1, sum_comm]
    refine sum_congr rfl fun k _ => ?_
    rw [sum_comm]
    exact sum_congr rfl fun l _ => by rw [mul_sum]
  rw [this, mul_sum]
  refine sum_congr rfl fun k hk => ?_
  rw [sum_eq_single k]
  · rw [ortho k (mem_range.1 hk) k (mem_range.1 hk), if_pos rfl]; ring
  · intro l hl ne
    rw [ortho k (mem_range.1 hk) l (mem_range.1 hl), if_neg (Ne.symm ne), mul_zero]
  · exact fun h => absurd hk h

end SmallPower.Plan
