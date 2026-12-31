import Mathlib
import SmallPower.Times

/-!
# How many planned slots are before a moment (section 7, (b))
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-- a moment before which, in every stretch `a`, lies exactly what is before `q a`, when `q` falls -/
theorem threshold (S : St W) (ℓ j : ℕ) (q : ℕ → ℝ) (q_anti : Antitone q) (J : ℕ)
    (l0 : ∀ a, 0 ≤ Len S ℓ j a) :
    ∃ t, t ≤ Start S ℓ j J ∧ ∀ a < J, ov S ℓ j a t = max 0 (min (q a - Start S ℓ j a) (Len S ℓ j a)) := by
  have mono : Monotone (Start S ℓ j) := monotone_nat_of_le_succ fun a => by
    rw [start_succ]; linarith [l0 a]
  induction J with
  | zero => exact ⟨_, le_rfl, fun a ha => absurd ha (Nat.not_lt_zero _)⟩
  | succ J ih =>
    obtain ⟨t, tJ, ht⟩ := ih
    rcases le_or_gt (q J - Start S ℓ j J) 0 with c | c
    · refine ⟨t, tJ.trans (mono (Nat.le_succ J)), fun a ha => ?_⟩
      rcases Nat.lt_succ_iff_lt_or_eq.1 ha with a1 | a1
      · exact ht a a1
      subst a1
      rw [max_eq_left ((min_le_left _ _).trans c)]
      unfold ov
      rw [min_eq_left tJ, min_eq_left (tJ.trans (mono (Nat.le_succ _))), sub_self]
    set m := min (q J - Start S ℓ j J) (Len S ℓ j J) with hm
    have m0 : 0 ≤ m := le_min c.le (l0 J)
    refine ⟨Start S ℓ j J + m, by rw [start_succ]; linarith [min_le_right (q J - Start S ℓ j J) (Len S ℓ j J)],
      fun a ha => ?_⟩
    rcases Nat.lt_succ_iff_lt_or_eq.1 ha with a1 | a1
    swap
    · subst a1
      rw [max_eq_right m0]
      have h2 : Start S ℓ j a + m ≤ Start S ℓ j (a + 1) := by
        rw [start_succ, hm]; linarith [min_le_right (q a - Start S ℓ j a) (Len S ℓ j a)]
      unfold ov
      rw [min_eq_left h2, min_eq_right (show Start S ℓ j a ≤ Start S ℓ j a + m by linarith)]
      ring
    have e1 : Start S ℓ j (a + 1) ≤ Start S ℓ j J := mono a1
    have full : Len S ℓ j a ≤ q a - Start S ℓ j a := by
      have h1 := q_anti a1.le
      have h2 := start_succ S ℓ j a
      linarith
    rw [min_eq_right full, max_eq_right (l0 a)]
    have h2 := mono (Nat.le_succ a)
    unfold ov
    rw [min_eq_right (show Start S ℓ j (a + 1) ≤ Start S ℓ j J + m by linarith),
      min_eq_right (show Start S ℓ j a ≤ Start S ℓ j J + m by linarith), start_succ]
    ring

theorem threshold_iff (S : St W) (ℓ j a : ℕ) {q t δ : ℝ} (lo : Start S ℓ j a < δ) (hi : δ < Start S ℓ j (a + 1))
    (e : ov S ℓ j a t = max 0 (min (q - Start S ℓ j a) (Len S ℓ j a))) : δ < t ↔ δ < q := by
  have s := start_succ S ℓ j a
  unfold ov at e
  constructor
  · intro c
    have h1 : δ - Start S ℓ j a ≤ min t (Start S ℓ j (a + 1)) - min t (Start S ℓ j a) := by
      rw [min_eq_right (lo.trans c).le]
      exact sub_le_sub_right (le_min c.le hi.le) _
    have h2 : δ - Start S ℓ j a < min t (Start S ℓ j (a + 1)) - min t (Start S ℓ j a) := by
      rw [min_eq_right (lo.trans c).le]
      exact sub_lt_sub_right (lt_min c hi) _
    rw [e] at h2
    rcases le_or_gt (min (q - Start S ℓ j a) (Len S ℓ j a)) 0 with z | z
    · rw [max_eq_left z] at h2; linarith
    · rw [max_eq_right z.le] at h2
      linarith [h2.trans_le (min_le_left _ _)]
  · intro c
    by_contra c'
    rw [not_lt] at c'
    have h1 : min t (Start S ℓ j (a + 1)) - min t (Start S ℓ j a) ≤ max 0 (δ - Start S ℓ j a) := by
      rw [min_eq_left (c'.trans hi.le)]
      rcases le_total t (Start S ℓ j a) with z | z
      · rw [min_eq_left z, sub_self]; exact le_max_left _ _
      · rw [min_eq_right z]; exact le_trans (by linarith) (le_max_right _ _)
    rw [e, max_eq_right (by linarith : (0:ℝ) ≤ δ - Start S ℓ j a)] at h1
    have : δ - Start S ℓ j a < min (q - Start S ℓ j a) (Len S ℓ j a) := lt_min (by linarith) (by linarith)
    linarith [le_max_right 0 (min (q - Start S ℓ j a) (Len S ℓ j a))]

/-! ## Two identities of stretches -/

theorem ramp_two {s l z : ℝ} (l0 : 0 ≤ l) : ramp s l (2 * z - s) + ramp s l (2 * z - s - l) = 2 * ramp s l z := by
  unfold ramp
  rw [← add_div, ← mul_div_assoc]
  refine congrArg (· / l) ?_
  rw [show 2 * z - s - s = 2 * (z - s) by ring, show 2 * z - s - l - s = 2 * (z - s) - l by ring]
  set u := z - s
  rcases le_total u 0 with c | c
  · rw [max_eq_left ((min_le_left _ _).trans (by linarith)), max_eq_left ((min_le_left _ _).trans (by linarith)),
      max_eq_left ((min_le_left _ _).trans c)]
    ring
  rcases le_total l u with c' | c'
  · rw [min_eq_right (by linarith : l ≤ 2 * u), min_eq_right (by linarith : l ≤ 2 * u - l), min_eq_right c',
      max_eq_right l0]
    ring
  rw [min_eq_left c', max_eq_right c]
  rcases le_total (2 * u) l with c2 | c2
  · rw [min_eq_left c2, max_eq_right (by linarith : (0:ℝ) ≤ 2 * u),
      max_eq_left ((min_le_left _ _).trans (by linarith))]
    ring
  · rw [min_eq_right c2, max_eq_right l0, min_eq_left (by linarith : 2 * u - l ≤ l),
      max_eq_right (by linarith : 0 ≤ 2 * u - l)]
    ring

theorem ramp_flip {s l z : ℝ} (l0 : 0 < l) : 1 - ramp s l (s + 2 * (s + l - z)) = ramp s l (2 * z - s - l) := by
  unfold ramp
  rw [eq_div_iff l0.ne', sub_mul, one_mul, div_mul_cancel₀ _ l0.ne',
    show s + 2 * (s + l - z) - s = 2 * (s + l - z) by ring, show 2 * z - s - l - s = 2 * (z - s) - l by ring]
  rcases le_total (2 * (s + l - z)) 0 with c | c
  · rw [max_eq_left ((min_le_left _ _).trans c), min_eq_right (by linarith : l ≤ 2 * (z - s) - l),
      max_eq_right l0.le, sub_zero]
  rcases le_total l (2 * (s + l - z)) with c' | c'
  · rw [min_eq_right c', max_eq_right l0.le, max_eq_left ((min_le_left _ _).trans (by linarith)), sub_self]
  rw [min_eq_left c', max_eq_right c, min_eq_left (by linarith : 2 * (z - s) - l ≤ l),
    max_eq_right (by linarith : 0 ≤ 2 * (z - s) - l)]
  ring

/-! ## The lanes -/

/-- the slot a set would have with the times of its own family's clock -/
noncomputable def mslot (X : Data W) (P : Par) (i : ℕ) (w : W) : ℝ :=
  let π := Start (clk X P i) i (X.cls w) (gm (clk X P i) (X.cls w) (orient X P w) (chs X P i w).2.1)
  let δ := dtime X P (baseSt X P i) i (chs X P i) w
  if orient X P w = porr X P w then (π + δ) / 2 else X.total - (δ - π) / 2

/-- what one lane is expected to hold before `z` -/
noncomputable def model (X : Data W) (P : Par) (i j : ℕ) (σ sm : Bool) (z : ℝ) : ℝ :=
  ∑ w ∈ lane X (baseSt X P i) i j σ sm, val X 3 w *
    ∑ a ∈ range ((clk X P i).J j), kid X (baseSt X P i) w σ a *
      ramp (Start (clk X P i) i j a) (Len (clk X P i) i j a)
        (if sm then 2 * z - Start (clk X P i) i j (gm (clk X P i) j σ a)
          else 2 * z - Start (clk X P i) i j a - Len (clk X P i) i j a)

theorem stretch_pos (H : Hyp X P D Q r h) {i j : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (ji : j < i) {a : ℕ}
    (ha : a < (clk X P i).J j) : 0 < Len (clk X P i) i j a := by
  have C := clockOK H i1 im
  obtain ⟨b, hb, e⟩ := C.lev.anc_surj i le_rfl j ji.le a ha
  exact sum_pos (fun x hx => C.c0 x (mem_range.1 (mem_filter.1 hx).1)) ⟨b, mem_filter.2 ⟨mem_range.2 hb, e⟩⟩

theorem lane_mem (H : Hyp X P D Q r h) {i j : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {σ sm : Bool} {w : W}
    (hw : w ∈ lane X (baseSt X P i) i j σ sm) :
    w ∈ X.F i ∧ X.cls w = j ∧ (σ == porr X P w) = sm := by
  unfold lane at hw
  obtain ⟨wF, c, s⟩ := mem_filter.1 hw
  exact ⟨wF, c, by rw [← (setOK H i1 im wF).psig]; exact s⟩

/-- a lane, one orientation, against its model -/
theorem lane_slots (H : Hyp X P D Q r h) {i j : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (ji : j < i) (σ sm : Bool)
    (z : ℝ) :
    |(∑ w ∈ (lane X (baseSt X P i) i j σ sm).filter (fun w => orient X P w = σ ∧ mslot X P i w < z), val X 3 w)
        - model X P i j σ sm z| ≤ 4 * (chooseErr P.N P.A r + 1) := by
  have C := clockOK H i1 im
  set S := clk X P i with hS
  set base := baseSt X P i with hbase
  set ch := chs X P i with hch
  set δ := dtime X P base i ch with hδ
  set L := lane X base i j σ sm with hL
  set e1 : ℝ := chooseErr P.N P.A r + 1 with he1
  have e10 : 0 ≤ e1 := by rw [he1]; unfold chooseErr; positivity
  have l0 : ∀ a, 0 ≤ Len S i j a := fun a => len_nonneg S (fun b hb => (C.c0 b hb).le) _ _
  have or : ∀ w ∈ X.F i, orient X P w = (ch w).1 := fun w hw => by
    unfold orient; rw [(mem_filter.1 hw).2]
  have row : ∀ t, |(∑ w ∈ L.filter (fun w => (ch w).1 = σ ∧ δ w < t), val X 3 w)
      - ∑ w ∈ L, val X 3 w * ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a)|
      ≤ 2 * e1 := by
    intro t
    have := lane_row H i1 im 3 σ sm j ji t
    rw [← hbase, ← hch, ← hS, ← hL, ← hδ] at this
    have s2 : scl P 3 = 2 := rfl
    rwa [s2] at this
  have mem : ∀ w ∈ L, w ∈ X.F i ∧ X.cls w = j ∧ (σ == porr X P w) = sm := fun w hw => lane_mem H i1 im hw
  have info : ∀ w ∈ L, (ch w).1 = σ → (ch w).2.1 < S.J j ∧ Start S i j (ch w).2.1 < δ w
      ∧ δ w < Start S i j ((ch w).2.1 + 1) := by
    intro w hw _
    obtain ⟨wF, c, _⟩ := mem w hw
    have O := setOK H i1 im wF
    rw [← c]
    exact ⟨O.lt, O.lo, O.hi⟩
  cases sm
  swap
  · -- same orientation as the parent
    set q : ℕ → ℝ := fun a => 2 * z - Start S i j (gm S j σ a) with hq
    have anti : Antitone q := fun a b ab => by
      have := start_mono S (ℓ := i) (fun b hb => (C.c0 b hb).le) j (gm_mono S j σ ab)
      simp only [hq]; linarith
    obtain ⟨t, _, ht⟩ := threshold S i j q anti (S.J j) l0
    have same : ∑ w ∈ L.filter (fun w => orient X P w = σ ∧ mslot X P i w < z), val X 3 w
        = ∑ w ∈ L.filter (fun w => (ch w).1 = σ ∧ δ w < t), val X 3 w := by
      refine sum_congr (filter_congr fun w hw => ?_) fun _ _ => rfl
      obtain ⟨wF, c, sm'⟩ := mem w hw
      rw [or w wF]
      refine and_congr_right fun s => ?_
      have pr : porr X P w = σ := (beq_iff_eq.1 sm').symm
      obtain ⟨lt, lo, hi⟩ := info w hw s
      have m : mslot X P i w = (Start S i j (gm S j σ (ch w).2.1) + δ w) / 2 := by
        unfold mslot
        rw [← hS, ← hbase, ← hch, ← hδ, or w wF, pr, s, c]
        dsimp only
        rw [if_pos rfl]
      rw [m, threshold_iff S i j (ch w).2.1 lo hi (ht _ lt)]
      simp only [hq]
      constructor <;> intro x <;> linarith
    have val_model : model X P i j σ true z
        = ∑ w ∈ L, val X 3 w * ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a) := by
      unfold model
      rw [← hS, ← hbase, ← hL]
      refine sum_congr rfl fun w _ => congrArg (val X 3 w * ·) (sum_congr rfl fun a ha => ?_)
      rw [if_pos rfl, ht a (mem_range.1 ha)]
      rfl
    rw [same, val_model]
    exact (row t).trans (by linarith)
  · -- the other orientation: only the last stretch
    set J := S.J j with hJ
    set s := Start S i j (J - 1) with hs
    set l := Len S i j (J - 1) with hl
    set A := ∑ w ∈ L, val X 3 w * kid X base w σ (J - 1) with hA
    have other : ∀ w ∈ L, porr X P w ≠ σ := fun w hw c => by
      have := (mem w hw).2.2
      rw [c] at this
      simp at this
    have kid0 : ∀ w ∈ L, ∀ a, a + 1 ≠ J → kid X base w σ a = 0 := by
      intro w hw a ha
      obtain ⟨wF, c, _⟩ := mem w hw
      have O := setOK H i1 im wF
      have J' : base.J (X.cls w) = J := by rw [c, hJ, C.AN j ji]
      have ps : σ ≠ psig X base w := by rw [O.psig]; exact (other w hw).symm
      unfold kid psig at *
      cases e : X.p w with
      | none =>
        rw [cls_none e] at c J'
        have J1 : J = 1 := J'.symm.trans C.K.one
        dsimp only
        rw [if_neg (by omega)]
      | some v =>
        rw [e] at ps
        dsimp only at ps ⊢
        rw [cls_some e] at J'
        rw [J', if_neg ha, if_neg ps]
    have expect : ∀ t, ∑ w ∈ L, val X 3 w * ∑ a ∈ range J, kid X base w σ a * (ov S i j a t / Len S i j a)
        = ∑ w ∈ L, val X 3 w * (kid X base w σ (J - 1) * ramp s l t) := by
      intro t
      refine sum_congr rfl fun w hw => congrArg (val X 3 w * ·) ?_
      have O := setOK H i1 im (mem w hw).1
      have J0 : 0 < J := by
        have := O.lt; rw [(mem w hw).2.1, ← hS, ← hJ] at this; omega
      rw [sum_eq_single (J - 1), ov_ramp S i j (J - 1) t (l0 _)]
      · intro a _ ne
        rw [kid0 w hw a (by omega), zero_mul]
      · exact fun c => absurd (mem_range.2 (by omega)) c
    by_cases empty : L.filter (fun w => (ch w).1 = σ) = ∅
    swap
    swap
    · -- nothing of this orientation
      have left : ∑ w ∈ L.filter (fun w => orient X P w = σ ∧ mslot X P i w < z), val X 3 w = 0 := by
        refine sum_eq_zero fun w hw => ?_
        obtain ⟨wL, o, _⟩ := mem_filter.1 hw
        have : w ∈ L.filter (fun w => (ch w).1 = σ) := mem_filter.2 ⟨wL, by rw [← or w (mem w wL).1]; exact o⟩
        rw [empty] at this
        exact absurd this (notMem_empty _)
      have top := row (Start S i j J)
      have none : L.filter (fun w => (ch w).1 = σ ∧ δ w < Start S i j J) = ∅ := by
        rw [filter_eq_empty_iff]
        intro w hw c
        have : w ∈ L.filter (fun w => (ch w).1 = σ) := mem_filter.2 ⟨hw, c.1⟩
        rw [empty] at this
        exact absurd this (notMem_empty _)
      rw [none, sum_empty, zero_sub, abs_neg, expect] at top
      -- the expectation of an empty lane is small
      have mb : |model X P i j σ false z|
          ≤ |∑ w ∈ L, val X 3 w * (kid X base w σ (J - 1) * ramp s l (Start S i j J))| := by
        have m : model X P i j σ false z = A * ramp s l (2 * z - s - l) := by
          unfold model
          rw [← hS, ← hbase, ← hL, ← hJ, hA, sum_mul]
          refine sum_congr rfl fun w hw => ?_
          have J0 : 0 < J := by
            have := (setOK H i1 im (mem w hw).1).lt; rw [(mem w hw).2.1, ← hS, ← hJ] at this; omega
          rw [sum_eq_single (J - 1), mul_assoc]
          · rfl
          · intro a _ ne
            rw [kid0 w hw a (by omega), zero_mul]
          · exact fun c => absurd (mem_range.2 (by omega)) c
        have e : ∑ w ∈ L, val X 3 w * (kid X base w σ (J - 1) * ramp s l (Start S i j J))
            = A * ramp s l (Start S i j J) := by
          rw [hA, sum_mul]
          exact sum_congr rfl fun _ _ => by ring
        have A0 : 0 ≤ A := sum_nonneg fun w hw =>
          mul_nonneg (val_nonneg _ _) (kid_nonneg C.K (mem w hw).1 _ _)
        rw [m, e, abs_mul, abs_mul, abs_of_nonneg A0, abs_of_nonneg (ramp_nonneg (l0 _)),
          abs_of_nonneg (ramp_nonneg (l0 _))]
        rcases L.eq_empty_or_nonempty with c | ⟨w, hw⟩
        · have : A = 0 := by rw [hA, c, sum_empty]
          rw [this, zero_mul, zero_mul]
        have J0 : 0 < J := by
          have := (setOK H i1 im (mem w hw).1).lt; rw [(mem w hw).2.1, ← hS, ← hJ] at this; omega
        have lp : 0 < l := stretch_pos H i1 im ji (by rw [← hS, ← hJ]; omega)
        have full : ramp s l (Start S i j J) = 1 := by
          refine ramp_one lp ?_
          have := start_succ S i j (J - 1)
          rw [show J - 1 + 1 = J by omega] at this
          linarith
        rw [full]
        exact mul_le_mul_of_nonneg_left (ramp_le_one lp) A0
      rw [left, zero_sub, abs_neg]
      exact (mb.trans top).trans (by linarith)
    obtain ⟨w0, h0⟩ := nonempty_iff_ne_empty.2 empty
    have w0L := (mem_filter.1 h0).1
    have J0 : 0 < J := by
      have := (setOK H i1 im (mem w0 w0L).1).lt; rw [(mem w0 w0L).2.1, ← hS, ← hJ] at this; omega
    have lp : 0 < l := stretch_pos H i1 im ji (by rw [← hS, ← hJ]; omega)
    have top_e : s + l = X.total := by
      have h1 := start_succ S i j (J - 1)
      rw [show J - 1 + 1 = J by omega, start_top S C.lev j ji.le, C.tot] at h1
      exact h1.symm
    have last : ∀ w ∈ L, (ch w).1 = σ → (ch w).2.1 = J - 1 := by
      intro w hw c
      have O := setOK H i1 im (mem w hw).1
      have := O.other (by rw [or w (mem w hw).1, c]; exact (other w hw).symm)
      rw [(mem w hw).2.1, ← hS, ← hJ, ← hch] at this
      omega
    set τ' := s + 2 * (X.total - z) with hτ
    have eA : ∀ t, ∑ w ∈ L, val X 3 w * (kid X base w σ (J - 1) * ramp s l t) = A * ramp s l t := by
      intro t
      rw [hA, sum_mul]
      exact sum_congr rfl fun _ _ => by ring
    have A0 : 0 ≤ A := sum_nonneg fun w hw => mul_nonneg (val_nonneg _ _) (kid_nonneg C.K (mem w hw).1 _ _)
    have below : |(∑ w ∈ L.filter (fun w => (ch w).1 = σ ∧ δ w ≤ τ'), val X 3 w) - A * ramp s l τ'| ≤ 2 * e1 := by
      have := le_of_lt_est (L.filter fun w => (ch w).1 = σ) δ (val X 3) (fun t => A * ramp s l t) τ'
        (2 * e1) (A / l) (fun t' => by rw [filter_filter, ← eA, ← expect]; exact row t') (fun κ κ0 => by
          have h1 := ramp_mono (s := s) (l := l) (y := τ') (y' := τ' + κ) lp.le (by linarith)
          have h2 := ramp_lip (s := s) (y := τ') lp.le κ0.le
          rw [← mul_sub, abs_of_nonneg (mul_nonneg A0 (by linarith))]
          refine (mul_le_mul_of_nonneg_left (show _ ≤ κ / l by linarith) A0).trans (le_of_eq (by ring)))
      rwa [filter_filter] at this
    have all : |(∑ w ∈ L.filter (fun w => (ch w).1 = σ), val X 3 w) - A| ≤ 2 * e1 := by
      have top := row (s + l)
      have e : L.filter (fun w => (ch w).1 = σ ∧ δ w < s + l) = L.filter (fun w => (ch w).1 = σ) := by
        refine filter_congr fun w hw => and_iff_left_of_imp fun c => ?_
        have := (info w hw c).2.2
        rw [last w hw c, show J - 1 + 1 = J by omega] at this
        have h1 := start_succ S i j (J - 1)
        rw [show J - 1 + 1 = J by omega] at h1
        linarith
      rw [e, expect, eA, ramp_one lp le_rfl, mul_one] at top
      exact top
    have count : ∑ w ∈ L.filter (fun w => orient X P w = σ ∧ mslot X P i w < z), val X 3 w
        = (∑ w ∈ L.filter (fun w => (ch w).1 = σ), val X 3 w)
          - ∑ w ∈ L.filter (fun w => (ch w).1 = σ ∧ δ w ≤ τ'), val X 3 w := by
      rw [eq_sub_iff_add_eq, add_comm, ← filter_filter, ← sum_filter_add_sum_filter_not
        (L.filter fun w => (ch w).1 = σ) (fun w => δ w ≤ τ')]
      congr 1
      refine sum_congr ?_ fun _ _ => rfl
      rw [filter_filter]
      refine filter_congr fun w hw => ?_
      rw [or w (mem w hw).1]
      refine and_congr_right fun c => ?_
      have m : mslot X P i w = X.total - (δ w - s) / 2 := by
        unfold mslot
        have g : gm S j σ (ch w).2.1 = J - 1 := by
          rw [last w hw c]
          unfold gm
          rw [← hJ]
          split <;> omega
        rw [← hS, ← hbase, ← hch, ← hδ, or w (mem w hw).1, c, (mem w hw).2.1]
        dsimp only
        rw [if_neg (other w hw).symm, g]
      rw [m, hτ, not_le]
      constructor <;> intro x <;> linarith
    have m : model X P i j σ false z = A - A * ramp s l τ' := by
      have : A - A * ramp s l τ' = A * ramp s l (2 * z - s - l) := by
        rw [← ramp_flip (z := z) lp, top_e, ← hτ]; ring
      rw [this]
      unfold model
      rw [← hS, ← hbase, ← hL, ← hJ, hA, sum_mul]
      refine sum_congr rfl fun w hw => ?_
      rw [sum_eq_single (J - 1), mul_assoc]
      · rfl
      · intro a _ ne
        rw [kid0 w hw a (by omega), zero_mul]
      · exact fun c => absurd (mem_range.2 (by omega)) c
    rw [count, m, sub_sub_sub_comm]
    refine (abs_sub _ _).trans ?_
    linarith

/-- **the model identity**: the four lanes together hold what is there -/
theorem model_sum (H : Hyp X P D Q r h) {i j : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (ji : j < i) (z : ℝ) :
    ∑ σ : Bool, ∑ sm : Bool, model X P i j σ sm z
      = ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), val X 3 w * mu X (clk X P i) i w z := by
  have C := clockOK H i1 im
  set S := clk X P i with hS
  set base := baseSt X P i with hbase
  set J := S.J j with hJ
  set cl := (X.F i).filter (fun w => X.cls w = j) with hcl
  set Ha : ℕ → ℝ := fun a => ∑ w ∈ cl, betaP X base w a * val X 3 w with hHa
  have l0 : ∀ a, 0 ≤ Len S i j a := fun a => len_nonneg S (fun b hb => (C.c0 b hb).le) _ _
  have right : ∑ w ∈ cl, val X 3 w * mu X S i w z
      = ∑ a ∈ range J, Ha a * ramp (Start S i j a) (Len S i j a) z := by
    simp only [hHa, sum_mul]
    rw [sum_comm]
    refine sum_congr rfl fun w hw => ?_
    obtain ⟨wF, c⟩ := mem_filter.1 hw
    unfold mu
    rw [c, ← hJ, mul_sum]
    refine sum_congr rfl fun a _ => ?_
    rw [ov_ramp S i j a z (l0 _), C.same w wF a]
    ring
  have left : ∑ σ : Bool, ∑ sm : Bool, model X P i j σ sm z
      = ∑ a ∈ range J, ∑ σ : Bool, ∑ sm : Bool,
          (∑ w ∈ lane X base i j σ sm, val X 3 w * kid X base w σ a) *
            ramp (Start S i j a) (Len S i j a)
              (if sm then 2 * z - Start S i j (gm S j σ a) else 2 * z - Start S i j a - Len S i j a) := by
    unfold model
    rw [← hS, ← hbase, ← hJ]
    conv_rhs => rw [sum_comm]
    refine sum_congr rfl fun σ _ => ?_
    conv_rhs => rw [sum_comm]
    refine sum_congr rfl fun sm _ => ?_
    simp only [mul_sum, sum_mul]
    rw [sum_comm]
    exact sum_congr rfl fun a _ => sum_congr rfl fun w _ => by ring
  rw [left, right]
  refine sum_congr rfl fun a ha => ?_
  have aJ := mem_range.1 ha
  have split : ∀ (σ : Bool) (f : W → ℝ), ∑ w ∈ cl, f w
      = ∑ w ∈ lane X base i j σ true, f w + ∑ w ∈ lane X base i j σ false, f w := by
    intro σ f
    rw [← sum_fiberwise cl (fun w => (σ == psig X base w)), Fintype.sum_bool]
    congr 1 <;>
    · refine sum_congr ?_ fun _ _ => rfl
      unfold lane
      rw [hcl, filter_filter]
  have half : ∀ σ : Bool, ∑ w ∈ cl, val X 3 w * kid X base w σ a = Ha a / 2 := fun σ =>
    lanes_half H i1 im _ (test_val i 3) σ j ji a
  have lm : ∀ (σ sm : Bool), ∀ w ∈ lane X base i j σ sm, w ∈ X.F i ∧ X.cls w = j ∧ (σ == psig X base w) = sm := by
    intro σ sm w hw
    unfold lane at hw
    obtain ⟨wF, c, s⟩ := mem_filter.1 hw
    exact ⟨wF, c, s⟩
  have kidv : ∀ (σ sm : Bool), ∀ w ∈ lane X base i j σ sm,
      kid X base w σ a = if a + 1 = J then betaP X base w a / 2
        else if sm then betaP X base w a else 0 := by
    intro σ sm w hw
    obtain ⟨wF, c, s⟩ := lm σ sm w hw
    have J' : base.J (X.cls w) = J := by rw [c, hJ, C.AN j ji]
    unfold psig at s
    cases e : X.p w with
    | none =>
      rw [cls_none e] at J' c
      have J1 : J = 1 := by rw [← J', C.K.one]
      have a0 : a = 0 := by omega
      rw [betaP_none _ e, if_pos a0, if_pos (by omega)]
      simp only [kid, e, if_pos a0]
    | some v =>
      rw [e] at s
      rw [cls_some e] at J'
      rw [betaP_some _ e]
      simp only [kid, e, J']
      dsimp only at s
      by_cases hl : a + 1 = J
      · rw [if_pos hl, if_pos hl]
      rw [if_neg hl, if_neg hl]
      cases sm
      · rw [if_neg (by simpa using s), if_neg Bool.false_ne_true]
      · rw [if_pos (by simpa using s), if_pos rfl]
  by_cases last : a + 1 = J
  swap
  · have zero : ∀ σ : Bool, ∑ w ∈ lane X base i j σ false, val X 3 w * kid X base w σ a = 0 := fun σ =>
      sum_eq_zero fun w hw => by rw [kidv σ false w hw, if_neg last]; simp
    have tr : ∀ σ : Bool, ∑ w ∈ lane X base i j σ true, val X 3 w * kid X base w σ a = Ha a / 2 := fun σ => by
      have := half σ
      rw [split σ, zero σ, add_zero] at this
      exact this
    have g : ∀ σ : Bool, gm S j σ a = if parity a = σ then a else a + 1 := fun σ => by
      unfold gm
      rw [← hJ]
      split <;> omega
    simp only [Fintype.sum_bool, if_true, zero, zero_mul, add_zero, tr, g, Bool.false_eq_true, if_false]
    have two := ramp_two (s := Start S i j a) (z := z) (l0 a)
    rw [show 2 * z - Start S i j a - Len S i j a = 2 * z - Start S i j (a + 1) by rw [start_succ]; ring] at two
    have key : ramp (Start S i j a) (Len S i j a) (2 * z - Start S i j (if parity a = true then a else a + 1))
        + ramp (Start S i j a) (Len S i j a) (2 * z - Start S i j (if parity a = false then a else a + 1))
        = 2 * ramp (Start S i j a) (Len S i j a) z := by
      cases parity a
      · simp only [Bool.false_eq_true, if_false, if_true]; rw [add_comm]; exact two
      · simp only [Bool.true_eq_false, if_false, if_true]; exact two
    linear_combination (Ha a / 2) * key
  -- the last stretch
  have lp : 0 < Len S i j a := stretch_pos H i1 im ji aJ
  set B : Bool → ℝ := fun ρ => ∑ w ∈ cl.filter (fun w => psig X base w = ρ), betaP X base w a * val X 3 w with hB
  have BH : B true + B false = Ha a := by
    simp only [hB, hHa]
    rw [← sum_fiberwise cl (fun w => psig X base w), Fintype.sum_bool]
  have lane_eq : ∀ (σ sm : Bool), ∑ w ∈ lane X base i j σ sm, val X 3 w * kid X base w σ a
      = B (if sm then σ else !σ) / 2 := by
    intro σ sm
    have e : lane X base i j σ sm = cl.filter (fun w => psig X base w = if sm then σ else !σ) := by
      unfold lane
      rw [hcl, filter_filter]
      refine filter_congr fun w _ => and_congr_right fun _ => ?_
      cases sm <;> cases σ <;> cases psig X base w <;> simp
    simp only [hB]
    rw [← e, sum_div]
    refine sum_congr rfl fun w hw => ?_
    rw [kidv σ sm w hw, if_pos last]
    ring
  have g : ∀ σ : Bool, gm S j σ a = a := fun σ => by
    unfold gm
    rw [← hJ]
    split <;> omega
  simp only [Fintype.sum_bool, lane_eq, g, if_true, Bool.false_eq_true, if_false, Bool.not_true, Bool.not_false]
  have two := ramp_two (s := Start S i j a) (z := z) lp.le
  linear_combination ((B true + B false) / 2) * two + (ramp (Start S i j a) (Len S i j a) z) * BH

/-- **(b)**: the planned slots of family `i` before `y`, against the last clock -/
theorem slots_est (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (y : ℝ) :
    |(∑ w ∈ (X.F i).filter (fun w => slot X P w < y), val X 3 w)
        - ∑ w ∈ X.F i, val X 3 w * mu X (run X P X.mi) X.mi w y|
      ≤ 16 * i * (chooseErr P.N P.A r + 1) + 2 * slk X P i := by
  have C := clockOK H i1 im
  set l := lag X P i with hl
  have l0 : 0 ≤ l := lag_nonneg H i1
  set E : ℝ := 16 * i * (chooseErr P.N P.A r + 1) with hE
  -- the model slots before `z`
  have mod : ∀ z, |(∑ w ∈ (X.F i).filter (fun w => mslot X P i w < z), val X 3 w)
      - ∑ w ∈ X.F i, val X 3 w * mu X (clk X P i) i w z| ≤ E := by
    intro z
    have clsi : ∀ w ∈ X.F i, X.cls w < i := fun w hw => by
      have := X.cls_lt w
      rwa [(mem_filter.1 hw).2] at this
    have lanes : ∑ w ∈ (X.F i).filter (fun w => mslot X P i w < z), val X 3 w
        = ∑ j ∈ range i, ∑ σ : Bool, ∑ sm : Bool,
            ∑ w ∈ (lane X (baseSt X P i) i j σ sm).filter (fun w => orient X P w = σ ∧ mslot X P i w < z),
              val X 3 w := by
      rw [sum_filter, ← sum_fiberwise_of_maps_to (g := X.cls) (t := range i) (s := X.F i)
        (fun w hw => mem_range.2 (clsi w hw))]
      refine sum_congr rfl fun j _ => ?_
      rw [← sum_fiberwise ((X.F i).filter fun w => X.cls w = j) (fun w => orient X P w)]
      refine sum_congr rfl fun σ _ => ?_
      rw [← sum_fiberwise (((X.F i).filter fun w => X.cls w = j).filter fun w => orient X P w = σ)
        (fun w => (σ == psig X (baseSt X P i) w))]
      refine sum_congr rfl fun sm _ => ?_
      rw [← sum_filter]
      refine sum_congr ?_ fun _ _ => rfl
      unfold lane
      ext w
      simp only [mem_filter]
      tauto
    have rhs : ∑ w ∈ X.F i, val X 3 w * mu X (clk X P i) i w z
        = ∑ j ∈ range i, ∑ σ : Bool, ∑ sm : Bool, model X P i j σ sm z := by
      rw [← sum_fiberwise_of_maps_to (g := X.cls) (t := range i) (s := X.F i)
        (fun w hw => mem_range.2 (clsi w hw))]
      exact sum_congr rfl fun j hj => (model_sum H i1 im (mem_range.1 hj) z).symm
    rw [lanes, rhs, ← sum_sub_distrib]
    have bound : ∀ j ∈ range i, |(∑ σ : Bool, ∑ sm : Bool,
          ∑ w ∈ (lane X (baseSt X P i) i j σ sm).filter (fun w => orient X P w = σ ∧ mslot X P i w < z), val X 3 w)
        - ∑ σ : Bool, ∑ sm : Bool, model X P i j σ sm z| ≤ 16 * (chooseErr P.N P.A r + 1 : ℝ) := by
      intro j hj
      have b := fun σ sm => lane_slots H i1 im (mem_range.1 hj) σ sm z
      have one : ∀ σ : Bool, |(∑ sm : Bool, ∑ w ∈ (lane X (baseSt X P i) i j σ sm).filter
              (fun w => orient X P w = σ ∧ mslot X P i w < z), val X 3 w)
            - ∑ sm : Bool, model X P i j σ sm z| ≤ 8 * (chooseErr P.N P.A r + 1 : ℝ) := fun σ => by
        rw [← sum_sub_distrib]
        refine (abs_sum_le_sum_abs _ _).trans ?_
        rw [Fintype.sum_bool]
        linarith [b σ true, b σ false]
      rw [← sum_sub_distrib]
      refine (abs_sum_le_sum_abs _ _).trans ?_
      rw [Fintype.sum_bool]
      linarith [one true, one false]
    refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum bound).trans (le_of_eq ?_))
    rw [sum_const, card_range, nsmul_eq_mul, hE]
    ring
  have near : ∀ w ∈ X.F i, |slot X P w - mslot X P i w| ≤ l := by
    intro w hw
    obtain ⟨t1, t2⟩ := times_near H i1 im hw
    rw [← hl] at t1 t2
    have O := setOK H i1 im hw
    have a1 := abs_le.1 t1
    have a2 := abs_le.1 t2
    unfold slot mslot
    dsimp only
    split
    · rw [abs_le]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
    · next c =>
      have last := O.other c
      set π := Start (clk X P i) i (X.cls w) (gm (clk X P i) (X.cls w) (orient X P w) (chs X P i w).2.1) with hπ
      set δ := dtime X P (baseSt X P i) i (chs X P i) w with hδ
      have πδ : π ≤ δ := by
        have g : gm (clk X P i) (X.cls w) (orient X P w) (chs X P i w).2.1 = (chs X P i w).2.1 := by
          unfold gm
          split <;> omega
        rw [hπ, g]
        exact O.lo.le
      have e : X.total - |ptime X P w - ppar X P w| / 2 - (X.total - (δ - π) / 2)
          = (|δ - π| - |ptime X P w - ppar X P w|) / 2 := by
        rw [abs_of_nonneg (sub_nonneg.2 πδ)]; ring
      rw [e, abs_div, abs_two]
      have h1 := abs_abs_sub_abs_le_abs_sub (δ - π) (ptime X P w - ppar X P w)
      have h2 : |δ - π - (ptime X P w - ppar X P w)| ≤ 2 * l := by
        rw [abs_le]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
      linarith
  have c3 : ∀ w, val X 3 w ≤ 2 := fun w => by
    have := (H.sS w).2.2.2
    exact (show val X 3 w = (X.c w : ℝ) from rfl) ▸ by exact_mod_cast this
  have lo : ∑ w ∈ (X.F i).filter (fun w => mslot X P i w < y - l), val X 3 w
      ≤ ∑ w ∈ (X.F i).filter (fun w => slot X P w < y), val X 3 w := by
    refine sum_le_sum_of_subset_of_nonneg (fun w hw => ?_) fun w _ _ => val_nonneg _ w
    rw [mem_filter] at hw ⊢
    have := abs_le.1 (near w hw.1)
    exact ⟨hw.1, by linarith [hw.2]⟩
  have hi : ∑ w ∈ (X.F i).filter (fun w => slot X P w < y), val X 3 w
      ≤ ∑ w ∈ (X.F i).filter (fun w => mslot X P i w < y + l), val X 3 w := by
    refine sum_le_sum_of_subset_of_nonneg (fun w hw => ?_) fun w _ _ => val_nonneg _ w
    rw [mem_filter] at hw ⊢
    have := abs_le.1 (near w hw.1)
    exact ⟨hw.1, by linarith [hw.2]⟩
  set μS := fun t => ∑ w ∈ X.F i, val X 3 w * mu X (clk X P i) i w t with hμS
  set μC := ∑ w ∈ X.F i, val X 3 w * mu X (run X P X.mi) X.mi w y with hμC
  have mono : ∀ u v, u ≤ v → μS u ≤ μS v := fun u v uv => sum_le_sum fun w hw =>
    mul_le_mul_of_nonneg_left (mu_mono H i1 im hw uv) (val_nonneg _ w)
  have diff : |μC - μS y| + (μS (y + l) - μS (y - l)) ≤ 2 * slk X P i := by
    have c := clocks_near H i1 im y
    rw [← hl] at c
    refine le_trans ?_ (mul_le_mul_of_nonneg_left c zero_le_two)
    rw [mul_add, mul_sum, mul_sum]
    refine add_le_add ?_ ?_
    · rw [hμC, hμS]
      dsimp only
      rw [← sum_sub_distrib]
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun w _ => ?_)
      rw [← mul_sub, abs_mul, abs_of_nonneg (val_nonneg _ w)]
      exact mul_le_mul_of_nonneg_right (c3 w) (abs_nonneg _)
    · rw [hμS]
      dsimp only
      rw [← sum_sub_distrib]
      refine sum_le_sum fun w hw => ?_
      rw [← mul_sub]
      exact mul_le_mul_of_nonneg_right (c3 w) (sub_nonneg.2 (mu_mono H i1 im hw (by linarith)))
  have m1 := mono (y - l) y (by linarith)
  have m2 := mono y (y + l) (by linarith)
  have d1 := abs_le.1 (le_refl |μC - μS y|)
  have d0 := abs_nonneg (μC - μS y)
  have a := abs_le.1 (mod (y - l))
  have b := abs_le.1 (mod (y + l))
  change -E ≤ _ - μS (y - l) ∧ _ - μS (y - l) ≤ E at a
  change -E ≤ _ - μS (y + l) ∧ _ - μS (y + l) ≤ E at b
  rw [abs_le]
  constructor <;> linarith [a.1, b.2]

end SmallPower.Plan
