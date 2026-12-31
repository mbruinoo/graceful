import Mathlib
import SmallPower.Transfer

/-!
# Planned times and planned slots, and how many there are before a moment (section 7)
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-! ## Planned times -/

/-- the orientation of a set -/
noncomputable def orient (X : Data W) (P : Par) (w : W) : Bool := (chs X P (X.fam w) w).1

/-- the planned time of a set, in the last clock -/
noncomputable def ptime (X : Data W) (P : Par) (w : W) : ℝ :=
  if X.fam w ≤ X.mi then Start (run X P X.mi) X.mi (X.fam w) (grp X (run X P X.mi) w)
  else dtime X P (baseSt X P (X.fam w)) (X.fam w) (chs X P (X.fam w)) w

/-- the planned time and the orientation of the parent; `U*` is at time `0` with orientation `+` -/
noncomputable def ppar (X : Data W) (P : Par) (w : W) : ℝ :=
  match X.p w with
  | none => 0
  | some v => ptime X P v

noncomputable def porr (X : Data W) (P : Par) (w : W) : Bool :=
  match X.p w with
  | none => false
  | some v => orient X P v

/-- the planned slot of the edges from `w` to its parent -/
noncomputable def slot (X : Data W) (P : Par) (w : W) : ℝ :=
  if orient X P w = porr X P w then (ppar X P w + ptime X P w) / 2
  else X.total - |ptime X P w - ppar X P w| / 2

/-- the moment of the parent's family at which the parent of a set drafted into stretch `a` stands -/
def gm (S : St W) (j : ℕ) (σ : Bool) (a : ℕ) : ℕ := min (if parity a = σ then a else a + 1) (S.J j - 1)

theorem gm_mono (S : St W) (j : ℕ) (σ : Bool) : Monotone (gm S j σ) :=
  monotone_nat_of_le_succ fun a => by
    unfold gm
    refine min_le_min ?_ le_rfl
    split <;> split <;> omega

/-- what a run records for the sets of an inner family -/
theorem run_records (H : Hyp X P D Q r h) {w : W} (wm : X.fam w ≤ X.mi) :
    (run X P X.mi).sig w = (chs X P (X.fam w) w).1 ∧
    (run X P X.mi).dint w = locate (clk X P (X.fam w)) (X.fam w)
      (dtime X P (baseSt X P (X.fam w)) (X.fam w) (chs X P (X.fam w)) w) := by
  have j1 := (X.fam_pos w).1
  obtain ⟨k, hk⟩ : ∃ k, X.fam w = k + 1 := ⟨X.fam w - 1, by omega⟩
  obtain ⟨s, d, _⟩ := (run_keep X P wm).2 w le_rfl
  have eb : baseSt X P (k + 1) = run X P k := by
    have : baseSt X P (k + 1) = run X P (k + 1 - 1) := if_pos (by omega)
    simpa using this
  have ec : clk X P (k + 1) = cut X P (k + 1) := if_pos (by omega)
  have mem : X.fam w = k + 1 := hk
  have e : chs X P (k + 1) = chosen X P k := by
    unfold chs chosen; rw [eb]
  rw [s, d, hk, eb, ec, e]
  refine ⟨if_pos mem, ?_⟩
  unfold dtime
  rw [Nat.add_sub_cancel]
  exact if_pos mem

/-- what is known of each set of family `i` once the drafts are fixed -/
structure SetOK (X : Data W) (P : Par) (i : ℕ) (w : W) : Prop where
  lt : (chs X P i w).2.1 < (clk X P i).J (X.cls w)
  lo : Start (clk X P i) i (X.cls w) (chs X P i w).2.1 < dtime X P (baseSt X P i) i (chs X P i) w
  hi : dtime X P (baseSt X P i) i (chs X P i) w < Start (clk X P i) i (X.cls w) ((chs X P i w).2.1 + 1)
  psig : psig X (baseSt X P i) w = porr X P w
  other : orient X P w ≠ porr X P w → (chs X P i w).2.1 + 1 = (clk X P i).J (X.cls w)
  /-- the parent stands at the moment `gm`, in the last clock -/
  par : ppar X P w = Start (run X P X.mi) X.mi (X.cls w)
    (gm (clk X P i) (X.cls w) (orient X P w) (chs X P i w).2.1)
  gmle : gm (clk X P i) (X.cls w) (orient X P w) (chs X P i w).2.1 < (clk X P i).J (X.cls w)

theorem setOK (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {w : W} (hw : w ∈ X.F i) :
    SetOK X P i w := by
  have C := clockOK H i1 im
  have I := inv_all H X.mi le_rfl
  have fw : X.fam w = i := (mem_filter.1 hw).2
  have or : orient X P w = (chs X P i w).1 := by unfold orient; rw [fw]
  have clsi : X.cls w < i := by have := X.cls_lt w; rwa [fw] at this
  obtain ⟨_, Gq, Gk, _⟩ := C.G
  have pos' := Gk w hw
  have lt : (chs X P i w).2.1 < (clk X P i).J (X.cls w) := by
    rw [C.AN _ clsi]; exact kid_lt C.K hw _ _ pos'
  set a := (chs X P i w).2.1 with ha
  set σ := (chs X P i w).1 with hσ
  set S := clk X P i with hS
  set base := baseSt X P i with hbase
  have c0 : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
  have len0 : 0 < Len S i (X.cls w) a := by
    obtain ⟨b, hb, e⟩ := C.lev.anc_surj i le_rfl _ clsi.le a lt
    exact sum_pos (fun x hx => C.c0 x (mem_range.1 (mem_filter.1 hx).1)) ⟨b, mem_filter.2 ⟨mem_range.2 hb, e⟩⟩
  have d : dtime X P base i (chs X P i) w
      = Start S i (X.cls w) a + ((chs X P i w).2.2 + 1 / 2) / P.N * Len S i (X.cls w) a := by
    obtain ⟨s1, s2⟩ := C.start _ clsi a
    unfold dtime pos
    rw [← ha, s1, s2]
  have Nr : (0:ℝ) < P.N := by exact_mod_cast H.N0
  have q1 : ((chs X P i w).2.2 : ℝ) + 1 ≤ P.N := by exact_mod_cast Gq w hw
  have q0 : (0:ℝ) ≤ (chs X P i w).2.2 := Nat.cast_nonneg _
  have f0 : (0:ℝ) < ((chs X P i w).2.2 + 1 / 2) / P.N := div_pos (by linarith) Nr
  have f1 : (((chs X P i w).2.2 : ℝ) + 1 / 2) / P.N < 1 := by rw [div_lt_one Nr]; linarith
  have lo : Start S i (X.cls w) a < dtime X P base i (chs X P i) w := by
    rw [d]; linarith [mul_pos f0 len0]
  have hi : dtime X P base i (chs X P i) w < Start S i (X.cls w) (a + 1) := by
    rw [d, start_succ]
    have := mul_lt_mul_of_pos_right f1 len0
    linarith
  -- the parent
  have main : psig X base w = porr X P w ∧ (σ ≠ porr X P w → a + 1 = S.J (X.cls w))
      ∧ ppar X P w = Start (run X P X.mi) X.mi (X.cls w) (gm S (X.cls w) σ a)
      ∧ gm S (X.cls w) σ a < S.J (X.cls w) := by
    cases e : X.p w with
    | none =>
      have c0' : X.cls w = 0 := cls_none e
      have J1 : S.J 0 = 1 := by rw [C.AN 0 (by omega), C.K.one]
      have p0 : porr X P w = false := by unfold porr; rw [e]
      have g0 : gm S (X.cls w) σ a = 0 := by
        unfold gm; rw [c0', J1]; omega
      refine ⟨by unfold psig; rw [e, p0], fun _ => ?_, ?_, ?_⟩
      · rw [c0', J1] at lt ⊢; omega
      · unfold ppar; rw [e, g0, start_zero]
      · rw [g0, c0', J1]; omega
    | some v =>
      have cv : X.cls w = X.fam v := cls_some e
      set j := X.fam v with hj
      have j1 : 1 ≤ j := (X.fam_pos v).1
      have jm : j ≤ X.mi := (X.par_lt w v e).2
      have ji : j < i := by omega
      have vF : v ∈ X.F j := mem_filter.2 ⟨mem_univ _, hj.symm⟩
      obtain ⟨Je, agree⟩ := C.agree j j1 ji jm
      obtain ⟨be, se⟩ := agree v vF
      have or_v : orient X P v = (run X P X.mi).sig v := by
        unfold orient; rw [(run_records H (w := v) (by rw [← hj]; exact jm)).1]
      have se' : base.sig v = (run X P X.mi).sig v := by
        rw [← hbase] at se
        rw [se, (grp_keep (X := X) (P := P) jm v (le_of_eq hj.symm)).2.2.2]
      have p1 : porr X P w = base.sig v := by unfold porr; rw [e]; dsimp only; rw [or_v, se']
      have psg : psig X base w = porr X P w := by unfold psig; rw [e, p1]
      -- the parent's family in the three states
      have JR : (run X P X.mi).J j = S.J j := by
        rw [C.AN j ji, ← hbase] at *
        rw [Je]; exact ((run_keep X P jm).1 j le_rfl).1
      have beR : ∀ b, beta X base v b = beta X (run X P X.mi) v b := fun b => by
        rw [← hbase] at be
        rw [be b, beta_keep X P jm v (le_of_eq hj.symm)]
      obtain ⟨gR, _, _, _⟩ := grp_keep (X := X) (P := P) jm v (le_of_eq hj.symm)
      have F := I.fam j j1 jm
      have gJ : grp X (run X P X.mi) v < S.J j := by
        rw [← JR, gR, ((run_keep X P jm).1 j le_rfl).1]; exact F.grpJ v vF
      have baseJ : base.J j = S.J j := by rw [C.AN j ji]
      have key : (σ ≠ base.sig v → a + 1 = S.J j) ∧ grp X (run X P X.mi) v = gm S j σ a := by
        have k := pos'
        unfold kid at k
        rw [e] at k
        dsimp only at k
        rw [← hj, baseJ] at k
        try rw [← hσ] at k
        try rw [← ha] at k
        rw [cv] at lt
        by_cases last : a + 1 = S.J j
        · rw [if_pos last, beR] at k
          refine ⟨fun _ => last, ?_⟩
          have g : grp X (run X P X.mi) v = a := by
            unfold beta at k
            by_cases ex : extra X (run X P X.mi) v
            · have ex2 := ex.2
              rw [← hj, JR] at ex2
              have := ex.1
              unfold grp
              rw [if_neg this, ← hj, JR, if_neg (by omega)]
              omega
            · rw [if_neg ex] at k
              by_cases c1 : a = grp X (run X P X.mi) v
              · exact c1.symm
              by_cases c2 : a + 1 = grp X (run X P X.mi) v
              · omega
              rw [if_neg c1, if_neg c2] at k
              norm_num at k
          rw [g]; unfold gm
          have : S.J j - 1 = a := by omega
          rw [this]
          split <;> omega
        · rw [if_neg last] at k
          by_cases s : σ = base.sig v
          swap
          · rw [if_neg s] at k; exact absurd k (lt_irrefl _)
          rw [if_pos s, beR] at k
          refine ⟨fun x => absurd s x, ?_⟩
          have ex : ¬ extra X (run X P X.mi) v := by
            intro ex
            unfold beta at k
            rw [if_pos ex, ← hj, JR, if_neg last] at k
            exact lt_irrefl _ k
          have sg : (run X P X.mi).sig v = parity (grp X (run X P X.mi) v) := by
            have dJ : (run X P X.mi).dint v < S.J j := by
              have := gJ
              unfold grp at this
              split at this
              · exact this
              · split at this
                · omega
                · exact this
            unfold extra at ex
            rw [← hj, JR] at ex
            unfold grp
            rw [← hj, JR]
            split
            · assumption
            · next c =>
              have flip : parity ((run X P X.mi).dint v + 1) = !parity ((run X P X.mi).dint v) := by
                unfold parity
                rcases Nat.mod_two_eq_zero_or_one ((run X P X.mi).dint v) with c | c <;> simp [c, Nat.add_mod]
              rw [if_pos (show (run X P X.mi).dint v + 1 < S.J j by
                have : (run X P X.mi).dint v + 1 ≠ S.J j := fun x => ex ⟨c, x⟩
                omega), flip]
              revert c
              cases (run X P X.mi).sig v <;> cases parity ((run X P X.mi).dint v) <;> simp
          have pg : parity (grp X (run X P X.mi) v) = σ := by rw [← sg, ← se', s]
          have two : a = grp X (run X P X.mi) v ∨ a + 1 = grp X (run X P X.mi) v := by
            by_contra c
            rw [not_or] at c
            unfold beta at k
            rw [if_neg ex, if_neg c.1, if_neg c.2, add_zero] at k
            exact lt_irrefl _ k
          unfold gm
          have flip : parity (a + 1) = !parity a := by
            unfold parity
            rcases Nat.mod_two_eq_zero_or_one a with c | c <;> simp [c, Nat.add_mod]
          rcases two with c | c
          · rw [if_pos (by rw [c]; exact pg), ← c]; omega
          · rw [if_neg (by rw [← pg, ← c, flip]; cases parity a <;> simp), c]
            omega
      refine ⟨psg, fun x => ?_, ?_, ?_⟩
      · rw [cv]; exact key.1 (by rw [← p1]; exact x)
      · rw [cv, ← key.2]
        unfold ppar ptime
        rw [e]
        dsimp only
        rw [if_pos (show X.fam v ≤ X.mi by rw [← hj]; exact jm), ← hj]
      · rw [cv, ← key.2]; exact gJ
  obtain ⟨m1, m2, m3, m4⟩ := main
  refine ⟨lt, lo, hi, m1, fun x => ?_, ?_, ?_⟩
  · rw [or] at x; exact m2 x
  · rw [or]; exact m3
  · rw [or]; exact m4

/-- planned and drafted times are close, and so are the parent's time and the moment of the drafting clock -/
theorem close (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {w : W} (hw : w ∈ X.F i) :
    |ptime X P w - dtime X P (baseSt X P i) i (chs X P i) w|
        ≤ (if i ≤ X.mi then (2 + 1 / 100) * tau X P i else 0) ∧
    |ppar X P w - Start (clk X P i) i (X.cls w)
        (gm (clk X P i) (X.cls w) (orient X P w) (chs X P i w).2.1)|
        ≤ (if i ≤ X.mi then tau X P i / 100 else 0) := by
  have C := clockOK H i1 im
  have O := setOK H i1 im hw
  have fw : X.fam w = i := (mem_filter.1 hw).2
  have clsi : X.cls w < i := by have := X.cls_lt w; rwa [fw] at this
  by_cases imi : i ≤ X.mi
  swap
  · rw [if_neg imi, if_neg imi]
    have e1 : ptime X P w = dtime X P (baseSt X P i) i (chs X P i) w := by
      unfold ptime; rw [fw, if_neg imi]
    have ec : clk X P i = padSt X.mi (run X P X.mi) := if_neg imi
    have jm : X.cls w ≤ X.mi := by
      unfold Data.cls
      cases e : X.p w with
      | none => exact Nat.zero_le _
      | some v => exact (X.par_lt w v e).2
    have e2 : ∀ g, Start (clk X P i) i (X.cls w) g = Start (run X P X.mi) X.mi (X.cls w) g := fun g => by
      rw [ec, pad_Start _ _ i (by omega) _ clsi.le, min_eq_left jm]
    rw [e1, O.par, e2, sub_self, sub_self, abs_zero]
    exact ⟨le_rfl, le_rfl⟩
  rw [if_pos imi, if_pos imi]
  have τ0 := tau_pos H i1 imi
  refine ⟨?_, by rw [O.par]; exact moved H i1 imi clsi.le _ O.gmle.le⟩
  set S := clk X P i with hS
  set δ := dtime X P (baseSt X P i) i (chs X P i) w with hδ
  set τ := tau X P i with hτ
  set R := run X P X.mi with hR
  have c0 : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
  obtain ⟨_, dn⟩ := run_records H (w := w) (by rw [fw]; exact imi)
  rw [fw, ← hS, ← hδ, ← hR] at dn
  -- the interval of level `i` of the draft
  have δ0 : 0 ≤ δ := by
    have : 0 ≤ Start S i (X.cls w) (chs X P i w).2.1 := by
      have := start_mono S c0 (X.cls w) (Nat.zero_le (chs X P i w).2.1)
      rwa [start_zero] at this
    exact this.trans O.lo.le
  have len0 : ∀ a < S.J i, 0 < Len S i i a := fun a ha => by rw [len_top _ _ _ ha]; exact C.c0 a ha
  have δT : δ < Start S i i (S.J i) := by
    have e1 : Start S i i (S.J i) = Start S i (X.cls w) (S.J (X.cls w)) := by
      rw [start_top S C.lev i le_rfl, start_top S C.lev _ clsi.le]
    rw [e1]
    exact O.hi.trans_le (start_mono S c0 _ O.lt)
  set d := locate S i δ with hd
  have dJ : d < S.J i := (locate_lt S i len0 δ δ0 _ le_rfl).2 δT
  have up : δ < Start S i i (d + 1) := (locate_lt S i len0 δ δ0 (d + 1) dJ).1 (by omega)
  have low : Start S i i d ≤ δ := by
    by_contra c
    have := (locate_lt S i len0 δ δ0 d dJ.le).2 (not_le.1 c)
    omega
  have J : R.J i = S.J i := by
    have ec : clk X P i = cut X P i := if_pos imi
    rw [hS, ec, hR, ((run_keep X P imi).1 i le_rfl).1]
    obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
    rfl
  set g := grp X R w with hg
  have gd : (g = d ∨ g = d + 1) ∧ g < S.J i := by
    have F := (inv_all H X.mi le_rfl).fam i i1 imi
    have gJ : g < S.J i := by
      have := F.grpJ w hw
      rw [← J, hg, hR, (grp_keep (X := X) (P := P) imi w fw.le).1, ((run_keep X P imi).1 i le_rfl).1]
      exact this
    refine ⟨?_, gJ⟩
    rw [hg]; unfold grp
    rw [dn]
    split
    · exact Or.inl rfl
    · split
      · exact Or.inr rfl
      · exact Or.inl rfl
  have len : ∀ a < S.J i, Len S i i a ≤ 2 * τ := by
    intro a ha
    have F := (inv_all H X.mi le_rfl).fam i i1 imi
    have ec : clk X P i = cut X P i := if_pos imi
    have Ji : (run X P i).J i = S.J i := by rw [← J, hR, ((run_keep X P imi).1 i le_rfl).1]
    have := (F.len a (by rw [Ji]; exact ha)).2
    rwa [← ec] at this
  have near : |Start S i i g - δ| ≤ 2 * τ := by
    rw [abs_le]
    have s1 := start_succ S i i d
    have l1 := len d dJ
    rcases gd.1 with c | c
    · rw [c]; constructor <;> linarith
    · rw [c]
      have s2 := start_succ S i i (d + 1)
      have l2 := len (d + 1) (c ▸ gd.2)
      have l0 := len0 (d + 1) (c ▸ gd.2)
      constructor <;> linarith
  have mv := moved H i1 imi le_rfl g gd.2.le
  rw [← hS, ← hR, ← hτ] at mv
  have T : ptime X P w = Start R X.mi i g := by
    unfold ptime; rw [fw, if_pos imi]
  rw [T]
  refine (abs_sub_le _ (Start S i i g) _).trans ?_
  linarith

end SmallPower.Plan
