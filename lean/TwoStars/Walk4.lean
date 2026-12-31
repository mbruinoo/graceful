import TwoStars.Walk3

/-!
# One tree: the run of all pieces but the last
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

theorem card_opts_le (A : Finset ℤ) : (opts A).card ≤ (A.card + 1)^2 := by
  unfold opts
  refine (card_insert_le _ _).trans ?_
  have h1 := card_union_le (A.image fun g => [g]) (A.offDiag.image fun p => [p.1, p.2])
  have h2 := card_image_le (s := A) (f := fun g => [g])
  have h3 := card_image_le (s := A.offDiag) (f := fun p => [p.1, p.2])
  have h4 : A.offDiag.card ≤ A.card * A.card := by
    rw [offDiag_card]; exact Nat.sub_le _ _
  nlinarith

namespace Ctx

include X

theorem sizes (f : V → ℤ) (card : ℕ) (types : Real.log (2 * card) ≤ HH γ X.nV) :
    Sizes X.nV (HH γ X.nV) (PP c X.nV) X.n' X.B.ξ X.B.w X.B.z (X.Cw f) (X.len - 1) X.sp card := by
  have X0 := X.large.X0
  have X30 := X.large.X_le
  have X1 := X.large.X1
  have n0 := X.large.n0
  have n1 := X.large.n1
  have γ0 := X.γ0
  have γ1 := X.large.γ1
  have S := X.reg.2
  have R := X.reg.1
  have Pp : PP c X.nV = Xp c X.nV ^ 26 := rfl
  have H8 : HH γ X.nV ^ 8 = (X.nV:ℝ) ^ (γ/2) := by
    rw [X.HH_pow]; congr 1; push_cast; ring
  have H16 : HH γ X.nV ^ 16 = (X.nV:ℝ) ^ γ := by
    rw [X.HH_pow]; congr 1; push_cast; ring
  have H24 : HH γ X.nV ^ 24 = (X.nV:ℝ) ^ (3*γ/2) := by
    rw [X.HH_pow]; congr 1; push_cast; ring
  have n'0 := X.n'0
  refine
    { P20 := R.P20, H100 := X.HH_big, PH := ?_, Hn := ?_, n'lo := R.n'lo, n'hi := R.n'hi
      wlo := R.wn, zlo := R.zn, zhi := R.zn'.trans R.n'hi, ξ0 := S.ok.ξ0, ξ1 := S.ok.ξ1, left := ?_
      size1 := X.size1 f, big := fun i _ => ?_, total := ?_, many := ?_, special := ?_, few := fun i hi => ?_
      types := types }
  · rw [Pp, ← pow_mul]
    refine X.large.Xpow_le _ _ ?_
    have := X.large.cγ
    push_cast
    linarith
  · rw [X.HH_pow]
    refine le_trans (Real.rpow_le_rpow_of_exponent_le n1 ?_) (le_of_eq (Real.rpow_one _))
    push_cast; linarith
  · refine le_trans ?_ (X.left f)
    rw [Pp, one_div]
    exact inv_anti₀ (pow_pos X0 _) (pow_le_pow_right₀ X1 (by norm_num))
  · rw [H16]
    have h := X.size_le f i
    refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (Nat.cast_nonneg _) h 2)
      (Real.rpow_nonneg n0.le _)).trans ?_
    rw [sq, ← Real.rpow_add n0, ← Real.rpow_add n0]
    refine le_trans (Real.rpow_le_rpow_of_exponent_le n1 ?_) (le_of_eq (Real.rpow_one _))
    linarith
  · have h1 := X.sum_Cw f
    have h2 := X.m_le
    have h3 : (0:ℝ) ≤ X.nV / Xp c X.nV := div_nonneg n0.le X0.le
    have h4 : ∑ i ∈ range (X.len - 1), ((X.Cw f i).size : ℝ) ≤ X.m := by
      have h : ∑ i ∈ range (X.len - 1), (X.Cw f i).size ≤ X.m := by omega
      exact_mod_cast h
    linarith
  · rw [H8]
    have h1 := X.len_le
    have h2 : ((X.len - 1 : ℕ) : ℝ) ≤ X.len := by exact_mod_cast Nat.sub_le _ _
    refine (mul_le_mul_of_nonneg_right (h2.trans h1) (Real.rpow_nonneg n0.le _)).trans ?_
    have e : 10 * (X.nV:ℝ) ^ (1 - γ) * (X.nV:ℝ) ^ (γ/2) = 10 * (X.nV:ℝ) ^ (1 - γ/2) := by
      rw [mul_assoc, ← Real.rpow_add n0]; congr 2; ring
    rw [e]
    have big : (10:ℝ) ≤ (X.nV:ℝ) ^ (γ/2) := by
      rw [← H8]
      exact le_trans (by norm_num) (X.HH_big.trans (le_self_pow₀ (le_trans (by norm_num) X.HH_big) (by norm_num)))
    have s : (X.nV:ℝ) ^ (1 - γ/2) * (X.nV:ℝ) ^ (γ/2) = X.nV := by
      rw [← Real.rpow_add n0]
      have : 1 - γ/2 + γ/2 = 1 := by ring
      rw [this, Real.rpow_one]
    have := mul_le_mul_of_nonneg_left big (Real.rpow_nonneg n0.le (1 - γ/2))
    rw [s] at this
    linarith
  · exact X.sp_sub
  · rw [H24]
    have c1 : X.sp.card ≤ 4 * X.Δ := X.card_sp X.Δ fun s _ => X.nb_nat s
    have c' : (X.sp.card:ℝ) ≤ 4 * (X.nV:ℝ) ^ (1/2 - 2*γ) := by
      have : (X.sp.card:ℝ) ≤ 4 * X.Δ := by exact_mod_cast c1
      exact this.trans (mul_le_mul_of_nonneg_left X.Δ_le (by norm_num))
    have h := X.size_le f i
    have nn : ∀ a : ℝ, 0 ≤ (X.nV:ℝ) ^ a := fun a => Real.rpow_nonneg n0.le a
    refine (mul_le_mul_of_nonneg_right (mul_le_mul c' h (Nat.cast_nonneg _) (mul_nonneg (by norm_num) (nn _)))
      (nn _)).trans ?_
    rw [mul_assoc, mul_assoc, ← Real.rpow_add n0, ← Real.rpow_add n0]
    refine mul_le_mul_of_nonneg_left ?_ (by norm_num)
    refine le_trans (Real.rpow_le_rpow_of_exponent_le n1 ?_) (le_of_eq (Real.rpow_one _))
    linarith

/-- there are only polynomially many tests -/
theorem types (ω : X.B.Ω) (f : V → ℤ) :
    Real.log (2 * Fintype.card (Tc X.Sb (X.Gc f) ⊕ X.T2 f)) ≤ HH γ X.nV := by
  have n60 := X.large.n_big
  have lo := X.D.F.lo
  have hi := X.D.F.hi
  set n := X.nV with hn
  have nn : (10:ℕ)^60 ≤ n := by
    have : (10:ℝ)^60 ≤ (n:ℝ) := n60
    exact_mod_cast this
  have n100 : 100 ≤ n := le_trans (by norm_num) nn
  have xc : (TwoStars.X X.D.F.M).card ≤ n := by
    unfold TwoStars.X
    rw [Int.card_Ioo]
    have : (X.D.F.M:ℤ) + 1 ≤ n := hi
    omega
  have gc : (X.Gc f).card ≤ n := card_image_le.trans (card_le_univ _)
  have gn : (X.Gn f).card ≤ n := card_image_le.trans (card_le_univ _)
  have g1 : (G1 X.B (X.Gn f)).card ≤ n + 4 := by
    unfold G1
    refine (card_union_le _ _).trans (Nat.add_le_add gn ?_)
    exact card_le_four
  have o1 : Fintype.card {gs // gs ∈ opts (X.Gc f)} ≤ (n+1)^2 := by
    rw [Fintype.card_coe]
    exact (card_opts_le _).trans (Nat.pow_le_pow_left (by omega) 2)
  have o2 : Fintype.card {gs // gs ∈ opts (G1 X.B (X.Gn f))} ≤ (n+5)^2 := by
    rw [Fintype.card_coe]
    exact (card_opts_le _).trans (Nat.pow_le_pow_left (by omega) 2)
  have k1 : Fintype.card (Kind X.Sb) ≤ 1 + 3 * n := by
    unfold Kind
    rw [Fintype.card_sum, Fintype.card_sum, Fintype.card_sum, Fintype.card_unit, Fintype.card_coe]
    have : (TwoStars.X X.Sb.M).card ≤ n := xc
    omega
  have t1 : Fintype.card (Tc X.Sb (X.Gc f)) ≤ (n+1)^2 * (1 + 3*n) := by
    unfold Tc
    rw [Fintype.card_prod]
    exact Nat.mul_le_mul o1 k1
  have t2 : Fintype.card (Fk X.B (X.Gn f)) ≤ (n+5)^2 * ((1 + n) * 3) := by
    unfold Fk
    rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_sum, Fintype.card_unit, Fintype.card_coe,
      Fintype.card_option, Fintype.card_fin]
    have : (TwoStars.X X.B.M).card ≤ n := xc
    refine Nat.mul_le_mul ((Fintype.card_coe _).symm.le.trans o2) (Nat.mul_le_mul ?_ le_rfl)
    rw [Fintype.card_coe]
    omega
  have t3 : Fintype.card X.Rj ≤ 3 * (n * (n * n)) := by
    unfold Rj
    rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_prod, Fintype.card_fin, Fintype.card_coe]
    exact Nat.mul_le_mul le_rfl (Nat.mul_le_mul xc (Nat.mul_le_mul xc xc))
  have total : 2 * Fintype.card (Tc X.Sb (X.Gc f) ⊕ X.T2 f) ≤ n^5 := by
    unfold T2
    rw [Fintype.card_sum, Fintype.card_sum]
    have a : (n+1)^2 * (1 + 3*n) ≤ 16 * n^3 := by
      have h1 : n + 1 ≤ 2*n := by omega
      have h2 : 1 + 3*n ≤ 4*n := by omega
      refine (Nat.mul_le_mul (Nat.pow_le_pow_left h1 2) h2).trans (le_of_eq ?_)
      ring
    have b : (n+5)^2 * ((1 + n) * 3) ≤ 24 * n^3 := by
      have h1 : n + 5 ≤ 2*n := by omega
      have h2 : (1 + n) * 3 ≤ 6*n := by omega
      refine (Nat.mul_le_mul (Nat.pow_le_pow_left h1 2) h2).trans (le_of_eq ?_)
      ring
    have d : 3 * (n * (n * n)) = 3 * n^3 := by ring
    have e : 100 * n^3 ≤ n^5 := by
      rw [show n^5 = n^2 * n^3 by ring]
      exact Nat.mul_le_mul_right _ (le_trans n100 (Nat.le_self_pow (by norm_num) n))
    omega
  have pos : 0 < 2 * Fintype.card (Tc X.Sb (X.Gc f) ⊕ X.T2 f) := by
    have : Nonempty (Tc X.Sb (X.Gc f)) := ⟨(⟨[], mem_insert_self _ _⟩, .inl ())⟩
    have : 0 < Fintype.card (Tc X.Sb (X.Gc f) ⊕ X.T2 f) := Fintype.card_pos
    omega
  have h : (2 * Fintype.card (Tc X.Sb (X.Gc f) ⊕ X.T2 f) : ℝ) ≤ (n:ℝ)^5 := by exact_mod_cast total
  refine (Real.log_le_log (by exact_mod_cast pos) h).trans ?_
  rw [Real.log_pow]
  have l := X.large.logn
  have l0 : 0 ≤ Real.log (n:ℝ) := Real.log_nonneg X.large.n1
  show ((5:ℕ):ℝ) * Real.log (n:ℝ) ≤ (n:ℝ)^(γ/16)
  change 100 * Real.log (n:ℝ) ≤ (n:ℝ)^(γ/16) at l
  push_cast
  linarith

end Ctx

end TwoStars
