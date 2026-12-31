import TwoStars.Walk14

/-!
# One tree: the tests of the good placement, and the record itself
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

variable {ω : X.B.Ω} {f : V → ℤ} (D : X.Done ω f)

theorem test_D (z : ℤ) (z0 : 0 ≤ z) :
    ∑ d ∈ D.sf.avL.filter (fun d => X.D.F.M - d ≤ z),
        b X.D.F.M (wP c X.nV) (zP c X.nV) d / X.n'
          / (b X.D.F.M (wP c X.nV) (zP c X.nV) d * ((eps c X.nV ^ 12 * X.nV + X.kk) / X.n'))
      ≤ (∑ l ∈ (TwoStars.X X.D.F.M).filter (fun l => X.D.F.M - l ≤ z),
          b X.D.F.M (wP c X.nV) (zP c X.nV) l / X.n') + (X.nV : ℝ) ^ (-((γ/16)/2)) := by
  have n'0 := X.n'0
  have n0 : (0:ℝ) < X.nV := X.large.n0
  have pos : 0 ≤ (X.nV : ℝ) ^ (-((γ/16)/2)) := (Real.rpow_pos_of_pos n0 _).le
  have S := X.reg.2
  have M := X.M_big
  have h100 : (100:ℤ) ≤ 10^50 := by norm_num
  have mem : ∀ d ∈ D.sf.avL, 0 < d ∧ d < X.D.F.M := by
    intro d hd
    have h0 := ((D.avL d).1 hd).1
    exact X.Xn_range (mem_filter.1 h0).1
  have rhs : ∀ z', 0 ≤ ∑ l ∈ (TwoStars.X X.D.F.M).filter (fun l => X.D.F.M - l ≤ z'),
      b X.D.F.M (wP c X.nV) (zP c X.nV) l / X.n' := by
    intro z'
    refine sum_nonneg fun l _ => div_nonneg ?_ n'0.le
    exact Start.b_nn (B := X.B) S.ok l
  -- it is enough to treat `0 < z < M`
  have key : ∀ z' : ℤ, 0 < z' → z' < X.D.F.M →
      ∑ d ∈ D.sf.avL.filter (fun d => X.D.F.M - d ≤ z'),
        b X.D.F.M (wP c X.nV) (zP c X.nV) d / X.n'
          / (b X.D.F.M (wP c X.nV) (zP c X.nV) d * ((eps c X.nV ^ 12 * X.nV + X.kk) / X.n'))
      ≤ (∑ l ∈ (TwoStars.X X.D.F.M).filter (fun l => X.D.F.M - l ≤ z'),
          b X.D.F.M (wP c X.nV) (zP c X.nV) l / X.n') + (X.nV : ℝ) ^ (-((γ/16)/2)) := by
    intro z' z1 z2
    have zm : z' ∈ TwoStars.X (X.S0 ω f).M := mem_Ioo.2 ⟨z1, z2⟩
    have nil : ([] : List ℤ) ∈ opts (X.Gc f) := Cut.mem_opts (by simp) List.nodup_nil (by simp)
    have h := (D.core (⟨[], nil⟩, .inr (.inr (.inr ⟨z', zm⟩)))).trans X.HH_half
    change |(testD (X.S0 ω f) z').ev D.sf - ∑ l ∈ (TwoStars.X X.D.F.M).filter (fun l => X.D.F.M - l ≤ z'),
      b X.D.F.M (wP c X.nV) (zP c X.nV) l / X.n'| ≤ _ at h
    have e : (testD (X.S0 ω f) z').ev D.sf
        = ∑ d ∈ D.sf.avL.filter (fun d => X.D.F.M - d ≤ z'),
          b X.D.F.M (wP c X.nV) (zP c X.nV) d / X.n'
            / (b X.D.F.M (wP c X.nV) (zP c X.nV) d * ((eps c X.nV ^ 12 * X.nV + X.kk) / X.n')) := by
      have J : (testD (X.S0 ω f) z').J = (Finset.Ioo 0 X.D.F.M).filter (fun l => X.D.F.M - l ≤ z') := rfl
      have T : ∀ l : ℤ, term D.sf ((testD (X.S0 ω f) z').F l)
          = if l ∈ D.sf.avL then (b X.D.F.M (wP c X.nV) (zP c X.nV) l
              * ((eps c X.nV ^ 12 * X.nV + X.kk) / X.n'))⁻¹ else 0 := by
        intro l
        have e : (testD (X.S0 ω f) z').F l = {((true, l) : Env.Elem)} := rfl
        rw [e]
        unfold term
        rw [prod_singleton]
        show (if l ∈ D.sf.avL then (b D.sf.M D.sf.w D.sf.z l * D.sf.s)⁻¹ else 0) = _
        rw [D.M, D.w, D.z, D.s, add_comm (X.kk:ℝ)]
        rfl
      unfold CTest.ev
      rw [J]
      symm
      have sub : D.sf.avL.filter (fun d => X.D.F.M - d ≤ z')
          ⊆ (Finset.Ioo 0 X.D.F.M).filter (fun l => X.D.F.M - l ≤ z') := fun d hd => by
        obtain ⟨a, b'⟩ := mem_filter.1 hd
        exact mem_filter.2 ⟨mem_Ioo.2 (mem d a), b'⟩
      rw [← sum_subset sub]
      · refine sum_congr rfl fun d hd => ?_
        rw [T, if_pos (mem_filter.1 hd).1, div_eq_mul_inv]
        rfl
      · intro d hd nd
        rw [T, if_neg fun c => nd (mem_filter.2 ⟨c, (mem_filter.1 hd).2⟩), mul_zero]
    rw [e] at h
    have := (abs_le.1 h).2
    linarith
  rcases eq_or_lt_of_le z0 with e | zp
  · have empty : D.sf.avL.filter (fun d => X.D.F.M - d ≤ z) = ∅ := by
      refine filter_eq_empty_iff.2 fun d hd c => ?_
      have := (mem d hd).2
      omega
    rw [empty, sum_empty]
    exact add_nonneg (rhs z) pos
  by_cases zM : z < X.D.F.M
  · exact key z zp zM
  have same : ∀ d : ℤ, 0 < d → d < X.D.F.M → (X.D.F.M - d ≤ z ↔ X.D.F.M - d ≤ X.D.F.M - 1) := by
    intro d a b'; omega
  have e1 : D.sf.avL.filter (fun d => X.D.F.M - d ≤ z) = D.sf.avL.filter (fun d => X.D.F.M - d ≤ X.D.F.M - 1) :=
    filter_congr fun d hd => same d (mem d hd).1 (mem d hd).2
  have e2 : (TwoStars.X X.D.F.M).filter (fun d => X.D.F.M - d ≤ z)
      = (TwoStars.X X.D.F.M).filter (fun d => X.D.F.M - d ≤ X.D.F.M - 1) :=
    filter_congr fun d hd => same d (mem_Ioo.1 hd).1 (mem_Ioo.1 hd).2
  rw [e1, e2]
  exact key _ (by omega) (by omega)

/-- the number of terms of a repair test that succeed, from its value at the end -/
theorem rep_value (j : Fin 3) (y0 d0 x : ℤ) :
    (((X.repD j y0 d0 x).spec X.B).tst X.B ω X.nV).ev D.sf
      = ((((X.repD j y0 d0 x).spec X.B).J.filter fun t =>
          (∀ y ∈ (X.repD j y0 d0 x).zs t, y ∈ Zset X.B ω)
            ∧ (X.repD j y0 d0 x).a t ∈ D.sf.cher ∧ (X.repD j y0 d0 x).b t ∈ D.sf.cher).card : ℝ) / X.nV := by
  set T := (X.repD j y0 d0 x).spec X.B with hT
  have val : ∀ y : ℤ, D.sf.val ((false, y), true) = if y ∈ D.sf.cher then 1 else 0 := by
    intro y
    show (if y ∈ D.sf.cher then (1:ℝ) else 0) + (D.sf.ρ:ℝ) * D.sf.π y = _
    rw [D.ρ, Nat.cast_zero, zero_mul, add_zero]
  have prod : ∀ t, ∏ f' ∈ T.F t, D.sf.val f'
      = if T.a t ∈ D.sf.cher ∧ T.b t ∈ D.sf.cher then 1 else 0 := by
    intro t
    unfold RepSpec.F
    by_cases ab : T.a t = T.b t
    · rw [ab, show ({((false, T.b t), true), ((false, T.b t), true)} : Finset (Env.Elem × Bool))
        = {((false, T.b t), true)} from insert_eq_of_mem (mem_singleton_self _), prod_singleton, val]
      simp
    · rw [prod_pair (by simpa using ab), val, val]
      by_cases p : T.a t ∈ D.sf.cher <;> by_cases q : T.b t ∈ D.sf.cher <;> simp [p, q]
  have zz : ∀ t, (∀ y ∈ T.zs t, RepSpec.zOn X.B ω y) ↔ ∀ y ∈ T.zs t, y ∈ Zset X.B ω := by
    intro t
    exact forall₂_congr fun y _ => (X.Zset_iff y).symm
  have e : (T.tst X.B ω X.nV).ev D.sf
      = ∑ t ∈ T.J, if (∀ y ∈ T.zs t, y ∈ Zset X.B ω) ∧ T.a t ∈ D.sf.cher ∧ T.b t ∈ D.sf.cher
          then 1 / (X.nV:ℝ) else 0 := by
    unfold Tst.ev RepSpec.tst
    refine sum_congr rfl fun t _ => ?_
    show (if _ then _ else _) * ∏ f' ∈ T.F t, D.sf.val f' = _
    rw [prod]
    simp only [zz]
    by_cases p : ∀ y ∈ T.zs t, y ∈ Zset X.B ω <;>
      by_cases q : T.a t ∈ D.sf.cher ∧ T.b t ∈ D.sf.cher <;> simp [p, q]
  rw [e, ← sum_filter, sum_const, nsmul_eq_mul, mul_one_div]
  rfl

/-- **the repair tests**: enough candidates -/
theorem rep_count (F : X.Facts ω) (j : Fin 3) (y0 d0 x : ℤ) (ok : X.repOK j y0 d0 x)
    (xX : x ∈ TwoStars.X X.D.F.M) (far : zP c X.nV < X.D.F.M - d0) :
    eps c X.nV ^ 10 * ((X.D.F.M - d0 : ℤ) : ℝ) / 2000 - (X.nV : ℝ) ^ (1 - (γ/16)/2)
      ≤ (((((X.repD j y0 d0 x).spec X.B).J.filter fun t =>
          (∀ y ∈ (X.repD j y0 d0 x).zs t, y ∈ Zset X.B ω)
            ∧ (X.repD j y0 d0 x).a t ∈ D.sf.cher ∧ (X.repD j y0 d0 x).b t ∈ D.sf.cher).card : ℕ) : ℝ) := by
  have n0 : (0:ℝ) < X.nV := X.large.n0
  have n1 : (1:ℝ) ≤ X.nV := X.large.n1
  have n'0 := X.n'0
  have X0 := X.large.X0
  have X1 := X.large.X1
  have H := X.HH_big
  have H0 : (0:ℝ) < HH γ X.nV := lt_of_lt_of_le (by positivity) H
  have R := ok.1
  have yX : y0 ∈ TwoStars.X X.D.F.M := mem_Ioo.2 ⟨R.y00, R.y0M⟩
  have dX : d0 ∈ TwoStars.X X.D.F.M := mem_Ioo.2 ⟨R.d00, R.d0M⟩
  set t : X.Rj := (j, ⟨y0, yX⟩, ⟨d0, dX⟩, ⟨x, xX⟩) with ht
  have et : X.repT t = (X.repD j y0 d0 x).spec X.B := by
    unfold repT; exact if_pos ok
  have eF : X.repF t = repφ X.B X.nV X.n' (qP c X.nV) ((X.repD j y0 d0 x).spec X.B) := by
    unfold repF; exact if_pos ok
  have h := D.fol (.inr t)
  change X.repF t - τR γ X.nV - (HH γ X.nV ^ 4)⁻¹ - (PP c X.nV ^ 100)⁻¹ - (HH γ X.nV ^ 4)⁻¹
    ≤ ((X.repT t).tst X.B ω X.nV).ev D.sf at h
  rw [et, eF, X.rep_value D] at h
  have τe : τR γ X.nV = (HH γ X.nV ^ 4)⁻¹ := rfl
  rw [τe] at h
  set K := (((X.repD j y0 d0 x).spec X.B).J.filter fun t =>
          (∀ y ∈ (X.repD j y0 d0 x).zs t, y ∈ Zset X.B ω)
            ∧ (X.repD j y0 d0 x).a t ∈ D.sf.cher ∧ (X.repD j y0 d0 x).b t ∈ D.sf.cher).card with hK
  set J := ((X.repD j y0 d0 x).spec X.B).J.card with hJ
  set ε := eps c X.nV with hε
  set Q : ℝ := ((X.D.F.M - d0 : ℤ) : ℝ) with hQ
  have e := X.large.eps_eq
  have e0 : 0 < ε := by rw [hε, e]; exact inv_pos.2 X0
  have e1 : ε ≤ 1/1000 := by
    rw [hε, e, one_div]
    exact inv_anti₀ (by norm_num) (le_trans (by norm_num) X.large.X_le)
  -- the number of terms
  have card : Q / 16 - 202 ≤ (J:ℝ) := by
    have Ok := X.repD_ok ok
    have cs := Forms.card_spec (D := X.repD j y0 d0 x) (B := X.B) Ok
      (le_trans (card_outO _) (by norm_num))
    have Ts : (X.repD j y0 d0 x).Ts = Tset X.D.F.M X.Nr d0 := by
      unfold repD
      split
      · rfl
      split <;> rfl
    rw [Ts] at cs
    have tc := Tset_card X.D.F.M X.Nr d0
    have hi := X.D.F.hi
    have nr : X.Nr = (X.nV:ℤ) / 8 := by
      unfold Nr; push_cast; rfl
    have d00 := R.d00
    have int : (X.D.F.M - d0) / 16 - 202 ≤ (J:ℤ) := by
      have cs' : ((Tset X.D.F.M X.Nr d0).card : ℤ) ≤ J + 200 := by exact_mod_cast cs
      rw [nr] at tc cs'
      change (X.nV:ℤ) ≥ X.D.F.M + 1 at hi
      omega
    have r : Q / 16 - 1 ≤ (((X.D.F.M - d0) / 16 : ℤ) : ℝ) := by
      have h1 : X.D.F.M - d0 ≤ 16 * ((X.D.F.M - d0) / 16) + 16 := by omega
      have h2 : Q ≤ 16 * (((X.D.F.M - d0) / 16 : ℤ) : ℝ) + 16 := by rw [hQ]; exact_mod_cast h1
      linarith
    have int' : (((X.D.F.M - d0) / 16 : ℤ) : ℝ) - 202 ≤ (J:ℝ) := by exact_mod_cast int
    have : Q / 16 - 203 ≤ (J:ℝ) := by linarith
    have int2 : (X.D.F.M - d0) - 16 * 202 ≤ 16 * (J:ℤ) := by
      have cs' : ((Tset X.D.F.M X.Nr d0).card : ℤ) ≤ J + 200 := by exact_mod_cast cs
      rw [nr] at tc cs'
      change (X.nV:ℤ) ≥ X.D.F.M + 1 at hi
      omega
    have h3 : Q - 16 * 202 ≤ 16 * (J:ℝ) := by rw [hQ]; exact_mod_cast int2
    linarith
  -- `d0` is far from `M`
  have Qbig : ε ^ 15 * X.nV - 1 ≤ Q := by
    have h1 : zP c X.nV + 1 ≤ X.D.F.M - d0 := far
    have h2 : ((zP c X.nV : ℤ) : ℝ) + 1 ≤ Q := by rw [hQ]; exact_mod_cast h1
    have h3 : ε ^ 13 * (wP c X.nV : ℝ) < (zP c X.nV : ℝ) + 1 := by
      unfold zP; exact Int.lt_floor_add_one _
    have h4 : ε ^ 2 * X.nV ≤ (wP c X.nV : ℝ) := by unfold wP; exact Int.le_ceil _
    have h5 := mul_le_mul_of_nonneg_left h4 (pow_nonneg e0.le 13)
    have h6 : ε ^ 13 * (ε ^ 2 * X.nV) = ε ^ 15 * X.nV := by ring
    linarith
  have big : (1000000:ℝ) ≤ ε ^ 16 * X.nV := by
    have h2 : (X.nV:ℝ) / Xp c X.nV ^ 17 = ε ^ 17 * X.nV := by rw [hε, e, inv_pow]; ring
    have h3 : (1000000:ℝ) ≤ ε ^ 17 * X.nV := by
      have h4 := X.large.X_n 18 (by norm_num)
      have h5 : Xp c X.nV ≤ ε ^ 17 * X.nV := by
        rw [← h2, le_div_iff₀ (pow_pos X0 _)]
        rw [← pow_succ']; exact h4
      exact le_trans (le_trans (by norm_num) X.large.X_le) h5
    refine h3.trans (mul_le_mul_of_nonneg_right ?_ n0.le)
    exact pow_le_pow_of_le_one e0.le (e1.trans (by norm_num)) (by norm_num)
  have e16 : ε ^ 16 ≤ ε ^ 15 := pow_le_pow_of_le_one e0.le (e1.trans (by norm_num)) (by norm_num)
  have Q2 : ε ^ 15 * X.nV / 2 ≤ Q := by
    have h1 := mul_le_mul_of_nonneg_right e16 n0.le
    linarith
  have Q3 : (500000:ℝ) ≤ Q := by
    have h1 := mul_le_mul_of_nonneg_right e16 n0.le
    linarith
  -- the floor
  have xi := X.one_xi
  have qlo : ε ^ 3 / 4 ≤ (qP c X.nV : ℝ) / (4 * X.n') := by
    have h1 : ε ^ 3 * X.nV ≤ (qP c X.nV : ℝ) := by unfold qP; exact Nat.le_ceil _
    have hi := X.reg.1.n'hi
    rw [div_le_div_iff₀ (by norm_num) (by linarith)]
    have := mul_le_mul_of_nonneg_left hi (pow_nonneg e0.le 3)
    linarith only [this, h1]
  have φlo : ε ^ 10 * (J:ℝ) / 16 ≤ repφ X.B X.nV X.n' (qP c X.nV) ((X.repD j y0 d0 x).spec X.B) * X.nV := by
    unfold repφ
    rw [← hJ, mul_assoc, div_mul_cancel₀ _ n0.ne']
    have h1 : ε ^ 4 ≤ (1 - X.B.ξ)^4 := pow_le_pow_left₀ e0.le xi 4
    have h2 : (ε ^ 3 / 4)^2 ≤ ((qP c X.nV : ℝ) / (4 * X.n'))^2 :=
      pow_le_pow_left₀ (by positivity) qlo 2
    have h3 := mul_le_mul h1 h2 (by positivity) (le_trans (by positivity) h1)
    have h4 := mul_le_mul_of_nonneg_left h3 (Nat.cast_nonneg (α := ℝ) J)
    refine le_trans (le_of_eq ?_) h4
    ring
  -- the errors
  have τn : (X.nV:ℝ) * (HH γ X.nV ^ 4)⁻¹ = (X.nV:ℝ) ^ (1 - γ/4) := by
    have h4 : (HH γ X.nV ^ 4)⁻¹ = (X.nV:ℝ) ^ (-(γ/4)) := by
      rw [X.HH_pow, ← Real.rpow_neg n0.le]; congr 1; push_cast; ring
    rw [h4, sub_eq_add_neg, Real.rpow_add n0, Real.rpow_one]
  have err : 3 * (X.nV:ℝ) ^ (1 - γ/4) ≤ (X.nV:ℝ) ^ (1 - (γ/16)/2) / 2 := by
    have e2 : (X.nV:ℝ) ^ (1 - (γ/16)/2) = (X.nV:ℝ) ^ (1 - γ/4) * (X.nV:ℝ) ^ (γ/4 - γ/32) := by
      rw [← Real.rpow_add n0]; congr 1; ring
    have h6 : (6:ℝ) ≤ (X.nV:ℝ) ^ (γ/4 - γ/32) := by
      have h1 : (X.nV:ℝ) ^ (γ/16) ≤ (X.nV:ℝ) ^ (γ/4 - γ/32) :=
        Real.rpow_le_rpow_of_exponent_le n1 (by have := X.γ0; linarith)
      have h2 : (10:ℝ)^1 ≤ 10^100 := pow_le_pow_right₀ (by norm_num) (by norm_num)
      rw [pow_one] at h2
      exact le_trans (by norm_num) (h2.trans (H.trans h1))
    rw [e2]
    have := mul_le_mul_of_nonneg_left h6 (Real.rpow_nonneg n0.le (1 - γ/4))
    linarith
  have big1 : (13:ℝ) ≤ (X.nV:ℝ) ^ (1 - (γ/16)/2) / 2 := by
    have h1 : (X.nV:ℝ) ^ (γ/16) ≤ (X.nV:ℝ) ^ (1 - (γ/16)/2) := by
      refine Real.rpow_le_rpow_of_exponent_le n1 ?_
      have := X.large.γ1
      linarith
    have h2 : (10:ℝ)^2 ≤ 10^100 := pow_le_pow_right₀ (by norm_num) (by norm_num)
    have h3 := h2.trans (H.trans h1)
    norm_num at h3 ⊢
    linarith
  have tiny : (X.nV:ℝ) * (PP c X.nV ^ 100)⁻¹ ≤ ε ^ 25 * X.nV / 1000 := by
    have h1 : (PP c X.nV ^ 100)⁻¹ = ε ^ 2600 := by
      unfold PP; rw [← pow_mul, hε, e, inv_pow]
    have h2 : ε ^ 2600 ≤ ε ^ 25 / 1000 := by
      have h3 : ε ^ 2575 ≤ 1/1000 := by
        have := pow_le_pow_of_le_one e0.le (e1.trans (by norm_num)) (show 1 ≤ 2575 by norm_num)
        rw [pow_one] at this
        exact this.trans e1
      have h4 := mul_le_mul_of_nonneg_left h3 (pow_nonneg e0.le 25)
      rw [← pow_add] at h4
      have h5 : ε ^ (25 + 2575) = ε ^ 2600 := by norm_num
      linarith
    rw [h1]
    have := mul_le_mul_of_nonneg_left h2 n0.le
    linarith
  have main : ε ^ 25 * X.nV / 1000 ≤ ε ^ 10 * Q * (1/256 - 1/2000) := by
    have h1 := mul_le_mul_of_nonneg_left Q2 (pow_nonneg e0.le 10)
    have h2 : ε ^ 10 * (ε ^ 15 * X.nV / 2) = ε ^ 25 * X.nV / 2 := by ring
    have h3 : 0 ≤ ε ^ 25 * X.nV := mul_nonneg (pow_nonneg e0.le _) n0.le
    rw [h2] at h1
    have h4 := mul_le_mul_of_nonneg_right h1 (show (0:ℝ) ≤ 1/256 - 1/2000 by norm_num)
    linarith
  -- put together
  have hv := mul_le_mul_of_nonneg_right h n0.le
  rw [div_mul_cancel₀ _ n0.ne'] at hv
  have J0 : ε ^ 10 * (Q / 16 - 202) / 16 ≤ ε ^ 10 * (J:ℝ) / 16 :=
    div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left card (pow_nonneg e0.le _)) (by norm_num)
  have ten : ε ^ 10 ≤ 1 := pow_le_one₀ e0.le (e1.trans (by norm_num))
  have τ3 : (X.nV:ℝ) * (HH γ X.nV ^ 4)⁻¹ ≤ (X.nV:ℝ) ^ (1 - γ/4) := τn.le
  have expand : (repφ X.B X.nV X.n' (qP c X.nV) ((X.repD j y0 d0 x).spec X.B) - (HH γ X.nV ^ 4)⁻¹
        - (HH γ X.nV ^ 4)⁻¹ - (PP c X.nV ^ 100)⁻¹ - (HH γ X.nV ^ 4)⁻¹) * X.nV
      = repφ X.B X.nV X.n' (qP c X.nV) ((X.repD j y0 d0 x).spec X.B) * X.nV
        - 3 * ((X.nV:ℝ) * (HH γ X.nV ^ 4)⁻¹) - (X.nV:ℝ) * (PP c X.nV ^ 100)⁻¹ := by ring
  rw [expand, τn] at hv
  have e10 : ε ^ 10 * (Q / 16 - 202) / 16 = ε ^ 10 * Q / 256 - ε ^ 10 * (202/16) := by ring
  have e11 : ε ^ 10 * Q * (1/256 - 1/2000) = ε ^ 10 * Q / 256 - ε ^ 10 * Q / 2000 := by ring
  have e12 : ε ^ 10 * (202/16) ≤ 13 := by linarith
  linarith

end Ctx

end TwoStars
