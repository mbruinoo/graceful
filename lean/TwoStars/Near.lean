import TwoStars.Base

/-! # `a` is `b` up to a factor `1 ± δ` -/

open Finset

namespace TwoStars

def Near (a c δ : ℝ) : Prop := |a - c| ≤ δ * c

theorem Near.sum {ι : Type} {s : Finset ι} {a c : ι → ℝ} {δ : ℝ} (h : ∀ i ∈ s, Near (a i) (c i) δ) :
    Near (∑ i ∈ s, a i) (∑ i ∈ s, c i) δ := by
  unfold Near
  rw [← sum_sub_distrib, mul_sum]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum h)

theorem Near.const_mul {a c δ t : ℝ} (h : Near a c δ) (t0 : 0 ≤ t) : Near (t * a) (t * c) δ := by
  unfold Near at *
  rw [← mul_sub, abs_mul, abs_of_nonneg t0, mul_left_comm]
  exact mul_le_mul_of_nonneg_left h t0

theorem Near.mono {a c δ δ' : ℝ} (h : Near a c δ) (c0 : 0 ≤ c) (l : δ ≤ δ') : Near a c δ' :=
  h.trans (mul_le_mul_of_nonneg_right l c0)

/-- `i e` and `j e` give `(i+j+1) e` -/
theorem Near.trans {a b c e i j : ℝ} (h1 : Near a b (i * e)) (h2 : Near b c (j * e)) (c0 : 0 ≤ c) (e0 : 0 ≤ e)
    (i0 : 0 ≤ i) (ij : i * j * e ≤ 1) : Near a c ((i + j + 1) * e) := by
  unfold Near at *
  have h3 := (abs_le.1 h2).2
  have h4 : i * e * b ≤ i * e * (c + j * e * c) :=
    mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg i0 e0)
  have h5 : (i * j * e) * (e * c) ≤ 1 * (e * c) := mul_le_mul_of_nonneg_right ij (mul_nonneg e0 c0)
  have := abs_sub_le a b c
  nlinarith only [this, h1, h2, h4, h5]

theorem Near.nonneg {a c δ : ℝ} (h : Near a c δ) (c0 : 0 ≤ c) (d : δ ≤ 1) : 0 ≤ a := by
  have := (abs_le.1 h).1
  have := mul_le_mul_of_nonneg_right d c0
  linarith

/-- dividing by something near `1` -/
theorem Near.div_one {a c t e δ : ℝ} (h : Near a c δ) (ht : |t - 1| ≤ e) (e3 : e ≤ 1/3) (c0 : 0 ≤ c)
    (d1 : δ ≤ 1) : Near (a / t) c (δ + 3 * e) := by
  obtain ⟨t1, t2⟩ := abs_le.1 ht
  have tpos : 0 < t := by linarith
  have e0 : 0 ≤ e := (abs_nonneg _).trans ht
  unfold Near at *
  rw [div_sub' tpos.ne', abs_div, abs_of_pos tpos, div_le_iff₀ tpos]
  have h1 : |a - t * c| ≤ δ * c + e * c := by
    have h2 : |c - t * c| ≤ e * c := by
      rw [show c - t * c = (1 - t) * c by ring, abs_mul, abs_of_nonneg c0, abs_sub_comm]
      exact mul_le_mul_of_nonneg_right ht c0
    exact (abs_sub_le a c (t * c)).trans (add_le_add h h2)
  have d0 : 0 ≤ δ * c := (abs_nonneg _).trans h
  refine h1.trans ?_
  have h3 : (1 - e) * ((δ + 3 * e) * c) ≤ t * ((δ + 3 * e) * c) := by
    refine mul_le_mul_of_nonneg_right (by linarith) ?_
    have : 0 ≤ e * c := mul_nonneg e0 c0
    linarith
  have h4 : δ * (e * c) ≤ 1 * (e * c) := mul_le_mul_of_nonneg_right d1 (mul_nonneg e0 c0)
  have h5 : e * (e * c) ≤ (1/3) * (e * c) := mul_le_mul_of_nonneg_right e3 (mul_nonneg e0 c0)
  nlinarith only [h3, h4, h5]

theorem Near.symm {a c δ : ℝ} (h : Near a c δ) (c0 : 0 ≤ c) (d : δ ≤ 1/2) (d0 : 0 ≤ δ) : Near c a (2 * δ) := by
  unfold Near at *
  rw [abs_sub_comm]
  have h1 := (abs_le.1 h).1
  have h2 : δ * c ≤ (1/2) * c := mul_le_mul_of_nonneg_right d c0
  have h3 : δ * (c / 2) ≤ δ * a := mul_le_mul_of_nonneg_left (by linarith) d0
  linarith

theorem Near.refl {a δ : ℝ} (a0 : 0 ≤ a) (d0 : 0 ≤ δ) : Near a a δ := by
  unfold Near
  rw [sub_self, abs_zero]
  exact mul_nonneg d0 a0

end TwoStars
