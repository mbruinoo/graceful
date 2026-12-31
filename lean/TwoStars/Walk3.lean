import TwoStars.Walk2

/-!
# One tree: the start of the run is close enough
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

theorem opts_mono {A B : Finset ℤ} (h : A ⊆ B) : opts A ⊆ opts B := by
  intro gs hg
  unfold opts at hg ⊢
  rcases mem_insert.1 hg with e | e
  · exact e ▸ mem_insert_self _ _
  refine mem_insert_of_mem (mem_union.2 ?_)
  rcases mem_union.1 e with e | e
  · exact Or.inl (image_subset_image h e)
  · refine Or.inr (image_subset_image (fun p hp => ?_) e)
    obtain ⟨a, b, ne⟩ := mem_offDiag.1 hp
    exact mem_offDiag.2 ⟨h a, h b, ne⟩

/-- an element of a shaped test carries little, whatever else is used -/
theorem shape_at {I : Type} [DecidableEq I] {Φ : CTest I} {β P : ℝ} (H : Shape Φ β) (β0 : 0 ≤ β) (P1 : 1 ≤ P)
    {S : State} (ι0 : ∀ el, 0 ≤ S.ι el) (ι1 : ∀ el, S.ι el ≤ P) (el : Elem) : Φ.at S el ≤ 8 * β * P^4 := by
  classical
  obtain ⟨T, cT, sub⟩ := H.few el
  exact at_le S Φ el T β P P1 ι0 ι1 H.c4 H.κ0 H.κ1 β0 sub cT

namespace Ctx

include X

theorem beta_xi : X.β ≤ X.B.ξ := by
  have n'0 := X.n'0
  refine X.beta_le.trans ?_
  have h2 := X.reg.1.n'hi
  have := mul_le_mul_of_nonneg_left h2 (inv_nonneg.2 (pow_nonneg X.large.X0.le 12))
  have m0 : (0:ℝ) ≤ X.m := Nat.cast_nonneg _
  rw [X.xi_eq, le_div_iff₀ n'0, X.large.eps_eq, inv_pow]
  linarith

theorem inv0 (ω : X.B.Ω) (UN UL : Finset ℤ) :
    Inv (state0 X.B ω X.n' (qP c X.nV) UN UL) ∅ (state0 X.B ω X.n' (qP c X.nV) UN UL) (PP c X.nV) :=
  inv_of (X.base ω UN UL ∅ (empty_subset _)) (runState_refl (X.base ω UN UL ∅ (empty_subset _))) X.beta_xi

/-- what one element carries in a shaped test -/
noncomputable def σ0 : ℝ := 8 * (1 / (X.B.z:ℝ)) * PP c X.nV ^ 4

theorem shape_drop {I : Type} [DecidableEq I] {Φ : CTest I} (H : Shape Φ (1 / (X.B.z:ℝ))) (ω : X.B.Ω)
    (UN UL : Finset ℤ) :
    |Φ.ev (state0 X.B ω X.n' (qP c X.nV) UN UL) - Φ.ev (X.Se ω)| ≤ (UN.card + UL.card) * X.σ0 := by
  have S := X.reg.2
  have I := X.inv0 ω ∅ ∅
  have zr : (0:ℝ) < X.B.z := by
    have := S.z1
    exact_mod_cast (show 0 < X.B.z by omega)
  have pos := pos_of _ ∅ _ _ S.ok.room S.z1 X.n'0 I
  have ι0 : ∀ el, 0 ≤ (state0 X.B ω X.n' (qP c X.nV) ∅ ∅).ι el := fun el => by
    unfold State.ι; split
    exacts [pos.ιL _, pos.ιN _]
  have ι1 : ∀ el, (state0 X.B ω X.n' (qP c X.nV) ∅ ∅).ι el ≤ PP c X.nV := fun el => by
    unfold State.ι; split
    exacts [I.ιL _, I.ιN _]
  refine ev_drop X.B ω X.n' _ UN UL Φ X.σ0 H.κ0 ι0 fun el => ?_
  exact shape_at H (div_nonneg zero_le_one zr.le) S.P1 ι0 ι1 el

theorem zlo16 : (X.nV:ℝ) / Xp c X.nV ^ 16 ≤ X.B.z := by
  have X0 := X.large.X0
  have X30 := X.large.X_le
  have zl := X.large.z_lo
  have h : (2:ℝ) ≤ (X.nV:ℝ) / Xp c X.nV ^ 16 :=
    le_trans (by norm_num) (X.large.nX_big 16 (by norm_num))
  have e : (X.nV:ℝ) / Xp c X.nV ^ 15 = Xp c X.nV * ((X.nV:ℝ) / Xp c X.nV ^ 16) := by
    rw [show (16:ℕ) = 15 + 1 from rfl, pow_succ]
    field_simp
  have := mul_le_mul_of_nonneg_right (le_trans (by norm_num : (2:ℝ) ≤ 10^30) X30)
    (le_trans (by norm_num : (0:ℝ) ≤ 2) h)
  show _ ≤ ((zP c X.nV : ℤ) : ℝ)
  linarith

theorem inv_z : 1 / (X.B.z:ℝ) ≤ Xp c X.nV ^ 16 / X.nV := by
  have h := X.zlo16
  have p : (0:ℝ) < (X.nV:ℝ) / Xp c X.nV ^ 16 := div_pos X.large.n0 (pow_pos X.large.X0 _)
  refine (one_div_le_one_div_of_le p h).trans (le_of_eq ?_)
  rw [one_div_div]

/-- the one small quantity: a few hundred powers of `Xp` over a root of `n` -/
theorem tiny : Xp c X.nV ^ 121 * (X.nV:ℝ) ^ (γ - 1/2) ≤ (HH γ X.nV ^ 4)⁻¹ := by
  rw [X.HH_pow, ← Real.rpow_neg X.large.n0.le]
  refine X.pw 121 _ _ ?_
  have := X.large.c1
  have := X.large.γ1
  push_cast
  linarith

theorem tiny1 : Xp c X.nV ^ 121 / X.nV ≤ Xp c X.nV ^ 121 * (X.nV:ℝ) ^ (γ - 1/2) := by
  rw [div_eq_mul_inv, ← Real.rpow_neg_one]
  refine mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le X.large.n1 ?_) (pow_nonneg X.large.X0.le _)
  have := X.γ0
  linarith

theorem used_card (f : V → ℤ) :
    ((X.UN f).card : ℝ) + (X.UL f).card ≤ 40 * (X.nV:ℝ) ^ (1/2 + γ) ∧ ((X.UN f).card : ℝ) ≤ 20 * (X.nV:ℝ) ^ (1/2 + γ) := by
  have w : (X.D.F.Sp ∪ X.Sc).card ≤ 8 + X.Sc.card := by
    have := card_union_le X.D.F.Sp X.Sc
    have := X.D.F.cS
    omega
  have a : (X.UN f).card ≤ 8 + X.Sc.card := card_image_le.trans w
  have b : (X.UL f).card ≤ 8 + X.Sc.card := card_image_le.trans ((X.inside_card _).trans w)
  have a' : ((X.UN f).card : ℝ) ≤ 8 + X.Sc.card := by exact_mod_cast a
  have b' : ((X.UL f).card : ℝ) ≤ 8 + X.Sc.card := by exact_mod_cast b
  have s := X.sc_le
  have one : (1:ℝ) ≤ (X.nV:ℝ) ^ (1/2 + γ) := Real.one_le_rpow X.large.n1 (by have := X.γ0; linarith)
  constructor <;> linarith

/-- taking away what `S` uses moves a shaped test very little -/
theorem used_small (f : V → ℤ) : (((X.UN f).card : ℝ) + (X.UL f).card) * X.σ0 ≤ (HH γ X.nV ^ 4)⁻¹ := by
  have X0 := X.large.X0
  have X30 := X.large.X_le
  have n0 := X.large.n0
  have S := X.reg.2
  have zr : (0:ℝ) < X.B.z := by
    have := S.z1
    exact_mod_cast (show 0 < X.B.z by omega)
  have h1 := (X.used_card f).1
  have h2 := X.inv_z
  have P4 : PP c X.nV ^ 4 = Xp c X.nV ^ 104 := by unfold PP; rw [← pow_mul]
  have s0 : X.σ0 ≤ 8 * (Xp c X.nV ^ 16 / X.nV) * Xp c X.nV ^ 104 := by
    unfold σ0; rw [P4]
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left h2 (by norm_num)) (pow_nonneg X0.le _)
  have s00 : 0 ≤ X.σ0 := by
    unfold σ0
    have := div_nonneg (zero_le_one' ℝ) zr.le
    have P1 := S.P1
    have : (0:ℝ) ≤ PP c X.nV := le_trans zero_le_one P1
    positivity
  refine (mul_le_mul h1 s0 s00 (mul_nonneg (by norm_num) (Real.rpow_nonneg n0.le _))).trans ?_
  have e : 40 * (X.nV:ℝ) ^ (1/2 + γ) * (8 * (Xp c X.nV ^ 16 / X.nV) * Xp c X.nV ^ 104)
      = 320 * (Xp c X.nV ^ 120 * (X.nV:ℝ) ^ (γ - 1/2)) := by
    have e1 : (X.nV:ℝ) ^ (γ - 1/2) = (X.nV:ℝ) ^ (1/2 + γ) / X.nV := by
      have : γ - 1/2 = (1/2 + γ) - 1 := by ring
      rw [this, Real.rpow_sub_one n0.ne']
    rw [e1, show (120:ℕ) = 16 + 104 from rfl, pow_add]
    ring
  rw [e]
  refine le_trans ?_ X.tiny
  rw [show (121:ℕ) = 120 + 1 from rfl, pow_succ' (Xp c X.nV) 120, mul_assoc]
  exact mul_le_mul_of_nonneg_right (le_trans (by norm_num) X30)
    (mul_nonneg (pow_nonneg X0.le _) (Real.rpow_nonneg n0.le _))

theorem rep_small (f : V → ℤ) :
    ((X.UN f).card : ℝ) * ((24:ℕ) / (X.nV:ℝ)) * PP c X.nV ^ 2 ≤ (HH γ X.nV ^ 4)⁻¹ := by
  have X0 := X.large.X0
  have X30 := X.large.X_le
  have n0 := X.large.n0
  have h1 := (X.used_card f).2
  have P2 : PP c X.nV ^ 2 = Xp c X.nV ^ 52 := by unfold PP; rw [← pow_mul]
  rw [P2]
  refine (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right h1 (div_nonneg (Nat.cast_nonneg _) n0.le))
    (pow_nonneg X0.le _)).trans ?_
  have e1 : (X.nV:ℝ) ^ (γ - 1/2) = (X.nV:ℝ) ^ (1/2 + γ) / X.nV := by
    have : γ - 1/2 = (1/2 + γ) - 1 := by ring
    rw [this, Real.rpow_sub_one n0.ne']
  have e : 20 * (X.nV:ℝ) ^ (1/2 + γ) * (((24:ℕ):ℝ) / X.nV) * Xp c X.nV ^ 52
      = 480 * (Xp c X.nV ^ 52 * (X.nV:ℝ) ^ (γ - 1/2)) := by
    rw [e1]; push_cast; ring
  rw [e]
  refine le_trans ?_ X.tiny
  have h69 : (480:ℝ) ≤ Xp c X.nV ^ 69 :=
    le_trans (le_trans (by norm_num) X30) (le_self_pow₀ X.large.X1 (by norm_num))
  rw [show (121:ℕ) = 69 + 52 from rfl, pow_add, mul_assoc]
  exact mul_le_mul_of_nonneg_right h69 (mul_nonneg (pow_nonneg X0.le _) (Real.rpow_nonneg n0.le _))

/-- the error of the start is small -/
theorem err (f : V → ℤ) :
    eC X.B (PP c X.nV) (τR γ X.nV) + (((X.UN f).card : ℝ) + (X.UL f).card) * X.σ0 ≤ (HH γ X.nV ^ 3)⁻¹ := by
  have X0 := X.large.X0
  have X30 := X.large.X_le
  have X1 := X.large.X1
  have n0 := X.large.n0
  set q : ℝ := Xp c X.nV ^ 121 / X.nV with hq
  have q0 : 0 ≤ q := div_nonneg (pow_nonneg X0.le _) n0.le
  have qs : q ≤ (HH γ X.nV ^ 4)⁻¹ := X.tiny1.trans X.tiny
  have le : ∀ (C : ℝ) (k : ℕ), C ≤ 10^30 → k + 1 ≤ 121 → C * (Xp c X.nV ^ k / X.nV) ≤ q := by
    intro C k hC hk
    rw [hq, ← mul_div_assoc]
    refine div_le_div_of_nonneg_right ?_ n0.le
    refine le_trans ?_ (pow_le_pow_right₀ X1 hk)
    rw [pow_succ' (Xp c X.nV) k]
    exact mul_le_mul_of_nonneg_right (hC.trans X30) (pow_nonneg X0.le _)
  have w : 96 / (X.B.w:ℝ) ≤ q := by
    have w2 : (X.nV:ℝ) / Xp c X.nV ^ 2 ≤ X.B.w := X.large.w_lo
    have p : (0:ℝ) < (X.nV:ℝ) / Xp c X.nV ^ 2 := div_pos n0 (pow_pos X0 _)
    refine (div_le_div_of_nonneg_left (by norm_num) p w2).trans ?_
    rw [div_div_eq_mul_div, mul_div_assoc]
    exact le 96 2 (by norm_num) (by norm_num)
  have z := X.inv_z
  have P4 : PP c X.nV ^ 4 = Xp c X.nV ^ 104 := by unfold PP; rw [← pow_mul]
  have zr : (0:ℝ) ≤ 1 / (X.B.z:ℝ) := by
    have := X.reg.2.z1
    have : (0:ℝ) ≤ X.B.z := by exact_mod_cast (show 0 ≤ X.B.z by omega)
    exact div_nonneg zero_le_one this
  have t2 : 206 * ((1 / (X.B.z:ℝ)) * (PP c X.nV ^ 4 + 1)) ≤ q := by
    have h : PP c X.nV ^ 4 + 1 ≤ 2 * Xp c X.nV ^ 104 := by
      have := one_le_pow₀ (n := 104) X1
      rw [P4]; linarith
    have P0 : 0 ≤ PP c X.nV ^ 4 + 1 := by rw [P4]; positivity
    refine (mul_le_mul_of_nonneg_left (mul_le_mul z h P0 (div_nonneg (pow_nonneg X0.le _) n0.le))
      (by norm_num)).trans ?_
    have e : 206 * (Xp c X.nV ^ 16 / X.nV * (2 * Xp c X.nV ^ 104)) = 412 * (Xp c X.nV ^ 120 / X.nV) := by
      rw [show (120:ℕ) = 16 + 104 from rfl, pow_add]; ring
    rw [e]
    exact le 412 120 (by norm_num) (by norm_num)
  have t3 : 206 * (1 / (X.B.z:ℝ)) ≤ q :=
    (mul_le_mul_of_nonneg_left z (by norm_num)).trans (le 206 16 (by norm_num) (by norm_num))
  have u := X.used_small f
  have H1 : (5:ℝ) ≤ HH γ X.nV := le_trans (by norm_num) X.HH_big
  have H0 : (0:ℝ) < HH γ X.nV := lt_of_lt_of_le (by norm_num) H1
  have five : 5 * (HH γ X.nV ^ 4)⁻¹ ≤ (HH γ X.nV ^ 3)⁻¹ := by
    rw [pow_succ (HH γ X.nV) 3, mul_inv, ← mul_assoc, mul_comm 5, mul_assoc]
    refine mul_le_of_le_one_right (inv_nonneg.2 (pow_nonneg H0.le _)) ?_
    rw [← div_eq_mul_inv, div_le_one H0]
    exact H1
  unfold eC τR
  linarith

end Ctx

end TwoStars
