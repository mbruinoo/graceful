import TwoStars.Events
import TwoStars.Fol
import TwoStars.Counts
import TwoStars.PlaceCount

/-!
# One start with everything
-/

open Finset

namespace TwoStars

open Env State

/-- the numbers of the large-`n` regime: `s = n^(1/8)` -/
structure Reg (B : Start) (P s τ n n' : ℝ) : Prop where
  s0 : (10:ℝ)^12 ≤ s
  ns : n = s^8
  P20 : (10:ℝ)^20 ≤ P
  Ps : P^16 ≤ s
  τ0 : 0 < τ
  τs : (τ⁻¹)^2 ≤ s
  τ1 : τ ≤ 1
  ξP : 1 / P ≤ B.ξ
  ξ1 : 1 / P ≤ 1 - B.ξ
  wn : n / P ≤ B.w
  zn : n / P ≤ B.z
  Mn : n - 4 ≤ B.M
  nM : (B.M:ℝ) ≤ n
  zn' : (B.z:ℝ) ≤ n'
  n'lo : n / 2 ≤ n'
  n'hi : n' ≤ n

/-- a list of numbers from `Gs` -/
abbrev Gl (Gs : Finset ℤ) := Σ k : Fin 6, (Fin k.1 → {g // g ∈ Gs})

def Gl.list {Gs : Finset ℤ} (l : Gl Gs) : List ℤ := List.ofFn fun i => (l.2 i).1

/-- where a node of `S` on the side of parity `r` may go -/
def room (B : Start) (gs : List ℤ) (r : ℤ) : Finset ℤ :=
  (Icc ((B.M + 3) / 4) (3 * B.M / 4)).filter fun y => y % 2 = r ∧ ∀ el ∈ Start.els gs y, el.2 ∈ B.Xn

theorem exp_le_of {E s : ℝ} (h : s^4 ≤ E) : 2 * Real.exp (-E) ≤ 2 * Real.exp (-(s^4)) :=
  mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 (by linarith)) (by norm_num)

theorem sum_small {s : ℝ} (s0 : (10:ℝ)^12 ≤ s) {k : ℝ} (k0 : 0 < k) (hk : k ≤ s^80) :
    k * (2 * Real.exp (-(s^4))) < 1 := by
  have s1 : 1 ≤ s := le_trans (by norm_num) s0
  have sp : 0 < s := by linarith
  have h1 : s^80 ≤ Real.exp (80 * s) := by
    have : s ≤ Real.exp s := by have := Real.add_one_le_exp s; linarith
    refine (pow_le_pow_left₀ sp.le this 80).trans (le_of_eq ?_)
    rw [← Real.exp_nat_mul]; norm_num
  have h2 : (2:ℝ) ≤ Real.exp s := by have := Real.add_one_le_exp s; linarith [le_trans (by norm_num : (1:ℝ) ≤ 10^12) s0]
  have h3 : k * 2 ≤ Real.exp (81 * s) := by
    rw [show 81 * s = 80 * s + s by ring, Real.exp_add]
    exact mul_le_mul (hk.trans h1) h2 (by norm_num) (Real.exp_pos _).le
  have h4 : 81 * s < s^4 := by
    have : (81:ℝ) < s^3 := by
      have := pow_le_pow_left₀ (by norm_num) s0 3
      exact lt_of_lt_of_le (by norm_num) this
    have := mul_lt_mul_of_pos_right this sp
    linarith [show s^3 * s = s^4 by ring]
  calc k * (2 * Real.exp (-(s^4))) = (k * 2) * Real.exp (-(s^4)) := by ring
    _ ≤ Real.exp (81 * s) * Real.exp (-(s^4)) := mul_le_mul_of_nonneg_right h3 (Real.exp_pos _).le
    _ = Real.exp (81 * s - s^4) := by rw [← Real.exp_add]; ring_nf
    _ < 1 := Real.exp_lt_one_iff.2 (by linarith)

namespace Reg

variable {B : Start} {P s τ n n' : ℝ} (R : Reg B P s τ n n')
include R

theorem s1 : 1 ≤ s := le_trans (by norm_num) R.s0
theorem sp : 0 < s := lt_of_lt_of_le one_pos R.s1
theorem P1 : 1 ≤ P := le_trans (by norm_num) R.P20
theorem Pp : 0 < P := lt_of_lt_of_le one_pos R.P1
theorem np : 0 < n := by rw [R.ns]; exact pow_pos R.sp 8

/-- `n` over sixteen powers of `P` and one of `1/τ` is still huge -/
theorem big {x K : ℝ} (K0 : 0 ≤ K) (Ks : K ≤ s^2) (h : n ≤ x * (K * (P^16 * (τ⁻¹)^2))) : s^4 ≤ x := by
  have sp := R.sp
  have le : K * (P^16 * (τ⁻¹)^2) ≤ s^4 := by
    have := mul_le_mul Ks (mul_le_mul R.Ps R.τs (sq_nonneg _) sp.le)
      (mul_nonneg (pow_nonneg R.Pp.le _) (sq_nonneg _)) (sq_nonneg s)
    linarith [show s^2 * (s * s) = s^4 by ring]
  have pos : 0 < K * (P^16 * (τ⁻¹)^2) := by
    rcases eq_or_lt_of_le K0 with k | k
    · rw [← k] at h; simp only [zero_mul, mul_zero] at h; exact absurd R.np (not_lt.2 h)
    · have := R.τ0; have := R.Pp; positivity
  have x0 : 0 ≤ x := by
    by_contra c
    have := mul_neg_of_neg_of_pos (not_le.1 c) pos
    linarith [R.np]
  have h2 := h.trans (mul_le_mul_of_nonneg_left le x0)
  rw [R.ns, show s^8 = s^4 * s^4 by ring] at h2
  exact le_of_mul_le_mul_right h2 (pow_pos sp 4)

end Reg

end TwoStars
