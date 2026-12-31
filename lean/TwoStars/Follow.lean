import TwoStars.Mean

/-!
# §6.4: follower tests (factors `ι` and `V`), and conditioning on no collision
-/

open Finset

namespace TwoStars

open Env State

variable {S : State} {C : Piece} {e P : ℝ} {r : ℕ} [Nonempty (Env.Num S.env)] {Xc : Finset ℤ}
  {Kc : Finset (Fin C.size)} {Q : ℝ}

/-- the change of one factor -/
noncomputable def dv (S : State) (C : Piece) [Nonempty (Env.Num S.env)] (f : Elem × Bool)
    (Kc : Finset (Fin C.size)) (u : Fin C.size → Num S.env) : ℝ :=
  (S.after C u Kc).val f - S.val f

theorem after_V (x : ℤ) (u : Fin C.size → Num S.env) :
    (S.after C u Kc).val ((false, x), true)
      = (if x ∈ S.cher ∪ Kc.image (fun j => (u j).1) then 1 else 0)
        + ((S.ρ - Kc.card : ℕ):ℝ) * (h S.M S.w S.z x * (S.after C u Kc).env.ιN x / S.n') := rfl

theorem val_V (x : ℤ) : S.val ((false, x), true) = (if x ∈ S.cher then 1 else 0) + S.ρ * S.π x := rfl

theorem after_iN (x : ℤ) (u : Fin C.size → Num S.env) (m : x ∈ (S.after C u Kc).avN) :
    (S.after C u Kc).env.ιN x = (S.A x - C.size * h S.M S.w S.z x / S.n')⁻¹ := if_pos m

theorem after_iN0 (x : ℤ) (u : Fin C.size → Num S.env) (m : x ∉ (S.after C u Kc).avN) :
    (S.after C u Kc).env.ιN x = 0 := if_neg m

theorem pi_free (x : ℤ) (fr : x ∈ S.avN) : S.π x = h S.M S.w S.z x * (S.A x)⁻¹ / S.n' := by
  unfold State.π
  rw [show S.env.ιN x = (S.A x)⁻¹ from if_pos fr]

theorem theta_pi (x : ℤ) (fr : x ∈ S.avN) : S.θ C.size (false, x) = C.size * S.π x := by
  rw [pi_free x fr]
  show (C.size:ℝ) * h S.M S.w S.z x / (S.n' * S.A x) = _
  rw [div_eq_mul_inv, mul_inv, div_eq_mul_inv]
  ring

theorem uses_num' (x : ℤ) (u : Fin C.size → Num S.env) :
    Uses C u (false, x) ↔ ∃ j ∈ (univ : Finset (Fin C.size)), (u j).1 = x := by
  constructor
  · rintro ⟨⟨j, c⟩, h⟩
    refine ⟨j, mem_univ _, ?_⟩
    unfold item Env.val at h
    match c, h with
    | 0, h => exact congrArg Prod.snd (Option.some.inj h)
    | 1, h =>
      dsimp only at h
      split at h
      · cases h
      · simp at h
    | 2, h =>
      dsimp only at h
      cases hg : (C.tch j.1)[0]? <;> simp [hg] at h
    | 3, h =>
      dsimp only at h
      cases hg : (C.tch j.1)[1]? <;> simp [hg] at h
  · rintro ⟨j, _, h⟩
    exact ⟨(j, 0), by simp [item, Env.val, h]⟩

/-- the value of `V` after the piece, for an available number -/
theorem V_new (G : StepOk S C) (x : ℤ) (fr : x ∈ S.avN) (u : Fin C.size → Num S.env) :
    (S.after C u Kc).val ((false, x), true)
      = if Uses C u (false, x) then (if ∃ j ∈ Kc, (u j).1 = x then 1 else 0)
        else ((S.ρ - Kc.card : ℕ):ℝ) * S.π x / (1 - S.θ C.size (false, x)) := by
  have nc := G.cher x fr
  have mc : x ∈ S.cher ∪ Kc.image (fun j => (u j).1) ↔ ∃ j ∈ Kc, (u j).1 = x := by
    rw [mem_union, mem_image]
    exact or_iff_right nc
  rw [after_V]
  by_cases use : Uses C u (false, x)
  · have : x ∉ (S.after C u Kc).avN := fun m => (mem_filter.1 m).2 use
    rw [if_pos use, after_iN0 x u this, mul_zero, zero_div, mul_zero, add_zero]
    exact if_congr mc rfl rfl
  · have m : x ∈ (S.after C u Kc).avN := mem_filter.2 ⟨fr, use⟩
    have no : ¬ ∃ j ∈ Kc, (u j).1 = x := by
      rintro ⟨j, _, q⟩
      exact use ⟨(j, 0), by simp [item, Env.val, q]⟩
    rw [if_neg use, after_iN x u m, if_neg (fun q => no (mc.1 q)), zero_add]
    have A0 := G.A0 x fr
    have n0 : 0 < S.n' := G.time.pos.n'
    obtain ⟨_, t1, t2⟩ := θ_le G (false, x) fr
    have d : 0 < 1 - S.θ C.size (false, x) := by linarith
    rw [theta_pi x fr] at d ⊢
    have inv : (S.A x - C.size * h S.M S.w S.z x / S.n')⁻¹ = (S.A x)⁻¹ * (1 - C.size * S.π x)⁻¹ := by
      rw [← mul_inv, pi_free x fr]
      congr 1
      have := A0.ne'
      have := n0.ne'
      field_simp
    rw [inv, pi_free x fr]
    ring

/-- a factor of a number that is not available is `0` or `1`, and can only change if the number is used -/
theorem V_gone (G : StepOk S C) (x : ℤ) (nf : x ∉ S.avN) (u : Fin C.size → Num S.env) :
    |dv S C ((false, x), true) Kc u| ≤ if Uses C u (false, x) then 1 else 0 := by
  have p0 : S.π x = 0 := by
    unfold State.π
    rw [show S.env.ιN x = 0 from if_neg nf, mul_zero, zero_div]
  have m : x ∉ (S.after C u Kc).avN := fun m => nf (mem_filter.1 m).1
  unfold dv
  rw [after_V, val_V, after_iN0 x u m, p0, mul_zero, zero_div, mul_zero, mul_zero]
  simp only [add_zero]
  by_cases c : x ∈ S.cher
  · rw [if_pos c, if_pos (mem_union_left _ c), sub_self, abs_zero]
    split <;> norm_num
  rw [if_neg c, sub_zero]
  by_cases q : x ∈ S.cher ∪ Kc.image (fun j => (u j).1)
  · rw [if_pos q]
    rcases mem_union.1 q with q | q
    · exact absurd q c
    obtain ⟨j, _, h⟩ := mem_image.1 q
    rw [if_pos ⟨(j, 0), by simp [item, Env.val, h]⟩, abs_one]
  · rw [if_neg q, abs_zero]
    split <;> norm_num

theorem iota_gone (el : Elem) (nf : ¬ free S el) (u : Fin C.size → Num S.env) :
    dv S C (el, false) Kc u = 0 := by
  have a : S.ι el = 0 := by
    obtain ⟨t, x⟩ := el
    unfold free at nf
    cases t
    · exact if_neg nf
    · exact if_neg nf
  have b' : (S.after C u Kc).ι el = 0 := by
    obtain ⟨t, x⟩ := el
    unfold free at nf
    cases t
    · have : x ∉ (S.after C u Kc).avN := fun m => nf (mem_filter.1 m).1
      exact if_neg this
    · have : x ∉ (S.after C u Kc).avL := fun m => nf (mem_filter.1 m).1
      exact if_neg this
  show (S.after C u Kc).ι el - S.ι el = 0
  rw [a, b', sub_zero]

/-- the factors we may use in a test: `ι` of anything, `V` of a number -/
def fine (S : State) (Q : ℝ) (f : Elem × Bool) : Prop := (f.2 = true → f.1.1 = false) ∧ 0 ≤ S.val f ∧ S.val f ≤ Q

/-- **any** factor changes little, and only by being used or by `θ` -/
theorem dv_abs (G : StepOk S C) (Q1 : 1 ≤ Q) (f : Elem × Bool) (F : fine S Q f)
    (kρ : Kc.card ≤ S.ρ) (u : Fin C.size → Num S.env) :
    |dv S C f Kc u| ≤ (1 + Q) * ((if Uses C u f.1 then 1 else 0) + 2 * τ S C) := by
  have T := G.time
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  have ind : (0:ℝ) ≤ if Uses C u f.1 then 1 else 0 := by split <;> norm_num
  have rhs : (if Uses C u f.1 then (1:ℝ) else 0) ≤ (1 + Q) * ((if Uses C u f.1 then 1 else 0) + 2 * τ S C) := by
    have := mul_le_mul_of_nonneg_right (show (1:ℝ) ≤ 1 + Q by linarith)
      (show 0 ≤ (if Uses C u f.1 then (1:ℝ) else 0) + 2 * τ S C by linarith)
    linarith
  have rhs0 : 0 ≤ (1 + Q) * ((if Uses C u f.1 then (1:ℝ) else 0) + 2 * τ S C) := ind.trans rhs
  obtain ⟨⟨t, x⟩, v⟩ := f
  obtain ⟨vn, v0, vQ⟩ := F
  simp only at vn ind rhs rhs0 ⊢
  cases v
  · by_cases fr : free S (t, x)
    swap
    · rw [iota_gone _ fr, abs_zero]; exact rhs0
    obtain ⟨th0, th1, th2⟩ := θ_le G (t, x) fr
    have v0' : 0 ≤ S.ι (t, x) := v0
    have vQ' : S.ι (t, x) ≤ Q := vQ
    have eq : dv S C ((t, x), false) Kc u = S.ι (t, x) * δ S C (t, x) u := by
      show (S.after C u Kc).ι (t, x) - S.ι (t, x) = _
      by_cases i0 : S.ι (t, x) = 0
      · have : (S.after C u Kc).ι (t, x) = 0 := by
          have := change_zero G {(t, x)} Kc u (by simpa [term] using i0)
          simpa [change, term, i0] using this
        rw [this, i0]; ring
      rw [(ι_after G (t, x) u Kc i0).2]; ring
    rw [eq, abs_mul, abs_of_nonneg v0']
    refine mul_le_mul (by linarith) ((δ_abs G (t, x) fr u).1.trans (by linarith)) (abs_nonneg _) (by linarith)
  · have tf : t = false := vn rfl
    subst tf
    by_cases fr : x ∈ S.avN
    swap
    · exact (V_gone G x fr u).trans rhs
    obtain ⟨th0, th1, th2⟩ := θ_le G (false, x) fr
    have nc := G.cher x fr
    have old : S.val ((false, x), true) = S.ρ * S.π x := by rw [val_V, if_neg nc, zero_add]
    rw [old] at v0 vQ
    have n0 : 0 < S.n' := T.pos.n'
    have p0 : 0 ≤ S.π x := by
      rw [pi_free x fr]
      exact div_nonneg (mul_nonneg (h_nn (E := S.env) T.pos x) (inv_nonneg.2 (G.A0 x fr).le)) n0.le
    have d : 0 < 1 - S.θ C.size (false, x) := by linarith
    unfold dv
    rw [V_new G x fr, old]
    by_cases use : Uses C u (false, x)
    · rw [if_pos use, if_pos use]
      have a : |(if ∃ j ∈ Kc, (u j).1 = x then (1:ℝ) else 0) - S.ρ * S.π x| ≤ 1 + Q := by
        rw [abs_le]; split <;> constructor <;> linarith
      refine a.trans (le_mul_of_one_le_right (by linarith) (by linarith))
    rw [if_neg use, if_neg use, zero_add]
    have Kk : (Kc.card:ℝ) ≤ C.size := by exact_mod_cast (card_le_univ Kc).trans_eq (Fintype.card_fin _)
    have cast : ((S.ρ - Kc.card : ℕ):ℝ) = S.ρ - Kc.card := Nat.cast_sub kρ
    have th : S.θ C.size (false, x) = C.size * S.π x := theta_pi x fr
    have eq : ((S.ρ - Kc.card : ℕ):ℝ) * S.π x / (1 - S.θ C.size (false, x)) - S.ρ * S.π x
        = (S.ρ * S.π x * S.θ C.size (false, x) - Kc.card * S.π x) / (1 - S.θ C.size (false, x)) := by
      rw [cast]
      field_simp
      ring
    rw [eq, abs_div, abs_of_pos d, div_le_iff₀ d]
    have k1 : (Kc.card:ℝ) * S.π x ≤ S.θ C.size (false, x) := th ▸ mul_le_mul_of_nonneg_right Kk p0
    have k0 : 0 ≤ (Kc.card:ℝ) * S.π x := mul_nonneg (Nat.cast_nonneg _) p0
    have a1 := mul_le_mul_of_nonneg_right vQ th0
    have a2 := mul_nonneg v0 th0
    have a3 : |S.ρ * S.π x * S.θ C.size (false, x) - Kc.card * S.π x| ≤ (1 + Q) * S.θ C.size (false, x) := by
      rw [abs_le]; constructor <;> linarith
    have a4 := mul_le_mul_of_nonneg_left th1 (show 0 ≤ 1 + Q by linarith)
    have a5 : (1 + Q) * (2 * τ S C) * (1/2) ≤ (1 + Q) * (2 * τ S C) * (1 - S.θ C.size (false, x)) :=
      mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg (by linarith) (by linarith))
    linarith

/-- the mean change of any factor about which we know enough -/
theorem dv_mean (G : Good5 S C e P r Xc) (Q1 : 1 ≤ Q) (f : Elem × Bool) (F : fine S Q f)
    (kρ : Kc.card ≤ S.ρ) (o : ok Xc S f.1) :
    |ex (S.env.Q C) C.size (dv S C f Kc)| ≤ 600 * Q * e * τ S C + 3 * Q * ω S C P := by
  have T := G.time
  have e0 := T.e0
  have w0 := ω_nn G.toGood4
  obtain ⟨⟨t, x⟩, v⟩ := f
  obtain ⟨vn, v0, vQ⟩ := F
  simp only at vn o
  have fr : free S (t, x) := by
    unfold ok at o
    unfold free
    cases t
    exacts [o, o.1]
  obtain ⟨th0, th1, th2⟩ := θ_le G.step (t, x) fr
  have t0 : 0 ≤ τ S C := th0.trans th1
  have et : 0 ≤ e * τ S C := mul_nonneg e0 t0
  have Q0 : 0 ≤ Q := by linarith
  cases v
  · have v0' : 0 ≤ S.ι (t, x) := v0
    have vQ' : S.ι (t, x) ≤ Q := vQ
    have eq : dv S C ((t, x), false) Kc = fun u => S.ι (t, x) * δ S C (t, x) u := by
      funext u
      show (S.after C u Kc).ι (t, x) - S.ι (t, x) = _
      by_cases i0 : S.ι (t, x) = 0
      · have : (S.after C u Kc).ι (t, x) = 0 := by
          have := change_zero G.step {(t, x)} Kc u (by simpa [term] using i0)
          simpa [change, term, i0] using this
        rw [this, i0]; ring
      rw [(ι_after G.step (t, x) u Kc i0).2]; ring
    rw [eq, ex_mul_left, abs_mul, abs_of_nonneg v0']
    refine (mul_le_mul vQ' (δ_mean G (t, x) o fr) (abs_nonneg _) Q0).trans ?_
    have := mul_le_mul_of_nonneg_right Q1 w0
    have := mul_nonneg Q0 et
    have := mul_nonneg Q0 w0
    linarith
  · have tf : t = false := vn rfl
    subst tf
    have xa : x ∈ S.avN := o
    have nc := G.cher x xa
    have old : S.val ((false, x), true) = S.ρ * S.π x := by rw [val_V, if_neg nc, zero_add]
    rw [old] at v0 vQ
    have n0 : 0 < S.n' := T.pos.n'
    have p0 : 0 ≤ S.π x := by
      rw [pi_free x xa]
      exact div_nonneg (mul_nonneg (h_nn (E := S.env) T.pos x) (inv_nonneg.2 (G.A0 x xa).le)) n0.le
    set t := S.θ C.size (false, x) with ht
    set R : ℝ := ((S.ρ - Kc.card : ℕ):ℝ) * S.π x with hR
    have d : 0 < 1 - t := by linarith
    set cher : (Fin C.size → Num S.env) → ℝ := fun u => if ∃ j ∈ Kc, u j = ⟨x, G.avN x xa⟩ then 1 else 0
      with hcher
    have eq : dv S C ((false, x), true) Kc = fun u =>
        cher u + ((R / (1 - t) - S.ρ * S.π x) + (- (R / (1 - t))) * (if Uses C u (false, x) then 1 else 0)) := by
      funext u
      unfold dv
      rw [V_new G.step x xa, old, ← ht, ← hR]
      have c : (if ∃ j ∈ Kc, (u j).1 = x then (1:ℝ) else 0) = cher u := by
        simp only [hcher]
        refine if_congr (exists_congr fun j => and_congr_right' ?_) rfl rfl
        exact ⟨fun q => Subtype.ext q, fun q => congrArg Subtype.val q⟩
      by_cases use : Uses C u (false, x)
      · rw [if_pos use, if_pos use, c]; ring
      · have z : cher u = 0 := by
          rw [← c]
          refine if_neg ?_
          rintro ⟨j, _, q⟩
          exact use ⟨(j, 0), by simp [item, Env.val, q]⟩
        rw [if_neg use, if_neg use, z]; ring
    have pc := p_nodes G.toGood4 x xa Kc
    unfold Env.Pr at pc
    have h1 := pu_θ G (false, x) o
    rw [← ht] at h1
    rw [eq, ex_add, ex_add, ex_const (isLaw C T.pos _), ex_mul_left]
    have th : t = C.size * S.π x := theta_pi x xa
    have Kk : (Kc.card:ℝ) ≤ C.size := by exact_mod_cast (card_le_univ Kc).trans_eq (Fintype.card_fin _)
    have cast : ((S.ρ - Kc.card : ℕ):ℝ) = S.ρ - Kc.card := Nat.cast_sub kρ
    have split : ex (S.env.Q C) C.size cher + ((R / (1 - t) - S.ρ * S.π x)
          + -(R / (1 - t)) * ex (S.env.Q C) C.size (fun u => if Uses C u (false, x) then 1 else 0))
        = (ex (S.env.Q C) C.size cher - Kc.card * S.π x) + R * ((t - pu S C (false, x)) / (1 - t)) := by
      unfold pu Env.Pr
      rw [hR, cast]
      field_simp
      ring
    rw [split]
    have k1 : (Kc.card:ℝ) * S.π x ≤ τ S C := (mul_le_mul_of_nonneg_right Kk p0).trans (th ▸ th1)
    have R0 : 0 ≤ R := mul_nonneg (Nat.cast_nonneg _) p0
    have RQ : R ≤ Q := by
      refine le_trans (mul_le_mul_of_nonneg_right ?_ p0) vQ
      rw [cast]
      have : (0:ℝ) ≤ Kc.card := Nat.cast_nonneg _
      linarith
    have q : |(t - pu S C (false, x)) / (1 - t)| ≤ 400 * e * τ S C + 2 * ω S C P := by
      rw [abs_div, abs_of_pos d, div_le_iff₀ d, abs_sub_comm]
      have a1 : 200 * e * t ≤ 200 * e * τ S C := mul_le_mul_of_nonneg_left th1 (by linarith)
      have a2 : (400 * e * τ S C + 2 * ω S C P) * (1/2) ≤ (400 * e * τ S C + 2 * ω S C P) * (1 - t) :=
        mul_le_mul_of_nonneg_left (by linarith) (by linarith)
      linarith
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_of_nonneg R0]
    have b1 := mul_le_mul RQ q (abs_nonneg _) Q0
    have b2 : 150 * e * (Kc.card * S.π x) ≤ 150 * e * τ S C := mul_le_mul_of_nonneg_left k1 (by linarith)
    have b3 := mul_le_mul_of_nonneg_right Q1 et
    have b4 := mul_le_mul_of_nonneg_right Q1 w0
    linarith

/-! ## A whole follower test -/

structure Tst.Ok (Φ : Tst) (S : State) (Q : ℝ) : Prop where
  κ : ∀ j ∈ Φ.J, 0 ≤ Φ.κ j
  c8 : ∀ j ∈ Φ.J, (Φ.F j).card ≤ 8
  fine : ∀ j ∈ Φ.J, ∀ f ∈ Φ.F j, fine S Q f
  inj : ∀ j ∈ Φ.J, ∀ f ∈ Φ.F j, ∀ g ∈ Φ.F j, f.1 = g.1 → f = g

/-- the total weight -/
noncomputable def Tst.W (Φ : Tst) : ℝ := ∑ j ∈ Φ.J, Φ.κ j

/-- the weight of the terms with a given element -/
noncomputable def Tst.at (Φ : Tst) (el : Elem) : ℝ := ∑ j ∈ Φ.J.filter (fun j => ∃ f ∈ Φ.F j, f.1 = el), Φ.κ j

/-- the constant by which values are multiplied -/
noncomputable def big (Q : ℝ) : ℝ := (3 * Q + 2) ^ 8

theorem big_nn (Q1 : 1 ≤ Q) : 0 ≤ big Q := by unfold big; positivity

/-- the change of one term, to first order -/
theorem tst_term (G : StepOk S C) (Q1 : 1 ≤ Q) (F : Finset (Elem × Bool)) (c8 : F.card ≤ 8)
    (fi : ∀ f ∈ F, fine S Q f) (kρ : Kc.card ≤ S.ρ) (u : Fin C.size → Num S.env) :
    |∏ f ∈ F, (S.after C u Kc).val f - ∏ f ∈ F, S.val f - ∑ f ∈ F, dv S C f Kc u * ∏ g ∈ F.erase f, S.val g|
      ≤ (∑ f ∈ F, ∑ g ∈ F.erase f, |dv S C f Kc u| * |dv S C g Kc u|) * big Q := by
  have T := G.time
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  have t2 : τ S C ≤ 1/2 := by
    have n0 : 0 < S.n' := T.pos.n'
    have ns := mul_pos n0 G.s0
    unfold τ
    rw [div_le_iff₀ ns]
    linarith [G.small]
  have e1 : ∀ f, (S.after C u Kc).val f = S.val f + dv S C f Kc u := fun f => by unfold dv; ring
  simp only [e1]
  have old : ∀ f ∈ F, |S.val f| ≤ 3 * Q + 2 := fun f h => by
    rw [abs_of_nonneg (fi f h).2.1]; linarith [(fi f h).2.2]
  have new : ∀ f ∈ F, |S.val f + dv S C f Kc u| ≤ 3 * Q + 2 := fun f h => by
    refine (abs_add_le _ _).trans ?_
    rw [abs_of_nonneg (fi f h).2.1]
    have a := dv_abs G Q1 f (fi f h) kρ u
    have i1 : (if Uses C u f.1 then (1:ℝ) else 0) ≤ 1 := by split <;> norm_num
    have := mul_le_mul_of_nonneg_left (show (if Uses C u f.1 then (1:ℝ) else 0) + 2 * τ S C ≤ 2 by linarith)
      (show 0 ≤ 1 + Q by linarith)
    linarith [(fi f h).2.2]
  refine (prod_first F _ _ (by linarith) old new).trans (mul_le_mul_of_nonneg_left ?_ ?_)
  · exact pow_le_pow_right₀ (by linarith) c8
  · exact sum_nonneg fun _ _ => sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _) (abs_nonneg _)

theorem dv_two (G : Good5 S C e P r Xc) (Q1 : 1 ≤ Q) (f g : Elem × Bool) (F : fine S Q f) (F' : fine S Q g)
    (ne : f.1 ≠ g.1) (kρ : Kc.card ≤ S.ρ) :
    ex (S.env.Q C) C.size (fun u => |dv S C f Kc u| * |dv S C g Kc u|) ≤ (1+Q)^2 * ω2 S C P := by
  have T := G.time
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  have bd : ∀ u, |dv S C f Kc u| * |dv S C g Kc u|
      ≤ (1+Q)^2 * ((if Uses C u f.1 ∧ Uses C u g.1 then 1 else 0) + 2 * τ S C * (if Uses C u f.1 then 1 else 0)
        + 2 * τ S C * (if Uses C u g.1 then 1 else 0) + 4 * τ S C ^ 2) := by
    intro u
    have a := dv_abs G.step Q1 f F kρ u
    have b' := dv_abs G.step Q1 g F' kρ u
    refine (mul_le_mul a b' (abs_nonneg _) (le_trans (abs_nonneg _) a)).trans (le_of_eq ?_)
    by_cases x : Uses C u f.1 <;> by_cases y : Uses C u g.1 <;> simp [x, y] <;> ring
  refine (ex_le (isLaw C T.pos _) bd).trans ?_
  rw [ex_mul_left, ex_add, ex_add, ex_add, ex_mul_left, ex_mul_left, ex_const (isLaw C T.pos _)]
  refine mul_le_mul_of_nonneg_left ?_ (sq_nonneg _)
  have both := used_twice T.floor f.1 g.1 ne
  have p1 := (pu_le T f.1).2
  have p2 := (pu_le T g.1).2
  have a1 := mul_le_mul_of_nonneg_left p1 (show 0 ≤ 2 * τ S C by linarith)
  have a2 := mul_le_mul_of_nonneg_left p2 (show 0 ≤ 2 * τ S C by linarith)
  unfold ω2
  unfold Env.Pr at both
  unfold pu Env.Pr at a1 a2
  linarith

/-- **6.1(d)** for a follower test -/
theorem tst_step (G : StepOk S C) (Q1 : 1 ≤ Q) (Φ : Tst) (O : Φ.Ok S Q) (σ : ℝ) (σ0 : 0 ≤ σ)
    (hσ : ∀ el, Φ.at el ≤ σ) (kρ : Kc.card ≤ S.ρ) (u : Fin C.size → Num S.env) :
    |Φ.ev (S.after C u Kc) - Φ.ev S| ≤ big Q * (1 + Q) * (32 * C.size * σ + 16 * τ S C * Φ.W) := by
  have T := G.time
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  have B0 := big_nn Q1
  set U : Finset Elem := (univ.image fun i : Fin C.size × Fin 4 => item C u i).biUnion Option.toFinset with hU
  have memU : ∀ el, Uses C u el → el ∈ U := by
    rintro el ⟨i, h⟩
    exact mem_biUnion.2 ⟨_, mem_image.2 ⟨i, mem_univ _, rfl⟩, by rw [h]; simp⟩
  have Uc : (U.card:ℝ) ≤ 4 * C.size := by
    have : U.card ≤ 4 * C.size := by
      refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 1 fun o _ => ?_).trans ?_)
      · cases o <;> simp
      · rw [smul_eq_mul, mul_one]
        refine card_image_le.trans (le_of_eq ?_)
        rw [card_univ, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin, mul_comm]
    exact_mod_cast this
  have one : ∀ j ∈ Φ.J, |Φ.κ j * ∏ f ∈ Φ.F j, (S.after C u Kc).val f - Φ.κ j * ∏ f ∈ Φ.F j, S.val f|
      ≤ big Q * (1 + Q) * (8 * (Φ.κ j * ∑ el ∈ U, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0)
        + 16 * τ S C * Φ.κ j) := by
    intro j hj
    have κ0 := O.κ j hj
    have c8 := O.c8 j hj
    rw [← mul_sub, abs_mul, abs_of_nonneg κ0]
    have nU : (0:ℝ) ≤ ∑ el ∈ U, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0 :=
      sum_nonneg fun _ _ => by split <;> norm_num
    have gen : ∀ F : Finset (Elem × Bool), (∀ f ∈ F, fine S Q f) →
        |∏ f ∈ F, (S.after C u Kc).val f - ∏ f ∈ F, S.val f|
          ≤ (∑ f ∈ F, |dv S C f Kc u|) * (3 * Q + 2) ^ F.card := by
      intro F
      have Q3 : (1:ℝ) ≤ 3 * Q + 2 := by linarith
      induction F using Finset.induction_on with
      | empty => simp
      | @insert a t at' ih =>
        intro fa
        have IH := ih (fun f h => fa f (mem_insert_of_mem h))
        rw [prod_insert at', prod_insert at', sum_insert at', card_insert_of_notMem at']
        have fa0 := fa a (mem_insert_self _ _)
        have e1 : (S.after C u Kc).val a * ∏ f ∈ t, (S.after C u Kc).val f - S.val a * ∏ f ∈ t, S.val f
            = (S.after C u Kc).val a * (∏ f ∈ t, (S.after C u Kc).val f - ∏ f ∈ t, S.val f)
              + dv S C a Kc u * ∏ f ∈ t, S.val f := by unfold dv; ring
        rw [e1]
        refine (abs_add_le _ _).trans ?_
        rw [abs_mul, abs_mul]
        have new : |(S.after C u Kc).val a| ≤ 3 * Q + 2 := by
          have : (S.after C u Kc).val a = S.val a + dv S C a Kc u := by unfold dv; ring
          rw [this]
          refine (abs_add_le _ _).trans ?_
          rw [abs_of_nonneg fa0.2.1]
          have d := dv_abs G Q1 a fa0 kρ u
          have i1 : (if Uses C u a.1 then (1:ℝ) else 0) ≤ 1 := by split <;> norm_num
          have t2 : τ S C ≤ 1/2 := by
            have n0 : 0 < S.n' := T.pos.n'
            have ns := mul_pos n0 G.s0
            unfold τ
            rw [div_le_iff₀ ns]
            linarith [G.small]
          have := mul_le_mul_of_nonneg_left
            (show (if Uses C u a.1 then (1:ℝ) else 0) + 2 * τ S C ≤ 2 by linarith) (show 0 ≤ 1 + Q by linarith)
          linarith [fa0.2.2]
        have old : |∏ f ∈ t, S.val f| ≤ (3*Q+2) ^ t.card := by
          rw [abs_prod]
          refine (prod_le_prod₀ (fun _ _ => abs_nonneg _) fun f h => ?_).trans (le_of_eq (prod_const _))
          have := fa f (mem_insert_of_mem h)
          rw [abs_of_nonneg this.2.1]; linarith [this.2.2]
        have h1 := mul_le_mul new IH (abs_nonneg _) (by linarith : (0:ℝ) ≤ 3 * Q + 2)
        have h2 := mul_le_mul_of_nonneg_left
          (old.trans (pow_le_pow_right₀ Q3 (Nat.le_add_right t.card 1))) (abs_nonneg (dv S C a Kc u))
        have e2 : (3*Q+2) * ((∑ f ∈ t, |dv S C f Kc u|) * (3*Q+2) ^ t.card)
            = (∑ f ∈ t, |dv S C f Kc u|) * (3*Q+2) ^ (t.card+1) := by ring
        rw [add_mul]
        linarith
    have s1 : ∑ f ∈ Φ.F j, |dv S C f Kc u|
        ≤ (1+Q) * ((∑ el ∈ U, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0) + 16 * τ S C) := by
      have h1 : ∑ f ∈ Φ.F j, |dv S C f Kc u|
          ≤ ∑ f ∈ Φ.F j, (1+Q) * ((if f.1 ∈ U then 1 else 0) + 2 * τ S C) := by
        refine sum_le_sum fun f h => (dv_abs G Q1 f (O.fine j hj f h) kρ u).trans
          (mul_le_mul_of_nonneg_left (add_le_add ?_ le_rfl) (by linarith))
        split
        · next q => rw [if_pos (memU _ q)]
        · split <;> norm_num
      refine h1.trans ?_
      rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul]
      refine mul_le_mul_of_nonneg_left (add_le_add ?_ ?_) (by linarith)
      · rw [← sum_filter, ← sum_filter, sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul, mul_one, mul_one]
        have : ((Φ.F j).filter fun f => f.1 ∈ U).card ≤ (U.filter fun el => ∃ f ∈ Φ.F j, f.1 = el).card := by
          refine card_le_card_of_injOn Prod.fst (fun f hf => ?_) fun f hf g hg q => ?_
          · obtain ⟨a, b'⟩ := mem_filter.1 hf
            exact mem_filter.2 ⟨b', f, a, rfl⟩
          · exact O.inj j hj f (mem_filter.1 hf).1 g (mem_filter.1 hg).1 q
        exact_mod_cast this
      · have : ((Φ.F j).card:ℝ) ≤ 8 := by exact_mod_cast c8
        have := mul_le_mul_of_nonneg_right this (show 0 ≤ 2 * τ S C by linarith)
        linarith
    have pw : (3*Q+2) ^ (Φ.F j).card ≤ big Q := pow_le_pow_right₀ (by linarith) c8
    have h := (gen _ (O.fine j hj)).trans (mul_le_mul s1 pw (by positivity)
      (mul_nonneg (by linarith) (by linarith)))
    refine (mul_le_mul_of_nonneg_left h κ0).trans ?_
    have x : 0 ≤ big Q * (1 + Q) * (Φ.κ j * ∑ el ∈ U, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0) :=
      mul_nonneg (mul_nonneg B0 (by linarith)) (mul_nonneg κ0 nU)
    linarith
  unfold Tst.ev
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum one).trans ?_)
  rw [← mul_sum, sum_add_distrib, ← mul_sum, ← mul_sum]
  have swap : ∑ j ∈ Φ.J, Φ.κ j * (∑ el ∈ U, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0) = ∑ el ∈ U, Φ.at el := by
    unfold Tst.at
    simp only [mul_sum, sum_filter, mul_ite, mul_one, mul_zero]
    rw [sum_comm]
  rw [swap]
  have h1 : ∑ el ∈ U, Φ.at el ≤ U.card * σ := by
    have := sum_le_card_nsmul U _ σ fun el _ => hσ el
    rwa [nsmul_eq_mul] at this
  have h2 := h1.trans (mul_le_mul_of_nonneg_right Uc σ0)
  refine mul_le_mul_of_nonneg_left ?_ (mul_nonneg B0 (by linarith))
  unfold Tst.W
  linarith

theorem pu_gone (G : Good5 S C e P r Xc) (x : ℤ) (nf : x ∉ S.avN) : pu S C (false, x) = 0 := by
  have T := G.time
  refine le_antisymm ?_ (pu_le T _).1
  by_cases xX : x ∈ X S.env.M
  swap
  · have : ∀ u : Fin C.size → Num S.env, ¬ Uses C u (false, x) := by
      intro u h
      obtain ⟨j, _, q⟩ := (uses_num' x u).1 h
      exact xX (q ▸ (u j).2)
    unfold pu Env.Pr
    simp only [this, if_false]
    rw [ex_zero]
  refine (Pr_union T.floor univ (fun (j : Fin C.size) u => u j = (⟨x, xX⟩ : Num S.env)) _ fun u h => ?_).trans ?_
  · obtain ⟨j, _, q⟩ := (uses_num' x u).1 h
    exact ⟨j, mem_univ _, Subtype.ext q⟩
  refine le_of_eq (sum_eq_zero fun j _ => ?_)
  rw [Pr_node T]
  exact not_on_S T.floor j.1 j.2 x (if_neg nf) _ rfl

/-- the mean change of a follower test under the free draw -/
theorem tst_free (G : Good5 S C e P r Xc) (Q1 : 1 ≤ Q) (Φ : Tst) (O : Φ.Ok S Q) (σ : ℝ)
    (hσ : ∀ el, Φ.at el ≤ σ) (kρ : Kc.card ≤ S.ρ) (bads : Finset Elem)
    (hb : ∀ j ∈ Φ.J, ∀ f ∈ Φ.F j, f.1 ∉ bads → f.2 = false → S.val f ≠ 0 → ok Xc S f.1) :
    |ex (S.env.Q C) C.size (fun u => Φ.ev (S.after C u Kc) - Φ.ev S)|
      ≤ big Q * (Φ.W * (8 * (600 * Q * e * τ S C + 3 * Q * ω S C P) + 56 * (1+Q)^2 * ω2 S C P)
        + 8 * bads.card * σ * ((1+Q) * (8 * C.size * S.env.mu P + 2 * τ S C))) := by
  have T := G.time
  have e0 := T.e0
  have w0 := ω_nn G.toGood4
  have m0 : 0 ≤ S.env.mu P := mu_nn T.floor
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  have B0 := big_nn Q1
  have Q0 : 0 ≤ Q := by linarith
  set α := 600 * Q * e * τ S C + 3 * Q * ω S C P with hα
  set γ := (1+Q) * (8 * C.size * S.env.mu P + 2 * τ S C) with hγ
  have α0 : 0 ≤ α := by
    have := mul_nonneg (mul_nonneg Q0 e0) t0
    have := mul_nonneg Q0 w0
    rw [hα]; linarith
  have γ0 : 0 ≤ γ := by
    have : 0 ≤ 8 * (C.size:ℝ) * S.env.mu P := by positivity
    exact mul_nonneg (by linarith) (by linarith)
  have w2 : 0 ≤ (1+Q)^2 * ω2 S C P := by
    have : 0 ≤ ω2 S C P := by unfold ω2; positivity
    positivity
  -- the mean change of each factor
  have crude : ∀ f, fine S Q f → |ex (S.env.Q C) C.size (dv S C f Kc)| ≤ γ := by
    intro f F
    have bd := ex_abs_le T (f := dv S C f Kc)
      (g := fun u => (1+Q) * ((if Uses C u f.1 then 1 else 0) + 2 * τ S C)) fun u => dv_abs G.step Q1 f F kρ u
    refine bd.trans ?_
    rw [ex_mul_left, ex_add, ex_const (isLaw C T.pos _)]
    have := (pu_le T f.1).2
    unfold pu Env.Pr at this
    exact mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  have good : ∀ f, fine S Q f → (f.2 = false → S.val f ≠ 0 → ok Xc S f.1) →
      |ex (S.env.Q C) C.size (dv S C f Kc)| ≤ α := by
    intro f F o
    by_cases k : ok Xc S f.1
    · exact dv_mean G Q1 f F kρ k
    obtain ⟨el, v⟩ := f
    cases v
    · have z : S.val (el, false) = 0 := by
        by_contra q
        exact k (o rfl q)
      have : dv S C (el, false) Kc = fun _ => 0 := by
        funext u
        show (S.after C u Kc).ι el - S.ι el = 0
        have i0 : S.ι el = 0 := z
        have : (S.after C u Kc).ι el = 0 := by
          have := change_zero G.step {el} Kc u (by simpa [term] using i0)
          simpa [change, term, i0] using this
        rw [this, i0, sub_zero]
      rw [this, ex_zero, abs_zero]; exact α0
    · obtain ⟨t, x⟩ := el
      have tf : t = false := F.1 rfl
      subst tf
      have nf : x ∉ S.avN := k
      have := (ex_abs_le T (f := dv S C ((false, x), true) Kc)
        (g := fun u => if Uses C u (false, x) then 1 else 0) fun u => V_gone G.step x nf u)
      have z := pu_gone G x nf
      unfold pu Env.Pr at z
      rw [z] at this
      exact this.trans α0
  set bad : ℕ → Prop := fun j => ∃ el ∈ bads, ∃ f ∈ Φ.F j, f.1 = el with hbad
  have one : ∀ j ∈ Φ.J, |ex (S.env.Q C) C.size (fun u =>
        Φ.κ j * ∏ f ∈ Φ.F j, (S.after C u Kc).val f - Φ.κ j * ∏ f ∈ Φ.F j, S.val f)|
      ≤ big Q * ((8 * α + 56 * (1+Q)^2 * ω2 S C P) * Φ.κ j
        + 8 * γ * (Φ.κ j * ∑ el ∈ bads, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0)) := by
    intro j hj
    have κ0 := O.κ j hj
    have c8 := O.c8 j hj
    have c8R : ((Φ.F j).card:ℝ) ≤ 8 := by exact_mod_cast c8
    have nU : (0:ℝ) ≤ ∑ el ∈ bads, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0 :=
      sum_nonneg fun _ _ => by split <;> norm_num
    set β := α + (if bad j then γ else 0) with hβ
    have mean : ∀ f ∈ Φ.F j, |ex (S.env.Q C) C.size (dv S C f Kc)| ≤ β := by
      intro f h
      have F := O.fine j hj f h
      by_cases bd : bad j
      · rw [hβ, if_pos bd]
        exact (crude f F).trans (le_add_of_nonneg_left α0)
      · rw [hβ, if_neg bd, add_zero]
        exact good f F (hb j hj f h fun q => bd ⟨_, q, f, h, rfl⟩)
    have β0 : 0 ≤ β := by
      rw [hβ]; split <;> linarith
    set R : (Fin C.size → Num S.env) → ℝ := fun u =>
      ∏ f ∈ Φ.F j, (S.after C u Kc).val f - ∏ f ∈ Φ.F j, S.val f
        - ∑ f ∈ Φ.F j, dv S C f Kc u * ∏ g ∈ (Φ.F j).erase f, S.val g with hR
    have eq : (fun u => Φ.κ j * ∏ f ∈ Φ.F j, (S.after C u Kc).val f - Φ.κ j * ∏ f ∈ Φ.F j, S.val f)
        = fun u => Φ.κ j * ((∑ f ∈ Φ.F j, (∏ g ∈ (Φ.F j).erase f, S.val g) * dv S C f Kc u) + R u) := by
      funext u
      have : ∑ f ∈ Φ.F j, (∏ g ∈ (Φ.F j).erase f, S.val g) * dv S C f Kc u
          = ∑ f ∈ Φ.F j, dv S C f Kc u * ∏ g ∈ (Φ.F j).erase f, S.val g :=
        sum_congr rfl fun _ _ => mul_comm _ _
      rw [this, hR]
      ring
    rw [eq, ex_mul_left, abs_mul, abs_of_nonneg κ0, ex_add, ex_sum]
    have first : |∑ f ∈ Φ.F j, ex (S.env.Q C) C.size
          (fun u => (∏ g ∈ (Φ.F j).erase f, S.val g) * dv S C f Kc u)| ≤ big Q * (8 * β) := by
      have each : ∀ f ∈ Φ.F j, |ex (S.env.Q C) C.size
          (fun u => (∏ g ∈ (Φ.F j).erase f, S.val g) * dv S C f Kc u)| ≤ big Q * β := by
        intro f h
        rw [ex_mul_left, abs_mul]
        refine mul_le_mul ?_ (mean f h) (abs_nonneg _) B0
        rw [abs_prod]
        refine (prod_le_prod₀ (g := fun _ => 3 * Q + 2) (fun _ _ => abs_nonneg _) fun g hg => ?_).trans ?_
        · have F := O.fine j hj g (mem_of_mem_erase hg)
          rw [abs_of_nonneg F.2.1]; linarith [F.2.2]
        · rw [prod_const]
          exact pow_le_pow_right₀ (by linarith) ((card_erase_le).trans c8)
      refine (abs_sum_le_sum_abs _ _).trans ((sum_le_card_nsmul _ _ _ each).trans ?_)
      rw [nsmul_eq_mul]
      have := mul_le_mul_of_nonneg_right c8R (mul_nonneg B0 β0)
      linarith
    have second : |ex (S.env.Q C) C.size R| ≤ big Q * (56 * (1+Q)^2 * ω2 S C P) := by
      have Rb : ∀ u, |R u| ≤ (∑ f ∈ Φ.F j, ∑ g ∈ (Φ.F j).erase f, |dv S C f Kc u| * |dv S C g Kc u|) * big Q :=
        fun u => tst_term G.step Q1 (Φ.F j) c8 (O.fine j hj) kρ u
      refine (ex_abs_le T Rb).trans ?_
      have : (fun u => (∑ f ∈ Φ.F j, ∑ g ∈ (Φ.F j).erase f, |dv S C f Kc u| * |dv S C g Kc u|) * big Q)
          = fun u => big Q * ∑ f ∈ Φ.F j, ∑ g ∈ (Φ.F j).erase f, |dv S C f Kc u| * |dv S C g Kc u| := by
        funext u; ring
      rw [this, ex_mul_left, ex_sum]
      refine mul_le_mul_of_nonneg_left ?_ B0
      have inner : ∀ f ∈ Φ.F j, ex (S.env.Q C) C.size
          (fun u => ∑ g ∈ (Φ.F j).erase f, |dv S C f Kc u| * |dv S C g Kc u|) ≤ 7 * ((1+Q)^2 * ω2 S C P) := by
        intro f h
        rw [ex_sum]
        refine (sum_le_card_nsmul _ _ ((1+Q)^2 * ω2 S C P) fun g hg => ?_).trans ?_
        · have hg' := mem_of_mem_erase hg
          exact dv_two G Q1 f g (O.fine j hj f h) (O.fine j hj g hg')
            (fun q => ne_of_mem_erase hg (O.inj j hj f h g hg' q).symm) kρ
        · rw [nsmul_eq_mul]
          have : ((Φ.F j).erase f).card ≤ 7 := by rw [card_erase_of_mem h]; omega
          exact mul_le_mul_of_nonneg_right (by exact_mod_cast this) w2
      have h1 := sum_le_card_nsmul _ _ _ inner
      rw [nsmul_eq_mul] at h1
      have := h1.trans (mul_le_mul_of_nonneg_right c8R (by linarith : 0 ≤ 7 * ((1+Q)^2 * ω2 S C P)))
      linarith
    refine (mul_le_mul_of_nonneg_left ((abs_add_le _ _).trans (add_le_add first second)) κ0).trans ?_
    have ind : (if bad j then γ else 0) ≤ γ * ∑ el ∈ bads, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0 := by
      split
      · next bd =>
        obtain ⟨el, a, q⟩ := bd
        refine le_mul_of_one_le_right γ0 (le_trans (by rw [if_pos q]) (single_le_sum
          (f := fun el => if ∃ f ∈ Φ.F j, f.1 = el then (1:ℝ) else 0)
          (fun _ _ => by split <;> norm_num) a))
      · exact mul_nonneg γ0 nU
    have := mul_le_mul_of_nonneg_left ind (show 0 ≤ 8 * (big Q * Φ.κ j) from
      mul_nonneg (by norm_num) (mul_nonneg B0 κ0))
    rw [hβ]
    linarith
  have eq : ex (S.env.Q C) C.size (fun u => Φ.ev (S.after C u Kc) - Φ.ev S)
      = ∑ j ∈ Φ.J, ex (S.env.Q C) C.size (fun u =>
          Φ.κ j * ∏ f ∈ Φ.F j, (S.after C u Kc).val f - Φ.κ j * ∏ f ∈ Φ.F j, S.val f) := by
    rw [← ex_sum]
    congr 1
    funext u
    unfold Tst.ev
    rw [← sum_sub_distrib]
  rw [eq]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum one).trans ?_)
  rw [← mul_sum, sum_add_distrib, ← mul_sum, ← mul_sum]
  have swap : ∑ j ∈ Φ.J, Φ.κ j * (∑ el ∈ bads, if ∃ f ∈ Φ.F j, f.1 = el then 1 else 0)
      = ∑ el ∈ bads, Φ.at el := by
    unfold Tst.at
    simp only [mul_sum, sum_filter, mul_ite, mul_one, mul_zero]
    rw [sum_comm]
  rw [swap]
  have h1 : ∑ el ∈ bads, Φ.at el ≤ bads.card * σ := by
    have := sum_le_card_nsmul bads _ σ fun el _ => hσ el
    rwa [nsmul_eq_mul] at this
  have h2 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ 8 * γ by linarith)
  refine mul_le_mul_of_nonneg_left ?_ B0
  unfold Tst.W
  linarith

/-! ## Conditioning on no collision -/

/-- the mean of `f` over the outcomes without a collision -/
noncomputable def cond (S : State) (C : Piece) [Nonempty (Env.Num S.env)] (f : (Fin C.size → Num S.env) → ℝ) : ℝ :=
  ex (S.env.Q C) C.size (fun u => if Good6 C u then f u else 0) / S.env.Pr C (fun u => Good6 C u)

theorem cond_near (T : S.env.Time C e P r) (f : (Fin C.size → Num S.env) → ℝ) (D : ℝ)
    (hf : ∀ u, |f u| ≤ D) (p : ℝ) (hp : S.env.Pr C (fun u => ¬ Good6 C u) ≤ p) (p2 : p ≤ 1/2) :
    |cond S C f - ex (S.env.Q C) C.size f| ≤ 4 * p * D := by
  set q := S.env.Pr C (fun u => ¬ Good6 C u) with hq
  have q0 : 0 ≤ q := ex_nonneg (isLaw C T.pos _) fun _ => by split <;> norm_num
  have D0 : 0 ≤ D := le_trans (abs_nonneg _) (hf fun _ => Classical.arbitrary _)
  have G1 : S.env.Pr C (fun u => Good6 C u) = 1 - q := by
    have : S.env.Pr C (fun u => Good6 C u) + q = 1 := by
      rw [hq]
      unfold Env.Pr
      rw [← ex_add]
      conv_rhs => rw [← ex_const (isLaw C T.pos C.size) (1:ℝ)]
      congr 1
      funext u
      by_cases g : Good6 C u <;> simp [g]
    linarith
  set x := ex (S.env.Q C) C.size (fun u => if Good6 C u then 0 else f u) with hx
  set E := ex (S.env.Q C) C.size f with hE
  have split : ex (S.env.Q C) C.size (fun u => if Good6 C u then f u else 0) = E - x := by
    have : ex (S.env.Q C) C.size (fun u => if Good6 C u then f u else 0) + x = E := by
      rw [hx, hE, ← ex_add]
      congr 1
      funext u
      split <;> simp
    linarith
  have xb : |x| ≤ q * D := by
    have := ex_abs_le T (f := fun u => if Good6 C u then 0 else f u)
      (g := fun u => D * if ¬ Good6 C u then 1 else 0) fun u => by
        by_cases g : Good6 C u
        · simp [g]
        · simpa [g] using hf u
    rw [ex_mul_left] at this
    rw [mul_comm]
    exact this
  have Eb : |E| ≤ D := by
    have := ex_abs_le T (f := f) (g := fun _ => D) hf
    rwa [ex_const (isLaw C T.pos _)] at this
  have d : 0 < 1 - q := by linarith
  unfold cond
  rw [split, G1]
  have e1 : (E - x) / (1 - q) - E = (q * E - x) / (1 - q) := by
    have := d.ne'
    field_simp
    ring
  rw [e1, abs_div, abs_of_pos d, div_le_iff₀ d]
  have a : |q * E - x| ≤ 2 * q * D := by
    refine (abs_sub _ _).trans ?_
    rw [abs_mul, abs_of_nonneg q0]
    have := mul_le_mul_of_nonneg_left Eb q0
    linarith
  have h1 := mul_le_mul_of_nonneg_right hp D0
  have h2 := mul_le_mul_of_nonneg_left (show 1/2 ≤ 1 - q by linarith) (show 0 ≤ 4 * p * D by
    have : 0 ≤ p := q0.trans hp
    positivity)
  linarith

end TwoStars
