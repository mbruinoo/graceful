import TwoStars.Walk7

/-!
# One tree: all pieces placed, and what the tests say at the end
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

/-- the non-special nodes of `S` -/
def kk : ℕ := (X.Sc \ X.D.F.E).card

theorem m_eq (f : V → ℤ) : X.m = ∑ l ∈ range X.len, (X.Cs f l).size + X.kk := by
  rw [X.sum_Cs]; rfl

theorem kk_le : X.kk ≤ X.m := by unfold kk m; omega

theorem s_end (f : V → ℤ) : X.B.ξ - ∑ l ∈ range X.len, ((X.Cw f l).size:ℝ) / X.n'
    = ((X.kk:ℝ) + eps c X.nV ^ 12 * X.nV) / X.n' := by
  have h : (X.m:ℝ) = ∑ l ∈ range X.len, ((X.Cs f l).size:ℝ) + X.kk := by exact_mod_cast X.m_eq f
  rw [← sum_div, X.xi_eq, div_sub_div_same, h]
  congr 1
  show _ = _
  have : ∑ i ∈ range X.len, ((X.Cw f i).size:ℝ) = ∑ l ∈ range X.len, ((X.Cs f l).size:ℝ) := rfl
  rw [this]; ring

theorem beta_end : X.β ≤ ((X.kk:ℝ) + eps c X.nV ^ 12 * X.nV) / X.n' := by
  have n'0 := X.n'0
  refine X.beta_le.trans ?_
  rw [le_div_iff₀ n'0, X.large.eps_eq, inv_pow]
  have h2 := X.reg.1.n'hi
  have := mul_le_mul_of_nonneg_left h2 (inv_nonneg.2 (pow_nonneg X.large.X0.le 12))
  have : (0:ℝ) ≤ X.kk := Nat.cast_nonneg _
  linarith

/-- one piece moves a test very little -/
theorem tiny2 : Xp c X.nV ^ 600 * ((X.nV:ℝ) ^ (1/2 - γ) / X.nV) ≤ (HH γ X.nV ^ 4)⁻¹ := by
  have n0 := X.large.n0
  have e : (X.nV:ℝ) ^ (1/2 - γ) / X.nV = (X.nV:ℝ) ^ (-(1/2) - γ) := by
    rw [← Real.rpow_sub_one n0.ne']; congr 1; ring
  rw [e, X.HH_pow, ← Real.rpow_neg n0.le]
  refine X.pw 600 _ _ ?_
  have := X.large.c1
  have := X.γ0
  have := X.large.γ1
  push_cast
  linarith

theorem step_small (s : ℝ) (hs : (Xp c X.nV ^ 12)⁻¹ ≤ s) (size : ℝ) (s0 : 0 ≤ size)
    (sz : size ≤ (X.nV:ℝ) ^ (1/2 - γ)) :
    128 * size * (1000 * PP c X.nV ^ 4 / X.B.z) + 384 * (2 * size / (X.n' * s)) ≤ (HH γ X.nV ^ 4)⁻¹
    ∧ big (PP c X.nV) * (1 + PP c X.nV) * (32 * size * (1000 * PP c X.nV ^ 4 / X.B.z)
        + 16 * (2 * size / (X.n' * s)) * (3 * PP c X.nV ^ 4)) ≤ (HH γ X.nV ^ 4)⁻¹ := by
  have X0 := X.large.X0
  have X30 := X.large.X_le
  have X1 := X.large.X1
  have n0 := X.large.n0
  have S := X.reg.2
  have R := X.reg.1
  have P1 := S.P1
  have P0 : (0:ℝ) < PP c X.nV := lt_of_lt_of_le one_pos P1
  have zr : (0:ℝ) < X.B.z := by
    have := S.z1
    exact_mod_cast (show 0 < X.B.z by omega)
  have s0' : 0 < s := lt_of_lt_of_le (inv_pos.2 (pow_pos X0 _)) hs
  set q : ℝ := size / X.nV with hq
  have q0 : 0 ≤ q := div_nonneg s0 n0.le
  have a : 1000 * PP c X.nV ^ 4 / X.B.z * size ≤ 1000 * Xp c X.nV ^ 120 * q := by
    have P4 : PP c X.nV ^ 4 = Xp c X.nV ^ 104 := by unfold PP; rw [← pow_mul]
    have e : 1000 * PP c X.nV ^ 4 / X.B.z * size = 1000 * Xp c X.nV ^ 104 * (1 / X.B.z) * size := by
      rw [P4]; ring
    rw [e]
    have h := mul_le_mul_of_nonneg_left X.inv_z (show 0 ≤ 1000 * Xp c X.nV ^ 104 by positivity)
    refine (mul_le_mul_of_nonneg_right h s0).trans (le_of_eq ?_)
    rw [hq, show (120:ℕ) = 104 + 16 from rfl, pow_add]; ring
  have b : 2 * size / (X.n' * s) ≤ 4 * Xp c X.nV ^ 120 * q := by
    have d : (X.nV:ℝ) / 2 * (Xp c X.nV ^ 12)⁻¹ ≤ X.n' * s :=
      mul_le_mul R.n'lo hs (inv_nonneg.2 (pow_nonneg X0.le _)) X.n'0.le
    have d0 : 0 < (X.nV:ℝ) / 2 * (Xp c X.nV ^ 12)⁻¹ := mul_pos (div_pos n0 two_pos) (inv_pos.2 (pow_pos X0 _))
    refine (div_le_div_of_nonneg_left (mul_nonneg zero_le_two s0) d0 d).trans ?_
    have e : 2 * size / ((X.nV:ℝ) / 2 * (Xp c X.nV ^ 12)⁻¹) = 4 * Xp c X.nV ^ 12 * q := by
      rw [hq]; field_simp; ring
    rw [e]
    exact mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ X1 (by norm_num)) (by norm_num)) q0
  -- the large one
  have big' : big (PP c X.nV) ≤ 390625 * PP c X.nV ^ 8 := by
    have e : big (PP c X.nV) = (3 * PP c X.nV + 2)^8 := rfl
    rw [e]
    refine (pow_le_pow_left₀ (by positivity) (show 3 * PP c X.nV + 2 ≤ 5 * PP c X.nV by linarith) 8).trans
      (le_of_eq ?_)
    ring
  have big0 : 0 ≤ big (PP c X.nV) := by
    have e : big (PP c X.nV) = (3 * PP c X.nV + 2)^8 := rfl
    rw [e]; positivity
  have t0 : 0 ≤ 2 * size / (X.n' * s) := div_nonneg (mul_nonneg zero_le_two s0) (mul_nonneg X.n'0.le s0'.le)
  have inner : 32 * size * (1000 * PP c X.nV ^ 4 / X.B.z) + 16 * (2 * size / (X.n' * s)) * (3 * PP c X.nV ^ 4)
      ≤ 32768 * Xp c X.nV ^ 224 * q := by
    have P4 : PP c X.nV ^ 4 = Xp c X.nV ^ 104 := by unfold PP; rw [← pow_mul]
    have h1 := mul_le_mul_of_nonneg_left a (show (0:ℝ) ≤ 32 by norm_num)
    have h2 := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left b (show (0:ℝ) ≤ 16 by norm_num))
      (show 0 ≤ 3 * PP c X.nV ^ 4 by positivity)
    have e2 : 16 * (4 * Xp c X.nV ^ 120 * q) * (3 * PP c X.nV ^ 4) = 192 * (Xp c X.nV ^ 224 * q) := by
      rw [P4, show (224:ℕ) = 120 + 104 from rfl, pow_add]; ring
    have m : Xp c X.nV ^ 120 * q ≤ Xp c X.nV ^ 224 * q :=
      mul_le_mul_of_nonneg_right (pow_le_pow_right₀ X1 (by norm_num)) q0
    have m0 : 0 ≤ Xp c X.nV ^ 224 * q := mul_nonneg (pow_nonneg X0.le _) q0
    have e1 : 32 * size * (1000 * PP c X.nV ^ 4 / X.B.z) = 32 * (1000 * PP c X.nV ^ 4 / X.B.z * size) := by ring
    linarith
  have qs : q ≤ (X.nV:ℝ) ^ (1/2 - γ) / X.nV := div_le_div_of_nonneg_right sz n0.le
  have fin : ∀ (C : ℝ) (k : ℕ), 0 ≤ C → C ≤ 10^30 → k + 1 ≤ 600 → C * (Xp c X.nV ^ k * q) ≤ (HH γ X.nV ^ 4)⁻¹ := by
    intro C k C0 hC hk
    refine le_trans ?_ X.tiny2
    have h1 : C * Xp c X.nV ^ k ≤ Xp c X.nV ^ 600 := by
      refine le_trans ?_ (pow_le_pow_right₀ X1 hk)
      rw [pow_succ' (Xp c X.nV) k]
      exact mul_le_mul_of_nonneg_right (hC.trans X30) (pow_nonneg X0.le _)
    rw [← mul_assoc]
    exact mul_le_mul h1 qs q0 (pow_nonneg X0.le _)
  constructor
  · have h1 := mul_le_mul_of_nonneg_left a (show (0:ℝ) ≤ 128 by norm_num)
    have h2 := mul_le_mul_of_nonneg_left b (show (0:ℝ) ≤ 384 by norm_num)
    have e1 : 128 * size * (1000 * PP c X.nV ^ 4 / X.B.z) = 128 * (1000 * PP c X.nV ^ 4 / X.B.z * size) := by ring
    have h3 := fin 129536 120 (by norm_num) (by norm_num) (by norm_num)
    linarith
  · have Y : big (PP c X.nV) * (1 + PP c X.nV) ≤ 390625 * PP c X.nV ^ 8 * (2 * PP c X.nV) :=
      mul_le_mul big' (by linarith) (by positivity) (by positivity)
    have i0 : 0 ≤ 32 * size * (1000 * PP c X.nV ^ 4 / X.B.z) + 16 * (2 * size / (X.n' * s)) * (3 * PP c X.nV ^ 4) := by
      have : 0 ≤ 1000 * PP c X.nV ^ 4 / (X.B.z:ℝ) := div_nonneg (by positivity) zr.le
      exact add_nonneg (mul_nonneg (mul_nonneg (by norm_num) s0) this)
        (mul_nonneg (mul_nonneg (by norm_num) t0) (by positivity))
    refine (mul_le_mul Y inner i0 (by positivity)).trans ?_
    have P9 : PP c X.nV ^ 8 * PP c X.nV = Xp c X.nV ^ 234 := by
      rw [← pow_succ]; unfold PP; rw [← pow_mul]
    have e : 390625 * PP c X.nV ^ 8 * (2 * PP c X.nV) * (32768 * Xp c X.nV ^ 224 * q)
        = (390625 * 2 * 32768) * (Xp c X.nV ^ 234 * Xp c X.nV ^ 224 * q) := by
      rw [← P9]; ring
    rw [e, ← pow_add]
    exact fin _ _ (by norm_num) (by norm_num) (by norm_num)

end Ctx

end TwoStars
