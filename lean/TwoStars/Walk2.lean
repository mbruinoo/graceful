import TwoStars.Walk1

/-!
# One tree: the sizes of the run
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

/-- powers of `Xp` cost little -/
theorem pw (k : ℕ) (a b : ℝ) (h : c * k + a ≤ b) : Xp c X.nV ^ k * (X.nV:ℝ) ^ a ≤ (X.nV:ℝ) ^ b := by
  rw [X.large.Xpow, ← Real.rpow_add X.large.n0]
  exact Real.rpow_le_rpow_of_exponent_le X.large.n1 h

theorem Xp26 (k : ℕ) (hk : k ≤ 1000000) : Xp c X.nV ^ k ≤ X.nV := X.large.X_n k hk

theorem HH_pow (k : ℕ) : HH γ X.nV ^ k = (X.nV:ℝ) ^ (γ / 16 * k) := by
  unfold HH
  rw [← Real.rpow_natCast, ← Real.rpow_mul X.large.n0.le]

theorem HH_big : (10:ℝ) ^ 100 ≤ HH γ X.nV := by
  have h : Xp c X.nV ^ 4 ≤ HH γ X.nV := by
    refine X.large.Xpow_le 4 _ ?_
    have := X.large.cγ
    have := X.γ0
    push_cast
    linarith
  refine le_trans ?_ h
  refine le_trans ?_ (pow_le_pow_left₀ (by norm_num) X.large.X_le 4)
  rw [← pow_mul]
  norm_num

theorem sc_le : (X.Sc.card : ℝ) ≤ 10 * (X.nV:ℝ) ^ (1/2 + γ) := by
  have h : X.Sc.card ≤ 2 * (X.nV / (LP γ X.nV + 1) + 4) := X.D.cS
  have h' : (X.Sc.card:ℝ) ≤ 2 * (((X.nV / (LP γ X.nV + 1) : ℕ) : ℝ) + 4) := by exact_mod_cast h
  have one : (1:ℝ) ≤ (X.nV:ℝ) ^ (1/2 + γ) := Real.one_le_rpow X.large.n1 (by have := X.γ0; linarith)
  have := X.div_L
  linarith

theorem LP_le : (LP γ X.nV : ℝ) ≤ (X.nV:ℝ) ^ (1/2 - γ) :=
  Nat.floor_le (Real.rpow_nonneg X.large.n0.le _)

theorem size_le (f : V → ℤ) (i : ℕ) : ((X.Cw f i).size : ℝ) ≤ (X.nV:ℝ) ^ (1/2 - γ) := by
  have one : (1:ℝ) ≤ (X.nV:ℝ) ^ (1/2 - γ) := Real.one_le_rpow X.large.n1 (by have := X.large.γ1; linarith)
  unfold Cw
  split
  swap
  · exact (show ((dummy.size : ℕ) : ℝ) = 1 by simp [dummy]) ▸ one
  next h =>
  have h' : i < X.len := by omega
  rw [X.size_eq f h', X.O_card]
  refine le_trans ?_ X.LP_le
  exact_mod_cast X.D.size _ (X.top_mem _)

theorem size1 (f : V → ℤ) (i : ℕ) : 1 ≤ (X.Cw f i).size := by
  unfold Cw
  split
  exacts [X.size_pos f i, le_rfl]

theorem sum_Cw (f : V → ℤ) : ∑ l ∈ range (X.len - 1), (X.Cw f l).size + (X.Sc \ X.D.F.E).card ≤ X.m := by
  have a : ∑ l ∈ range (X.len - 1), (X.Cw f l).size = ∑ l ∈ range (X.len - 1), (X.Cs f l).size :=
    sum_congr rfl fun l hl => by rw [X.Cw_eq f (mem_range.1 hl)]
  have b : ∑ l ∈ range (X.len - 1), (X.Cs f l).size ≤ ∑ l ∈ range X.len, (X.Cs f l).size :=
    sum_le_sum_of_subset (range_mono (Nat.sub_le _ _))
  rw [X.sum_Cs] at b
  unfold m
  omega

theorem xi_eq : X.B.ξ = ((X.m:ℝ) + eps c X.nV ^ 12 * X.nV) / X.n' := rfl

theorem n'0 : 0 < X.n' := lt_of_lt_of_le (div_pos X.large.n0 (by norm_num)) X.reg.1.n'lo

/-- what is left of the step parameter after all the pieces but the last -/
theorem left (f : V → ℤ) :
    (Xp c X.nV ^ 12)⁻¹ ≤ X.B.ξ - ∑ l ∈ range (X.len - 1), ((X.Cw f l).size:ℝ) / X.n' := by
  have n'0 := X.n'0
  have h1 : (∑ l ∈ range (X.len - 1), ((X.Cw f l).size:ℝ)) ≤ X.m := by
    have := X.sum_Cw f
    have h : ∑ l ∈ range (X.len - 1), (X.Cw f l).size ≤ X.m := by omega
    exact_mod_cast h
  rw [← sum_div, X.xi_eq, div_sub_div_same, le_div_iff₀ n'0, X.large.eps_eq, inv_pow]
  have h2 := X.reg.1.n'hi
  have := mul_le_mul_of_nonneg_left h2 (inv_nonneg.2 (pow_nonneg X.large.X0.le 12))
  linarith

/-- the step parameter below which the run is not followed -/
noncomputable def β : ℝ := 8 / Xp c X.nV ^ 13

theorem beta_le : X.β ≤ (Xp c X.nV ^ 12)⁻¹ := by
  have X0 := X.large.X0
  unfold β
  rw [pow_succ (Xp c X.nV) 12, div_le_iff₀ (mul_pos (pow_pos X0 _) X0), inv_mul_eq_div]
  rw [mul_div_cancel_left₀ _ (pow_ne_zero 12 X0.ne')]
  exact le_trans (by norm_num) X.large.X_le

theorem base (ω : X.B.Ω) (UN UL G0 : Finset ℤ) (GU : G0 ⊆ UN) :
    Base (state0 X.B ω X.n' (qP c X.nV) UN UL) G0 X.β (PP c X.nV) := by
  have S := X.reg.2
  have X0 := X.large.X0
  have X30 := X.large.X_le
  have w2 := X.large.w_lo
  have zh := X.large.z_hi
  have zl := X.large.z_lo
  have wh := X.large.w_hi
  have big : Xp c X.nV ^ 14 ≤ (X.nV:ℝ) / Xp c X.nV ^ 2 := by
    rw [le_div_iff₀ (pow_pos X0 _), ← pow_add]
    exact X.Xp26 _ (by norm_num)
  have h13 : (1:ℝ) ≤ Xp c X.nV ^ 13 := one_le_pow₀ X.large.X1
  have h14 : 10 * Xp c X.nV ^ 13 ≤ Xp c X.nV ^ 14 := by
    rw [pow_succ' (Xp c X.nV) 13]
    exact mul_le_mul_of_nonneg_right (le_trans (by norm_num) X30) (by positivity)
  have wpos : (0:ℝ) < wP c X.nV := lt_of_lt_of_le (div_pos X.large.n0 (pow_pos X0 _)) w2
  refine base_state0 S.ok S.wz S.z1 ω X.n' X.n'0 _ UN UL GU ?_ ?_ S.P1 ?_ ?_
  · exact div_pos (by norm_num) (pow_pos X0 _)
  · show ((zP c X.nV:ℝ) + 3) / (2 * (wP c X.nV:ℝ)) ≤ 8 / Xp c X.nV ^ 13 / 8
    have e : 8 / Xp c X.nV ^ 13 / 8 = 1 / Xp c X.nV ^ 13 := by
      field_simp
    rw [e, div_le_div_iff₀ (mul_pos two_pos wpos) (pow_pos X0 _)]
    have a := (le_div_iff₀ (pow_pos X0 13)).1 zh
    linarith
  · show 8 ≤ PP c X.nV * (8 / Xp c X.nV ^ 13)
    have e : PP c X.nV * (8 / Xp c X.nV ^ 13) = 8 * Xp c X.nV ^ 13 := by
      unfold PP
      rw [show (26:ℕ) = 13 + 13 from rfl, pow_add]
      field_simp
    rw [e]; linarith
  · show (wP c X.nV:ℝ) ≤ PP c X.nV * (8 / Xp c X.nV ^ 13) * (zP c X.nV:ℝ)
    have e : PP c X.nV * (8 / Xp c X.nV ^ 13) = 8 * Xp c X.nV ^ 13 := by
      unfold PP
      rw [show (26:ℕ) = 13 + 13 from rfl, pow_add]
      field_simp
    rw [e]
    have a := mul_le_mul_of_nonneg_left zl (show 0 ≤ 8 * Xp c X.nV ^ 13 by positivity)
    have b : 8 * Xp c X.nV ^ 13 * ((X.nV:ℝ) / Xp c X.nV ^ 15 - 1)
        = 8 * ((X.nV:ℝ) / Xp c X.nV ^ 2) - 8 * Xp c X.nV ^ 13 := by
      rw [show (15:ℕ) = 13 + 2 from rfl, pow_add]
      field_simp
    rw [b] at a
    linarith

/-! ## the number of pieces -/

theorem nb_le (s : V) : (((G.neighborFinset s).filter (· ∉ X.Xl)).card : ℝ) ≤ (X.nV:ℝ) ^ (1/2 - 2 * γ) := by
  have key : ∀ w, lvs G w ⊆ X.Xl → (inner G w : ℝ) ≤ (X.nV:ℝ) ^ (1/2 - 2 * γ) →
      (((G.neighborFinset w).filter (· ∉ X.Xl)).card : ℝ) ≤ (X.nV:ℝ) ^ (1/2 - 2 * γ) := by
    intro w sub h
    refine le_trans ?_ h
    have ls : lvs G w ⊆ G.neighborFinset w := fun y hy => (mem_neighborFinset ..).2 ((mem_lvs G).1 hy).1
    have e : inner G w = (G.neighborFinset w \ lvs G w).card := by
      rw [card_sdiff_of_subset ls, card_neighborFinset_eq_degree]
      unfold inner
      rw [leaves_eq]
    rw [e]
    refine Nat.cast_le.2 (card_le_card fun y hy => ?_)
    obtain ⟨a, b⟩ := mem_filter.1 hy
    exact Finset.mem_sdiff.2 ⟨a, fun d => b (sub d)⟩
  by_cases su : s = u
  · rw [su]
    exact key u (fun y hy => mem_union_left _ (mem_union_left _ hy)) X.iu
  by_cases sv : s = v
  · rw [sv]
    exact key v (fun y hy => mem_union_left _ (mem_union_right _ hy)) X.iv
  refine le_trans ?_ (X.deg s su sv)
  rw [← card_neighborFinset_eq_degree]
  exact Nat.cast_le.2 (card_filter_le _ _)

noncomputable def Δ : ℕ := ⌊(X.nV:ℝ) ^ (1/2 - 2 * γ)⌋₊

theorem nb_nat (s : V) : ((G.neighborFinset s).filter (· ∉ X.Xl)).card ≤ X.Δ := Nat.le_floor (X.nb_le s)

theorem Δ_le : (X.Δ : ℝ) ≤ (X.nV:ℝ) ^ (1/2 - 2 * γ) := Nat.floor_le (Real.rpow_nonneg X.large.n0.le _)

theorem len_le : (X.len : ℝ) ≤ 10 * (X.nV:ℝ) ^ (1 - γ) := by
  have h : X.len ≤ X.Sc.card * X.Δ := by
    unfold len
    rw [X.D.cut.order_length]
    exact X.D.cut.card_tops X.Δ fun s _ => X.nb_nat s
  have h' : (X.len:ℝ) ≤ (X.Sc.card:ℝ) * X.Δ := by exact_mod_cast h
  refine h'.trans ((mul_le_mul X.sc_le X.Δ_le (Nat.cast_nonneg _)
    (mul_nonneg (by norm_num) (Real.rpow_nonneg X.large.n0.le _))).trans (le_of_eq ?_))
  rw [mul_assoc, ← Real.rpow_add X.large.n0]
  congr 2
  ring

end Ctx

end TwoStars
