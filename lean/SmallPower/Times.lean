import Mathlib
import SmallPower.Slots

/-!
# How many planned times are before a moment, against the last clock
-/

open Finset Filter Topology

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-- from `<` to `≤`, when the expectation moves continuously -/
theorem le_of_lt_est (s : Finset W) (δ f : W → ℝ) (G : ℝ → ℝ) (t E K : ℝ)
    (est : ∀ t', |(∑ w ∈ s.filter (fun w => δ w < t'), f w) - G t'| ≤ E)
    (lip : ∀ κ, 0 < κ → |G (t + κ) - G t| ≤ κ * K) :
    |(∑ w ∈ s.filter (fun w => δ w ≤ t), f w) - G t| ≤ E := by
  have ev : ∀ᶠ κ in 𝓝[>] (0:ℝ), ∀ w ∈ s, t < δ w → t + κ ≤ δ w := by
    rw [eventually_all_finset]
    intro w _
    by_cases c : t < δ w
    · have : ∀ᶠ κ in 𝓝 (0:ℝ), κ < δ w - t := eventually_lt_nhds (by linarith)
      exact (this.filter_mono nhdsWithin_le_nhds).mono fun κ x _ => by linarith
    · exact Eventually.of_forall fun _ x => absurd x c
  have le : ∀ᶠ κ in 𝓝[>] (0:ℝ), |(∑ w ∈ s.filter (fun w => δ w ≤ t), f w) - G t| ≤ E + κ * K := by
    refine (ev.and self_mem_nhdsWithin).mono fun κ ⟨x, κ0⟩ => ?_
    have κ0' : (0:ℝ) < κ := κ0
    have e : s.filter (fun w => δ w < t + κ) = s.filter (fun w => δ w ≤ t) := by
      refine filter_congr fun w hw => ⟨fun a => ?_, fun a => by linarith⟩
      by_contra c
      have := x w hw (not_le.1 c)
      linarith
    have h1 := est (t + κ)
    rw [e] at h1
    exact (abs_sub_le _ (G (t + κ)) _).trans (add_le_add h1 (lip κ κ0'))
  have lim : Tendsto (fun κ : ℝ => E + κ * K) (𝓝[>] 0) (𝓝 E) := by
    have : Tendsto (fun κ : ℝ => E + κ * K) (𝓝 0) (𝓝 (E + 0 * K)) :=
      tendsto_const_nhds.add (tendsto_id.mul_const K)
    rw [zero_mul, add_zero] at this
    exact this.mono_left nhdsWithin_le_nhds
  exact ge_of_tendsto lim le

theorem ramp_lip {s l y κ : ℝ} (l0 : 0 ≤ l) (κ0 : 0 ≤ κ) : ramp s l (y + κ) ≤ ramp s l y + κ / l := by
  unfold ramp
  rw [← add_div]
  refine div_le_div_of_nonneg_right ?_ l0
  refine max_le (add_nonneg (le_max_left _ _) κ0) ?_
  have : min (y + κ - s) l ≤ min (y - s) l + κ := by
    rw [← min_add_add_right]
    exact min_le_min (by linarith) (by linarith)
  exact this.trans (add_le_add (le_max_right _ _) le_rfl)

/-- the lateness allowed between a planned and a drafted time -/
noncomputable def lag (X : Data W) (P : Par) (i : ℕ) : ℝ := if i ≤ X.mi then 3 * tau X P i else 0

/-- what the last clock and the lag cost in family `i` -/
noncomputable def slk (X : Data W) (P : Par) (i : ℕ) : ℝ := if i ≤ X.mi then 30 * i * P.M i else 0

theorem lag_nonneg (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) : 0 ≤ lag X P i := by
  unfold lag; split
  · next c => exact mul_nonneg (by norm_num) (tau_pos H i1 c).le
  · exact le_rfl

theorem times_near (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {w : W} (hw : w ∈ X.F i) :
    |ptime X P w - dtime X P (baseSt X P i) i (chs X P i) w| ≤ lag X P i ∧
    |ppar X P w - Start (clk X P i) i (X.cls w)
        (gm (clk X P i) (X.cls w) (orient X P w) (chs X P i w).2.1)| ≤ lag X P i := by
  obtain ⟨a, b⟩ := close H i1 im hw
  unfold lag
  split
  · next c =>
    have τ := tau_pos H i1 c
    rw [if_pos c] at a b
    exact ⟨a.trans (by nlinarith), b.trans (by linarith)⟩
  · next c =>
    rw [if_neg c] at a b
    exact ⟨a, b⟩

/-- the clock of family `i` and the last clock differ by little, summed over the sets of the family -/
theorem clocks_near (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (y : ℝ) :
    (∑ w ∈ X.F i, |mu X (run X P X.mi) X.mi w y - mu X (clk X P i) i w y|)
      + (∑ w ∈ X.F i, (mu X (clk X P i) i w (y + lag X P i) - mu X (clk X P i) i w (y - lag X P i)))
      ≤ slk X P i := by
  unfold lag slk
  split
  · next c =>
    have τ := tau_pos H i1 c
    have M := (M_big H i1 c).2.1
    have a := transfer H i1 c y
    have b := growth H i1 c (y - 3 * tau X P i) (y + 3 * tau X P i) (by linarith)
    have e : 2 * (y + 3 * tau X P i - (y - 3 * tau X P i)) * (X.F i).card / X.total
        = 12 * (tau X P i * (X.F i).card / X.total) := by ring
    rw [e, tau_F H i1 c] at b
    have i1' : (1:ℝ) ≤ i := by exact_mod_cast i1
    nlinarith
  · next c =>
    have z : ∀ w ∈ X.F i, |mu X (run X P X.mi) X.mi w y - mu X (clk X P i) i w y| = 0 := by
      intro w hw
      have ec : clk X P i = padSt X.mi (run X P X.mi) := if_neg c
      have cl : X.cls w ≤ X.mi := by
        unfold Data.cls
        cases e : X.p w with
        | none => exact Nat.zero_le _
        | some v => exact (X.par_lt w v e).2
      have fw : X.fam w = i := (mem_filter.1 hw).2
      have cli : X.cls w < i := by have := X.cls_lt w; rwa [fw] at this
      have eb : mu X (clk X P i) i w y = mu X (run X P X.mi) X.mi w y := by
        unfold mu
        rw [ec, pad_J_le _ cl]
        refine sum_congr rfl fun a _ => ?_
        have e1 := pad_Start X.mi (run X P X.mi) i (by omega) (X.cls w) cli.le a
        have e2 := pad_Start X.mi (run X P X.mi) i (by omega) (X.cls w) cli.le (a + 1)
        have e3 := pad_Len X.mi (run X P X.mi) i (by omega) (X.cls w) cli.le a
        rw [min_eq_left cl] at e1 e2 e3
        unfold ov
        rw [e1, e2, e3]
        congr 1
        cases e : X.p w with
        | none => rw [betaP_none _ e, betaP_none _ e]
        | some v =>
          have vm : X.fam v ≤ X.mi := (X.par_lt w v e).2
          rw [betaP_some _ e, betaP_some _ e]
          unfold beta extra grp
          simp only [pad_J_le (run X P X.mi) vm]
          rfl
      rw [eb, sub_self, abs_zero]
    rw [sum_eq_zero z, zero_add]
    simp

/-- **(5)** for drafted times up to and including `t` -/
theorem draft_le (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (k : Fin 4) (σ : Bool) (t : ℝ) :
    |(∑ w ∈ (X.F i).filter (fun w => (chs X P i w).1 = σ ∧ dtime X P (baseSt X P i) i (chs X P i) w ≤ t),
            val X k w) - (∑ w ∈ X.F i, val X k w * mu X (clk X P i) i w t) / 2|
      ≤ 2 * i * (scl P k * (chooseErr P.N P.A r + 1)) := by
  have C := clockOK H i1 im
  have c0 : ∀ b < (clk X P i).J i, 0 ≤ (clk X P i).c b := fun b hb => (C.c0 b hb).le
  set K := (∑ w ∈ X.F i, val X k w * ∑ a ∈ range ((clk X P i).J (X.cls w)),
      betaP X (clk X P i) w a / Len (clk X P i) i (X.cls w) a) / 2 with hK
  have := le_of_lt_est ((X.F i).filter fun w => (chs X P i w).1 = σ)
    (dtime X P (baseSt X P i) i (chs X P i)) (val X k)
    (fun t => (∑ w ∈ X.F i, val X k w * mu X (clk X P i) i w t) / 2) t
    (2 * i * (scl P k * (chooseErr P.N P.A r + 1))) K
    (fun t' => by rw [filter_filter]; exact draft_est H i1 im k σ t') (fun κ κ0 => by
      rw [abs_of_nonneg (sub_nonneg.2 (div_le_div_of_nonneg_right (sum_le_sum fun w hw =>
        mul_le_mul_of_nonneg_left (mu_mono H i1 im hw (by linarith)) (val_nonneg k w)) zero_le_two)),
        hK, ← mul_div_assoc, ← sub_div, mul_sum, ← sum_sub_distrib]
      refine div_le_div_of_nonneg_right (sum_le_sum fun w hw => ?_) zero_le_two
      rw [← mul_sub, mul_left_comm]
      refine mul_le_mul_of_nonneg_left ?_ (val_nonneg k w)
      rw [mu_eq _ _ c0, mu_eq _ _ c0, ← sum_sub_distrib, mul_sum]
      refine sum_le_sum fun a _ => ?_
      have b0 := betaP_nn H i1 im hw a
      have := ramp_lip (s := Start (clk X P i) i (X.cls w) a) (y := t) (len_nonneg _ c0 (X.cls w) a) κ0.le
      rw [← mul_sub]
      refine (mul_le_mul_of_nonneg_left (show _ ≤ κ / Len (clk X P i) i (X.cls w) a by linarith) b0).trans
        (le_of_eq (by ring)))
  rwa [filter_filter] at this

/-- **(A)**: the sets of one orientation planned before `y` are half of what the last clock says -/
theorem times_est (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (k : Fin 4)
    (hk : ∀ w, val X k w ≤ scl P k) (σ : Bool) (y : ℝ) :
    |(∑ w ∈ (X.F i).filter (fun w => orient X P w = σ ∧ ptime X P w < y), val X k w)
        - (∑ w ∈ X.F i, val X k w * mu X (run X P X.mi) X.mi w y) / 2|
      ≤ scl P k * (2 * i * (chooseErr P.N P.A r + 1) + slk X P i) := by
  set ch := chs X P i with hch
  set δ := dtime X P (baseSt X P i) i ch with hδ
  set l := lag X P i with hl
  have l0 : 0 ≤ l := lag_nonneg H i1
  have s0 := scl_pos H k
  set E := 2 * i * (scl P k * (chooseErr P.N P.A r + 1)) with hE
  have or : ∀ w ∈ X.F i, orient X P w = (ch w).1 := fun w hw => by
    unfold orient; rw [(mem_filter.1 hw).2]
  have near : ∀ w ∈ X.F i, |ptime X P w - δ w| ≤ l := fun w hw => (times_near H i1 im hw).1
  -- the sandwich
  have lo : ∑ w ∈ (X.F i).filter (fun w => (ch w).1 = σ ∧ δ w < y - l), val X k w
      ≤ ∑ w ∈ (X.F i).filter (fun w => orient X P w = σ ∧ ptime X P w < y), val X k w := by
    refine sum_le_sum_of_subset_of_nonneg (fun w hw => ?_) fun w _ _ => val_nonneg k w
    rw [mem_filter] at hw ⊢
    have := abs_le.1 (near w hw.1)
    exact ⟨hw.1, by rw [or w hw.1]; exact hw.2.1, by linarith [hw.2.2]⟩
  have hi : ∑ w ∈ (X.F i).filter (fun w => orient X P w = σ ∧ ptime X P w < y), val X k w
      ≤ ∑ w ∈ (X.F i).filter (fun w => (ch w).1 = σ ∧ δ w ≤ y + l), val X k w := by
    refine sum_le_sum_of_subset_of_nonneg (fun w hw => ?_) fun w _ _ => val_nonneg k w
    rw [mem_filter] at hw ⊢
    have := abs_le.1 (near w hw.1)
    exact ⟨hw.1, by rw [← or w hw.1]; exact hw.2.1, by linarith [hw.2.2]⟩
  have a := abs_le.1 (draft_est H i1 im k σ (y - l))
  have b := abs_le.1 (draft_le H i1 im k σ (y + l))
  rw [← hch, ← hδ, ← hE] at a b
  -- the expectations
  set μS := fun t => ∑ w ∈ X.F i, val X k w * mu X (clk X P i) i w t with hμS
  set μC := ∑ w ∈ X.F i, val X k w * mu X (run X P X.mi) X.mi w y with hμC
  have mono : ∀ u v, u ≤ v → μS u ≤ μS v := fun u v uv => sum_le_sum fun w hw =>
    mul_le_mul_of_nonneg_left (mu_mono H i1 im hw uv) (val_nonneg k w)
  have diff : |μC - μS y| + (μS (y + l) - μS (y - l)) ≤ scl P k * slk X P i := by
    have c := clocks_near H i1 im y
    rw [← hl] at c
    refine le_trans ?_ (mul_le_mul_of_nonneg_left c s0.le)
    rw [mul_add, mul_sum, mul_sum]
    refine add_le_add ?_ ?_
    · rw [hμC, hμS]
      dsimp only
      rw [← sum_sub_distrib]
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun w _ => ?_)
      rw [← mul_sub, abs_mul, abs_of_nonneg (val_nonneg k w)]
      exact mul_le_mul_of_nonneg_right (hk w) (abs_nonneg _)
    · rw [hμS]
      dsimp only
      rw [← sum_sub_distrib]
      refine sum_le_sum fun w hw => ?_
      rw [← mul_sub]
      exact mul_le_mul_of_nonneg_right (hk w) (sub_nonneg.2 (mu_mono H i1 im hw (by linarith)))
  have m1 := mono (y - l) y (by linarith)
  have m2 := mono y (y + l) (by linarith)
  have d1 := abs_le.1 (le_refl |μC - μS y|)
  have d0 := abs_nonneg (μC - μS y)
  change -E ≤ _ - μS (y - l) / 2 ∧ _ - μS (y - l) / 2 ≤ E at a
  change -E ≤ _ - μS (y + l) / 2 ∧ _ - μS (y + l) / 2 ≤ E at b
  have e : scl P k * (2 * i * (chooseErr P.N P.A r + 1) + slk X P i) = E + scl P k * slk X P i := by
    rw [hE]; ring
  rw [e, abs_le]
  constructor <;> linarith [a.1, b.2]

end SmallPower.Plan
