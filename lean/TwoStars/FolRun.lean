import TwoStars.RepTests
import TwoStars.RunInv

/-!
# The follower tests along a run
-/

open Finset

namespace TwoStars

open Env State

variable {B : Start} {G0 : Finset ℤ} {P : ℝ}

/-- a core-shaped test seen as a follower test -/
noncomputable def asTst (Φ : CTest ℤ) : Tst := ⟨Φ.J, Φ.κ, fun j => (Φ.F j).image fun el => (el, false)⟩

theorem prod_asTst (S : State) (Φ : CTest ℤ) (j : ℤ) : ∏ f ∈ (asTst Φ).F j, S.val f = term S (Φ.F j) := by
  show ∏ f ∈ (Φ.F j).image (fun el => (el, false)), S.val f = _
  rw [prod_image fun a _ b _ e => (Prod.mk.inj e).1]
  rfl

theorem ev_asTst (S : State) (Φ : CTest ℤ) : (asTst Φ).ev S = Φ.ev S := by
  unfold Tst.ev CTest.ev
  exact sum_congr rfl fun j _ => by rw [prod_asTst]; rfl

/-- a state of a run in which the factors are bounded -/
structure Bounded (S : State) (P : ℝ) : Prop where
  room : Room S.M S.w S.z
  avN : ∀ x ∈ S.avN, x ∈ X S.M
  A0 : ∀ x ∈ S.avN, 0 < S.A x
  n0 : 0 < S.n'
  P1 : 1 ≤ P
  ιN : ∀ x, S.env.ιN x ≤ P
  ιL : ∀ l, S.env.ιL l ≤ P
  avL : ∀ l ∈ S.avL, 0 < l ∧ S.z < S.M - l
  cher : ∀ x ∈ S.avN, x ∉ S.cher
  ρ : (S.ρ:ℝ) ≤ S.n'

theorem ι_bounds {S : State} (B' : Bounded S P) (w0 : 0 < S.w) (s0 : 0 ≤ S.s) (el : Elem) :
    0 ≤ S.ι el ∧ S.ι el ≤ P := by
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one B'.P1
  obtain ⟨c, x⟩ := el
  unfold State.ι
  cases c
  · change 0 ≤ S.env.ιN x ∧ S.env.ιN x ≤ P
    refine ⟨?_, B'.ιN x⟩
    show (0:ℝ) ≤ if x ∈ S.avN then (S.A x)⁻¹ else 0
    split
    · next m => exact (inv_pos.2 (B'.A0 x m)).le
    · exact le_rfl
  · change 0 ≤ S.env.ιL x ∧ S.env.ιL x ≤ P
    refine ⟨?_, B'.ιL x⟩
    show (0:ℝ) ≤ if x ∈ S.avL then (TwoStars.b S.M S.w S.z x * S.s)⁻¹ else 0
    split
    · refine inv_nonneg.2 (mul_nonneg ?_ s0)
      unfold TwoStars.b
      refine sum_nonneg fun y _ => ?_
      unfold k; split
      · exact div_nonneg zero_le_one (by exact_mod_cast w0.le)
      · exact le_rfl
    · exact le_rfl

theorem V_bounds {S : State} (B' : Bounded S P) (x : ℤ) :
    0 ≤ S.val ((false, x), true) ∧ S.val ((false, x), true) ≤ P := by
  change 0 ≤ (if x ∈ S.cher then (1:ℝ) else 0) + S.ρ * S.π x
    ∧ (if x ∈ S.cher then (1:ℝ) else 0) + S.ρ * S.π x ≤ P
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one B'.P1
  have π0 : x ∉ S.avN → S.π x = 0 := fun n => by
    unfold State.π
    rw [show S.env.ιN x = 0 from if_neg n, mul_zero, zero_div]
  by_cases a : x ∈ S.avN
  · rw [if_neg (B'.cher x a), zero_add]
    have xX := B'.avN x a
    unfold X at xX
    have h0 := h_le_one B'.room (mem_Ioo.1 xX).1 (mem_Ioo.1 xX).2
    have hnn : 0 ≤ h S.M S.w S.z x := by
      unfold h
      refine mul_nonneg (by norm_num) (sum_nonneg fun y _ => ?_)
      unfold k; split
      · have : 0 < S.w := by have := B'.room.zw; have := B'.room.z0; omega
        exact div_nonneg zero_le_one (by exact_mod_cast this.le)
      · exact le_rfl
    have i0 : 0 ≤ S.env.ιN x := by
      show (0:ℝ) ≤ if x ∈ S.avN then (S.A x)⁻¹ else 0
      rw [if_pos a]; exact (inv_pos.2 (B'.A0 x a)).le
    have πb : 0 ≤ S.π x ∧ S.π x ≤ P / S.n' := by
      unfold State.π
      refine ⟨div_nonneg (mul_nonneg hnn i0) B'.n0.le, div_le_div_of_nonneg_right ?_ B'.n0.le⟩
      have := mul_le_mul h0 (B'.ιN x) i0 zero_le_one
      linarith
    refine ⟨mul_nonneg (Nat.cast_nonneg _) πb.1, ?_⟩
    have := mul_le_mul B'.ρ πb.2 πb.1 B'.n0.le
    rwa [mul_div_cancel₀ _ B'.n0.ne'] at this
  · rw [π0 a, mul_zero, add_zero]
    split
    exacts [⟨zero_le_one, B'.P1⟩, ⟨le_rfl, P0⟩]

/-- the special and parity tests are fine -/
theorem asTst_ok {S : State} (B' : Bounded S P) (w0 : 0 < S.w) (s0 : 0 ≤ S.s) (Φ : CTest ℤ) {β : ℝ}
    (H : Shape Φ β) : (asTst Φ).Ok S P where
  κ := H.κ0
  c8 j hj := by
    refine card_image_le.trans ((H.c4 j hj).trans (by norm_num))
  fine j _ f hf := by
    obtain ⟨el, _, rfl⟩ := mem_image.1 hf
    have := ι_bounds B' w0 s0 el
    exact ⟨fun c => Bool.noConfusion c, this.1, this.2⟩
  inj j _ f hf g hg e := by
    obtain ⟨a, _, rfl⟩ := mem_image.1 hf
    obtain ⟨c, _, rfl⟩ := mem_image.1 hg
    simp only at e
    rw [e]

theorem asTst_at (Φ : CTest ℤ) {β : ℝ} (β0 : 0 ≤ β) (H : Shape Φ β) (el : Elem) : (asTst Φ).at el ≤ 8 * β := by
  obtain ⟨T, cT, sub⟩ := H.few el
  unfold Tst.at
  have s : (asTst Φ).J.filter (fun j => ∃ f ∈ (asTst Φ).F j, f.1 = el) ⊆ T := by
    intro j hj
    obtain ⟨a, f, hf, e⟩ := mem_filter.1 hj
    obtain ⟨x, hx, rfl⟩ := mem_image.1 hf
    simp only at e
    exact sub j a (e ▸ hx)
  refine (sum_le_card_nsmul _ _ β fun j hj => H.κ1 j (mem_filter.1 hj).1).trans ?_
  rw [nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast (card_le_card s).trans cT) β0

theorem asTst_bad {S : State} (Φ : CTest ℤ) (Xc : Finset ℤ) : ∀ j ∈ (asTst Φ).J, ∀ f ∈ (asTst Φ).F j,
    f.1 ∉ Xc.image (fun l => ((true, l) : Elem)) → f.2 = false → S.val f ≠ 0 → ok Xc S f.1 := by
  intro j _ f hf nb _ v
  obtain ⟨el, _, rfl⟩ := mem_image.1 hf
  have i0 : term S {el} ≠ 0 := by
    unfold term
    rw [prod_singleton]
    exact v
  refine coreBad_ok S Xc {el} i0 (fun e he => ?_) el (mem_singleton_self _)
  rw [mem_singleton] at he
  rw [he]; exact nb

/-! ## The repair tests -/

namespace RepSpec

variable (T : RepSpec) {K : ℕ}

theorem tst_ok {S : State} (B' : Bounded S P) {n : ℝ} (n0 : 0 < n) (ω : B.Ω)
    (ab : ∀ t ∈ T.J, T.a t ≠ T.b t) : (T.tst B ω n).Ok S P where
  κ t _ := by
    show (0:ℝ) ≤ if _ then 1/n else 0
    split
    exacts [(one_div_pos.2 n0).le, le_rfl]
  c8 t _ := by
    show (T.F t).card ≤ 8
    exact card_le_two.trans (by norm_num)
  fine t _ f hf := by
    change f ∈ T.F t at hf
    unfold F at hf
    simp only [mem_insert, mem_singleton] at hf
    rcases hf with rfl | rfl <;> exact ⟨fun _ => rfl, V_bounds B' _⟩
  inj t ht f hf g hg e := by
    change f ∈ T.F t at hf
    change g ∈ T.F t at hg
    unfold F at hf hg
    simp only [mem_insert, mem_singleton] at hf hg
    rcases hf with rfl | rfl <;> rcases hg with rfl | rfl
    · rfl
    · exact absurd (Prod.mk.inj e).2 (ab t ht)
    · exact absurd (Prod.mk.inj e).2.symm (ab t ht)
    · rfl

theorem Good.ab (G : T.Good B K) : ∀ t ∈ T.J, T.a t ≠ T.b t := fun t ht => by
  have := (G.nd t ht).of_map _
  simpa using (List.nodup_append.1 this).2.1

theorem tst_at (G : T.Good B K) (O : B.Ok) {n : ℝ} (n0 : 0 < n) (ω : B.Ω) (el : Elem) :
    (T.tst B ω n).at el ≤ K / n := by
  classical
  unfold Tst.at
  set F := (T.tst B ω n).J.filter (fun j => ∃ f ∈ (T.tst B ω n).F j, f.1 = el) with hF
  have κ : ∀ j ∈ F, (T.tst B ω n).κ j ≤ 1 / n := fun j _ => by
    show (if _ then 1/n else 0) ≤ 1/n
    split
    exacts [le_rfl, (one_div_pos.2 n0).le]
  have sub : F ⊆ T.J.filter (fun t => ∃ y ∈ T.zs t ++ [T.a t, T.b t],
      (B.fold y - 1).toNat = (B.fold el.2 - 1).toNat) := by
    intro j hj
    obtain ⟨a, f, hf, e⟩ := mem_filter.1 hj
    refine mem_filter.2 ⟨a, el.2, ?_, rfl⟩
    change f ∈ T.F j at hf
    unfold RepSpec.F at hf
    simp only [mem_insert, mem_singleton] at hf
    rcases hf with rfl | rfl
    · rw [← e]; exact List.mem_append_right _ List.mem_cons_self
    · rw [← e]; exact List.mem_append_right _ (List.mem_cons_of_mem _ List.mem_cons_self)
  refine (sum_le_card_nsmul _ _ _ κ).trans ?_
  rw [nsmul_eq_mul, mul_one_div]
  refine div_le_div_of_nonneg_right ?_ n0.le
  exact_mod_cast (card_le_card sub).trans (G.few _)

theorem tst_W {n : ℝ} (n0 : 0 < n) (ω : B.Ω) (J : (T.J.card : ℝ) ≤ n) : (T.tst B ω n).W ≤ 1 := by
  unfold Tst.W
  have : ∀ j ∈ (T.tst B ω n).J, (T.tst B ω n).κ j ≤ 1 / n := fun j _ => by
    show (if _ then 1/n else 0) ≤ 1/n
    split
    exacts [le_rfl, (one_div_pos.2 n0).le]
  refine (sum_le_card_nsmul _ _ _ this).trans ?_
  rw [nsmul_eq_mul, mul_one_div, div_le_one n0]
  exact J

/-- removing what `S` uses takes away at most the terms through those numbers -/
theorem drop (G : T.Good B K) (O : B.Ok) {n n' : ℝ} (n0 : 0 < n) (q : ℕ) (ω : B.Ω) (UN UL : Finset ℤ)
    (b0 : Bounded (state0 B ω n' q ∅ ∅) P) (b1 : Bounded (state0 B ω n' q UN UL) P) :
    (T.tst B ω n).ev (state0 B ω n' q ∅ ∅) - UN.card * (K / n) * P^2
      ≤ (T.tst B ω n).ev (state0 B ω n' q UN UL) := by
  classical
  set S := state0 B ω n' q UN UL with hS
  set S0 := state0 B ω n' q ∅ ∅ with hS0
  set Φ := T.tst B ω n with hΦ
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one b0.P1
  have same : ∀ x, x ∉ UN → S.val ((false, x), true) = S0.val ((false, x), true) := by
    intro x nx
    have i : S.env.ιN x = S0.env.ιN x := by
      show (if x ∈ S.avN then (S.A x)⁻¹ else 0) = if x ∈ S0.avN then (S0.A x)⁻¹ else 0
      refine if_congr ?_ rfl rfl
      show x ∈ B.Xn.filter (fun x => B.avail ω (false, x) ∧ x ∉ UN)
        ↔ x ∈ B.Xn.filter (fun x => B.avail ω (false, x) ∧ x ∉ (∅ : Finset ℤ))
      simp [mem_filter, nx]
    change (if x ∈ S.cher then (1:ℝ) else 0) + S.ρ * (h S.M S.w S.z x * S.env.ιN x / S.n') = _
    rw [i]
    rfl
  set Bd := UN.biUnion (fun x => Φ.J.filter fun j => ∃ f ∈ Φ.F j, f.1 = ((false, x) : Elem)) with hBd
  have prodb : ∀ (j : ℤ), ∀ j' ∈ Φ.J, ∏ f ∈ Φ.F j', S0.val f ≤ P^2 := by
    intro _ j' hj
    have : ∀ f ∈ Φ.F j', 0 ≤ S0.val f ∧ S0.val f ≤ P := fun f hf => by
      change f ∈ T.F j' at hf
      unfold RepSpec.F at hf
      simp only [mem_insert, mem_singleton] at hf
      rcases hf with rfl | rfl <;> exact V_bounds b0 _
    refine (prod_le_prod₀ (fun f hf => (this f hf).1) fun f hf => (this f hf).2).trans ?_
    rw [prod_const]
    refine pow_le_pow_right₀ b0.P1 ?_
    show (T.F j').card ≤ 2
    exact card_le_two
  have κ0 : ∀ j, 0 ≤ Φ.κ j := fun j => by
    show (0:ℝ) ≤ if _ then 1/n else 0
    split
    exacts [(one_div_pos.2 n0).le, le_rfl]
  have each : ∀ j ∈ Φ.J, Φ.κ j * ∏ f ∈ Φ.F j, S0.val f - (if j ∈ Bd then Φ.κ j * P^2 else 0)
      ≤ Φ.κ j * ∏ f ∈ Φ.F j, S.val f := by
    intro j hj
    by_cases c : j ∈ Bd
    · rw [if_pos c]
      have nn : 0 ≤ ∏ f ∈ Φ.F j, S.val f := prod_nonneg fun f hf => by
        change f ∈ T.F j at hf
        unfold RepSpec.F at hf
        simp only [mem_insert, mem_singleton] at hf
        rcases hf with rfl | rfl <;> exact (V_bounds b1 _).1
      have := mul_le_mul_of_nonneg_left (prodb j j hj) (κ0 j)
      have := mul_nonneg (κ0 j) nn
      linarith
    · rw [if_neg c, sub_zero]
      refine le_of_eq (congrArg _ (prod_congr rfl fun f hf => ?_))
      have nu : ∀ x, f = (((false, x) : Elem), true) → x ∉ UN := fun x e u => c (by
        refine mem_biUnion.2 ⟨x, u, mem_filter.2 ⟨hj, f, hf, by rw [e]⟩⟩)
      change f ∈ T.F j at hf
      unfold RepSpec.F at hf
      simp only [mem_insert, mem_singleton] at hf
      rcases hf with rfl | rfl
      · exact (same _ (nu _ rfl)).symm
      · exact (same _ (nu _ rfl)).symm
  have cBd : ∑ j ∈ Φ.J, (if j ∈ Bd then Φ.κ j * P^2 else 0) ≤ UN.card * (K / n) * P^2 := by
    rw [sum_ite_mem]
    have s1 : ∑ j ∈ Φ.J ∩ Bd, Φ.κ j * P^2 ≤ ∑ x ∈ UN, Φ.at ((false, x) : Elem) * P^2 := by
      have le : ∀ j ∈ Φ.J ∩ Bd, Φ.κ j * P^2
          ≤ ∑ x ∈ UN, if (∃ f ∈ Φ.F j, f.1 = ((false, x) : Elem)) then Φ.κ j * P^2 else 0 := by
        intro j hj
        obtain ⟨x, hx, m⟩ := mem_biUnion.1 (mem_inter.1 hj).2
        refine le_trans (le_of_eq (if_pos (mem_filter.1 m).2).symm)
          (single_le_sum (f := fun x => if (∃ f ∈ Φ.F j, f.1 = ((false, x) : Elem)) then Φ.κ j * P^2 else 0)
            (fun y _ => by
              split
              exacts [mul_nonneg (κ0 j) (sq_nonneg _), le_rfl]) hx)
      refine (sum_le_sum le).trans ?_
      rw [sum_comm]
      refine sum_le_sum fun x _ => ?_
      unfold Tst.at
      rw [sum_mul, sum_filter]
      exact sum_le_sum_of_subset_of_nonneg inter_subset_left fun j _ _ => by
        split
        exacts [mul_nonneg (κ0 j) (sq_nonneg _), le_rfl]
    refine s1.trans ?_
    rw [← sum_mul]
    refine mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)
    refine (sum_le_card_nsmul _ _ (K / n) fun x _ => tst_at T G O n0 ω _).trans ?_
    rw [nsmul_eq_mul]
  have := sum_le_sum each
  rw [sum_sub_distrib] at this
  unfold Tst.ev
  linarith

end RepSpec

end TwoStars
