import Mathlib
import SmallPower.Rows

/-!
# The clock each family is drafted in, and what has been drafted before a moment

Inner families are drafted during the steps.  The outer families are drafted at the end, in the last clock; to use the
same lemmas, that clock is padded with copies of its finest level.
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-! ## The padded clock -/

def padSt (mi : ℕ) (st : St W) : St W :=
  { st with
    J := fun j => if j ≤ mi then st.J j else st.J mi
    up := fun j b => if j ≤ mi then st.up j b else b }

theorem pad_J_le {mi j : ℕ} (st : St W) (hj : j ≤ mi) : (padSt mi st).J j = st.J j := if_pos hj

theorem pad_J_ge {mi j : ℕ} (st : St W) (hj : mi ≤ j) : (padSt mi st).J j = st.J mi := by
  change (if j ≤ mi then st.J j else st.J mi) = _
  split
  · rw [show j = mi by omega]
  · rfl

theorem pad_anc (mi : ℕ) (st : St W) (ℓ : ℕ) (hℓ : mi ≤ ℓ) : ∀ j ≤ ℓ, ∀ b,
    anc (padSt mi st).up ℓ j b = anc st.up mi (min j mi) b := by
  induction ℓ, hℓ using Nat.le_induction with
  | base =>
    intro j hj b
    rw [min_eq_left hj]
    exact anc_congr (fun i hi => funext fun x => if_pos hi) j b
  | succ ℓ hℓ ih =>
    intro j hj b
    have up : (padSt mi st).up (ℓ + 1) b = b := if_neg (by omega)
    rw [anc]
    split
    · next c =>
      rw [min_eq_right (by omega : mi ≤ j), anc_self]
    · rw [up, ih j (by omega) b]

theorem pad_Len (mi : ℕ) (st : St W) (ℓ : ℕ) (hℓ : mi ≤ ℓ) (j : ℕ) (hj : j ≤ ℓ) (a : ℕ) :
    Len (padSt mi st) ℓ j a = Len st mi (min j mi) a := by
  unfold Len
  rw [pad_J_ge st hℓ]
  exact sum_congr (filter_congr fun b _ => by rw [pad_anc mi st ℓ hℓ j hj]) fun _ _ => rfl

theorem pad_Start (mi : ℕ) (st : St W) (ℓ : ℕ) (hℓ : mi ≤ ℓ) (j : ℕ) (hj : j ≤ ℓ) (a : ℕ) :
    Start (padSt mi st) ℓ j a = Start st mi (min j mi) a :=
  sum_congr rfl fun a _ => pad_Len mi st ℓ hℓ j hj a

theorem pad_levels {mi i : ℕ} (st : St W) (lev : Levels st.J st.up mi) (im : mi ≤ i) :
    Levels (padSt mi st).J (padSt mi st).up i := by
  have lo : ∀ j ≤ mi, (padSt mi st).J j = st.J j := fun j hj => pad_J_le st hj
  have hi : ∀ j, mi ≤ j → (padSt mi st).J j = st.J mi := fun j hj => pad_J_ge st hj
  have up_lo : ∀ j ≤ mi, ∀ b, (padSt mi st).up j b = st.up j b := fun j hj b => if_pos hj
  have up_hi : ∀ j, mi < j → ∀ b, (padSt mi st).up j b = b := fun j hj b => if_neg (by omega)
  refine ⟨by rw [lo 0 (Nat.zero_le _)]; exact lev.one, fun k hk b hb => ?_, fun k hk a ha => ?_, fun k hk => ?_⟩
  · rcases Nat.lt_or_ge k mi with c | c
    · rw [up_lo _ c, lo k c.le]
      rw [lo _ c] at hb
      exact lev.maps k c b hb
    · rw [up_hi _ (by omega), hi k c]
      rwa [hi _ (by omega)] at hb
  · rcases Nat.lt_or_ge k mi with c | c
    · rw [lo k c.le] at ha
      obtain ⟨b, hb, e⟩ := lev.surj k c a ha
      exact ⟨b, by rwa [lo _ c], by rw [up_lo _ c]; exact e⟩
    · rw [hi k c] at ha
      exact ⟨a, by rwa [hi _ (by omega)], up_hi _ (by omega) _⟩
  · intro x y xy
    rcases Nat.lt_or_ge k mi with c | c
    · rw [up_lo _ c, up_lo _ c]
      exact lev.mono k c xy
    · rw [up_hi _ (by omega), up_hi _ (by omega)]
      exact xy

/-! ## The clocks of a family -/

/-- the state family `i` is drafted from -/
noncomputable def baseSt (X : Data W) (P : Par) (i : ℕ) : St W :=
  if i ≤ X.mi then run X P (i - 1) else padSt X.mi (run X P X.mi)

/-- the clock family `i` is drafted in -/
noncomputable def clk (X : Data W) (P : Par) (i : ℕ) : St W :=
  if i ≤ X.mi then cut X P i else padSt X.mi (run X P X.mi)

/-- the drafts of family `i` -/
noncomputable def chs (X : Data W) (P : Par) (i : ℕ) : W → Opt :=
  Classical.epsilon (Good X (baseSt X P i) P.S P.L P.N P.A i)

/-- what is known of the clock of family `i` -/
structure ClockOK (X : Data W) (P : Par) (i : ℕ) : Prop where
  K : ParOK X P (baseSt X P i) i
  G : Good X (baseSt X P i) P.S P.L P.N P.A i (chs X P i)
  lev : Levels (clk X P i).J (clk X P i).up i
  c0 : ∀ b < (clk X P i).J i, 0 < (clk X P i).c b
  AN : ∀ j < i, (clk X P i).J j = (baseSt X P i).J j
  start : ∀ j < i, ∀ a, Start (clk X P i) i j a = Start (baseSt X P i) (i - 1) j a
    ∧ Len (clk X P i) i j a = Len (baseSt X P i) (i - 1) j a
  tot : ∑ b ∈ range ((clk X P i).J i), (clk X P i).c b = X.total
  same : ∀ w ∈ X.F i, ∀ a, betaP X (clk X P i) w a = betaP X (baseSt X P i) w a
  agree : ∀ j, 1 ≤ j → j < i → j ≤ X.mi → (baseSt X P i).J j = (run X P j).J j ∧
    ∀ v ∈ X.F j, (∀ a, beta X (baseSt X P i) v a = beta X (run X P j) v a)
      ∧ (baseSt X P i).sig v = (run X P j).sig v

theorem clockOK (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) : ClockOK X P i := by
  by_cases c : i ≤ X.mi
  · have eb : baseSt X P i = run X P (i - 1) := if_pos c
    have ec : clk X P i = cut X P i := if_pos c
    obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
    have km : k < X.mi := by omega
    have I := inv_all H k km.le
    have C := cutOK H I km
    have K := parOK H I km
    simp only [Nat.add_sub_cancel] at eb
    have G : Good X (baseSt X P (k + 1)) P.S P.L P.N P.A (k + 1) (chs X P (k + 1)) := by
      unfold chs
      exact Classical.epsilon_spec (by rw [eb]; exact exists_good H i1 im K)
    refine ⟨by rw [eb]; exact K, G, by rw [ec]; exact C.lev, by rw [ec]; exact C.c0,
      fun j hj => by rw [eb, ec]; exact C.J j (by omega),
      fun j hj a => by rw [eb, ec, Nat.add_sub_cancel]; exact ⟨C.start j (by omega) a, C.len j (by omega) a⟩,
      by rw [ec]; exact C.tot, fun w hw a => ?_, fun j j1 ji _ => ?_⟩
    · rw [eb, ec]
      exact betaP_keep (le_of_eq (mem_filter.1 hw).2) _ (fun v hv a => beta_cut v hv a) a
    · have jk : j ≤ k := by omega
      rw [eb]
      refine ⟨((run_keep X P jk).1 j le_rfl).1, fun v hv => ?_⟩
      have fv : X.fam v ≤ j := le_of_eq (mem_filter.1 hv).2
      exact ⟨fun a => beta_keep X P jk v fv a, (grp_keep (X := X) (P := P) jk v fv).2.2.2⟩
  · have eb : baseSt X P i = padSt X.mi (run X P X.mi) := if_neg c
    have ec : clk X P i = padSt X.mi (run X P X.mi) := if_neg c
    have c' : X.mi < i := not_le.1 c
    have I := inv_all H X.mi le_rfl
    set R := run X P X.mi with hR
    have A1 : 1 ≤ P.A := le_trans H.n0 H.An
    have JA : ∀ j ≤ X.mi, R.J j ≤ P.A := by
      intro j hj
      rcases Nat.eq_zero_or_pos j with z | z
      · rw [z, I.levels.one]; exact A1
      · rw [((run_keep X P hj).1 j le_rfl).1]
        exact (I.fam j z hj).JA
    have K : ParOK X P (padSt X.mi R) i := by
      refine ⟨by rw [pad_J_le R (Nat.zero_le _)]; exact I.levels.one, fun j _ => ?_, fun w _ v e => ?_⟩
      · rcases le_or_gt j X.mi with z | z
        · rw [pad_J_le R z]; exact JA j z
        · rw [pad_J_ge R z.le]; exact JA _ le_rfl
      · have p := (X.par_lt w v e).2
        have j1 := (X.fam_pos v).1
        have F := I.fam _ j1 p
        have vF : v ∈ X.F (X.fam v) := mem_filter.2 ⟨mem_univ _, rfl⟩
        obtain ⟨g, t, Je, _⟩ := grp_keep (X := X) (P := P) p v le_rfl
        have J' : (padSt X.mi R).J (X.fam v) = (run X P (X.fam v)).J (X.fam v) := by
          rw [pad_J_le R p, hR, Je]
        have g' : grp X (padSt X.mi R) v = grp X (run X P (X.fam v)) v := by
          rw [← g, ← hR]
          unfold grp
          rw [pad_J_le R p]
          rfl
        have t' : (padSt X.mi R).th v = (run X P (X.fam v)).th v := by rw [← t]; rfl
        rw [J', g', t']
        exact ⟨(F.th v vF).1, (F.th v vF).2, F.grpJ v vF, F.JA, F.th1 v vF⟩
    have G : Good X (baseSt X P i) P.S P.L P.N P.A i (chs X P i) := by
      unfold chs
      exact Classical.epsilon_spec (by rw [eb]; exact exists_good H i1 im K)
    have lev := pad_levels R I.levels c'.le
    have Ji : (padSt X.mi R).J i = R.J X.mi := pad_J_ge R c'.le
    refine ⟨by rw [eb]; exact K, G, by rw [ec]; exact lev, fun b hb => ?_, fun j _ => by rw [eb, ec],
      fun j hj a => ?_, ?_, fun w _ a => by rw [eb, ec], fun j j1 _ jm => ?_⟩
    · rw [ec] at hb ⊢
      rw [Ji] at hb
      exact I.cpos b hb
    · rw [eb, ec]
      have h1 : X.mi ≤ i - 1 := by omega
      have h2 : j ≤ i - 1 := by omega
      exact ⟨by rw [pad_Start _ _ i c'.le j hj.le, pad_Start _ _ (i - 1) h1 j h2],
        by rw [pad_Len _ _ i c'.le j hj.le, pad_Len _ _ (i - 1) h1 j h2]⟩
    · rw [ec, Ji]
      exact I.tot
    · rw [eb]
      obtain ⟨_, _, Je, _⟩ : True ∧ True ∧ R.J j = (run X P j).J j ∧ True :=
        ⟨trivial, trivial, ((run_keep X P jm).1 j le_rfl).1, trivial⟩
      refine ⟨by rw [pad_J_le R jm]; exact Je, fun v hv => ?_⟩
      have fv : X.fam v ≤ j := le_of_eq (mem_filter.1 hv).2
      refine ⟨fun a => ?_, (grp_keep (X := X) (P := P) jm v fv).2.2.2⟩
      have b := beta_keep X P jm v fv a
      rw [← b, ← hR]
      unfold beta extra grp
      simp only [pad_J_le R (fv.trans jm)]
      rfl

/-! ## The two sorts of sets before a moment have the same expectation -/

/-- the facts about family `j` that the lanes into later families use -/
theorem lanes_half (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (χ : W → ℝ) (hχ : Test X i χ)
    (σ : Bool) (j : ℕ) (hj : j < i) (a : ℕ) :
    ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), χ w * kid X (baseSt X P i) w σ a
      = (∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X (baseSt X P i) w a * χ w) / 2 := by
  have C := clockOK H i1 im
  set base := baseSt X P i with hb
  set cl := (X.F i).filter (fun w => X.cls w = j) with hcl
  have par : 1 ≤ j → ∀ w ∈ cl, ∃ v, X.p w = some v ∧ v ∈ X.F j ∧ j ≤ X.mi := by
    intro j1 w hw
    have e := (mem_filter.1 hw).2
    cases e' : X.p w with
    | none => rw [cls_none e'] at e; omega
    | some v =>
      rw [cls_some e'] at e
      exact ⟨v, rfl, mem_filter.2 ⟨mem_univ _, e⟩, e ▸ (X.par_lt w v e').2⟩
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
    rw [betaP_none _ none]
    simp only [kid, none]
    split <;> ring
  by_cases empty : cl = ∅
  · rw [empty, sum_empty, sum_empty, zero_div]
  have jm : j ≤ X.mi := by
    obtain ⟨w, hw⟩ := nonempty_iff_ne_empty.2 empty
    obtain ⟨_, _, _, jm⟩ := par j1 w hw
    exact jm
  obtain ⟨Je, agree⟩ := C.agree j j1 hj jm
  have F := (inv_all H X.mi le_rfl).fam j j1 jm
  by_cases last : a + 1 = base.J j
  · rw [sum_div]
    refine sum_congr rfl fun w hw => ?_
    obtain ⟨v, e, vF, _⟩ := par j1 w hw
    have fv : X.fam v = j := (mem_filter.1 vF).2
    rw [betaP_some _ e]
    simp only [kid, e, fv, if_pos last]
    ring
  by_cases out : base.J j ≤ a
  · have z : ∀ w ∈ cl, betaP X base w a = 0 ∧ kid X base w σ a = 0 := by
      intro w hw
      obtain ⟨v, e, vF, _⟩ := par j1 w hw
      have fv : X.fam v = j := (mem_filter.1 vF).2
      have b0 : beta X base v a = 0 := by
        refine beta_zero _ v a ?_ (by rw [fv]; exact out)
        exact (C.K.ok w (mem_filter.1 hw).1 v e).2.2.1
      refine ⟨by rw [betaP_some _ e, b0], ?_⟩
      simp only [kid, e, b0, fv, if_neg last]
      split <;> rfl
    rw [sum_eq_zero fun w hw => by rw [(z w hw).2, mul_zero],
      sum_eq_zero fun w hw => by rw [(z w hw).1, zero_mul], zero_div]
  have Je' : base.J j = (run X P j).J j := Je
  have inner : a + 1 < (run X P j).J j := by omega
  obtain ⟨α, hα⟩ := H.childLin i j j1 hj im χ hχ
  have regroup : ∀ g : W → ℝ, ∑ v ∈ X.F j, g v * child X i χ v
      = ∑ w ∈ cl, (match X.p w with | none => 0 | some v => g v) * χ w := by
    intro g
    have maps : ∀ w ∈ cl, X.p w ∈ (X.F j).image some := by
      intro w hw
      obtain ⟨v, e, vF, _⟩ := par j1 w hw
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
      = ∑ v ∈ X.F j, (if base.sig v = σ then beta X base v a else 0) * child X i χ v := by
    rw [sum_filter]
    refine sum_congr rfl fun v hv => ?_
    rw [(agree v hv).2, (agree v hv).1, hα v hv]
    split <;> simp [lin]
  have l2 : ∑ v ∈ X.F j, beta X (run X P j) v a * lin X j α v
      = ∑ v ∈ X.F j, beta X base v a * child X i χ v := by
    refine sum_congr rfl fun v hv => ?_
    rw [(agree v hv).1, hα v hv]
    rfl
  rw [l1, l2, regroup, regroup] at ex
  have r1 : ∑ w ∈ cl, χ w * kid X base w σ a
      = ∑ w ∈ cl, (match X.p w with
          | none => 0
          | some v => if base.sig v = σ then beta X base v a else 0) * χ w := by
    refine sum_congr rfl fun w hw => ?_
    obtain ⟨v, e, vF, _⟩ := par j1 w hw
    have fv : X.fam v = j := (mem_filter.1 vF).2
    simp only [kid, e, fv, if_neg last]
    rw [mul_comm]
    by_cases s : σ = base.sig v
    · rw [if_pos s, if_pos s.symm]
    · rw [if_neg s, if_neg (Ne.symm s)]
  have r2 : ∑ w ∈ cl, betaP X base w a * χ w
      = ∑ w ∈ cl, (match X.p w with | none => 0 | some v => beta X base v a) * χ w := by
    refine sum_congr rfl fun w hw => ?_
    obtain ⟨v, e, _⟩ := par j1 w hw
    rw [betaP_some _ e]
    simp only [e]
  rw [r1, r2]
  exact ex

end SmallPower.Plan
