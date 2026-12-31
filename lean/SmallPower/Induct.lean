import Mathlib
import SmallPower.Moves

/-!
# The induction of section 6
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-- the mass as a linear function, with small coefficients -/
theorem mass_coeff (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) :
    ∃ α : ℕ → ℝ, (∀ v ∈ X.F i, (X.mass v : ℝ) = lin X i α v) ∧
      (∑ k ∈ range (X.d i), |α k|) * (X.F i).card
        ≤ Real.sqrt r * Real.sqrt P.L * ∑ v ∈ X.F i, (X.mass v : ℝ) := by
  obtain ⟨α, hα⟩ := (H.self i i1 im).1
  refine ⟨α, hα, ?_⟩
  have n0 := card_pos H i1 im
  have L0 := Lpos H
  set s := ∑ v ∈ X.F i, (X.mass v : ℝ) with hs
  have s0 : 0 ≤ s := sum_nonneg fun _ _ => Nat.cast_nonneg _
  have e1 : ∑ v ∈ X.F i, lin X i α v = s := sum_congr rfl fun v hv => (hα v hv).symm
  have f2 := nonneg_le H i1 im α (fun v hv => by
    have : (X.mass v : ℝ) = lin X i α v := hα v hv
    rw [← this]; exact Nat.cast_nonneg _)
  rw [e1] at f2
  have s1 : ∑ v ∈ X.F i, lin X i α v ^ 2 ≤ (X.F i).card * (Real.sqrt P.L * s / (X.F i).card) ^ 2 := by
    refine f2.trans_eq ?_
    rw [div_pow, mul_pow, Real.sq_sqrt L0.le]
    field_simp
  have := coeff_le H i1 im α _ (div_nonneg (mul_nonneg (Real.sqrt_nonneg _) s0) n0.le) s1
  refine (mul_le_mul_of_nonneg_right this n0.le).trans_eq ?_
  field_simp

/-- (a) for a linear function -/
theorem grow_lin {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) (α : ℕ → ℝ) (u v : ℝ)
    (u0 : 0 ≤ u) (uv : u ≤ v) (vT : v ≤ X.total) :
    |pie X (cut X P (k + 1)) (k + 1) (k + 1) (lin X (k + 1) α) v
        - pie X (cut X P (k + 1)) (k + 1) (k + 1) (lin X (k + 1) α) u
        - (v - u) / (2 * X.total) * ∑ w ∈ X.F (k + 1), lin X (k + 1) α w|
      ≤ (v - u) / (2 * X.total) * (X.F (k + 1)).card * (∑ n ∈ range (X.d (k + 1)), |α n|)
          * zeta D Q h (k + 1) := by
  set i := k + 1 with hi
  have i1 : 1 ≤ i := by omega
  have im : i ≤ X.m := le_trans (show i ≤ X.mi from km) X.mi_le
  have L0 := Lpos H
  set S := cut X P i with hS
  set l := v - u with hl
  have each : ∀ n < X.d i, |(pie X S i i (fun w => X.u w n) v - pie X S i i (fun w => X.u w n) u)
        - l / (2 * X.total) * ∑ w ∈ X.F i, X.u w n|
      ≤ l / (2 * X.total) * (X.F i).card * zeta D Q h i := by
    intro n hn
    have bnd : ∀ w ∈ X.F i, |X.u w n| ≤ P.L := by
      intro w hw
      refine (abs_u H i1 im hn hw).trans ?_
      rw [Real.sqrt_le_left L0.le]; nlinarith [H.L1]
    exact pie_growth H I km _ (Test.u n hn) bnd u v u0 uv vT
  have c := abs_comb α (fun n => pie X S i i (fun w => X.u w n) v - pie X S i i (fun w => X.u w n) u)
    (fun n => l / (2 * X.total) * ∑ w ∈ X.F i, X.u w n) _ each
  have e1 : ∑ n ∈ range (X.d i), α n * (pie X S i i (fun w => X.u w n) v - pie X S i i (fun w => X.u w n) u)
      = pie X S i i (lin X i α) v - pie X S i i (lin X i α) u := by
    rw [pie_lin, pie_lin, ← sum_sub_distrib]
    exact sum_congr rfl fun _ _ => by ring
  have e2 : ∑ n ∈ range (X.d i), α n * (l / (2 * X.total) * ∑ w ∈ X.F i, X.u w n)
      = l / (2 * X.total) * ∑ w ∈ X.F i, lin X i α w := by
    have s := sum_lin (X := X) (X.F i) i (fun _ => 1) α
    simp only [one_mul] at s
    rw [s, mul_sum]
    exact sum_congr rfl fun _ _ => by ring
  rw [e1, e2] at c
  exact c.trans_eq (by ring)

theorem inv_zero (H : Hyp X P D Q r h) : Inv X P D Q h 0 := by
  have n0 : (0:ℝ) < X.total := by exact_mod_cast H.n0
  have J : ∀ j, (run X P 0).J j = 1 := fun _ => rfl
  have len : Len (run X P 0) 0 0 0 = X.total := by
    rw [len_top _ _ _ (by rw [J]; omega)]; rfl
  have lev : Levels (run X P 0).J (run X P 0).up 0 :=
    ⟨rfl, fun i hi => by omega, fun i hi => by omega, fun i hi => by omega⟩
  refine ⟨lev, fun b _ => n0, ?_, ?_, fun j j1 j0 => by omega, fun j j1 j0 => by omega, ?_⟩
  · rw [J]; simp [run, st0]
  · intro b hb
    rw [J] at hb
    obtain rfl : b = 0 := by omega
    have tot := total_amount X (run X P 0) 0 (fun w hw => by
      have c : X.cls w = 0 := by omega
      have : X.p w = none := by
        cases e : X.p w with
        | none => rfl
        | some v => rw [cls_some e] at c; have := (X.fam_pos v).1; omega
      rw [c, J, sum_range_one, betaP_none _ this, if_pos rfl])
    rw [sum_range_one, J, sum_range_one] at tot
    rw [sum_range_one]
    change amount X (run X P 0) 0 0 0 / Len (run X P 0) 0 0 0 = 1
    rw [tot, len, div_self n0.ne']
  · intro a ha
    rw [J] at ha
    obtain rfl : a = 0 := by omega
    refine ⟨0, le_rfl, ?_⟩
    rw [len]
    have : 0 ≤ mv X P D Q 0 :=
      div_nonneg (by simp [T]) (mul_nonneg zero_le_two (pow_pos (Qpos H) _).le)
    have e : T X P 0 = X.total := if_pos rfl
    rw [e]
    simpa using this

set_option maxHeartbeats 4000000 in
theorem inv_succ {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) : Inv X P D Q h (k + 1) := by
  set i := k + 1 with hi
  have i1 : 1 ≤ i := by omega
  have imi : i ≤ X.mi := km
  have im : i ≤ X.m := le_trans imi X.mi_le
  have C := cutOK H I km
  have Dr := drafted_ok H I km
  obtain ⟨Fi, part⟩ := famOK H I km
  set S := cut X P i with hS
  set st := run X P k with hst
  set st' := run X P i with hst'
  have D2 := D_pos H i1 imi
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
  have J : st'.J = S.J := Dr.J
  have up : st'.up = S.up := Dr.up
  have lev : Levels S.J S.up i := C.lev
  have levN : Levels st'.J st'.up i := by rw [J, up]; exact lev
  -- the shares of all the families treated
  have fams : ∀ j, 1 ≤ j → j ≤ i → FamOK X P D Q h j := by
    intro j j1 ji
    rcases lt_or_eq_of_le ji with c | c
    · exact I.fam j j1 (by omega)
    · rw [c]; exact Fi
  have par : ∀ w, X.cls w ≤ i → (∀ a, 0 ≤ betaP X st' w a) ∧
      ∑ a ∈ range (st'.J (X.cls w)), betaP X st' w a = 1 := by
    intro w hw
    cases e : X.p w with
    | none =>
      rw [cls_none e, levN.one]
      refine ⟨fun a => ?_, ?_⟩
      · rw [betaP_none _ e]; split <;> norm_num
      · rw [sum_range_one, betaP_none _ e, if_pos rfl]
    | some v =>
      rw [cls_some e] at hw ⊢
      set j := X.fam v with hj
      have j1 : 1 ≤ j := (X.fam_pos v).1
      have F := fams j j1 hw
      have vF : v ∈ X.F j := mem_filter.2 ⟨mem_univ _, hj.symm⟩
      obtain ⟨g, t, Je, _⟩ := grp_keep (X := X) (P := P) hw v (le_of_eq hj.symm)
      rw [← hj] at Je
      refine ⟨fun a => ?_, ?_⟩
      · rw [betaP_some _ e]
        exact beta_nonneg _ v a (by rw [t]; exact (F.th v vF).1) (by rw [t]; exact (F.th v vF).2)
      · simp only [betaP_some _ e]
        refine sum_beta _ v _ ?_ (by rw [← hj]) (fun c => ?_)
        · rw [g, ← hj, Je]; exact F.grpJ v vF
        · rw [t]; exact F.th1 v vF (by rw [← g]; exact c)
  -- the amounts before and after
  set z : ℕ → ℕ → ℝ := fun j a => if j ≤ k then amount X st k j a else 0 with hz
  set z' : ℕ → ℕ → ℝ := fun j a => if j ≤ i then amount X st' i j a else 0 with hz'
  set μ : ℕ → ℕ → ℝ := fun j a => if j ≤ k then
    ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X S w a * X.mass w else 0 with hμ
  set ν : ℕ → ℝ := fun a => ∑ v ∈ X.F i, beta X st' v a * X.mass v with hν
  have new : ∀ a, z' i a = ν a := by
    intro a
    simp only [hz', if_pos le_rfl, hν]
    unfold amount
    have maps : ∀ w ∈ univ.filter (fun w => X.cls w = i), X.p w ∈ (X.F i).image some := by
      intro w hw
      have e := (mem_filter.1 hw).2
      cases e' : X.p w with
      | none => rw [cls_none e'] at e; omega
      | some v =>
        rw [cls_some e'] at e
        exact mem_image.2 ⟨v, mem_filter.2 ⟨mem_univ _, e⟩, rfl⟩
    rw [← sum_fiberwise_of_maps_to maps, sum_image (fun a _ b _ e => Option.some_injective _ e)]
    refine sum_congr rfl fun v hv => ?_
    have fv := (mem_filter.1 hv).2
    rw [X.mass_eq v, Nat.cast_sum, mul_sum]
    refine sum_congr ?_ fun w hw => ?_
    · ext w
      simp only [mem_filter, mem_univ, true_and]
      exact ⟨fun x => x.2, fun x => ⟨by rw [cls_some x]; exact fv, x⟩⟩
    · have e := (mem_filter.1 hw).2
      have : i < X.fam w := by rw [← fv]; exact (X.par_lt w v e).1
      rw [betaP_some _ e, if_pos this, Nat.cast_add]
  have old : ∀ j < i, ∀ a, z' j a = z j a - μ j a := by
    intro j hj a
    simp only [hz, hz', hμ, if_pos (show j ≤ i by omega), if_pos (show j ≤ k by omega)]
    unfold amount
    have e1 : (X.F i).filter (fun w => X.cls w = j)
        = (univ.filter (fun w => X.cls w = j)).filter (fun w => X.fam w = i) := by
      ext w
      simp only [Data.F, mem_filter, mem_univ, true_and]
      exact And.comm
    rw [e1, sum_filter (fun w => X.fam w = i), ← sum_sub_distrib]
    refine sum_congr rfl fun w hw => ?_
    have cw := (mem_filter.1 hw).2
    have b1 : betaP X st' w a = betaP X st w a := by
      cases e : X.p w with
      | none => rw [betaP_none _ e, betaP_none _ e]
      | some v =>
        rw [cls_some e] at cw
        rw [betaP_some _ e, betaP_some _ e, beta_keep X P (show k ≤ i by omega) v (by omega)]
    have b2 : betaP X S w a = betaP X st w a := by
      cases e : X.p w with
      | none => rw [betaP_none _ e, betaP_none _ e]
      | some v =>
        rw [cls_some e] at cw
        rw [betaP_some _ e, betaP_some _ e]
        exact beta_cut v (by omega) a
    rw [b1, b2]
    have lt := X.cls_lt w
    by_cases c : X.fam w = i
    · rw [if_pos c, if_neg (show ¬ i < X.fam w by omega), if_pos (show k < X.fam w by omega)]
      ring
    · rw [if_neg c, sub_zero]
      have : (i < X.fam w) = (k < X.fam w) := propext (by omega)
      simp only [this]
  have z'0 : ∀ j ≤ i, ∀ a, 0 ≤ z' j a := by
    intro j hj a
    simp only [hz', if_pos hj]
    refine sum_nonneg fun w hw => mul_nonneg ((par w (by rw [(mem_filter.1 hw).2]; exact hj)).1 a) ?_
    refine add_nonneg (Nat.cast_nonneg _) ?_
    split
    · exact Nat.cast_nonneg _
    · exact le_rfl
  have z'0' : ∀ j a, 0 ≤ z' j a := by
    intro j a
    by_cases c : j ≤ i
    · exact z'0 j c a
    · simp only [hz', if_neg c]; exact le_rfl
  -- the mass
  obtain ⟨α, hα, hcoef⟩ := mass_coeff H i1 im
  set Am := ∑ n ∈ range (X.d i), |α n| with hAm
  have Am0 : 0 ≤ Am := sum_nonneg fun _ _ => abs_nonneg _
  set sm := ∑ v ∈ X.F i, (X.mass v : ℝ) with hsm
  have sm0 : 0 < sm := H.massPos i i1 imi
  set sq := Real.sqrt r * Real.sqrt P.L with hsq
  have sq0 : 0 ≤ sq := mul_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
  have sqQ : sq ≤ Q / 100 := sqrt_rL H
  have elin : ∑ v ∈ X.F i, lin X i α v = sm := sum_congr rfl fun v hv => (hα v hv).symm
  have mlin : ∀ (s : St W) (a : ℕ), ∑ v ∈ X.F i, beta X s v a * X.mass v
      = ∑ v ∈ X.F i, beta X s v a * lin X i α v := fun s a => sum_congr rfl fun v hv => by rw [hα v hv]
  have pm : ∀ u, pie X S i i (fun w => (X.mass w : ℝ)) u = pie X S i i (lin X i α) u := by
    intro u
    unfold pie
    exact congrArg (· / 2) (sum_congr rfl fun v hv => by dsimp only; rw [hα v hv])
  obtain ⟨ζ0, ζ1⟩ := zeta_small H (H.h1 i i1 imi) (H.hD i i1 im)
  have sqζ : sq * zeta D Q h i ≤ 1 / 2 := by
    refine (mul_le_mul sqQ ζ1 ζ0 (by positivity)).trans ?_
    have : Q / 100 * (1 / (2 * Q)) = 1 / 200 := by field_simp; ring
    rw [this]; norm_num
  have ν0 : ∀ a < S.J i, 0 < ν a := by
    intro a ha
    have ha' : a < st'.J i := by rw [J]; exact ha
    have am := Fi.amt a ha' α
    change |∑ v ∈ X.F i, beta X st' v a * lin X i α v - Len S i i a / X.total * ∑ v ∈ X.F i, lin X i α v|
      ≤ Len S i i a * (X.F i).card / X.total * Am * eps D Q h i at am
    rw [← mlin, elin] at am
    have l0 : 0 < Len S i i a := lt_of_lt_of_le (by linarith) (C.newl a ha).1
    have e0 : 0 ≤ eps D Q h i := add_nonneg (mul_nonneg (pow_pos q _).le η0.le) η0.le
    have eQ : eps D Q h i ≤ 2 / Q := by
      have h1 := H.h1 i i1 imi
      have h2 := H.hD i i1 im
      have a1 := pow_eta H (show D - h i + 1 ≤ D by omega)
      have a2 := pow_eta H (show 0 + 1 ≤ D by omega)
      rw [pow_zero, one_mul] at a2
      unfold eps
      rw [show (2:ℝ) / Q = 1 / Q + 1 / Q by ring]
      exact add_le_add a1 a2
    have small : Am * (X.F i).card * eps D Q h i ≤ sm / 2 := by
      have h1 := mul_le_mul_of_nonneg_right hcoef e0
      refine h1.trans ?_
      have h2 : sq * eps D Q h i ≤ 1 / 2 := by
        refine (mul_le_mul sqQ eQ e0 (by positivity)).trans ?_
        have : Q / 100 * (2 / Q) = 1 / 50 := by field_simp; ring
        rw [this]; norm_num
      have h3 := mul_le_mul_of_nonneg_right h2 sm0.le
      calc sq * sm * eps D Q h i = (sq * eps D Q h i) * sm := by ring
        _ ≤ 1 / 2 * sm := h3
        _ = sm / 2 := by ring
    have k0 : 0 < Len S i i a / X.total := div_pos l0 n0
    have e2 : Len S i i a * (X.F i).card / X.total * Am * eps D Q h i
        = Len S i i a / X.total * (Am * (X.F i).card * eps D Q h i) := by ring
    rw [e2] at am
    have := mul_le_mul_of_nonneg_left small k0.le
    have c := (abs_le.1 (am.trans this)).1
    have : 0 < Len S i i a / X.total * sm := mul_pos k0 sm0
    change 0 < ∑ v ∈ X.F i, beta X st' v a * X.mass v
    linarith
  -- the new clock
  have tot_z' : ∑ j ∈ range (i + 1), ∑ a ∈ range (S.J j), z' j a = X.total := by
    have t := total_amount X st' i (fun w hw => (par w hw).2)
    rw [J] at t
    rw [← t]
    exact sum_congr rfl fun j hj => sum_congr rfl fun a _ => if_pos (by have := mem_range.1 hj; omega)
  have ck : ∀ b < S.J i, st'.c b = newlen S.J S.up i z' b := by
    intro b hb
    change newlen S.J S.up i (fun l a => amount X st' i l a) b = _
    exact newlen_congr S.J S.up i _ _ lev.maps (fun j hj a _ => (if_pos hj).symm) b hb
  have nd := newlen_density S.J S.up (X.total:ℝ) n0 i z' lev.maps lev.one z'0'
    (fun b hb => by rw [new]; exact ν0 b hb) lev.surj tot_z'
  have cpos : ∀ b < S.J i, 0 < st'.c b := fun b hb => by rw [ck b hb]; exact nd.1 b hb
  have lenN : ∀ j a, Len st' i j a
      = ∑ b ∈ (range (S.J i)).filter (fun b => anc S.up i j b = a), newlen S.J S.up i z' b := by
    intro j a
    unfold Len
    rw [J, up]
    exact sum_congr rfl fun b hb => ck b (mem_range.1 (mem_filter.1 hb).1)
  have dens' : ∀ b < st'.J i, ∑ j ∈ range (i + 1), z' j (anc st'.up i j b) / Len st' i j (anc st'.up i j b) = 1 := by
    intro b hb
    rw [J] at hb
    have := nd.2.2 b hb
    simp only [lenN, up]
    exact this
  have totN : ∑ b ∈ range (st'.J i), st'.c b = X.total := by
    have pos : ∀ j ≤ i, ∀ a < S.J j, 0 < Len st' i j a := by
      intro j hj a ha
      rw [lenN]; exact nd.2.1 j hj a ha
    have e1 : ∀ j ∈ range (i + 1), ∑ a ∈ range (S.J j), z' j a
        = ∑ b ∈ range (st'.J i), st'.c b * (z' j (anc st'.up i j b) / Len st' i j (anc st'.up i j b)) := by
      intro j hj
      have jl : j ≤ i := by have := mem_range.1 hj; omega
      rw [← sum_fiberwise_of_maps_to (g := anc st'.up i j) (t := range (S.J j)) (s := range (st'.J i))
        (fun b hb => mem_range.2 (by
          rw [← J]; exact levN.anc_lt i le_rfl j jl b (mem_range.1 hb)))]
      refine sum_congr rfl fun a ha => ?_
      have : ∀ b ∈ (range (st'.J i)).filter (fun b => anc st'.up i j b = a),
          st'.c b * (z' j (anc st'.up i j b) / Len st' i j (anc st'.up i j b))
            = st'.c b * (z' j a / Len st' i j a) := fun b hb => by rw [(mem_filter.1 hb).2]
      rw [sum_congr rfl this, ← sum_mul]
      change _ = Len st' i j a * (z' j a / Len st' i j a)
      have := (pos j jl a (mem_range.1 ha)).ne'
      field_simp
    rw [← tot_z', sum_congr rfl e1, sum_comm]
    exact sum_congr rfl fun b hb => by rw [← mul_sum, dens' b (mem_range.1 hb), mul_one]
  have dens : ∀ b < S.J i, ∑ j ∈ range (i + 1), z j (anc S.up i j b) / Len S i j (anc S.up i j b) = 1 := by
    intro b hb
    have hb' : b < before st τ (st.J k) := by
      rwa [show S.J i = before st τ (st.J k) from refine_J_top st k τ] at hb
    have ub : S.up i b < st.J k := refine_up_lt st k τ b hb'
    rw [sum_range_succ]
    have last : z i (anc S.up i i b) = 0 := if_neg (by omega)
    rw [last, zero_div, add_zero, ← I.dens _ ub]
    refine sum_congr rfl fun j hj => ?_
    have jk : j ≤ k := by have := mem_range.1 hj; omega
    have an : anc S.up i j b = anc st.up k j (S.up i b) := refine_anc st k τ j b jk
    rw [an, C.len j jk]
    exact congrArg (· / _) (if_pos jk)
  -- (b)
  set M : ℝ → ℝ := fun u => 2 * pie X S i i (fun w => (X.mass w : ℝ)) u with hM
  have hM' : ∀ u, M u = ∑ j ∈ range (i + 1), ∑ a ∈ range (S.J j), μ j a * ov S i j a u / Len S i j a := by
    intro u
    simp only [hM]
    rw [pie_classes, mul_div_cancel₀ _ (two_ne_zero' ℝ), sum_range_succ _ i]
    have last : ∑ a ∈ range (S.J i), μ i a * ov S i i a u / Len S i i a = 0 :=
      sum_eq_zero fun a _ => by
        have : μ i a = 0 := if_neg (by omega)
        rw [this, zero_mul, zero_div]
    rw [last, add_zero]
    refine sum_congr rfl fun j hj => sum_congr rfl fun a _ => ?_
    have jk : j ≤ k := by have := mem_range.1 hj; omega
    simp only [hμ, if_pos jk]
    rw [mul_div_assoc]
  set δ := 2 * (Am * E1 X P r) with hδ
  have δ0 : 0 ≤ δ := mul_nonneg two_pos.le (mul_nonneg Am0 E0)
  set β := 32 * E1 X P r * sq * X.total / (X.F i).card with hβ
  have β0 : 0 ≤ β := div_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) E0) sq0) n0.le) card.le
  have near : ∀ n ≤ S.J i, |∑ a ∈ range n, ν a - M (Start S i i n)| ≤ δ := by
    intro n hn
    have p := part n hn α
    have e : ∑ a ∈ range n, ν a = ∑ a ∈ range n, ∑ v ∈ X.F i, beta X st' v a * lin X i α v :=
      sum_congr rfl fun a _ => mlin st' a
    simp only [hM]
    rw [e, pm]
    exact p
  have grow : ∀ kk < i, ∀ I' < S.J kk,
      4 * δ ≤ M (Start S i kk (I' + 1)) - M (Start S i kk I') ∧
      8 * δ * Len S i kk I' ≤ β * (M (Start S i kk (I' + 1)) - M (Start S i kk I')) := by
    intro kk hk I' hI
    have kk' : kk ≤ k := by omega
    set s := Start S i kk I' with hs
    set e := Start S i kk (I' + 1) with he
    set l := Len S i kk I' with hl
    have es : e - s = l := by rw [he, start_succ]; ring
    have lb : 3 / 4 * τ ≤ l := by
      rw [hl, C.len kk kk']
      exact C.old kk kk' I' (by rw [← C.J kk kk']; exact hI)
    have l0 : 0 ≤ l := by linarith
    have c0' : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
    have s0 : 0 ≤ s := by
      have := start_mono S c0' kk (Nat.zero_le I')
      rwa [start_zero] at this
    have eT : e ≤ X.total := by
      have := start_mono S c0' kk (show I' + 1 ≤ S.J kk by omega)
      rwa [start_top S lev kk (by omega), C.tot] at this
    have gl := grow_lin H I km α s e s0 (by linarith) eT
    change |pie X S i i (lin X i α) e - pie X S i i (lin X i α) s
        - (e - s) / (2 * X.total) * ∑ w ∈ X.F i, lin X i α w|
      ≤ (e - s) / (2 * X.total) * (X.F i).card * Am * zeta D Q h i at gl
    rw [es, elin] at gl
    set Δ := M e - M s with hΔ
    have ΔL : l / X.total * sm / 2 ≤ Δ := by
      have small : Am * (X.F i).card * zeta D Q h i ≤ sm / 2 := by
        refine (mul_le_mul_of_nonneg_right hcoef ζ0).trans ?_
        have h3 := mul_le_mul_of_nonneg_right sqζ sm0.le
        calc sq * sm * zeta D Q h i = (sq * zeta D Q h i) * sm := by ring
          _ ≤ 1 / 2 * sm := h3
          _ = sm / 2 := by ring
      have k0 : 0 ≤ l / (2 * X.total) := div_nonneg l0 (by positivity)
      have h1 := mul_le_mul_of_nonneg_left small k0
      have h2 : l / (2 * X.total) * (X.F i).card * Am * zeta D Q h i ≤ l / (2 * X.total) * (sm / 2) :=
        le_trans (le_of_eq (by ring)) h1
      have c := (abs_le.1 (gl.trans h2)).1
      have e1 : Δ = 2 * (pie X S i i (lin X i α) e - pie X S i i (lin X i α) s) := by
        simp only [hΔ, hM, pm]; ring
      have e2 : l / X.total * sm / 2 = 2 * (l / (2 * X.total) * sm - l / (2 * X.total) * (sm / 2)) := by ring
      rw [e1, e2]
      linarith
    -- the sizes
    have Fs : Am * (X.F i).card ≤ sq * sm := hcoef
    have lM : 3 / 2 * P.M i ≤ l * (X.F i).card / X.total := by
      have m := div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right lb card.le) n0.le
      rw [show 3 / 4 * τ * (X.F i).card / X.total = 3 / 4 * (τ * (X.F i).card / X.total) by ring, τF] at m
      linarith
    have big : 16 * (sq * E1 X P r) ≤ l * (X.F i).card / X.total := by
      have h1 : sq * E1 X P r ≤ Q / 100 * E1 X P r := mul_le_mul_of_nonneg_right sqQ E0
      have h2 : Q * E1 X P r ≤ E1 X P r * Q ^ 8 := by
        rw [mul_comm]
        refine mul_le_mul_of_nonneg_left ?_ E0
        calc Q = Q ^ 1 := (pow_one Q).symm
          _ ≤ Q ^ 8 := pow_le_pow_right₀ (by linarith [H.Q100]) (by norm_num)
      linarith [Mpos]
    set F : ℝ := ((X.F i).card : ℝ) with hF
    have F0 : 0 < F := card
    have four : 4 * δ ≤ Δ := by
      refine le_trans ?_ ΔL
      have h1 : 4 * δ * F ≤ l / X.total * sm / 2 * F := by
        have h2 := mul_le_mul_of_nonneg_left Fs (show 0 ≤ 8 * E1 X P r by linarith)
        have h3 := mul_le_mul_of_nonneg_right big sm0.le
        calc 4 * δ * F = 8 * E1 X P r * (Am * F) := by rw [hδ]; ring
          _ ≤ 8 * E1 X P r * (sq * sm) := h2
          _ = (16 * (sq * E1 X P r) * sm) / 2 := by ring
          _ ≤ (l * F / X.total * sm) / 2 := div_le_div_of_nonneg_right h3 two_pos.le
          _ = l / X.total * sm / 2 * F := by ring
      exact le_of_mul_le_mul_right h1 F0
    refine ⟨four, ?_⟩
    have h1 : 8 * δ * l ≤ β * (l / X.total * sm / 2) := by
      have e1 : β * (l / X.total * sm / 2) = 16 * E1 X P r * l * (sq * sm) / F := by
        rw [hβ]; field_simp; ring
      rw [e1, le_div_iff₀ F0]
      have h2 := mul_le_mul_of_nonneg_left Fs
        (show 0 ≤ 16 * E1 X P r * l from mul_nonneg (by linarith) l0)
      calc 8 * δ * l * F = 16 * E1 X P r * l * (Am * F) := by rw [hδ]; ring
        _ ≤ 16 * E1 X P r * l * (sq * sm) := h2
    exact h1.trans (mul_le_mul_of_nonneg_left ΔL β0)
  have bd := boundaries S st' i J up lev C.c0 (fun b hb => cpos b (by rwa [J] at hb)) z z' μ ν M dens dens' old
    (fun a => if_neg (by omega)) (fun a => if_neg (by omega)) new z'0 ν0 (X.total:ℝ) C.tot totN hM' δ β δ0 β0
    near grow
  -- how far that is, in the units of the levels
  have step_small : ∀ j ≤ i, ∀ kk ≤ i, ∀ a ≤ S.J kk, |Start st' i kk a - Start S i kk a| ≤ mv X P D Q j := by
    intro j hj kk hk a ha
    refine (bd kk hk a ha).trans ?_
    have kQ : (kk:ℝ) ≤ Q := by
      have : (kk:ℝ) ≤ X.m := by exact_mod_cast le_trans hk im
      linarith [H.mQ]
    have h1 : (kk:ℝ) * β ≤ Q ^ 4 * X.total / (X.F i).card := by
      rw [hβ, ← mul_div_assoc]
      refine div_le_div_of_nonneg_right ?_ card.le
      rw [show (kk:ℝ) * (32 * E1 X P r * sq * X.total) = ((kk:ℝ) * (32 * E1 X P r) * sq) * X.total by ring]
      refine mul_le_mul_of_nonneg_right ?_ n0.le
      have a1 : (kk:ℝ) * (32 * E1 X P r) ≤ Q * (32 * Q ^ 2) :=
        mul_le_mul kQ (mul_le_mul_of_nonneg_left (E1_le H) (by norm_num)) (by linarith) q.le
      have a2 := mul_le_mul a1 sqQ sq0 (by positivity)
      refine a2.trans ?_
      have : 0 ≤ Q ^ 4 := by positivity
      nlinarith
    refine h1.trans ?_
    have h2 : Q ^ 4 * X.total / (X.F i).card = Q ^ 4 * τ / (2 * P.M i) := by
      rw [hτ]; unfold tau; field_simp
    rw [h2]
    unfold mv
    have Ta := T_anti (X := X) (P := P) H hj i1 imi
    have T0 := T_pos H (le_trans hj imi)
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have h3 : Q ^ 4 * Q ^ (2 * D + 6) ≤ P.M i := by
      refine le_trans (le_of_eq ?_) M0
      rw [← pow_add]; congr 1; omega
    calc Q ^ 4 * τ * (2 * Q ^ (2 * D + 6)) = 2 * (τ * (Q ^ 4 * Q ^ (2 * D + 6))) := by ring
      _ ≤ 2 * (T X P j * P.M i) :=
        mul_le_mul_of_nonneg_left (mul_le_mul Ta h3 (by positivity) T0.le) two_pos.le
      _ = T X P j * (2 * P.M i) := by ring
  -- the invariant
  refine ⟨levN, fun b hb => cpos b (by rwa [J] at hb), totN, ?_, fams, ?_, ?_⟩
  · intro b hb
    have := dens' b hb
    rw [← this]
    exact sum_congr rfl fun j hj => congrArg (· / _) (if_pos (show j ≤ i by have := mem_range.1 hj; omega)).symm
  · intro j j1 ji a ha
    have Je : (run X P j).J j = st'.J j := ((run_keep X P ji).1 j le_rfl).1.symm
    have ha' : a ≤ S.J j := by rw [← J, ← Je]; exact ha
    have s := step_small j ji j ji a ha'
    rcases lt_or_eq_of_le ji with c | c
    · have jk : j ≤ k := by omega
      have m := I.moves j j1 jk a ha
      rw [← C.start j jk] at m
      have t := abs_sub_le (Start st' i j a) (Start S i j a) (Start (cut X P j) j j a)
      have e : ((i - j + 1 : ℕ) : ℝ) = ((k - j + 1 : ℕ) : ℝ) + 1 := by
        rw [show i - j + 1 = (k - j + 1) + 1 by omega, Nat.cast_add, Nat.cast_one]
      rw [e, add_mul, one_mul]
      linarith
    · rw [c] at s ⊢
      have e' : i - i + 1 = 1 := by omega
      rw [e', Nat.cast_one, one_mul]
      exact s
  · intro a ha
    have haS : a < S.J i := by rwa [J] at ha
    have hb' : a < before st τ (st.J k) := by
      rwa [show S.J i = before st τ (st.J k) from refine_J_top st k τ] at haS
    have ub : S.up i a < st.J k := refine_up_lt st k τ a hb'
    set b := S.up i a with hb
    have lS : Len S i i a = st.c b / cnt st τ b := by
      rw [len_top _ _ _ haS]; exact refine_c st k τ a
    have lst : Len st k k b = st.c b := len_top _ _ _ ub
    have lN : ∀ j ≤ i, Len S i i a - 2 * mv X P D Q j ≤ Len st' i i a := by
      intro j hj
      have m1 := (abs_le.1 (step_small j hj i le_rfl a (by omega))).2
      have m2 := (abs_le.1 (step_small j hj i le_rfl (a + 1) (by omega))).1
      rw [start_succ, start_succ] at m2
      linarith
    rcases Nat.lt_or_ge (cnt st τ b) 2 with c | c
    · have c1 : cnt st τ b = 1 := by have := cnt_pos st τ b; omega
      obtain ⟨j, jk, lbj⟩ := I.lb b ub
      refine ⟨j, by omega, ?_⟩
      have := lN j (by omega)
      rw [lS, c1, Nat.cast_one, div_one, ← lst] at this
      have e : ((i - j + 1 : ℕ) : ℝ) = ((k - j + 1 : ℕ) : ℝ) + 1 := by
        rw [show i - j + 1 = (k - j + 1) + 1 by omega, Nat.cast_add, Nat.cast_one]
      rw [e]
      linarith
    · refine ⟨i, le_rfl, ?_⟩
      have Ti : T X P i = τ := if_neg (by omega)
      have big : τ ≤ Len S i i a := by
        rw [lS]
        have cp : (0:ℝ) < cnt st τ b := by exact_mod_cast cnt_pos st τ b
        rw [le_div_iff₀ cp]
        have fl : cnt st τ b = ⌊st.c b / τ⌋₊ := by unfold cnt at c ⊢; omega
        have x0 : 0 ≤ st.c b / τ := div_nonneg (I.cpos b ub).le τ0.le
        have := Nat.floor_le x0
        rw [← fl, le_div_iff₀ τ0] at this
        linarith
      have := lN i le_rfl
      rw [Ti, Nat.sub_self, zero_add, Nat.cast_one, mul_one]
      linarith

/-- **Section 6**: the invariant holds after every step. -/
theorem inv_all (H : Hyp X P D Q r h) : ∀ k ≤ X.mi, Inv X P D Q h k := by
  intro k
  induction k with
  | zero => exact fun _ => inv_zero H
  | succ k ih => exact fun km => inv_succ H (ih (by omega)) (by omega)

end SmallPower.Plan
