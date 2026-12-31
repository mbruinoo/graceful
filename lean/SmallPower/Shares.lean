import Mathlib
import SmallPower.Step

/-!
# The shares exist, and the amounts of the sets just treated
-/

open Finset Matrix

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-! ## Linearity -/

theorem Pm_lin (st : St W) (i : ℕ) (σ : Bool) (j : ℕ) (α : ℕ → ℝ) :
    Pm X st i σ j (lin X i α) = ∑ k ∈ range (X.d i), α k * Pm X st i σ j (fun w => X.u w k) := by
  unfold Pm lin
  rw [sum_comm]
  exact sum_congr rfl fun k _ => by rw [mul_sum]

theorem pie_lin (S : St W) (ℓ i : ℕ) (α : ℕ → ℝ) (u : ℝ) :
    pie X S ℓ i (lin X i α) u = ∑ k ∈ range (X.d i), α k * pie X S ℓ i (fun w => X.u w k) u := by
  unfold pie lin
  have : ∀ k ∈ range (X.d i), α k * ((∑ w ∈ X.F i, X.u w k * ∑ a ∈ range (S.J (X.cls w)),
        betaP X S w a * ov S ℓ (X.cls w) a u / Len S ℓ (X.cls w) a) / 2)
      = (∑ w ∈ X.F i, α k * X.u w k * ∑ a ∈ range (S.J (X.cls w)),
        betaP X S w a * ov S ℓ (X.cls w) a u / Len S ℓ (X.cls w) a) / 2 := by
    intro k _
    rw [mul_div_assoc', mul_sum]
    exact congrArg (· / 2) (sum_congr rfl fun w _ => by ring)
  rw [sum_congr rfl this, ← sum_div, sum_comm]
  exact congrArg (· / 2) (sum_congr rfl fun w _ => by rw [sum_mul])

theorem sum_lin (s : Finset W) (i : ℕ) (g : W → ℝ) (α : ℕ → ℝ) :
    ∑ w ∈ s, g w * lin X i α w = ∑ k ∈ range (X.d i), α k * ∑ w ∈ s, g w * X.u w k := by
  unfold lin
  have : ∀ w ∈ s, g w * ∑ k ∈ range (X.d i), α k * X.u w k
      = ∑ k ∈ range (X.d i), α k * (g w * X.u w k) := fun w _ => by
    rw [mul_sum]; exact sum_congr rfl fun k _ => by ring
  rw [sum_congr rfl this, sum_comm]
  exact sum_congr rfl fun k _ => by rw [mul_sum]

/-- what `n` linear errors add up to -/
theorem abs_comb {n : ℕ} (α x y : ℕ → ℝ) (e : ℝ) (h : ∀ k < n, |x k - y k| ≤ e) :
    |∑ k ∈ range n, α k * x k - ∑ k ∈ range n, α k * y k| ≤ (∑ k ∈ range n, |α k|) * e := by
  rw [← sum_sub_distrib, sum_mul]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun k hk => ?_)
  rw [← mul_sub, abs_mul]
  exact mul_le_mul_of_nonneg_left (h k (mem_range.1 hk)) (abs_nonneg _)

/-! ## A matrix near a multiple of the identity -/

theorem near_identity {d : ℕ} (G : Matrix (Fin d) (Fin d) ℝ) (g e : ℝ) (g0 : 0 < g) (e0 : 0 ≤ e)
    (near : ∀ k l, |G k l - if k = l then g else 0| ≤ e) (small : d * e ≤ g / 2) (w : Fin d → ℝ)
    (hw : ∀ k, |w k| ≤ e) (v : Fin d → ℝ) (V : ℝ) (V0 : 0 ≤ V) (hv : ∑ k, v k ^ 2 ≤ V ^ 2) :
    G *ᵥ (G⁻¹ *ᵥ w) = w ∧ |v ⬝ᵥ (G⁻¹ *ᵥ w)| ≤ V * (2 * Real.sqrt d * e / g) := by
  have quad : ∀ z : Fin d → ℝ, g / 2 * ∑ k, z k ^ 2 ≤ z ⬝ᵥ (G *ᵥ z) := by
    intro z
    have split : z ⬝ᵥ (G *ᵥ z) = g * ∑ k, z k ^ 2
        + ∑ k, ∑ l, z k * (G k l - if k = l then g else 0) * z l := by
      unfold dotProduct mulVec dotProduct
      rw [mul_sum, ← sum_add_distrib]
      refine sum_congr rfl fun k _ => ?_
      have : ∑ l, z k * (G k l - if k = l then g else 0) * z l
          = z k * ∑ l, G k l * z l - g * z k ^ 2 := by
        have : ∀ l, z k * (G k l - if k = l then g else 0) * z l
            = z k * (G k l * z l) - (if k = l then g * z k * z l else 0) := by
          intro l; split <;> ring
        rw [sum_congr rfl fun l _ => this l, sum_sub_distrib, ← mul_sum, sum_ite_eq univ k, if_pos (mem_univ _)]
        ring
      rw [this]; ring
    have low : -(e * (∑ k, |z k|) ^ 2) ≤ ∑ k, ∑ l, z k * (G k l - if k = l then g else 0) * z l := by
      rw [sq, sum_mul_sum, mul_sum, ← sum_neg_distrib]
      refine sum_le_sum fun k _ => ?_
      rw [mul_sum, ← sum_neg_distrib]
      refine sum_le_sum fun l _ => ?_
      refine neg_le_of_abs_le ?_
      rw [abs_mul, abs_mul]
      calc |z k| * |G k l - if k = l then g else 0| * |z l| ≤ |z k| * e * |z l| :=
            mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (near k l) (abs_nonneg _)) (abs_nonneg _)
        _ = e * (|z k| * |z l|) := by ring
    have cs := sq_sum_le_card_mul_sum_sq (s := univ) (f := fun k => |z k|)
    simp only [sq_abs, card_univ, Fintype.card_fin] at cs
    have s0 : 0 ≤ ∑ k, z k ^ 2 := sum_nonneg fun _ _ => sq_nonneg _
    have : e * (∑ k, |z k|) ^ 2 ≤ g / 2 * ∑ k, z k ^ 2 :=
      calc e * (∑ k, |z k|) ^ 2 ≤ e * (d * ∑ k, z k ^ 2) := mul_le_mul_of_nonneg_left cs e0
        _ = (d * e) * ∑ k, z k ^ 2 := by ring
        _ ≤ g / 2 * ∑ k, z k ^ 2 := mul_le_mul_of_nonneg_right small s0
    rw [split]
    linarith
  have det : G.det ≠ 0 := by
    intro c
    obtain ⟨z, z0, hz⟩ := exists_mulVec_eq_zero_iff.2 c
    have := quad z
    rw [hz, dotProduct_zero] at this
    have s0 : 0 ≤ ∑ k, z k ^ 2 := sum_nonneg fun _ _ => sq_nonneg _
    have s1 : ∑ k, z k ^ 2 = 0 := by
      refine le_antisymm ?_ s0
      by_contra c
      have := mul_pos (half_pos g0) (not_le.1 c)
      linarith
    refine z0 (funext fun k => ?_)
    have := (sum_eq_zero_iff_of_nonneg fun _ _ => sq_nonneg _).1 s1 k (mem_univ _)
    simpa using this
  have inv : G *ᵥ (G⁻¹ *ᵥ w) = w := by
    rw [mulVec_mulVec, mul_nonsing_inv _ (isUnit_iff_ne_zero.2 det), one_mulVec]
  refine ⟨inv, ?_⟩
  set z := G⁻¹ *ᵥ w with hz
  have q := quad z
  rw [inv] at q
  set s := ∑ k, z k ^ 2 with hs
  have s0 : 0 ≤ s := sum_nonneg fun _ _ => sq_nonneg _
  have zw : z ⬝ᵥ w ≤ e * (Real.sqrt d * Real.sqrt s) := by
    have h1 : z ⬝ᵥ w ≤ e * ∑ k, |z k| := by
      unfold dotProduct
      rw [mul_sum]
      refine sum_le_sum fun k _ => ?_
      refine (le_abs_self _).trans ?_
      rw [abs_mul, mul_comm e]
      exact mul_le_mul_of_nonneg_left (hw k) (abs_nonneg _)
    have cs := sq_sum_le_card_mul_sum_sq (s := univ) (f := fun k => |z k|)
    simp only [sq_abs, card_univ, Fintype.card_fin] at cs
    have h2 : ∑ k, |z k| ≤ Real.sqrt d * Real.sqrt s := by
      rw [← Real.sqrt_mul (Nat.cast_nonneg d)]
      exact Real.le_sqrt_of_sq_le cs
    exact h1.trans (mul_le_mul_of_nonneg_left h2 e0)
  have zlen : Real.sqrt s ≤ 2 * Real.sqrt d * e / g := by
    rcases eq_or_lt_of_le (Real.sqrt_nonneg s) with c | c
    · rw [← c]; positivity
    · have : g / 2 * Real.sqrt s ≤ e * Real.sqrt d := by
        have h3 : g / 2 * Real.sqrt s * Real.sqrt s ≤ e * Real.sqrt d * Real.sqrt s := by
          rw [mul_assoc, Real.mul_self_sqrt s0]
          exact q.trans (zw.trans_eq (by ring))
        exact le_of_mul_le_mul_right h3 c
      rw [le_div_iff₀ g0]
      linarith
  have cs := sum_mul_sq_le_sq_mul_sq univ v z
  have h4 : (v ⬝ᵥ z) ^ 2 ≤ (V * Real.sqrt s) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt s0]
    exact cs.trans (mul_le_mul_of_nonneg_right hv s0)
  have := abs_le_of_sq_le_sq' h4 (mul_nonneg V0 (Real.sqrt_nonneg _))
  exact (abs_le.2 this).trans (mul_le_mul_of_nonneg_left zlen V0)

/-! ## The state after the step -/

/-- the drafts chosen at step `k + 1` -/
noncomputable def chosen (X : Data W) (P : Par) (k : ℕ) : W → Opt :=
  Classical.epsilon (Good X (run X P k) P.S P.L P.N P.A (k + 1))

/-- everything about the drafts of the family being treated -/
structure Drafted (X : Data W) (P : Par) (r k : ℕ) : Prop where
  J : (run X P (k + 1)).J = (cut X P (k + 1)).J
  up : (run X P (k + 1)).up = (cut X P (k + 1)).up
  dint : ∀ w ∈ X.F (k + 1), (run X P (k + 1)).dint w < (cut X P (k + 1)).J (k + 1)
  /-- (5): the sums of the coordinates before a moment -/
  five : ∀ σ : Bool, ∀ b ≤ (cut X P (k + 1)).J (k + 1), ∀ α : ℕ → ℝ,
    |Pm X (run X P (k + 1)) (k + 1) σ b (lin X (k + 1) α)
        - pie X (cut X P (k + 1)) (k + 1) (k + 1) (lin X (k + 1) α)
          (Start (cut X P (k + 1)) (k + 1) (k + 1) b)|
      ≤ (∑ n ∈ range (X.d (k + 1)), |α n|) * E1 X P r
  /-- the same for products of two coordinates -/
  fiveuu : ∀ σ : Bool, ∀ b ≤ (cut X P (k + 1)).J (k + 1), ∀ n < X.d (k + 1), ∀ l < X.d (k + 1),
    |Pm X (run X P (k + 1)) (k + 1) σ b (fun w => X.u w n * X.u w l)
        - pie X (cut X P (k + 1)) (k + 1) (k + 1) (fun w => X.u w n * X.u w l)
          (Start (cut X P (k + 1)) (k + 1) (k + 1) b)| ≤ E1 X P r

theorem chooseErr_mono (N A : ℕ) {d d' : ℕ} (h : d ≤ d') : chooseErr N A d ≤ chooseErr N A d' := by
  unfold chooseErr
  have : (d:ℝ) ≤ d' := by exact_mod_cast h
  have d0 : (0:ℝ) ≤ d := Nat.cast_nonneg _
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  nlinarith

theorem Pm_scale (st : St W) (i : ℕ) (σ : Bool) (j : ℕ) (c : ℝ) (f : W → ℝ) :
    Pm X st i σ j (fun w => c * f w) = c * Pm X st i σ j f := by
  unfold Pm; rw [mul_sum]

theorem pie_scale (S : St W) (ℓ i : ℕ) (c : ℝ) (f : W → ℝ) (u : ℝ) :
    pie X S ℓ i (fun w => c * f w) u = c * pie X S ℓ i f u := by
  unfold pie
  rw [← mul_div_assoc, mul_sum]
  exact congrArg (· / 2) (sum_congr rfl fun w _ => by ring)

theorem drafted_ok {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) : Drafted X P r k := by
  set i := k + 1 with hi
  have i1 : 1 ≤ i := by omega
  have imi : i ≤ X.mi := km
  have im : i ≤ X.m := le_trans imi X.mi_le
  have C := cutOK H I km
  have K := parOK H I km
  have G : Good X (run X P k) P.S P.L P.N P.A i (chosen X P k) :=
    Classical.epsilon_spec (exists_good H i1 im K)
  set ch := chosen X P k with hch
  set S := cut X P (k + 1) with hS
  set after := run X P (k + 1) with hafter
  have sig : ∀ w ∈ X.F i, after.sig w = (ch w).1 := fun w hw => if_pos (mem_filter.1 hw).2
  have dint : ∀ w ∈ X.F i, after.dint w = locate S i (pos X (run X P k) (i - 1) P.N w (ch w).2.1 (ch w).2.2) :=
    fun w hw => if_pos (mem_filter.1 hw).2
  have bk : ∀ w ∈ X.F i, ∀ a, betaP X S w a = betaP X (run X P k) w a := fun w hw a =>
    betaP_keep (le_of_eq (mem_filter.1 hw).2) S (fun v hv a => beta_cut v hv a) a
  have start : ∀ j < i, ∀ a, Start S i j a = Start (run X P k) (i - 1) j a
      ∧ Len S i j a = Len (run X P k) (i - 1) j a := fun j hj a =>
    ⟨C.start j (by omega) a, C.len j (by omega) a⟩
  have AN : ∀ j < i, S.J j = (run X P k).J j := fun j hj => C.J j (by omega)
  have len0 : ∀ a < S.J i, 0 < Len S i i a := fun a ha => by rw [len_top _ _ _ ha]; exact C.c0 a ha
  have S0 : (0:ℝ) < P.S := by linarith [H.S1]
  have L0 := Lpos H
  -- the two sorts of coordinates have the same expectation for both orientations
  have hex : ∀ χ : W → ℝ, Test X i χ → ∀ σ : Bool, ∀ j < i, ∀ a,
      ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), χ w * kid X (run X P k) w σ a
        = (∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X S w a * χ w) / 2 := by
    intro χ hχ σ j hj a
    set cl := (X.F i).filter (fun w => X.cls w = j) with hcl
    have kb : ∀ w ∈ cl, betaP X S w a = betaP X (run X P k) w a := fun w hw => bk w (mem_filter.1 hw).1 a
    rcases Nat.eq_zero_or_pos j with j0 | j1
    · rw [sum_div]
      refine sum_congr rfl fun w hw => ?_
      have e := (mem_filter.1 hw).2
      have none : X.p w = none := by
        cases e' : X.p w with
        | none => rfl
        | some v =>
          rw [cls_some e'] at e
          have := (X.fam_pos v).1
          omega
      rw [kb w hw, betaP_none _ none]
      simp only [kid, none]
      split <;> ring
    have jk : j ≤ k := by omega
    have F := I.fam j j1 jk
    have par : ∀ w ∈ cl, ∃ v, X.p w = some v ∧ v ∈ X.F j := by
      intro w hw
      have e := (mem_filter.1 hw).2
      cases e' : X.p w with
      | none => rw [cls_none e'] at e; omega
      | some v =>
        rw [cls_some e'] at e
        exact ⟨v, rfl, mem_filter.2 ⟨mem_univ _, e⟩⟩
    have Jj : (run X P k).J j = (run X P j).J j := ((run_keep X P jk).1 j le_rfl).1
    by_cases last : a + 1 = (run X P k).J j
    · rw [sum_div]
      refine sum_congr rfl fun w hw => ?_
      obtain ⟨v, e, vF⟩ := par w hw
      have fv : X.fam v = j := (mem_filter.1 vF).2
      rw [kb w hw, betaP_some _ e]
      simp only [kid, e, fv, if_pos last]
      ring
    by_cases out : (run X P k).J j ≤ a
    · have z : ∀ w ∈ cl, betaP X (run X P k) w a = 0 ∧ kid X (run X P k) w σ a = 0 := by
        intro w hw
        obtain ⟨v, e, vF⟩ := par w hw
        have fv : X.fam v = j := (mem_filter.1 vF).2
        have b0 : beta X (run X P k) v a = 0 := by
          refine beta_zero _ v a ?_ (by rw [fv]; exact out)
          exact (K.ok w (mem_filter.1 hw).1 v e).2.2.1
        refine ⟨by rw [betaP_some _ e, b0], ?_⟩
        simp only [kid, e, b0, fv, if_neg last]
        split <;> rfl
      rw [sum_eq_zero fun w hw => by rw [(z w hw).2, mul_zero],
        sum_eq_zero fun w hw => by rw [kb w hw, (z w hw).1, zero_mul], zero_div]
    have inner : a + 1 < (run X P j).J j := by omega
    obtain ⟨α, hα⟩ := H.childLin i j j1 hj im χ hχ
    have regroup : ∀ g : W → ℝ, ∑ v ∈ X.F j, g v * child X i χ v
        = ∑ w ∈ cl, (match X.p w with | none => 0 | some v => g v) * χ w := by
      intro g
      have maps : ∀ w ∈ cl, X.p w ∈ (X.F j).image some := by
        intro w hw
        obtain ⟨v, e, vF⟩ := par w hw
        rw [e]; exact mem_image_of_mem _ vF
      rw [← sum_fiberwise_of_maps_to maps, sum_image (fun a _ b _ e => Option.some_injective _ e)]
      refine sum_congr rfl fun v hv => ?_
      unfold child
      rw [mul_sum]
      have fv := (mem_filter.1 hv).2
      refine sum_congr ?_ fun w hw => ?_
      · ext w
        simp only [hcl, mem_filter, mem_univ, true_and]
        constructor
        · rintro ⟨e, f⟩
          exact ⟨⟨mem_filter.2 ⟨mem_univ _, f⟩, by rw [cls_some e]; exact fv⟩, e⟩
        · rintro ⟨⟨f, _⟩, e⟩
          exact ⟨e, (mem_filter.1 f).2⟩
      · rw [(mem_filter.1 hw).2]
    have ex := F.exact a inner α σ
    have l1 : ∑ v ∈ (X.F j).filter (fun v => (run X P j).sig v = σ), beta X (run X P j) v a * lin X j α v
        = ∑ v ∈ X.F j, (if (run X P k).sig v = σ then beta X (run X P k) v a else 0) * child X i χ v := by
      rw [sum_filter]
      refine sum_congr rfl fun v hv => ?_
      have fv : X.fam v ≤ j := le_of_eq (mem_filter.1 hv).2
      rw [(grp_keep (X := X) (P := P) jk v fv).2.2.2, beta_keep X P jk v fv, hα v hv]
      split <;> simp [lin]
    have l2 : ∑ v ∈ X.F j, beta X (run X P j) v a * lin X j α v
        = ∑ v ∈ X.F j, beta X (run X P k) v a * child X i χ v := by
      refine sum_congr rfl fun v hv => ?_
      rw [beta_keep X P jk v (le_of_eq (mem_filter.1 hv).2), hα v hv]
      rfl
    rw [l1, l2, regroup, regroup] at ex
    have r1 : ∑ w ∈ cl, χ w * kid X (run X P k) w σ a
        = ∑ w ∈ cl, (match X.p w with
            | none => 0
            | some v => if (run X P k).sig v = σ then beta X (run X P k) v a else 0) * χ w := by
      refine sum_congr rfl fun w hw => ?_
      obtain ⟨v, e, vF⟩ := par w hw
      have fv : X.fam v = j := (mem_filter.1 vF).2
      simp only [kid, e, fv, if_neg last]
      rw [mul_comm]
      by_cases s : σ = (run X P k).sig v
      · rw [if_pos s, if_pos s.symm]
      · rw [if_neg s, if_neg (Ne.symm s)]
    have r2 : ∑ w ∈ cl, betaP X S w a * χ w
        = ∑ w ∈ cl, (match X.p w with | none => 0 | some v => beta X (run X P k) v a) * χ w := by
      refine sum_congr rfl fun w hw => ?_
      obtain ⟨v, e, _⟩ := par w hw
      rw [kb w hw, betaP_some _ e]
      simp only [e]
    rw [r1, r2]
    exact ex
  have one : ∀ (c : Coord (X.d i)) (κ : ℝ) (χ : W → ℝ), Test X i χ → (∀ w, chi X P.S P.L (X.d i) w c = κ * χ w) →
      ∀ σ : Bool, ∀ b ≤ S.J i,
      |κ * (Pm X after i σ b χ - pie X S i i χ (Start S i i b))| ≤ 2 * i * chooseErr P.N P.A (X.d i) + 1 := by
    intro c κ χ hχ hc σ b hb
    have ex : ∀ j < i, ∀ a, ∑ w ∈ (X.F i).filter (fun w => X.cls w = j),
          chi X P.S P.L (X.d i) w c * kid X (run X P k) w σ a
        = (∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X S w a * chi X P.S P.L (X.d i) w c) / 2 := by
      intro j hj a
      have h1 := hex χ hχ σ j hj a
      have e1 : ∀ w ∈ (X.F i).filter (fun w => X.cls w = j),
          chi X P.S P.L (X.d i) w c * kid X (run X P k) w σ a = κ * (χ w * kid X (run X P k) w σ a) :=
        fun w _ => by rw [hc]; ring
      have e2 : ∀ w ∈ (X.F i).filter (fun w => X.cls w = j),
          betaP X S w a * chi X P.S P.L (X.d i) w c = κ * (betaP X S w a * χ w) := fun w _ => by rw [hc]; ring
      rw [sum_congr rfl e1, sum_congr rfl e2, ← mul_sum, ← mul_sum, h1, mul_div_assoc]
    have := drafted H i1 im (run X P k) S K ch G C.lev C.c0 AN bk start after sig dint c σ ex b hb
    have e : (fun w => chi X P.S P.L (X.d i) w c) = fun w => κ * χ w := funext hc
    rw [e, Pm_scale, pie_scale, ← mul_sub] at this
    exact this
  have bnd : ∀ d ≤ r, 2 * (i:ℝ) * chooseErr P.N P.A d + 1 ≤ 2 * X.m * chooseErr P.N P.A r + 1 := by
    intro d hd
    have a := chooseErr_mono P.N P.A hd
    have b : (i:ℝ) ≤ X.m := by exact_mod_cast im
    have c := chooseErr_nonneg P.N P.A d
    have : (0:ℝ) ≤ i := Nat.cast_nonneg _
    have := mul_le_mul b a c (Nat.cast_nonneg _)
    linarith
  have dr := H.dr i i1 im
  have err0 : 0 ≤ 2 * (X.m:ℝ) * chooseErr P.N P.A r + 1 := by
    have := chooseErr_nonneg P.N P.A r
    positivity
  have coord : ∀ n < X.d i, ∀ σ : Bool, ∀ b ≤ S.J i,
      |Pm X after i σ b (fun w => X.u w n) - pie X S i i (fun w => X.u w n) (Start S i i b)| ≤ E1 X P r := by
    intro n hn σ b hb
    have sq : 0 < Real.sqrt P.L := Real.sqrt_pos.2 L0
    have := one (.inl ⟨n, hn⟩) (Real.sqrt P.L)⁻¹ _ (Test.u n hn) (fun w => by
      simp only [chi]; rw [div_eq_inv_mul]) σ b hb
    rw [abs_mul, abs_inv, abs_of_pos sq, inv_mul_le_iff₀ sq] at this
    refine this.trans ?_
    have sL : Real.sqrt P.L ≤ P.L := by
      rw [Real.sqrt_le_left L0.le]; nlinarith [H.L1]
    unfold E1
    rw [mul_comm]
    exact mul_le_mul (bnd _ dr) sL sq.le err0
  refine ⟨rfl, rfl, fun w hw => ?_, fun σ b hb α => ?_, fun σ b hb n hn l hl => ?_⟩
  · -- every draft lies before the end
    have Gk := G.2.2.1 w hw
    have oa := kid_lt K hw _ _ Gk
    have oq := G.2.1 w hw
    have cl : X.cls w < i := by
      have := X.cls_lt w
      rwa [(mem_filter.1 hw).2] at this
    set j := X.cls w with hj
    set a := (ch w).2.1
    set q := (ch w).2.2
    have Jj : S.J j = (run X P k).J j := AN j cl
    have N0 := H.N0
    have Nr : (0:ℝ) < P.N := by exact_mod_cast N0
    have c0' : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
    have lj : 0 < Len S i j a := by
      obtain ⟨b, hb, e⟩ := C.lev.anc_surj i le_rfl j cl.le a (by rw [Jj]; exact oa)
      exact sum_pos (fun x hx => C.c0 x (mem_range.1 (mem_filter.1 hx).1))
        ⟨b, mem_filter.2 ⟨mem_range.2 hb, e⟩⟩
    have frac : (0:ℝ) ≤ (q + 1 / 2) / P.N ∧ ((q:ℝ) + 1 / 2) / P.N < 1 := by
      have : (q:ℝ) + 1 ≤ P.N := by exact_mod_cast oq
      have q0 : (0:ℝ) ≤ q := Nat.cast_nonneg _
      exact ⟨div_nonneg (by linarith) Nr.le, by rw [div_lt_one Nr]; linarith⟩
    have pm : pos X (run X P k) (i - 1) P.N w a q = Start S i j a + (q + 1 / 2) / P.N * Len S i j a := by
      obtain ⟨s1, s2⟩ := start j cl a
      rw [s1, s2]; rfl
    have s0 : 0 ≤ Start S i j a := by
      have := start_mono S c0' j (Nat.zero_le a)
      rwa [start_zero] at this
    have p0 : 0 ≤ pos X (run X P k) (i - 1) P.N w a q := by
      rw [pm]; exact add_nonneg s0 (mul_nonneg frac.1 lj.le)
    have pT : pos X (run X P k) (i - 1) P.N w a q < Start S i i (S.J i) := by
      have e1 : Start S i i (S.J i) = Start S i j (S.J j) := by
        rw [start_top S C.lev i le_rfl, start_top S C.lev j cl.le]
      have e2 : Start S i j (a + 1) ≤ Start S i j (S.J j) := start_mono S c0' j (by rw [Jj]; omega)
      rw [start_succ] at e2
      have : (q + 1 / 2) / P.N * Len S i j a < 1 * Len S i j a := mul_lt_mul_of_pos_right frac.2 lj
      rw [pm, e1]
      linarith
    rw [dint w hw]
    exact (locate_lt S i len0 _ p0 _ le_rfl).2 pT
  · rw [Pm_lin, pie_lin]
    exact abs_comb α _ _ _ fun n hn => coord n hn σ b hb
  · have := one (.inr (.inl (⟨n, hn⟩, ⟨l, hl⟩))) P.L⁻¹ _ (Test.uu n l hn hl) (fun w => by
      simp only [chi]; rw [div_eq_inv_mul]) σ b hb
    rw [abs_mul, abs_inv, abs_of_pos L0, inv_mul_le_iff₀ L0] at this
    refine this.trans ?_
    unfold E1
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_right (bnd _ dr) L0.le

/-! ## The shares -/

/-- what is known of the family being treated, once the shares are set -/
structure Shared (X : Data W) (P : Par) (k : ℕ) : Prop where
  th : ∀ v ∈ X.F (k + 1), 0 ≤ (run X P (k + 1)).th v ∧ (run X P (k + 1)).th v ≤ 1
  grpJ : ∀ v ∈ X.F (k + 1), grp X (run X P (k + 1)) v < (cut X P (k + 1)).J (k + 1)
  th1 : ∀ v ∈ X.F (k + 1), grp X (run X P (k + 1)) v = 0 → (run X P (k + 1)).th v = 1
  /-- what the group at a moment passes forward is `x_j` -/
  xj : ∀ j < (cut X P (k + 1)).J (k + 1), ∀ α : ℕ → ℝ,
    ∑ v ∈ (X.F (k + 1)).filter (fun v => ¬ extra X (run X P (k + 1)) v ∧ grp X (run X P (k + 1)) v = j),
        (run X P (k + 1)).th v * lin X (k + 1) α v
      = xm X (run X P (k + 1)) (k + 1) j (lin X (k + 1) α)

set_option maxHeartbeats 2000000 in
theorem shared_ok {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) : Shared X P k := by
  set i := k + 1 with hi
  have i1 : 1 ≤ i := by omega
  have imi : i ≤ X.mi := km
  have im : i ≤ X.m := le_trans imi X.mi_le
  have C := cutOK H I km
  have Dr := drafted_ok H I km
  set S := cut X P (k + 1) with hS
  set st := run X P (k + 1) with hst
  have D2 := D_pos H i1 imi
  have J : st.J = S.J := Dr.J
  have dJ : ∀ w ∈ X.F i, st.dint w < st.J i := fun w hw => by rw [J]; exact Dr.dint w hw
  have gJ : ∀ v ∈ X.F i, grp X st v < S.J i := by
    intro v hv
    have d := Dr.dint v hv
    have f : X.fam v = i := (mem_filter.1 hv).2
    unfold grp
    rw [f, J]
    split
    · exact d
    · split
      · assumption
      · exact d
  -- the formula for the share
  set st1 := record X (run X P k) (refine_ (run X P k) k (tau X P i)) i P.N (chosen X P k) with hst1
  have thv : ∀ v ∈ X.F i, st.th v = share X st1 i v := fun v hv => if_pos (mem_filter.1 hv).2
  have th1 : ∀ v ∈ X.F i, grp X st v = 0 → st.th v = 1 := by
    intro v hv g
    rw [thv v hv]
    unfold share
    rw [if_pos (show grp X st1 v = 0 from g)]
  have n0 : (0:ℝ) < X.total := by exact_mod_cast H.n0
  have q := Qpos H
  have L0 := Lpos H
  have η0 := eta_pos H
  have E0 := E1_nonneg H
  set τ := tau X P i with hτ
  have τ0 : 0 < τ := tau_pos H i1 imi
  obtain ⟨M0, Mpos, ME⟩ := M_big H i1 imi
  have card := card_pos H i1 im
  have τF : τ * (X.F i).card / X.total = 2 * P.M i := tau_F H i1 imi
  have dr : (X.d i : ℝ) ≤ r := by exact_mod_cast H.dr i i1 im
  have c0' : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
  -- everything about a moment with `j ≥ 1`
  have main : ∀ j, 1 ≤ j → j < S.J i →
      (∀ v ∈ (X.F i).filter (fun v => ¬ extra X st v ∧ grp X st v = j), 0 ≤ st.th v ∧ st.th v ≤ 1) ∧
      (∀ n < X.d i, ∑ v ∈ (X.F i).filter (fun v => ¬ extra X st v ∧ grp X st v = j), st.th v * X.u v n
        = xm X st i j (fun v => X.u v n)) := by
    intro j j1 jJ
    set g := (X.F i).filter (fun v => ¬ extra X st v ∧ grp X st v = j) with hg
    set l := Len S i i (j - 1) with hl
    set l' := Len S i i j with hl'
    have lb : 3 / 4 * τ ≤ l ∧ l ≤ 2 * τ := C.newl (j - 1) (by change j - 1 < S.J i; omega)
    have lb' : 3 / 4 * τ ≤ l' ∧ l' ≤ 2 * τ := C.newl j jJ
    set t0 := Start S i i (j - 1) with ht0
    set t1 := Start S i i j with ht1
    set t2 := Start S i i (j + 1) with ht2
    have d1 : t1 - t0 = l := by
      have := start_succ S i i (j - 1)
      rw [Nat.sub_add_cancel j1] at this
      rw [ht1, this]; ring
    have d2 : t2 - t1 = l' := by rw [ht2, start_succ]; ring
    have l0 : 0 ≤ l := by linarith
    have l0' : 0 ≤ l' := by linarith
    have T0 : 0 ≤ t0 := by
      have := start_mono S c0' i (Nat.zero_le (j - 1))
      rwa [start_zero] at this
    have T2 : t2 ≤ X.total := by
      have := start_mono S c0' i (show j + 1 ≤ S.J i by omega)
      rwa [start_top S C.lev i le_rfl, C.tot] at this
    have T1 : t1 ≤ X.total := le_trans (by linarith) T2
    set b := l' / (l + l') with hb
    have ll : 0 < l + l' := by linarith
    have b01 : 3 / 11 ≤ b ∧ b ≤ 8 / 11 := by
      rw [hb, le_div_iff₀ ll, div_le_iff₀ ll]
      constructor <;> linarith
    set g' := (l + l') * (X.F i).card / (2 * X.total) with hg'
    have g'M : 3 / 2 * P.M i ≤ g' := by
      have e : g' = (l + l') / τ * (τ * (X.F i).card / X.total) / 2 := by rw [hg']; field_simp
      rw [e, τF]
      have : 3 / 2 ≤ (l + l') / τ := by rw [le_div_iff₀ τ0]; linarith
      nlinarith
    have g'0 : 0 < g' := lt_of_lt_of_le (by linarith) g'M
    set ζ := zeta D Q h i with hζ
    obtain ⟨ζ0, ζ1⟩ := zeta_small H (H.h1 i i1 imi) (H.hD i i1 im)
    set e := g' * ζ + 2 * E1 X P r with he
    have e0 : 0 ≤ e := add_nonneg (mul_nonneg g'0.le ζ0) (mul_nonneg two_pos.le E0)
    -- the group is drafted in the two intervals
    have gs : ∀ f : W → ℝ, ∑ w ∈ g, f w
        = Pm X st i (parity j) (j + 1) f - Pm X st i (parity j) (j - 1) f := fun f =>
      group_sum X st i j f dJ (by rw [J]; exact jJ)
    have grow : ∀ χ : W → ℝ, Test X i χ → (∀ w ∈ X.F i, |χ w| ≤ P.L) → ∀ u v : ℝ, 0 ≤ u → u ≤ v → v ≤ X.total →
        |pie X S i i χ v - pie X S i i χ u - (v - u) / (2 * X.total) * ∑ w ∈ X.F i, χ w|
          ≤ (v - u) / (2 * X.total) * (X.F i).card * ζ := fun χ hχ hB u v u0 uv vT =>
      pie_growth H I km χ hχ hB u v u0 uv vT
    -- the matrix
    have near : ∀ n m : Fin (X.d i), |Gam X st i j n m - if n = m then g' else 0| ≤ e := by
      intro n m
      have G1 : Gam X st i j n m = ∑ w ∈ g, X.u w n * X.u w m := rfl
      have bnd : ∀ w ∈ X.F i, |X.u w n * X.u w m| ≤ P.L := by
        intro w hw
        rw [abs_mul]
        have := mul_le_mul (abs_u H i1 im n.2 hw) (abs_u H i1 im m.2 hw) (abs_nonneg _) (Real.sqrt_nonneg _)
        rwa [Real.mul_self_sqrt L0.le] at this
      have gr := grow _ (Test.uu (X := X) (i := i) n m n.2 m.2) bnd t0 t2 T0 (by linarith) T2
      have o := H.ortho i i1 im n n.2 m m.2
      have f1 := Dr.fiveuu (parity j) (j + 1) (by change _ ≤ S.J i; omega) n n.2 m m.2
      have f2 := Dr.fiveuu (parity j) (j - 1) (by change _ ≤ S.J i; omega) n n.2 m m.2
      have e2 : (t2 - t0) / (2 * X.total) * ∑ w ∈ X.F i, X.u w n * X.u w m = if n = m then g' else 0 := by
        rw [o, show t2 - t0 = l + l' by linarith]
        by_cases c : n = m
        · rw [if_pos (by rw [c]), if_pos c, hg']; ring
        · rw [if_neg (fun x => c (Fin.ext x)), if_neg c, mul_zero]
      have e3 : (t2 - t0) / (2 * X.total) * (X.F i).card * ζ = g' * ζ := by
        rw [show t2 - t0 = l + l' by linarith, hg']; ring
      rw [G1, gs, ← e2]
      rw [e3] at gr
      rw [abs_le] at gr f1 f2 ⊢
      rw [he]
      constructor <;> linarith [gr.1, gr.2, f1.1, f1.2, f2.1, f2.2]
    -- what is wanted against half of the group
    set wv : Fin (X.d i) → ℝ := fun n => xm X st i j (fun z => X.u z n) - b * ∑ z ∈ g, X.u z n with hwv
    have wle : ∀ n, |wv n| ≤ e := by
      intro n
      have gr1 := grow _ (Test.u (X := X) (i := i) n n.2)
      have bnd : ∀ w ∈ X.F i, |X.u w n| ≤ P.L := by
        intro w hw
        refine (abs_u H i1 im n.2 hw).trans ?_
        rw [Real.sqrt_le_left L0.le]; nlinarith [H.L1]
      set U := ∑ w ∈ X.F i, X.u w n with hU
      have pos1 := gr1 bnd t0 t1 T0 (by linarith) T1
      have pos2 := gr1 bnd t1 t2 (by linarith) (by linarith) T2
      rw [d1] at pos1
      rw [d2] at pos2
      have five1 : ∀ σ : Bool, ∀ b ≤ S.J i, |Pm X st i σ b (fun w => X.u w n)
            - pie X S i i (fun w => X.u w n) (Start S i i b)| ≤ E1 X P r := by
        intro σ b hb
        have := Dr.five σ b hb (fun m => if m = (n:ℕ) then 1 else 0)
        have el : lin X i (fun m => if m = (n:ℕ) then 1 else 0) = fun w => X.u w n := funext fun w => by
          simp [lin, n.2]
        have es : ∑ m ∈ range (X.d i), |if m = (n:ℕ) then (1:ℝ) else 0| = 1 := by
          rw [sum_eq_single (n:ℕ)]
          · simp
          · intro m _ ne; simp [ne]
          · exact fun c => absurd (mem_range.2 n.2) c
        rw [← hi, el, es, one_mul] at this
        exact this
      have flip : parity (j - 1) = !parity j := by
        unfold parity
        rcases Nat.mod_two_eq_zero_or_one j with c | c
        · have : (j - 1) % 2 = 1 := by omega
          simp [c, this]
        · have : (j - 1) % 2 = 0 := by omega
          simp [c, this]
      have flip2 : (!parity (j - 1)) = parity j := by rw [flip, Bool.not_not]
      have sumg : ∑ z ∈ g, X.u z n = xm X st i j (fun z => X.u z n) + xm X st i (j - 1) (fun z => X.u z n) := by
        rw [gs]
        unfold xm
        rw [flip2, flip, Nat.sub_add_cancel j1]
        ring
      have x1 : |xm X st i j (fun z => X.u z n) - l' / (2 * X.total) * U|
          ≤ l' / (2 * X.total) * (X.F i).card * ζ + 2 * E1 X P r := by
        have f1 := five1 (parity j) (j + 1) (by omega)
        have f2 := five1 (!parity j) j (by omega)
        unfold xm
        rw [abs_le] at pos2 f1 f2 ⊢
        constructor <;> linarith [pos2.1, pos2.2, f1.1, f1.2, f2.1, f2.2]
      have x0 : |xm X st i (j - 1) (fun z => X.u z n) - l / (2 * X.total) * U|
          ≤ l / (2 * X.total) * (X.F i).card * ζ + 2 * E1 X P r := by
        have f1 := five1 (parity (j - 1)) j (by omega)
        have f2 := five1 (!parity (j - 1)) (j - 1) (by omega)
        unfold xm
        rw [Nat.sub_add_cancel j1]
        rw [abs_le] at pos1 f1 f2 ⊢
        constructor <;> linarith [pos1.1, pos1.2, f1.1, f1.2, f2.1, f2.2]
      set x := xm X st i j (fun z => X.u z n) with hx
      set y := xm X st i (j - 1) (fun z => X.u z n) with hy
      have wn : wv n = (1 - b) * (x - l' / (2 * X.total) * U) - b * (y - l / (2 * X.total) * U) := by
        have cancel : (1 - b) * l' = b * l := by rw [hb]; field_simp; ring
        have : (1 - b) * (l' / (2 * X.total) * U) = b * (l / (2 * X.total) * U) := by
          rw [show (1 - b) * (l' / (2 * X.total) * U) = (1 - b) * l' / (2 * X.total) * U by ring, cancel]
          ring
        simp only [hwv]
        rw [sumg]
        linear_combination this
      have b0 : 0 ≤ b := by linarith [b01.1]
      have b1 : 0 ≤ 1 - b := by linarith [b01.2]
      rw [wn]
      refine (abs_sub _ _).trans ?_
      rw [abs_mul, abs_mul, abs_of_nonneg b0, abs_of_nonneg b1]
      refine (add_le_add (mul_le_mul_of_nonneg_left x1 b1) (mul_le_mul_of_nonneg_left x0 b0)).trans ?_
      have m1 : (1 - b) * (l' / (2 * X.total) * (X.F i).card * ζ) + b * (l / (2 * X.total) * (X.F i).card * ζ)
          ≤ g' * ζ := by
        have : (1 - b) * l' + b * l ≤ l + l' := by
          have := mul_le_of_le_one_left l0' (show 1 - b ≤ 1 by linarith)
          have := mul_le_of_le_one_left l0 (show b ≤ 1 by linarith [b01.2])
          linarith
        have k0 : 0 ≤ (X.F i).card / (2 * (X.total:ℝ)) * ζ :=
          mul_nonneg (div_nonneg card.le (by positivity)) ζ0
        have := mul_le_mul_of_nonneg_right this k0
        rw [hg']
        refine le_trans (le_of_eq (by ring)) (this.trans (le_of_eq (by ring)))
      rw [he]
      have : (1 - b) * (2 * E1 X P r) + b * (2 * E1 X P r) = 2 * E1 X P r := by ring
      rw [mul_add, mul_add]
      linarith
    -- so the matrix can be inverted and the shares are near the middle
    have eg : e / g' ≤ ζ + 2 * E1 X P r / g' := by rw [he, add_div, mul_div_cancel_left₀ _ g'0.ne']
    have Eg : E1 X P r / g' ≤ 1 / Q ^ 8 := by
      rw [div_le_div_iff₀ g'0 (pow_pos q _), one_mul]
      linarith
    have q8 : (1:ℝ) / Q ^ 8 ≤ 1 / Q := one_div_le_one_div_of_le q (by
      calc Q = Q ^ 1 := (pow_one Q).symm
        _ ≤ Q ^ 8 := pow_le_pow_right₀ (by linarith [H.Q100]) (by norm_num))
    have eg2 : e / g' ≤ 5 / 2 / Q := by
      have : 2 * E1 X P r / g' ≤ 2 / Q := by
        rw [mul_div_assoc, show (2:ℝ) / Q = 2 * (1 / Q) by ring]
        exact mul_le_mul_of_nonneg_left (Eg.trans q8) two_pos.le
      have : ζ ≤ (1/2) / Q := ζ1.trans_eq (by ring)
      have h5 : (1/2) / Q + 2 / Q = 5 / 2 / Q := by ring
      linarith
    have eg3 : e ≤ 5 / 2 / Q * g' := by rwa [div_le_iff₀ g'0] at eg2
    have small : (X.d i : ℝ) * e ≤ g' / 2 := by
      have d1' : (X.d i : ℝ) ≤ Q / 100 := dr.trans (r_le H)
      have := mul_le_mul d1' eg3 e0 (by positivity)
      refine this.trans ?_
      have : Q / 100 * (5 / 2 / Q * g') = g' / 40 := by field_simp; ring
      rw [this]; linarith
    have vv : ∀ v ∈ g, st.th v = b + (fun n : Fin (X.d i) => X.u v n) ⬝ᵥ ((Gam X st i j)⁻¹ *ᵥ wv)
        ∧ 0 ≤ st.th v ∧ st.th v ≤ 1 := by
      intro v hv
      obtain ⟨vF, -, gv⟩ := mem_filter.1 hv
      set Vn := Real.sqrt (X.d i) * Real.sqrt P.L with hVn
      have Vsq : ∑ n : Fin (X.d i), X.u v n ^ 2 ≤ Vn ^ 2 := by
        rw [hVn, mul_pow, Real.sq_sqrt (Nat.cast_nonneg _), Real.sq_sqrt L0.le]
        have : ∀ n : Fin (X.d i), X.u v n ^ 2 ≤ P.L := by
          intro n
          have := pow_le_pow_left₀ (abs_nonneg _) (abs_u H i1 im n.2 vF) 2
          rwa [sq_abs, Real.sq_sqrt L0.le] at this
        refine (sum_le_sum fun n _ => this n).trans_eq ?_
        rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
      obtain ⟨-, small2⟩ := near_identity (Gam X st i j) g' e g'0 e0 near small wv wle
        (fun n => X.u v n) Vn (by positivity) Vsq
      have dev : |(fun n : Fin (X.d i) => X.u v n) ⬝ᵥ ((Gam X st i j)⁻¹ *ᵥ wv)| ≤ 1 / 20 := by
        refine small2.trans ?_
        have e1 : Vn * (2 * Real.sqrt (X.d i) * e / g') = 2 * ((X.d i : ℝ) * Real.sqrt P.L) * (e / g') := by
          have := Real.mul_self_sqrt (Nat.cast_nonneg (α := ℝ) (X.d i))
          rw [hVn]
          linear_combination (2 * Real.sqrt P.L * e / g') * this
        rw [e1]
        have d2' : (X.d i : ℝ) * Real.sqrt P.L ≤ Q / 100 :=
          (mul_le_mul_of_nonneg_right dr (Real.sqrt_nonneg _)).trans (r_sqrtL H)
        have := mul_le_mul (mul_le_mul_of_nonneg_left d2' two_pos.le) eg2 (div_nonneg e0 g'0.le) (by positivity)
        refine this.trans ?_
        have : 2 * (Q / 100) * (5 / 2 / Q) = 1 / 20 := by field_simp; ring
        exact this.le
      have gv1 : grp X st1 v = j := gv
      have fm : st.th v = max 0 (min 1 (b + (fun n : Fin (X.d i) => X.u v n) ⬝ᵥ ((Gam X st i j)⁻¹ *ᵥ wv))) := by
        rw [thv v vF]
        unfold share
        rw [if_neg (by rw [gv1]; omega)]
        dsimp only
        rw [gv1]
        rfl
      have d3 := abs_le.1 dev
      have r1 : b + (fun n : Fin (X.d i) => X.u v n) ⬝ᵥ ((Gam X st i j)⁻¹ *ᵥ wv) ≤ 1 := by
        linarith [b01.2, d3.2]
      have r0 : 0 ≤ b + (fun n : Fin (X.d i) => X.u v n) ⬝ᵥ ((Gam X st i j)⁻¹ *ᵥ wv) := by
        linarith [b01.1, d3.1]
      rw [min_eq_right r1, max_eq_right r0] at fm
      exact ⟨fm, fm ▸ r0, fm ▸ r1⟩
    refine ⟨fun v hv => (vv v hv).2, fun n hn => ?_⟩
    have inv : Gam X st i j *ᵥ ((Gam X st i j)⁻¹ *ᵥ wv) = wv :=
      (near_identity (Gam X st i j) g' e g'0 e0 near small wv wle (fun _ => 0) 0 le_rfl (by simp)).1
    set z := (Gam X st i j)⁻¹ *ᵥ wv with hz
    have e1 : ∀ v ∈ g, st.th v * X.u v n = b * X.u v n + ∑ m : Fin (X.d i), (X.u v n * X.u v m) * z m := by
      intro v hv
      rw [(vv v hv).1, add_mul]
      congr 1
      unfold dotProduct
      rw [sum_mul]
      exact sum_congr rfl fun m _ => by ring
    rw [sum_congr rfl e1, sum_add_distrib, ← mul_sum, sum_comm]
    have e2 : ∑ m : Fin (X.d i), ∑ v ∈ g, (X.u v n * X.u v m) * z m = wv ⟨n, hn⟩ := by
      conv_rhs => rw [← inv]
      unfold mulVec dotProduct
      exact sum_congr rfl fun m _ => by rw [← sum_mul]; rfl
    rw [e2]
    simp only [hwv]
    ring
  -- the moment `0`
  have zero : ∀ n < X.d i, ∑ v ∈ (X.F i).filter (fun v => ¬ extra X st v ∧ grp X st v = 0), st.th v * X.u v n
      = xm X st i 0 (fun v => X.u v n) := by
    intro n hn
    have e1 : ∀ v ∈ (X.F i).filter (fun v => ¬ extra X st v ∧ grp X st v = 0), st.th v * X.u v n = X.u v n := by
      intro v hv
      obtain ⟨vF, -, g⟩ := mem_filter.1 hv
      rw [th1 v vF g, one_mul]
    have J0 : 0 < st.J i := by
      rw [J]
      by_contra c
      have c' : S.J i = 0 := by omega
      have := C.tot
      rw [← hi, c', sum_range_zero] at this
      linarith
    rw [sum_congr rfl e1, group_sum X st i 0 _ dJ J0]
    unfold xm
    simp [Pm, parity]
  have coord : ∀ j < S.J i, ∀ n < X.d i,
      ∑ v ∈ (X.F i).filter (fun v => ¬ extra X st v ∧ grp X st v = j), st.th v * X.u v n
        = xm X st i j (fun v => X.u v n) := by
    intro j jJ n hn
    rcases Nat.eq_zero_or_pos j with c | c
    · rw [c]; exact zero n hn
    · exact (main j c jJ).2 n hn
  refine ⟨fun v hv => ?_, gJ, th1, fun j jJ α => ?_⟩
  · rcases Nat.eq_zero_or_pos (grp X st v) with c | c
    · rw [th1 v hv c]; exact ⟨zero_le_one, le_rfl⟩
    by_cases ex : extra X st v
    · -- an extra set: its share is not used, but it is in range
      rw [thv v hv]
      unfold share
      split
      · exact ⟨zero_le_one, le_rfl⟩
      · exact ⟨le_max_left _ _, max_le zero_le_one (min_le_left _ _)⟩
    · exact (main _ c (gJ v hv)).1 v (mem_filter.2 ⟨hv, ex, rfl⟩)
  · rw [sum_lin, ← hi]
    unfold xm
    rw [Pm_lin, Pm_lin, ← sum_sub_distrib]
    refine sum_congr rfl fun n hn => ?_
    have := coord j jJ n (mem_range.1 hn)
    unfold xm at this
    rw [this]; ring

end SmallPower.Plan
