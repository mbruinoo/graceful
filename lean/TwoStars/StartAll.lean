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

/-! ### the corner -/

omit R in
theorem corner_mean_le (O : B.Ok) (w2 : 2 ≤ B.w) (MH : (B.H:ℝ) ≤ n) :
    ex (indep B.prob) B.H (corner B) ≤ B.w + n / B.w := by
  refine (corner_mean B O).trans ?_
  have even := O.even
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by omega)
  have each : ∀ i : Fin B.H, B.cy ((i:ℤ)+1) ≤ (if (i:ℕ) < B.w.toNat then 1 else 0) + 1 / (B.w:ℝ) := by
    intro i
    have iH := i.2
    unfold Start.H at iH
    have yM : 0 < B.M - ((i:ℤ)+1) := by omega
    have c := Start.cy_range O yM
    have inv : (0:ℝ) ≤ 1 / (B.w:ℝ) := by positivity
    by_cases q : (i:ℕ) < B.w.toNat
    · rw [if_pos q]; linarith
    rw [if_neg q, zero_add]
    have qi : B.w ≤ (i:ℤ) := by omega
    have l0 : 0 < B.M - ((i:ℤ)+1) := yM
    have zw := O.room.zw
    have far : B.z < B.M - (B.M - ((i:ℤ)+1)) := by omega
    obtain ⟨k, e, lo, _⟩ := b_count O.room l0 far
    have m : min (B.M - (B.M - ((i:ℤ)+1))) B.w = B.w := min_eq_right (by omega)
    rw [m] at lo
    unfold Start.cy
    rw [e, sub_le_comm, le_div_iff₀ w0, sub_mul, one_mul, div_mul_cancel₀ _ w0.ne']
    have : ((B.w - 1 : ℤ) : ℝ) ≤ (k:ℤ) := by exact_mod_cast lo
    push_cast at this ⊢
    linarith
  refine (sum_le_sum fun i _ => each i).trans ?_
  rw [sum_add_distrib, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
  refine add_le_add ?_ ?_
  · rw [sum_boole]
    have : (univ.filter fun i : Fin B.H => (i:ℕ) < B.w.toNat).card ≤ B.w.toNat := by
      have h := card_le_card_of_injOn (s := univ.filter fun i : Fin B.H => (i:ℕ) < B.w.toNat)
        (t := range B.w.toNat) (fun i : Fin B.H => (i:ℕ))
        (fun i hi => mem_range.2 (mem_filter.1 hi).2) (fun a _ b _ e => Fin.ext e)
      rwa [card_range] at h
    have h2 : ((B.w.toNat : ℕ) : ℝ) = (B.w:ℝ) := by
      have : ((B.w.toNat : ℕ) : ℤ) = B.w := Int.toNat_of_nonneg (by omega)
      exact_mod_cast this
    exact (Nat.cast_le.2 this).trans h2.le
  · rw [mul_one_div]
    exact div_le_div_of_nonneg_right MH w0.le

theorem ev_corner (S : Setup B G0 P) (MH : (B.H:ℝ) ≤ n) (H0 : 0 < B.H) :
    Whp B (2 * Real.exp (-(s^4))) (fun ω => corner B ω ≤ 3 * B.w) := by
  have Pp := R.Pp
  have np := R.np
  have s0 := R.s0
  have w0 : (0:ℝ) < B.w := lt_of_lt_of_le (div_pos np Pp) R.wn
  have mean := corner_mean_le (n := n) S.ok (by have := S.w8; omega) MH
  have nw : n / (B.w:ℝ) ≤ B.w := by
    have h1 : n / (B.w:ℝ) ≤ P := by
      rw [div_le_iff₀ w0]
      have := (div_le_iff₀ Pp).1 R.wn
      linarith
    refine h1.trans (le_trans ?_ R.wn)
    rw [le_div_iff₀ Pp, R.ns]
    have h2 : P^2 ≤ s := le_trans (pow_le_pow_right₀ R.P1 (by norm_num)) R.Ps
    have h3 : s ≤ s^8 := by
      calc s = s^1 := (pow_one s).symm
        _ ≤ s^8 := pow_le_pow_right₀ R.s1 (by norm_num)
    linarith [show P^2 = P * P by ring]
  have dev := corner_dev B S.ok (B.w:ℝ) w0.le H0
  have big : s^4 ≤ (B.w:ℝ)^2 / (2 * B.H) := by
    have H0' : (0:ℝ) < B.H := by exact_mod_cast H0
    refine R.big (K := 2) (by norm_num) (by nlinarith) ?_
    have wn := (div_le_iff₀ Pp).1 R.wn
    have h1 : n^2 ≤ (B.w:ℝ)^2 * P^2 := by
      have := pow_le_pow_left₀ np.le wn 2
      linarith [show ((B.w:ℝ) * P)^2 = (B.w:ℝ)^2 * P^2 by ring]
    have h2 : n ≤ (B.w:ℝ)^2 / (2 * B.H) * (2 * P^2) := by
      rw [show (B.w:ℝ)^2 / (2 * B.H) * (2 * P^2) = (B.w:ℝ)^2 * P^2 / B.H by field_simp, le_div_iff₀ H0']
      have := mul_le_mul_of_nonneg_left MH np.le
      nlinarith
    refine h2.trans (mul_le_mul_of_nonneg_left ?_ (div_nonneg (sq_nonneg _) (by positivity)))
    have P2 : P^2 ≤ P^16 := pow_le_pow_right₀ R.P1 (by norm_num)
    have τ1 : 1 ≤ (τ⁻¹)^2 := one_le_pow₀ ((one_le_inv₀ R.τ0).2 R.τ1)
    have : P^16 ≤ P^16 * (τ⁻¹)^2 := le_mul_of_one_le_right (pow_nonneg Pp.le _) τ1
    linarith
  refine ⟨fun ω => (B.w:ℝ) ≤ |corner B ω - ex (indep B.prob) B.H (corner B)|, fun _ => Real.decidableLE _ _,
    dev.trans (exp_le_of big), fun ω h => ?_⟩
  have := (abs_lt.1 (not_le.1 h)).2
  linarith

/-- some fold pair puts a leaf in the corner -/
theorem ev_some (S : Setup B G0 P) (zH : B.z.toNat ≤ B.H) (zw : (B.z:ℤ) < B.w) (out : B.out.card ≤ 1) :
    Whp B (2 * Real.exp (-(s^4))) (fun ω => ∃ j : Fin B.H, ω j = 1 ∨ ω j = 2) := by
  have Pp := R.Pp
  have np := R.np
  have s0 := R.s0
  have O := S.ok
  have L := indep_law B.prob B.H (fun j hj a => Start.prob_nn O j hj a) (fun j _ => Start.prob_one (B := B) j)
  have ξ0 := O.ξ0
  have ξ1 := O.ξ1
  -- the pairs which surely use the corner if they use anything
  set J : Finset (Fin B.H) := univ.filter fun j => (j:ℕ) < B.z.toNat ∧ ((j:ℕ):ℤ)+1 ∉ B.out with hJ
  have cJ : B.z.toNat - 1 ≤ J.card := by
    set A : Finset (Fin B.H) := univ.filter fun j => (j:ℕ) < B.z.toNat with hA
    have cA : A.card = B.z.toNat := by
      have : A = (univ : Finset (Fin B.z.toNat)).image (Fin.castLE zH) := by
        ext j
        rw [hA, mem_filter, mem_image]
        constructor
        · rintro ⟨_, h⟩
          exact ⟨⟨j, h⟩, mem_univ _, Fin.ext rfl⟩
        · rintro ⟨a, _, rfl⟩
          exact ⟨mem_univ _, a.2⟩
      rw [this, card_image_of_injective _ (Fin.castLE_injective zH), card_univ, Fintype.card_fin]
    have bad : (A.filter fun j : Fin B.H => ¬ ((j:ℕ):ℤ)+1 ∉ B.out).card ≤ 1 := by
      refine le_trans (card_le_card_of_injOn (fun j : Fin B.H => ((j:ℕ):ℤ)+1) (t := B.out)
        (fun j hj => not_not.1 (mem_filter.1 hj).2) fun a _ b _ e => ?_) out
      exact Fin.ext (by simpa using e)
    have split := card_filter_add_card_filter_not (s := A) (fun j : Fin B.H => ((j:ℕ):ℤ)+1 ∉ B.out)
    have : A.filter (fun j : Fin B.H => ((j:ℕ):ℤ)+1 ∉ B.out) = J := by
      rw [hA, hJ, filter_filter]
    rw [this, cA] at split
    omega
  set g : ℕ → Fin 4 → ℝ := fun j a => if ∃ i ∈ J, (i:ℕ) = j then (if a = 1 ∨ a = 2 then 0 else 1) else 1 with hg
  have le : ∀ ω : B.Ω, (if ¬ ∃ j : Fin B.H, ω j = 1 ∨ ω j = 2 then (1:ℝ) else 0) ≤ ∏ j : Fin B.H, g j (ω j) := by
    intro ω
    by_cases c : ∃ j : Fin B.H, ω j = 1 ∨ ω j = 2
    · rw [if_neg (not_not.2 c)]
      refine prod_nonneg fun j _ => ?_
      simp only [hg]; split_ifs <;> norm_num
    · rw [if_pos c, prod_eq_one]
      intro j _
      simp only [hg]
      split_ifs with _ h
      · exact absurd ⟨j, h⟩ c
      · rfl
      · rfl
  have val : ex (indep B.prob) B.H (fun ω => ∏ j : Fin B.H, g j (ω j)) = (1 - B.ξ)^J.card := by
    rw [ex_prod B.prob B.H g]
    have each : ∀ j : Fin B.H, ∑ a, B.prob j a * g j a = if j ∈ J then 1 - B.ξ else 1 := by
      intro j
      have mem : (∃ i ∈ J, (i:ℕ) = (j:ℕ)) ↔ j ∈ J :=
        ⟨fun ⟨i, hi, e⟩ => Fin.ext e ▸ hi, fun h => ⟨j, h, rfl⟩⟩
      by_cases c : j ∈ J
      swap
      · simp only [hg, mem, if_neg c, mul_one]
        exact Start.prob_one (B := B) j
      simp only [hg, mem, if_pos c]
      obtain ⟨_, jz, jo⟩ := mem_filter.1 c
      have even := O.even
      have zz : ((j:ℕ):ℤ) + 1 ≤ B.z := by omega
      have wM := O.room.wM
      have y0 : 0 < B.M - (((j:ℕ):ℤ)+1) := by omega
      have cy1 : B.cy (((j:ℕ):ℤ)+1) = 1 := by
        unfold Start.cy
        have : b B.M B.w B.z (B.M - (((j:ℕ):ℤ)+1)) = 0 := b_zero (by omega) y0
        rw [this, sub_zero]
      rw [Fin.sum_univ_four]
      unfold Start.prob
      simp only [if_neg jo, cy1]
      norm_num [Fin.ext_iff]
    rw [prod_congr rfl fun j _ => each j, prod_ite_mem, univ_inter, prod_const]
  have zpos : (0:ℝ) < B.z := lt_of_lt_of_le (div_pos np Pp) R.zn
  have bound : (1 - B.ξ)^J.card ≤ 2 * Real.exp (-(s^4)) := by
    have h1 : 1 - B.ξ ≤ Real.exp (-B.ξ) := by
      have := Real.add_one_le_exp (-B.ξ); linarith
    have h2 : (1 - B.ξ)^J.card ≤ Real.exp (-(B.ξ * J.card)) := by
      refine (pow_le_pow_left₀ (by linarith) h1 _).trans (le_of_eq ?_)
      rw [← Real.exp_nat_mul]; congr 1; ring
    have zc : (B.z:ℝ) / 2 ≤ J.card := by
      have z2 : 2 ≤ B.z := by
        have h : (2:ℝ) ≤ B.z := by
          refine le_trans ?_ R.zn
          rw [le_div_iff₀ Pp, R.ns]
          have h2 : P ≤ s := le_trans (by
            calc P = P^1 := (pow_one P).symm
              _ ≤ P^16 := pow_le_pow_right₀ R.P1 (by norm_num)) R.Ps
          have h3 : s^2 ≤ s^8 := pow_le_pow_right₀ R.s1 (by norm_num)
          have : 2 * s ≤ s^2 := by
            rw [sq]; exact mul_le_mul_of_nonneg_right (le_trans (by norm_num) s0) R.sp.le
          linarith
        exact_mod_cast h
      have : B.z ≤ 2 * (J.card : ℤ) := by omega
      have : (B.z:ℝ) ≤ 2 * ((J.card : ℤ) : ℝ) := by exact_mod_cast this
      push_cast at this
      linarith
    have big : s^4 ≤ B.ξ * J.card := by
      refine R.big (K := 2) (by norm_num) (by nlinarith) ?_
      have ξP : 1 ≤ B.ξ * P := (div_le_iff₀ Pp).1 R.ξP
      have zn := (div_le_iff₀ Pp).1 R.zn
      have h3 : n ≤ B.ξ * J.card * (2 * P^2) := by
        have : n ≤ (B.z:ℝ) * P * (B.ξ * P) :=
          zn.trans (le_mul_of_one_le_right (mul_pos zpos Pp).le ξP)
        have h4 := mul_le_mul_of_nonneg_right zc (show 0 ≤ 2 * B.ξ * P^2 from
          mul_nonneg (mul_nonneg (by norm_num) ξ0) (sq_nonneg _))
        nlinarith
      refine h3.trans (mul_le_mul_of_nonneg_left ?_ (mul_nonneg ξ0 (Nat.cast_nonneg _)))
      have P2 : P^2 ≤ P^16 := pow_le_pow_right₀ R.P1 (by norm_num)
      have τ1 : 1 ≤ (τ⁻¹)^2 := one_le_pow₀ ((one_le_inv₀ R.τ0).2 R.τ1)
      have : P^16 ≤ P^16 * (τ⁻¹)^2 := le_mul_of_one_le_right (pow_nonneg Pp.le _) τ1
      linarith
    refine h2.trans (le_trans (Real.exp_le_exp.2 (show -(B.ξ * J.card) ≤ -(s^4) by linarith)) ?_)
    have := Real.exp_pos (-(s^4))
    linarith
  refine ⟨fun ω => ¬ ∃ j : Fin B.H, ω j = 1 ∨ ω j = 2, inferInstance, ?_, fun ω h => not_not.1 h⟩
  exact (ex_le L le).trans (val.le.trans bound)

/-! ### places for the nodes of `S` -/

omit R in
theorem pe_half (S : Setup B G0 P) (ξ0 : 0 ≤ B.ξ) (w8 : 8 ≤ B.w) (Mw : 8 * B.w ≤ B.M) (el : Bool × ℤ)
    (x : el.2 ∈ B.Xn) (short : el.1 = true → el.2 ≤ 3 * B.M / 4 + 4) : B.ξ / 2 ≤ B.pe el := by
  have O := S.ok
  obtain ⟨c, u⟩ := el
  have xX : u ∈ X B.M := (mem_filter.1 x).1
  unfold X at xX
  obtain ⟨u0, uM⟩ := mem_Ioo.1 xX
  have even := O.even
  cases c
  · have f := Start.fold_range O x
    have f' : 0 < B.fold u ∧ 2 * B.fold u < B.M := f
    have cy := Start.cy_range O (y := B.fold u) (by omega)
    have pe : B.pe (false, u) = B.ξ * (1 - B.cy (B.fold u) / 2) := rfl
    rw [pe]
    have := mul_le_mul_of_nonneg_left (show 1/2 ≤ 1 - B.cy (B.fold u) / 2 by linarith [cy.2]) ξ0
    linarith
  · have pe : B.pe (true, u) = if B.M / 2 < u then B.ξ * b B.M B.w B.z (B.M - (B.M - u)) else B.ξ := rfl
    rw [pe]
    split
    swap
    · linarith
    rw [sub_sub_cancel]
    have sh : u ≤ 3 * B.M / 4 + 4 := short rfl
    have wz := S.wz
    have z1 := S.z1
    have far : B.z < B.M - u := by omega
    obtain ⟨k, e, lo, _⟩ := b_count O.room u0 far
    rw [min_eq_right (show B.w ≤ B.M - u by omega)] at lo
    have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by omega)
    have half : (1:ℝ)/2 ≤ b B.M B.w B.z u := by
      rw [e, le_div_iff₀ w0]
      have : ((B.w - 1 : ℤ) : ℝ) ≤ (k:ℤ) := by exact_mod_cast lo
      have w8' : (8:ℝ) ≤ B.w := by exact_mod_cast w8
      push_cast at this ⊢
      linarith
    have := mul_le_mul_of_nonneg_left half ξ0
    linarith

/-- how many places there are -/
theorem card_room (S : Setup B G0 P) (nbig : (10:ℝ)^6 ≤ n) (gs : List ℤ) (len : gs.length ≤ 5)
    (rng : ∀ g ∈ gs, 0 ≤ g ∧ g ≤ B.M + 3) (out : B.out.card ≤ 1) {r : ℤ} (r0 : r = 0 ∨ r = 1) :
    n / 8 ≤ ((room B gs r).card : ℝ) := by
  have O := S.ok
  have even := O.even
  have Mn := R.Mn
  have big : (10:ℤ)^5 ≤ B.M := by
    have : ((10:ℤ)^5 : ℝ) ≤ (B.M:ℝ) := by push_cast; linarith
    exact_mod_cast this
  -- the values of the right parity
  set I : Finset ℤ := (Icc ((B.M + 3) / 4) (3 * B.M / 4)).filter fun y => y % 2 = r with hI
  have cI : B.M / 4 - 2 ≤ (I.card : ℤ) := by
    set J : Finset ℤ := Ico (B.M / 8 + 1) (3 * B.M / 8 - 1) with hJ
    have sub : J.image (fun k => 2 * k + r) ⊆ I := by
      intro y hy
      obtain ⟨k, hk, rfl⟩ := mem_image.1 hy
      rw [hJ, mem_Ico] at hk
      rw [hI, mem_filter, mem_Icc]
      omega
    have h := card_le_card sub
    rw [card_image_of_injective _ (fun a b e => by omega), hJ, Int.card_Ico] at h
    omega
  -- the excluded values
  set V : Finset ℤ := B.out ∪ B.out.image (fun v => B.M - v) ∪ {B.M / 2} with hV
  have cV : V.card ≤ 3 := by
    have h1 := card_union_le (B.out ∪ B.out.image (fun v => B.M - v)) {B.M / 2}
    have h2 := card_union_le B.out (B.out.image (fun v => B.M - v))
    have h3 := card_image_le (s := B.out) (f := fun v => B.M - v)
    rw [card_singleton, ← hV] at h1
    omega
  set W : Finset ℤ := V ∪ gs.toFinset.biUnion (fun g => insert g (V.image (fun v => g + v) ∪ V.image (fun v => g - v)))
    with hW
  have cW : W.card ≤ 40 := by
    have h1 := card_union_le V (gs.toFinset.biUnion
      (fun g => insert g (V.image (fun v => g + v) ∪ V.image (fun v => g - v))))
    rw [← hW] at h1
    have h2 : (gs.toFinset.biUnion (fun g => insert g (V.image (fun v => g + v) ∪ V.image (fun v => g - v)))).card
        ≤ gs.toFinset.card * 7 := by
      refine card_biUnion_le.trans ?_
      refine (sum_le_card_nsmul _ _ 7 fun g _ => ?_).trans (by rw [smul_eq_mul])
      have a := card_insert_le g (V.image (fun v => g + v) ∪ V.image (fun v => g - v))
      have b := card_union_le (V.image (fun v => g + v)) (V.image (fun v => g - v))
      have c := card_image_le (s := V) (f := fun v => g + v)
      have d := card_image_le (s := V) (f := fun v => g - v)
      omega
    have h3 := (List.toFinset_card_le gs).trans len
    have h4 := Nat.mul_le_mul_right 7 h3
    omega
  have sub : I \ W ⊆ room B gs r := by
    intro y hy
    obtain ⟨yI, yW⟩ := Finset.mem_sdiff.1 hy
    rw [hI, mem_filter] at yI
    obtain ⟨yr, par⟩ := yI
    have yr' := mem_Icc.1 yr
    unfold room
    refine mem_filter.2 ⟨yr, par, fun el he => ?_⟩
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
    rcases mem_insert.1 he with e | e
    · rw [e]
      exact inX y (by omega) (by omega) fun c => yW (by rw [hW]; exact mem_union_left _ c)
    obtain ⟨g, gm, e⟩ := List.mem_map.1 (List.mem_toFinset.1 e)
    rw [← e]
    have gr := rng g gm
    have gW : ∀ x, x ∈ insert g (V.image (fun v => g + v) ∪ V.image (fun v => g - v)) → x ∈ W := by
      intro x hx
      rw [hW]
      exact mem_union_right _ (mem_biUnion.2 ⟨g, List.mem_toFinset.2 gm, hx⟩)
    have ne : y ≠ g := fun c => yW (gW y (by rw [c]; exact mem_insert_self _ _))
    have a0 : 0 < |y - g| := abs_pos.2 (sub_ne_zero.2 ne)
    have aM : |y - g| < B.M := by rw [abs_lt]; omega
    refine inX _ a0 aM fun c => yW (gW y (mem_insert_of_mem (mem_union.2 ?_)))
    rcases abs_cases (y - g) with ⟨q, _⟩ | ⟨q, _⟩
    · exact Or.inl (mem_image.2 ⟨_, c, by rw [q]; ring⟩)
    · exact Or.inr (mem_image.2 ⟨_, c, by rw [q]; ring⟩)
  have h1 := card_le_card sub
  have h2 := card_le_card_sdiff_add_card (s := I) (t := W)
  have : B.M / 4 - 42 ≤ ((room B gs r).card : ℤ) := by omega
  have : ((B.M / 4 - 42 : ℤ) : ℝ) ≤ (((room B gs r).card : ℤ) : ℝ) := by exact_mod_cast this
  have q : (B.M:ℝ)/4 - 1 ≤ ((B.M / 4 : ℤ) : ℝ) := by
    have h : (B.M:ℤ) - 4 ≤ 4 * (B.M / 4) := by omega
    have : (B.M:ℝ) - 4 ≤ 4 * ((B.M / 4 : ℤ) : ℝ) := by exact_mod_cast h
    linarith
  push_cast at this q ⊢
  linarith

set_option maxRecDepth 20000 in
theorem ev_room (S : Setup B G0 P) (nbig : (10:ℝ)^6 ≤ n) (gs : List ℤ) (len : gs.length ≤ 5)
    (rng : ∀ g ∈ gs, 0 ≤ g ∧ g ≤ B.M + 3) (out : B.out.card ≤ 1) (Mw : 8 * B.w ≤ B.M) (MH : (B.H:ℝ) ≤ n)
    {r : ℤ} (r0 : r = 0 ∨ r = 1) :
    Whp B (2 * Real.exp (-(s^4))) (fun ω => (B.ξ / 2)^6 * (n / 8) / 2 ≤ B.count gs (room B gs r) ω) := by
  have Pp := R.Pp
  have np := R.np
  have s0 := R.s0
  have O := S.ok
  have ξ0 := O.ξ0
  have ξ1 := O.ξ1
  have ξP : 1 ≤ B.ξ * P := (div_le_iff₀ Pp).1 R.ξP
  have ξpos : 0 < B.ξ := lt_of_lt_of_le (by positivity) R.ξP
  have crd := card_room R S nbig gs len rng out r0
  set μ : ℝ := (B.ξ / 2)^6 * (n / 8) with hμ
  have μpos : 0 < μ := mul_pos (pow_pos (by linarith) 6) (by linarith)
  have hq : ∀ y ∈ room B gs r, ∀ el ∈ Start.els gs y, B.ξ / 2 ≤ B.pe el := by
    intro y hy el he
    obtain ⟨yr, _, all⟩ := mem_filter.1 hy
    have yr' := mem_Icc.1 yr
    refine pe_half S ξ0 S.w8 Mw el (all el he) fun t => ?_
    rcases mem_insert.1 he with e | e
    · rw [e] at t; exact absurd t (by simp)
    obtain ⟨g, gm, e⟩ := List.mem_map.1 (List.mem_toFinset.1 e)
    rw [← e]
    have := rng g gm
    have even := O.even
    show |y - g| ≤ _
    rw [abs_le]; omega
  have hμ' : μ ≤ (B.ξ/2)^(gs.length+1) * (room B gs r).card := by
    refine mul_le_mul ?_ crd (by linarith) (pow_nonneg (by linarith) _)
    exact pow_le_pow_of_le_one (by linarith) (by linarith) (by omega)
  have dev := Start.count_low' O gs (room B gs r) (room B gs r) (Subset.refl _)
    (fun y hy el he => (mem_filter.1 hy).2.2 el he) (B.ξ/2) (by linarith) (by linarith) hq μ (484 * n) μpos.le hμ'
    (by linarith) (by
      have : (2 + 4 * (gs.length:ℝ))^2 ≤ 484 := by
        have : (gs.length:ℝ) ≤ 5 := by exact_mod_cast len
        nlinarith [Nat.cast_nonneg (α := ℝ) gs.length]
      have := mul_le_mul MH this (sq_nonneg _) np.le
      linarith)
  have big : s^4 ≤ (μ/2)^2 / (2 * (484 * n)) := by
    refine R.big (K := 4096 * 64 * 3872) (by norm_num) (by
      have : (10:ℝ)^24 ≤ s^2 := le_trans (by norm_num) (pow_le_pow_left₀ (by norm_num) s0 2)
      exact le_trans (by norm_num) this) ?_
    have l1 : n ≤ μ * (512 * P^6) := by
      have h := pow_le_pow_left₀ zero_le_one ξP 6
      rw [one_pow, mul_pow] at h
      have h' := mul_le_mul_of_nonneg_left h np.le
      have e : μ * (512 * P^6) = n * (B.ξ^6 * P^6) := by rw [hμ]; ring
      rw [e]; linarith
    have l2 : n^2 ≤ μ^2 * (512 * P^6)^2 := by
      have := pow_le_pow_left₀ np.le l1 2
      rwa [mul_pow] at this
    have l3 : n ≤ (μ/2)^2 / (2 * (484 * n)) * (3872 * (512 * P^6)^2) := by
      rw [show (μ/2)^2 / (2 * (484 * n)) * (3872 * (512 * P^6)^2) = μ^2 * (512 * P^6)^2 / n by field_simp; ring,
        le_div_iff₀ np]
      linarith [show n * n = n^2 by ring]
    refine l3.trans (mul_le_mul_of_nonneg_left ?_ (div_nonneg (sq_nonneg _) (by positivity)))
    have P12 : P^12 ≤ P^16 := pow_le_pow_right₀ R.P1 (by norm_num)
    have τ1 : 1 ≤ (τ⁻¹)^2 := one_le_pow₀ ((one_le_inv₀ R.τ0).2 R.τ1)
    have : P^16 ≤ P^16 * (τ⁻¹)^2 := le_mul_of_one_le_right (pow_nonneg Pp.le _) τ1
    have e : 3872 * (512 * P^6)^2 = 3872 * 262144 * P^12 := by ring
    rw [e]
    nlinarith [pow_pos Pp 12]
  refine ⟨fun ω => B.count gs (room B gs r) ω < μ / 2, fun _ => Real.decidableLT _ _,
    dev.trans (exp_le_of big), fun ω h => not_lt.1 h⟩

end TwoStars
