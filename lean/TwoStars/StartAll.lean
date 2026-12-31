import TwoStars.StartOne

/-!
# One start with everything: the events
-/

open Finset

namespace TwoStars

open Env State

variable {B : Start} {G0 : Finset ℤ} {P s τ n n' : ℝ} (R : Reg B P s τ n n')

include R

/-- a core or follower test is far from its mean only rarely -/
theorem dev_core : 2 * Real.exp (-(τ^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (3 * P^4)))))
    ≤ 2 * Real.exp (-(s^4)) := by
  have Pp := R.Pp
  have zpos : (0:ℝ) < B.z := lt_of_lt_of_le (div_pos R.np Pp) R.zn
  refine exp_le_of (R.big (K := 1152) (by norm_num) ?_ ?_)
  · have := R.s0; nlinarith
  · have τ0 := R.τ0
    have e : τ^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (3 * P^4))) = τ^2 * B.z / (1152 * P^8) := by
      field_simp
      ring
    have nz : n ≤ P * (B.z:ℝ) := by
      have := (div_le_iff₀ Pp).1 R.zn
      linarith
    rw [e]
    have : τ^2 * (B.z:ℝ) / (1152 * P^8) * (1152 * (P^16 * (τ⁻¹)^2)) = P^8 * B.z := by
      field_simp
    rw [this]
    refine nz.trans (mul_le_mul_of_nonneg_right ?_ zpos.le)
    calc P = P^1 := (pow_one P).symm
      _ ≤ P^8 := pow_le_pow_right₀ R.P1 (by norm_num)

omit R in
theorem Whp.mono {δ δ' : ℝ} {Q Q' : B.Ω → Prop} (h : Whp B δ Q) (le : δ ≤ δ') (imp : ∀ ω, Q ω → Q' ω) : Whp B δ' Q' := by
  obtain ⟨Bd, dec, hb, hq⟩ := h
  exact ⟨Bd, dec, hb.trans le, fun ω nb => imp ω (hq ω nb)⟩

/-! ## The families -/

theorem ev_core (S : Setup B G0 P) (q : ℕ) (ω0 : B.Ω) (total : n' = ∑ x ∈ X B.M, h B.M B.w B.z x)
    (c : Tc (state0 B ω0 n' q ∅ ∅) G0) :
    Whp B (2 * Real.exp (-(s^4)))
      (fun ω => |(coreT (state0 B ω0 n' q ∅ ∅) G0 c).ev (state0 B ω n' q ∅ ∅) - coreφ (state0 B ω0 n' q ∅ ∅) G0 c|
        ≤ eC B P τ) :=
  Whp.mono (core_event S n' q ω0 R.zn' total τ R.τ0.le c) (dev_core R) fun _ h => h

theorem ev_fol (S : Setup1 B G0 P) (q : ℕ) (ω0 : B.Ω) (total : n' = ∑ x ∈ X B.M, h B.M B.w B.z x)
    (t : Fk B G0) :
    Whp B (2 * Real.exp (-(s^4)))
      (fun ω => folφ B G0 t - τ ≤ (folC B G0 (state0 B ω0 n' q ∅ ∅) t).ev (state0 B ω n' q ∅ ∅)) := by
  obtain ⟨gs, u, o⟩ := t
  have d := dev_core R
  rcases u with u | x
  · obtain ⟨Bd, dec, hb, hq⟩ := fol_R (B := B) (G0 := G0) S n' q ω0 R.zn' total gs o τ R.τ0.le
    exact ⟨Bd, dec, hb.trans d, hq⟩
  · by_cases c : x.1 ∈ gs.1
    · refine Whp.sure S.ok (mul_nonneg (by norm_num) (Real.exp_pos _).le) fun ω => ?_
      have e1 : (folC B G0 (state0 B ω0 n' q ∅ ∅) (gs, .inr x, o)).ev (state0 B ω n' q ∅ ∅) = 0 := by
        unfold folC folBase CTest.ev
        simp only [if_pos c, filter_empty, sum_empty]
      have e2 : folφ B G0 (gs, .inr x, o) = 0 := by
        unfold folφ
        cases o <;> simp only [if_pos c]
      rw [e1, e2]
      linarith [R.τ0]
    · obtain ⟨Bd, dec, hb, hq⟩ := fol_F (B := B) (G0 := G0) S n' q ω0 R.zn' gs x o c τ R.τ0.le
      exact ⟨Bd, dec, hb.trans d, hq⟩

/-- the floor of a repair test -/
noncomputable def repφ (B : Start) (n n' : ℝ) (q : ℕ) (T : RepSpec) : ℝ :=
  (T.J.card : ℝ) * ((1 - B.ξ)^4 * ((q:ℝ) / (4 * n'))^2 / n)

theorem ev_rep (S : Setup B G0 P) (q : ℕ) (qn : (q:ℝ) ≤ n') (D : Forms) (O : D.Ok B)
    (J0 : ((D.spec B).J.card : ℝ) ≤ n) :
    Whp B (2 * Real.exp (-(s^4)))
      (fun ω => repφ B n n' q (D.spec B) - τ ≤ ((D.spec B).tst B ω n).ev (state0 B ω n' q ∅ ∅)) := by
  have Pp := R.Pp
  have np := R.np
  have n'0 : 0 < n' := lt_of_lt_of_le (by linarith) R.n'lo
  obtain ⟨Bd, dec, hb, hq⟩ := RepSpec.start_rep (T := D.spec B) (K := 24) S (D.spec_good O) n n' q np n'0 qn R.n'hi
    (by norm_num) J0 τ R.τ0.le
  refine ⟨Bd, dec, hb.trans (exp_le_of (R.big (K := 400) (by norm_num) ?_ ?_)), hq⟩
  · have := R.s0; nlinarith
  · have τ0 := R.τ0
    have e : τ^2 / (2 * (8 * (((24:ℕ):ℝ) * P^2 / n) * P^2)) = τ^2 * n / (384 * P^4) := by
      field_simp
      push_cast
      ring
    rw [e]
    have : τ^2 * n / (384 * P^4) * (400 * (P^16 * (τ⁻¹)^2)) = n * (P^12 * (400/384)) := by
      field_simp
    rw [this]
    have : (1:ℝ) ≤ P^12 * (400/384) := by
      have := one_le_pow₀ (n := 12) R.P1
      linarith
    exact le_mul_of_one_le_right np.le this

theorem card_chJ (O : B.Ok) (out : B.out.card ≤ 4) {a : ℤ} (a0 : 0 < a) (aM : a < B.M) :
    B.M / 2 - 50 ≤ ((chJ B a).card : ℤ) := by
  have even := O.even
  -- the values of `y` whose partner is in range
  set I : Finset ℤ := if B.M ≤ 2 * a then Ioo 0 a else Ioo a B.M with hI
  have cI : B.M / 2 - 2 ≤ (I.card : ℤ) := by
    rw [hI]
    split
    · rw [Int.card_Ioo]; omega
    · rw [Int.card_Ioo]; omega
  have mr : ∀ y ∈ I, (0 < y ∧ y < B.M) ∧ (0 < mate B.M a y ∧ mate B.M a y < B.M) ∧
      (mate B.M a y = a - y ∧ B.M ≤ 2 * a ∨ mate B.M a y = B.M + a - y ∧ ¬ B.M ≤ 2 * a) := by
    intro y hy
    rw [hI] at hy
    unfold mate
    by_cases c : B.M ≤ 2 * a
    · rw [if_pos c] at hy ⊢
      rw [mem_Ioo] at hy
      exact ⟨by omega, by omega, Or.inl ⟨rfl, c⟩⟩
    · rw [if_neg c] at hy ⊢
      rw [mem_Ioo] at hy
      exact ⟨by omega, by omega, Or.inr ⟨rfl, c⟩⟩
  -- the bad values
  set V : Finset ℤ := B.out ∪ B.out.image (fun v => B.M - v) ∪ {B.M / 2} with hV
  have cV : V.card ≤ 9 := by
    have h1 := card_union_le (B.out ∪ B.out.image (fun v => B.M - v)) {B.M / 2}
    have h2 := card_union_le B.out (B.out.image (fun v => B.M - v))
    have h3 := card_image_le (s := B.out) (f := fun v => B.M - v)
    rw [card_singleton, ← hV] at h1
    omega
  set W : Finset ℤ := V ∪ V.image (fun v => a - v) ∪ V.image (fun v => B.M + a - v)
    ∪ {a / 2, (B.M + a) / 2} with hW
  have cW : W.card ≤ 40 := by
    have h1 := card_union_le (V ∪ V.image (fun v => a - v) ∪ V.image (fun v => B.M + a - v))
      {a / 2, (B.M + a) / 2}
    have h2 := card_union_le (V ∪ V.image (fun v => a - v)) (V.image (fun v => B.M + a - v))
    have h3 := card_union_le V (V.image (fun v => a - v))
    have h4 := card_image_le (s := V) (f := fun v => a - v)
    have h5 := card_image_le (s := V) (f := fun v => B.M + a - v)
    have h6 : ({a / 2, (B.M + a) / 2} : Finset ℤ).card ≤ 2 := card_le_two
    rw [← hW] at h1
    omega
  have sub : I \ W ⊆ chJ B a := by
    intro y hy
    obtain ⟨yI, yW⟩ := Finset.mem_sdiff.1 hy
    obtain ⟨yr, mr', form⟩ := mr y yI
    have inX : ∀ x : ℤ, 0 < x → x < B.M → x ∉ V → x ∈ B.Xn := by
      intro x x0 xM xV
      rw [hV, mem_union, mem_union, mem_singleton, not_or, not_or] at xV
      obtain ⟨⟨o1, o2⟩, h⟩ := xV
      refine mem_filter.2 ⟨by unfold X; exact mem_Ioo.2 ⟨x0, xM⟩, ?_, by omega⟩
      unfold Start.fold
      intro c
      rcases le_total x (B.M - x) with q | q
      · rw [min_eq_left q] at c; exact o1 c
      · rw [min_eq_right q] at c
        exact o2 (mem_image.2 ⟨B.M - x, c, by ring⟩)
    have y1 : y ∉ V := fun c => yW (by
      rw [hW]; exact mem_union_left _ (mem_union_left _ (mem_union_left _ c)))
    have y2 : mate B.M a y ∉ V := fun c => by
      apply yW
      rw [hW]
      rcases form with ⟨e, _⟩ | ⟨e, _⟩
      · exact mem_union_left _ (mem_union_left _ (mem_union_right _ (mem_image.2 ⟨_, c, by rw [e]; ring⟩)))
      · exact mem_union_left _ (mem_union_right _ (mem_image.2 ⟨_, c, by rw [e]; ring⟩))
    have y3 : y ≠ a / 2 ∧ y ≠ (B.M + a) / 2 := by
      constructor <;> intro c <;> apply yW <;> rw [hW] <;> refine mem_union_right _ ?_ <;> simp [c]
    refine mem_filter.2 ⟨inX y yr.1 yr.2 y1, inX _ mr'.1 mr'.2 y2, ?_⟩
    unfold Start.fold
    intro c
    rcases form with ⟨e, h⟩ | ⟨e, h⟩ <;> rw [e] at c <;> omega
  have h1 := card_le_card sub
  have h2 := card_le_card_sdiff_add_card (s := I) (t := W)
  omega

set_option maxRecDepth 20000 in
theorem ev_cherry (S : Setup B G0 P) {a : ℤ} (a0 : 0 < a) (aM : a < B.M) :
    Whp B (2 * Real.exp (-(s^4)))
      (fun ω => (1 - B.ξ)^2 * ((B.M:ℝ)/2 - 51) / 2 ≤ ((candCherry B.M (Zset B ω) a).card : ℝ)) := by
  have Pp := R.Pp
  have np := R.np
  have s0 := R.s0
  have ξ1 : 1 / P ≤ 1 - B.ξ := R.ξ1
  have ξp : 0 < 1 - B.ξ := lt_of_lt_of_le (by positivity) ξ1
  have nbig : (10:ℝ)^90 ≤ n := by
    rw [R.ns]
    exact le_trans (by norm_num) (pow_le_pow_left₀ (by norm_num) s0 8)
  have cJ : (B.M:ℝ)/2 - 51 ≤ (chJ B a).card := by
    have h := card_chJ R S.ok S.outc a0 aM
    have : ((B.M / 2 - 50 : ℤ) : ℝ) ≤ ((chJ B a).card : ℤ) := by exact_mod_cast h
    have e2 : ((B.M / 2 : ℤ) : ℝ) = (B.M:ℝ)/2 := by
      obtain ⟨k, hk⟩ := S.ok.even
      rw [hk, Int.mul_ediv_cancel_left _ (by norm_num)]
      push_cast; ring
    push_cast at this
    rw [e2] at this
    linarith
  have Mn := R.Mn
  have nM := R.nM
  have μlo : n / 4 ≤ (B.M:ℝ)/2 - 51 := by linarith [le_trans (by norm_num : (10:ℝ)^4 ≤ 10^90) nbig]
  set μ : ℝ := (1 - B.ξ)^2 * ((B.M:ℝ)/2 - 51) with hμ
  have μpos : 0 < μ := mul_pos (pow_pos ξp 2) (by linarith [div_pos np (show (0:ℝ) < 4 by norm_num)])
  have cW : ((chJ B a).card : ℝ) ≤ n := by
    have sub : chJ B a ⊆ X B.M := fun y hy => (mem_filter.1 (mem_filter.1 hy).1).1
    have h1 := card_le_card sub
    unfold X at h1
    rw [Int.card_Ioo] at h1
    have M0 : 0 < B.M := lt_trans a0 aM
    have : ((chJ B a).card : ℤ) ≤ B.M := by omega
    have : ((chJ B a).card : ℝ) ≤ B.M := by exact_mod_cast this
    linarith
  obtain ⟨Bd, dec, hb, hq⟩ := cherry_low B S.ok a ξp.le μ (mul_le_mul_of_nonneg_left cJ (sq_nonneg _)) μpos n np cW
  refine ⟨Bd, dec, hb.trans (exp_le_of (R.big (K := 8192) (by norm_num) ?_ ?_)), hq⟩
  · nlinarith
  · have τ1 : 1 ≤ (τ⁻¹)^2 := one_le_pow₀ ((one_le_inv₀ R.τ0).2 R.τ1)
    have l1 : (1/P)^2 * (n/4) ≤ μ :=
      mul_le_mul (pow_le_pow_left₀ (by positivity) ξ1 2) μlo (by positivity) (sq_nonneg _)
    have l2 : n^2 ≤ 16 * P^4 * μ^2 := by
      have h := pow_le_pow_left₀ (by positivity) l1 2
      have h' := mul_le_mul_of_nonneg_left h (show 0 ≤ 16 * P^4 by positivity)
      refine le_trans (le_of_eq ?_) h'
      field_simp
      ring
    have e : (μ/2)^2 / (2 * (8 * 8 * n)) = μ^2 / (512 * n) := by field_simp; ring
    rw [e]
    have h3 : n ≤ μ^2 / (512 * n) * (512 * (16 * P^4)) := by
      rw [show μ^2 / (512 * n) * (512 * (16 * P^4)) = 16 * P^4 * μ^2 / n by field_simp, le_div_iff₀ np]
      nlinarith
    refine h3.trans (mul_le_mul_of_nonneg_left ?_ (div_nonneg (sq_nonneg _) (by positivity)))
    have P4 : P^4 ≤ P^16 := pow_le_pow_right₀ R.P1 (by norm_num)
    have : P^16 ≤ P^16 * (τ⁻¹)^2 := le_mul_of_one_le_right (pow_nonneg Pp.le _) τ1
    linarith

end TwoStars
