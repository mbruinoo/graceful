import Mathlib
import SmallPower.Edges

/-!
# Section 7: the count of nodes and of edges before a moment, over all families
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-! ## The last clock -/

/-- what of the set `w` is before `y` in the last clock -/
noncomputable def muC (X : Data W) (P : Par) (w : W) (y : ℝ) : ℝ := mu X (run X P X.mi) X.mi w y

theorem parOK_last (H : Hyp X P D Q r h) {w : W} :
    (∀ a, 0 ≤ betaP X (run X P X.mi) w a) ∧ (∀ a, (run X P X.mi).J (X.cls w) ≤ a → betaP X (run X P X.mi) w a = 0)
      ∧ (∑ a ∈ range ((run X P X.mi).J (X.cls w)), betaP X (run X P X.mi) w a) = 1 := by
  have i1 := (X.fam_pos w).1
  have im := (X.fam_pos w).2
  have C := clockOK H i1 im
  have wF : w ∈ X.F (X.fam w) := mem_filter.2 ⟨mem_univ _, rfl⟩
  have cli := X.cls_lt w
  have I := inv_all H X.mi le_rfl
  have clm : X.cls w ≤ X.mi := by
    unfold Data.cls
    cases e : X.p w with
    | none => exact Nat.zero_le _
    | some v => exact (X.par_lt w v e).2
  have same : ∀ a, betaP X (run X P X.mi) w a = betaP X (baseSt X P (X.fam w)) w a := by
    intro a
    cases e : X.p w with
    | none => rw [betaP_none _ e, betaP_none _ e]
    | some v =>
      have cl := cli
      rw [cls_some e] at cl
      have vm : X.fam v ≤ X.mi := (X.par_lt w v e).2
      have vF : v ∈ X.F (X.fam v) := mem_filter.2 ⟨mem_univ _, rfl⟩
      obtain ⟨_, agree⟩ := C.agree _ (X.fam_pos v).1 cl vm
      rw [betaP_some _ e, betaP_some _ e, (agree v vF).1, beta_keep X P vm v le_rfl]
  have J : (run X P X.mi).J (X.cls w) = (baseSt X P (X.fam w)).J (X.cls w) := by
    cases e : X.p w with
    | none => rw [cls_none e, I.levels.one, C.K.one]
    | some v =>
      have cl := cli
      rw [cls_some e] at cl ⊢
      have vm : X.fam v ≤ X.mi := (X.par_lt w v e).2
      obtain ⟨Je, _⟩ := C.agree _ (X.fam_pos v).1 cl vm
      rw [Je, ((run_keep X P vm).1 _ le_rfl).1]
  refine ⟨fun a => by rw [same]; exact betaP_nonneg C.K wF a, fun a ha => ?_, ?_⟩
  · rw [same]
    rw [J] at ha
    cases e : X.p w with
    | none =>
      rw [cls_none e, C.K.one] at ha
      rw [betaP_none _ e, if_neg (by omega)]
    | some v =>
      have ok := C.K.ok w wF v e
      rw [cls_some e] at ha
      rw [betaP_some _ e]
      exact beta_zero _ v a ok.2.2.1 ha
  · rw [sum_congr rfl fun a _ => same a]
    exact sum_betaP C.K wF _ J.ge

theorem c0_last (H : Hyp X P D Q r h) : ∀ b < (run X P X.mi).J X.mi, 0 ≤ (run X P X.mi).c b :=
  fun b hb => ((inv_all H X.mi le_rfl).cpos b hb).le

theorem muC_eq (H : Hyp X P D Q r h) (w : W) (y : ℝ) :
    muC X P w y = ∑ a ∈ range ((run X P X.mi).J (X.cls w)), betaP X (run X P X.mi) w a
      * ramp (Start (run X P X.mi) X.mi (X.cls w) a) (Len (run X P X.mi) X.mi (X.cls w) a) y :=
  mu_eq _ _ (c0_last H) _ _

theorem muC_nonneg (H : Hyp X P D Q r h) (w : W) (y : ℝ) : 0 ≤ muC X P w y := by
  rw [muC_eq H]
  exact sum_nonneg fun a _ => mul_nonneg ((parOK_last H).1 a) (ramp_nonneg (len_nonneg _ (c0_last H) _ _))

theorem muC_le_one (H : Hyp X P D Q r h) (w : W) (y : ℝ) : muC X P w y ≤ 1 := by
  rw [muC_eq H, ← (parOK_last H (w := w)).2.2]
  refine sum_le_sum fun a _ => mul_le_of_le_one_right ((parOK_last H).1 a) ?_
  rcases (len_nonneg _ (c0_last H) (X.cls w) a).lt_or_eq with c | c
  · exact ramp_le_one c
  · unfold ramp; rw [← c, div_zero]; exact zero_le_one

theorem muC_mono (H : Hyp X P D Q r h) (w : W) {y y' : ℝ} (yy : y ≤ y') : muC X P w y ≤ muC X P w y' := by
  rw [muC_eq H, muC_eq H]
  exact sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (ramp_mono (len_nonneg _ (c0_last H) _ _) yy)
    ((parOK_last H).1 a)

/-! ## (9): the nodes before `y` are `y` -/

theorem sum_families (f : W → ℝ) : ∑ w, f w = ∑ i ∈ Icc 1 X.m, ∑ w ∈ X.F i, f w :=
  (sum_fiberwise_of_maps_to (g := X.fam) (t := Icc 1 X.m) (s := univ)
    (fun w _ => mem_Icc.2 (X.fam_pos w)) f).symm

/-- a stretch is affine between two neighbouring finest boundaries -/
theorem ov_affine (st : St W) (ℓ j a n : ℕ) (lev : Levels st.J st.up ℓ) (jl : j ≤ ℓ) (c0 : ∀ b < st.J ℓ, 0 ≤ st.c b)
    (hn : n < st.J ℓ) (lam : ℝ) (l0 : 0 ≤ lam) (l1 : lam ≤ 1) :
    ov st ℓ j a ((1 - lam) * cum st n + lam * cum st (n + 1))
      = (1 - lam) * ov st ℓ j a (cum st n) + lam * ov st ℓ j a (cum st (n + 1)) := by
  have step : cum st n ≤ cum st (n + 1) := cum_mono st c0 (Nat.le_succ n) hn
  have mono := start_mono st c0 ℓ
  have bnd : ∀ b, min ((1 - lam) * cum st n + lam * cum st (n + 1)) (Start st ℓ j b)
      = (1 - lam) * min (cum st n) (Start st ℓ j b) + lam * min (cum st (n + 1)) (Start st ℓ j b) := by
    intro b
    have e : Start st ℓ j b = cum st (pre st ℓ j b) := start_cum lev j b
    have pl : pre st ℓ j b ≤ st.J ℓ := pre_le _ _ _
    have lo : cum st n ≤ (1 - lam) * cum st n + lam * cum st (n + 1) := by
      nlinarith
    have hi : (1 - lam) * cum st n + lam * cum st (n + 1) ≤ cum st (n + 1) := by nlinarith
    rcases le_or_gt (pre st ℓ j b) n with c | c
    · have h1 : Start st ℓ j b ≤ cum st n := by rw [e]; exact cum_mono st c0 c hn.le
      rw [min_eq_right (h1.trans lo), min_eq_right h1, min_eq_right (h1.trans step)]
      ring
    · have h1 : cum st (n + 1) ≤ Start st ℓ j b := by rw [e]; exact cum_mono st c0 c pl
      rw [min_eq_left (hi.trans h1), min_eq_left (step.trans h1), min_eq_left h1]
  unfold ov
  rw [bnd, bnd]
  ring

theorem find_cell (f : ℕ → ℝ) (y : ℝ) : ∀ J, f 0 ≤ y → y ≤ f J → 0 < J →
    ∃ n < J, f n ≤ y ∧ y ≤ f (n + 1) := by
  intro J
  induction J with
  | zero => intro _ _ h; exact absurd h (lt_irrefl 0)
  | succ J ih =>
    intro h0 hJ _
    rcases le_or_gt y (f J) with c | c
    · rcases Nat.eq_zero_or_pos J with z | z
      · subst z; exact ⟨0, Nat.one_pos, h0, hJ⟩
      · obtain ⟨n, hn, a, b⟩ := ih h0 c z
        exact ⟨n, by omega, a, b⟩
    · exact ⟨J, Nat.lt_succ_self _, c.le, hJ⟩

/-- **(9)** -/
theorem nodes_eq (H : Hyp X P D Q r h) (y : ℝ) (y0 : 0 ≤ y) (yT : y ≤ X.total) :
    ∑ w, (X.s w : ℝ) * muC X P w y = y := by
  have I := inv_all H X.mi le_rfl
  set R := run X P X.mi with hR
  have c0 := c0_last H
  rw [← hR] at c0
  set J := R.J X.mi with hJ
  have top : cum R J = X.total := by
    unfold cum; exact I.tot
  have J0 : 0 < J := by
    by_contra c
    have z : J = 0 := by omega
    have : cum R J = 0 := by rw [z]; rfl
    rw [top] at this
    have : X.total = 0 := by exact_mod_cast this
    have := H.n0
    omega
  set z : ℕ → ℕ → ℝ := fun j a => amount X R X.mi j a with hz
  have key : ∀ t, ∑ j ∈ range (X.mi + 1), ∑ a ∈ range (R.J j), z j a * ov R X.mi j a t / Len R X.mi j a
      = ∑ w, (X.s w : ℝ) * muC X P w t := by
    intro t
    have clm : ∀ w ∈ (univ : Finset W), X.cls w ∈ range (X.mi + 1) := by
      intro w _
      rw [mem_range, Nat.lt_succ_iff]
      unfold Data.cls
      cases e : X.p w with
      | none => exact Nat.zero_le _
      | some v => exact (X.par_lt w v e).2
    rw [← sum_fiberwise_of_maps_to clm]
    refine sum_congr rfl fun j _ => ?_
    have am : ∀ a, z j a = ∑ w ∈ univ.filter (fun w => X.cls w = j), betaP X R w a * (X.s w : ℝ) := by
      intro a
      simp only [hz]
      unfold amount
      refine sum_congr rfl fun w _ => congrArg (betaP X R w a * ·) ?_
      split
      · next c =>
        have : X.mass w = 0 := by
          rw [X.mass_eq]
          refine sum_eq_zero fun w' hw' => ?_
          have := (X.par_lt w' w (mem_filter.1 hw').2).2
          omega
        rw [this, Nat.cast_zero, add_zero]
      · rw [add_zero]
    simp only [am, sum_mul, sum_div]
    rw [sum_comm]
    refine sum_congr rfl fun w hw => ?_
    have cw := (mem_filter.1 hw).2
    unfold muC mu
    rw [← hR, cw, mul_sum]
    exact sum_congr rfl fun a _ => by ring
  obtain ⟨n, hn, a, b⟩ := find_cell (cum R) y J (by rw [show cum R 0 = 0 from rfl]; exact y0)
    (by rw [top]; exact yT) J0
  have at_n : ∀ n ≤ J, ∑ j ∈ range (X.mi + 1), ∑ a ∈ range (R.J j),
      z j a * ov R X.mi j a (cum R n) / Len R X.mi j a = cum R n := fun n hn =>
    dens_cum R X.mi z I.levels c0 I.dens n hn
  obtain ⟨lam, l0, l1, ey⟩ : ∃ lam, 0 ≤ lam ∧ lam ≤ 1 ∧ y = (1 - lam) * cum R n + lam * cum R (n + 1) := by
    rcases eq_or_lt_of_le (a.trans b) with c | c
    · exact ⟨0, le_rfl, zero_le_one, by rw [sub_zero, one_mul, zero_mul, add_zero]; linarith⟩
    · refine ⟨(y - cum R n) / (cum R (n + 1) - cum R n), div_nonneg (by linarith) (by linarith),
        by rw [div_le_one (by linarith)]; linarith, ?_⟩
      have : cum R (n + 1) - cum R n ≠ 0 := by
        have : (0:ℝ) < cum R (n + 1) - cum R n := by linarith
        exact this.ne'
      field_simp
      ring
  rw [← key]
  have lin : ∀ j ∈ range (X.mi + 1), ∑ a ∈ range (R.J j), z j a * ov R X.mi j a y / Len R X.mi j a
      = (1 - lam) * (∑ a ∈ range (R.J j), z j a * ov R X.mi j a (cum R n) / Len R X.mi j a)
        + lam * ∑ a ∈ range (R.J j), z j a * ov R X.mi j a (cum R (n + 1)) / Len R X.mi j a := by
    intro j hj
    have jm : j ≤ X.mi := Nat.lt_succ_iff.1 (mem_range.1 hj)
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun a _ => ?_
    conv_lhs => rw [ey]
    rw [ov_affine R X.mi j a n I.levels jm c0 hn lam l0 l1]
    ring
  rw [sum_congr rfl lin, sum_add_distrib, ← mul_sum, ← mul_sum, at_n n hn.le, at_n (n + 1) hn, ← ey]

/-! ## Step 1: the model -/

/-- what the families construction says about the edges -/
structure Edges (X : Data W) (zs u0 : ℝ) : Prop where
  c1 : ∀ w, 1 ≤ X.c w
  ident : ∀ v, (∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1)) + X.e v + 1 ≤ X.s v
  zsum : ∑ v, ((X.s v : ℝ) - 1 - X.e v - ∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1)) ≤ zs
  usum : ∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1) ≤ u0

/-- the error of step 1 -/
noncomputable def Delta (X : Data W) (P : Par) (r : ℕ) : ℝ :=
  ∑ j ∈ Icc 1 X.mi, 2 * P.S * (2 * Real.sqrt r * E1 X P r + 8 * P.M j + 3 * slk X P j)

theorem family_part (H : Hyp X P D Q r h) {zs u0 : ℝ} (G : Edges X zs u0) {j : ℕ} (j1 : 1 ≤ j) (jm : j ≤ X.mi)
    (y : ℝ) (y0 : 0 ≤ y) (yT : y ≤ X.total) :
    |∑ v ∈ X.F j, (∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1))
        * ((∑ a ∈ range ((run X P X.mi).J j), beta X (run X P X.mi) v a
            * ramp (Start (run X P X.mi) X.mi j a) (Len (run X P X.mi) X.mi j a) y) - muC X P v y)|
      ≤ 2 * P.S * (2 * Real.sqrt r * E1 X P r + 8 * P.M j + 3 * slk X P j) := by
  have im : j ≤ X.m := le_trans jm X.mi_le
  have I := inv_all H X.mi le_rfl
  set R := run X P X.mi with hR
  set b : W → ℝ := fun v => ∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1) with hb
  have b0 : ∀ v, 0 ≤ b v := fun v => sum_nonneg fun w _ => by
    have : (1:ℝ) ≤ X.c w := by exact_mod_cast G.c1 w
    linarith
  have S1 := H.S1
  have bS : ∀ v, b v ≤ 2 * P.S := by
    intro v
    have h1 := G.ident v
    have h2 := H.sS v
    have h3 : (X.s v : ℝ) = X.s0 v + X.s1 v := by unfold Data.s; push_cast; ring
    have h4 : (0:ℝ) ≤ X.e v := Nat.cast_nonneg _
    simp only [hb]
    linarith [h2.1, h2.2.1]
  have c0 := c0_last H
  rw [← hR] at c0
  -- the clock of the step of family `j`
  set S := clk X P j with hS
  have ec : S = cut X P j := if_pos jm
  have C := clockOK H j1 im
  have c0S : ∀ b < S.J j, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
  have JRS : R.J j = S.J j := by
    obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
    rw [ec, hR, ((run_keep X P jm).1 _ le_rfl).1]; rfl
  set J := R.J j with hJ
  set τ := tau X P j with hτ
  have τ0 : 0 < τ := tau_pos H j1 jm
  have M0 : 0 < P.M j := (M_big H j1 jm).2.1
  have lenR : ∀ a < J, 0 < Len R X.mi j a := by
    intro a ha
    obtain ⟨x, hx, e⟩ := I.levels.anc_surj X.mi le_rfl j jm a ha
    exact sum_pos (fun z hz => I.cpos z (mem_range.1 (mem_filter.1 hz).1)) ⟨x, mem_filter.2 ⟨mem_range.2 hx, e⟩⟩
  have monoR := start_mono R c0 j
  set ν : W → ℝ → ℝ := fun v t => ∑ a ∈ range J, beta X R v a * ramp (Start R X.mi j a) (Len R X.mi j a) t with hν
  have beta0 : ∀ v ∈ X.F j, ∀ a, 0 ≤ beta X R v a := by
    intro v hv a
    have F := I.fam j j1 jm
    have th := F.th v hv
    obtain ⟨_, t, _⟩ := grp_keep (X := X) (P := P) jm v (le_of_eq (mem_filter.1 hv).2)
    rw [← hR] at t
    unfold beta
    rw [t]
    split
    · split <;> norm_num
    · refine add_nonneg ?_ ?_ <;> split <;> linarith [th.1, th.2]
  set G1 : ℝ → ℝ := fun t => ∑ v ∈ X.F j, b v * ν v t with hG1
  set G2 : ℝ → ℝ := fun t => ∑ v ∈ X.F j, b v * muC X P v t with hG2
  have mono1 : ∀ s t, s ≤ t → G1 s ≤ G1 t := fun s t st => sum_le_sum fun v hv =>
    mul_le_mul_of_nonneg_left (sum_le_sum fun a _ => mul_le_mul_of_nonneg_left
      (ramp_mono (len_nonneg _ c0 _ _) st) (beta0 v hv a)) (b0 v)
  have mono2 : ∀ s t, s ≤ t → G2 s ≤ G2 t := fun s t st => sum_le_sum fun v _ =>
    mul_le_mul_of_nonneg_left (muC_mono H v st) (b0 v)
  have nuB : ∀ v, ∀ n ≤ J, ν v (Start R X.mi j n) = ∑ a ∈ range n, beta X R v a := by
    intro v n hn
    simp only [hν]
    rw [← sum_range_add_sum_Ico _ hn]
    have hi : ∑ a ∈ Ico n J, beta X R v a * ramp (Start R X.mi j a) (Len R X.mi j a) (Start R X.mi j n) = 0 :=
      sum_eq_zero fun a ha => by
        rw [ramp_zero (len_nonneg _ c0 _ _) (monoR (mem_Ico.1 ha).1), mul_zero]
    rw [hi, add_zero]
    refine sum_congr rfl fun a ha => ?_
    have an := mem_range.1 ha
    rw [ramp_one (lenR a (by omega)), mul_one]
    rw [← start_succ]
    exact monoR an
  -- `b` is a linear function of the coordinates
  have blin : ∃ α : ℕ → ℝ, ∀ v ∈ X.F j, b v = lin X j α v := by
    have each : ∀ i ∈ Ioc j X.m, ∃ α : ℕ → ℝ, ∀ v ∈ X.F j,
        child X i (fun w => (X.c w : ℝ)) v - child X i (fun _ => 1) v = lin X j α v := by
      intro i hi
      obtain ⟨ji, im'⟩ := mem_Ioc.1 hi
      obtain ⟨α, hα⟩ := H.childLin i j j1 ji im' _ (Test.c)
      obtain ⟨β, hβ⟩ := H.childLin i j j1 ji im' _ (Test.one)
      refine ⟨fun k => α k - β k, fun v hv => ?_⟩
      rw [hα v hv, hβ v hv]
      unfold lin
      rw [← sum_sub_distrib]
      exact sum_congr rfl fun k _ => by ring
    choose! α hα using each
    refine ⟨fun k => ∑ i ∈ Ioc j X.m, α i k, fun v hv => ?_⟩
    have fv : X.fam v = j := (mem_filter.1 hv).2
    have e : lin X j (fun k => ∑ i ∈ Ioc j X.m, α i k) v = ∑ i ∈ Ioc j X.m, lin X j (α i) v := by
      unfold lin
      rw [sum_comm]
      exact sum_congr rfl fun k _ => sum_mul _ _ _
    rw [e, sum_congr rfl fun i hi => (hα i hi v hv).symm]
    simp only [hb]
    have maps : ∀ w ∈ univ.filter (fun w => X.p w = some v), X.fam w ∈ Ioc j X.m := by
      intro w hw
      have := (X.par_lt w v (mem_filter.1 hw).2).1
      exact mem_Ioc.2 ⟨by omega, (X.fam_pos w).2⟩
    rw [← sum_fiberwise_of_maps_to maps]
    refine sum_congr rfl fun i _ => ?_
    unfold child
    rw [← sum_sub_distrib, filter_filter]
  obtain ⟨α, hα⟩ := blin
  have coeff : ∑ k ∈ range (X.d j), |α k| ≤ Real.sqrt r * (2 * P.S) := by
    refine coeff_le H j1 im α (2 * P.S) (by linarith) ?_
    rw [← nsmul_eq_mul, ← sum_const]
    refine sum_le_sum fun v hv => ?_
    rw [← hα v hv]
    exact pow_le_pow_left₀ (b0 v) (bS v) 2
  -- at the boundaries of the level
  have E0 : 0 ≤ E1 X P r := by
    unfold E1 chooseErr
    have := H.L1
    positivity
  set A := 2 * P.S * (2 * Real.sqrt r * E1 X P r) with hA
  have near : ∀ n ≤ J, ∑ v ∈ X.F j, b v * |muC X P v (Start R X.mi j n) - mu X S j v (Start S j j n)|
        ≤ 2 * P.S * slk X P j := by
    intro n hn
    have mv := moved H j1 jm le_rfl n (by rw [← hS, ← JRS]; exact hn)
    rw [← hS, ← hR, ← hτ] at mv
    have cn := clocks_near H j1 im (Start R X.mi j n)
    have lg : lag X P j = 3 * τ := by rw [hτ]; exact if_pos jm
    rw [← hR, ← hS, lg] at cn
    have each : ∀ v ∈ X.F j, |muC X P v (Start R X.mi j n) - mu X S j v (Start S j j n)|
        ≤ |mu X R X.mi v (Start R X.mi j n) - mu X S j v (Start R X.mi j n)|
          + (mu X S j v (Start R X.mi j n + 3 * τ) - mu X S j v (Start R X.mi j n - 3 * τ)) := by
      intro v hv
      refine (abs_sub_le _ (mu X S j v (Start R X.mi j n)) _).trans (add_le_add le_rfl ?_)
      have d := abs_le.1 mv
      rw [abs_le]
      have m1 := mu_mono H j1 im hv (y := Start R X.mi j n - 3 * τ) (y' := Start S j j n) (by linarith [d.2])
      have m2 := mu_mono H j1 im hv (y := Start S j j n) (y' := Start R X.mi j n + 3 * τ) (by linarith [d.1])
      have m3 := mu_mono H j1 im hv (y := Start R X.mi j n - 3 * τ) (y' := Start R X.mi j n) (by linarith)
      have m4 := mu_mono H j1 im hv (y := Start R X.mi j n) (y' := Start R X.mi j n + 3 * τ) (by linarith)
      rw [← hS] at m1 m2 m3 m4
      constructor <;> linarith
    refine (sum_le_sum fun v hv => mul_le_mul (bS v) (each v hv) (abs_nonneg _) (by linarith)).trans ?_
    rw [← mul_sum, sum_add_distrib]
    exact mul_le_mul_of_nonneg_left cn (by linarith)
  have at_n : ∀ n ≤ J, |G1 (Start R X.mi j n) - G2 (Start R X.mi j n)| ≤ A + 2 * P.S * slk X P j := by
    intro n hn
    obtain ⟨k, hk⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
    have km : k < X.mi := by omega
    have F := (famOK H (inv_all H k km.le) km).2 n (by
      rw [← hk, ← ec, ← JRS]; exact hn) α
    rw [← hk, ← ec] at F
    have beq : ∀ a, ∑ v ∈ X.F j, beta X (run X P j) v a * lin X j α v = ∑ v ∈ X.F j, b v * beta X R v a := by
      intro a
      refine sum_congr rfl fun v hv => ?_
      rw [hα v hv, mul_comm, hR, beta_keep X P jm v (le_of_eq (mem_filter.1 hv).2)]
    have lhs : ∑ a ∈ range n, ∑ v ∈ X.F j, beta X (run X P j) v a * lin X j α v = G1 (Start R X.mi j n) := by
      simp only [beq, hG1]
      rw [sum_comm]
      exact sum_congr rfl fun v _ => by rw [nuB v n hn, mul_sum]
    have rhs : 2 * pie X S j j (lin X j α) (Start S j j n) = ∑ v ∈ X.F j, b v * mu X S j v (Start S j j n) := by
      rw [pie_mu, mul_div_cancel₀ _ (two_ne_zero)]
      exact sum_congr rfl fun v hv => by rw [hα v hv]
    rw [lhs, rhs] at F
    have F' : |G1 (Start R X.mi j n) - ∑ v ∈ X.F j, b v * mu X S j v (Start S j j n)| ≤ A := by
      refine F.trans ?_
      rw [hA]
      have := mul_le_mul_of_nonneg_right coeff E0
      nlinarith [this]
    refine (abs_sub_le _ (∑ v ∈ X.F j, b v * mu X S j v (Start S j j n)) _).trans (add_le_add F' ?_)
    simp only [hG2]
    rw [← sum_sub_distrib]
    refine (abs_sum_le_sum_abs _ _).trans (le_trans (sum_le_sum fun v _ => ?_) (near n hn))
    rw [← mul_sub, abs_mul, abs_of_nonneg (b0 v), abs_sub_comm]
  -- how much comes between two boundaries
  have jump : ∀ n < J, G2 (Start R X.mi j (n + 1)) - G2 (Start R X.mi j n)
      ≤ 2 * P.S * (8 * P.M j + 2 * slk X P j) := by
    intro n hn
    have len : Len S j j n ≤ 2 * τ := by
      have F := (I.fam j j1 jm)
      have Je : (run X P j).J j = J := by rw [hJ, hR, ((run_keep X P jm).1 _ le_rfl).1]
      have := (F.len n (by rw [Je]; exact hn)).2
      rwa [← ec] at this
    have g := growth H j1 jm (Start S j j n) (Start S j j (n + 1)) (start_mono S c0S j (Nat.le_succ n))
    rw [← hS] at g
    have g' : ∑ v ∈ X.F j, (mu X S j v (Start S j j (n + 1)) - mu X S j v (Start S j j n)) ≤ 8 * P.M j := by
      refine g.trans ?_
      have s := start_succ S j j n
      have tf := tau_F H j1 jm
      rw [← hτ] at tf
      have n0 : (0:ℝ) ≤ (X.F j).card / X.total := div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)
      have e : 2 * (Start S j j (n + 1) - Start S j j n) * (X.F j).card / X.total
          = 2 * (Start S j j (n + 1) - Start S j j n) * ((X.F j).card / X.total) := by ring
      rw [mul_div_assoc] at tf
      rw [e]
      have := mul_le_mul_of_nonneg_right (show 2 * (Start S j j (n + 1) - Start S j j n) ≤ 4 * τ by linarith) n0
      linarith
    have S' : ∑ v ∈ X.F j, b v * (mu X S j v (Start S j j (n + 1)) - mu X S j v (Start S j j n))
        ≤ 2 * P.S * (8 * P.M j) := by
      refine le_trans (sum_le_sum fun v hv => mul_le_mul_of_nonneg_right (bS v)
        (sub_nonneg.2 (mu_mono H j1 im hv (start_mono S c0S j (Nat.le_succ n))))) ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left g' (by linarith)
    have n1 := near (n + 1) hn
    have n2 := near n hn.le
    have split : G2 (Start R X.mi j (n + 1)) - G2 (Start R X.mi j n)
        ≤ ∑ v ∈ X.F j, b v * (mu X S j v (Start S j j (n + 1)) - mu X S j v (Start S j j n))
          + ∑ v ∈ X.F j, b v * |muC X P v (Start R X.mi j (n + 1)) - mu X S j v (Start S j j (n + 1))|
          + ∑ v ∈ X.F j, b v * |muC X P v (Start R X.mi j n) - mu X S j v (Start S j j n)| := by
      simp only [hG2]
      rw [← sum_sub_distrib, ← sum_add_distrib, ← sum_add_distrib]
      refine sum_le_sum fun v _ => ?_
      rw [← mul_sub, ← mul_add, ← mul_add]
      refine mul_le_mul_of_nonneg_left ?_ (b0 v)
      have a1 := le_abs_self (muC X P v (Start R X.mi j (n + 1)) - mu X S j v (Start S j j (n + 1)))
      have a2 := neg_abs_le (muC X P v (Start R X.mi j n) - mu X S j v (Start S j j n))
      linarith
    refine split.trans ?_
    linarith
  -- between the boundaries
  have J0 : 0 < J := by
    obtain ⟨w, hw⟩ := H.nonempty j j1 im
    have := (I.fam j j1 jm).grpJ w hw
    rw [hJ, hR, ((run_keep X P jm).1 _ le_rfl).1]
    omega
  have s0 : Start R X.mi j 0 = 0 := start_zero _ _ _
  have sJ : Start R X.mi j J = X.total := by
    rw [hJ, start_top R I.levels j jm]
    exact I.tot
  obtain ⟨n, hn, lo, hi⟩ := find_cell (Start R X.mi j) y J (by rw [s0]; exact y0) (by rw [sJ]; exact yT) J0
  have goal : |G1 y - G2 y| ≤ 2 * P.S * (2 * Real.sqrt r * E1 X P r + 8 * P.M j + 3 * slk X P j) := by
    have a := abs_le.1 (at_n n hn.le)
    have c := abs_le.1 (at_n (n + 1) hn)
    have jp := jump n hn
    have m1 := mono1 _ _ lo
    have m2 := mono1 _ _ hi
    have m3 := mono2 _ _ lo
    have m4 := mono2 _ _ hi
    have e : 2 * P.S * (2 * Real.sqrt r * E1 X P r + 8 * P.M j + 3 * slk X P j)
        = (A + 2 * P.S * slk X P j) + 2 * P.S * (8 * P.M j + 2 * slk X P j) := by rw [hA]; ring
    rw [e, abs_le]
    constructor <;> linarith [a.1, a.2, c.1, c.2]
  have e : ∑ v ∈ X.F j, b v * (ν v y - muC X P v y) = G1 y - G2 y := by
    simp only [hG1, hG2]
    rw [← sum_sub_distrib]
    exact sum_congr rfl fun v _ => mul_sub _ _ _
  change |∑ v ∈ X.F j, b v * (ν v y - muC X P v y)| ≤ _
  rw [e]
  exact goal

/-- **Step 1**: in the model the edges before `y` are `y`, up to what was given up and the boundaries -/
theorem model_edges (H : Hyp X P D Q r h) {zs u0 : ℝ} (G : Edges X zs u0) (y : ℝ) (y0 : 0 ≤ y)
    (yT : y ≤ X.total) :
    y - zs - Delta X P r ≤ ∑ w, ((X.e w : ℝ) + X.c w) * muC X P w y ∧
    ∑ w, ((X.e w : ℝ) + X.c w) * muC X P w y ≤ y + u0 + Delta X P r := by
  have I := inv_all H X.mi le_rfl
  set R := run X P X.mi with hR
  set b : W → ℝ := fun v => ∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1) with hb
  have c1 : ∀ w, (0:ℝ) ≤ (X.c w : ℝ) - 1 := fun w => by
    have : (1:ℝ) ≤ X.c w := by exact_mod_cast G.c1 w
    linarith
  set ν : W → ℝ := fun v => ∑ a ∈ range (R.J (X.fam v)), beta X R v a
      * ramp (Start R X.mi (X.fam v) a) (Len R X.mi (X.fam v) a) y with hν
  set μ : W → ℝ := fun w => muC X P w y with hμ
  have child_mu : ∀ w v, X.p w = some v → μ w = ν v := by
    intro w v e
    simp only [hμ, hν]
    rw [muC_eq H, cls_some e, ← hR]
    exact sum_congr rfl fun a _ => by rw [betaP_some _ e]
  have split : ∑ w, ((X.c w : ℝ) - 1) * μ w
      = (∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1) * μ w) + ∑ v, b v * ν v := by
    rw [← sum_fiberwise_of_maps_to (g := X.p) (t := univ) (s := univ) (fun _ _ => mem_univ _),
      Fintype.sum_option]
    refine congrArg _ (sum_congr rfl fun v _ => ?_)
    simp only [hb, sum_mul]
    exact sum_congr rfl fun w hw => by rw [child_mu w v (mem_filter.1 hw).2]
  have nodes := nodes_eq H y y0 yT
  set z : W → ℝ := fun v => (X.s v : ℝ) - 1 - X.e v - b v with hz
  have z0 : ∀ v, 0 ≤ z v := fun v => by
    have := G.ident v
    simp only [hz, hb]; linarith
  have main : ∑ w, ((X.e w : ℝ) + X.c w) * μ w = y
      + ((∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1) * μ w)
        - (∑ v, z v * μ v) + ∑ v, b v * (ν v - μ v)) := by
    have e : ∀ w, ((X.e w : ℝ) + X.c w) * μ w
        = (X.s w : ℝ) * μ w + ((X.c w : ℝ) - 1) * μ w - (z w + b w) * μ w := fun w => by
      simp only [hz]; ring
    simp only [e, sum_sub_distrib, sum_add_distrib, add_mul, mul_sub]
    rw [split]
    change ∑ w, (X.s w : ℝ) * muC X P w y = y at nodes
    change ∑ w, (X.s w : ℝ) * μ w = y at nodes
    rw [nodes]
    ring
  have U : 0 ≤ ∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1) * μ w ∧
      ∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1) * μ w ≤ u0 :=
    ⟨sum_nonneg fun w _ => mul_nonneg (c1 w) (muC_nonneg H w y),
     le_trans (sum_le_sum fun w _ => mul_le_of_le_one_right (c1 w) (muC_le_one H w y)) G.usum⟩
  have Z : 0 ≤ ∑ v, z v * μ v ∧ ∑ v, z v * μ v ≤ zs :=
    ⟨sum_nonneg fun v _ => mul_nonneg (z0 v) (muC_nonneg H v y),
     le_trans (sum_le_sum fun v _ => mul_le_of_le_one_right (z0 v) (muC_le_one H v y)) G.zsum⟩
  have E : |∑ v, b v * (ν v - μ v)| ≤ Delta X P r := by
    have inner : ∑ v, b v * (ν v - μ v) = ∑ j ∈ Icc 1 X.mi, ∑ v ∈ X.F j, b v * (ν v - μ v) := by
      rw [sum_families (X := X)]
      refine (sum_subset (Icc_subset_Icc_right X.mi_le) fun i hi ni => sum_eq_zero fun v hv => ?_).symm
      have fv := (mem_filter.1 hv).2
      have : b v = 0 := by
        refine sum_eq_zero fun w hw => absurd (X.par_lt w v (mem_filter.1 hw).2).2 (fun c => ni ?_)
        rw [fv] at c
        exact mem_Icc.2 ⟨(mem_Icc.1 hi).1, c⟩
      rw [this, zero_mul]
    rw [inner]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j hj => ?_)
    obtain ⟨j1, jm⟩ := mem_Icc.1 hj
    have := family_part H G j1 jm y y0 yT
    rw [← hR] at this
    refine le_trans (le_of_eq (congrArg abs (sum_congr rfl fun v hv => ?_))) this
    have fv : X.fam v = j := (mem_filter.1 hv).2
    simp only [hν, hμ, fv, hb]
  have E' := abs_le.1 E
  change y - zs - Delta X P r ≤ ∑ w, ((X.e w : ℝ) + X.c w) * μ w ∧
    ∑ w, ((X.e w : ℝ) + X.c w) * μ w ≤ y + u0 + Delta X P r
  rw [main]
  constructor <;> linarith [U.1, U.2, Z.1, Z.2, E'.1, E'.2]

/-! ## The counts with the planned times and slots -/

/-- what one family costs -/
noncomputable def Phi (X : Data W) (P : Par) (r i : ℕ) : ℝ := 2 * i * (chooseErr P.N P.A r + 1) + slk X P i

noncomputable def Phis (X : Data W) (P : Par) (r : ℕ) : ℝ := ∑ i ∈ Icc 1 X.m, Phi X P r i

/-- the whole error of section 7 -/
noncomputable def delta (X : Data W) (P : Par) (r : ℕ) : ℝ := Delta X P r + (2 * P.S + 16) * Phis X P r

/-- the number of nodes of one colour in a set -/
def scol (X : Data W) (col : Bool) (w : W) : ℕ := if col then X.s1 w else X.s0 w

/-- **(10)**: before `y` are `y/2` of the low nodes (`t = false`), and of the high ones (`t = true`) -/
theorem node_count (H : Hyp X P D Q r h) (t : Bool) (y : ℝ) (y0 : 0 ≤ y) (yT : y ≤ X.total) :
    |(∑ w ∈ univ.filter (fun w => ptime X P w < y), (scol X (orient X P w ^^ t) w : ℝ)) - y / 2|
      ≤ 2 * P.S * Phis X P r := by
  have half : y / 2 = ∑ i ∈ Icc 1 X.m, (∑ w ∈ X.F i, (X.s w : ℝ) * muC X P w y) / 2 := by
    rw [← sum_div, ← sum_families (X := X), nodes_eq H y y0 yT]
  rw [sum_filter, sum_families (X := X), half, ← sum_sub_distrib, Phis, mul_sum]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
  obtain ⟨i1, im⟩ := mem_Icc.1 hi
  have one : ∀ σ : Bool, |(∑ w ∈ (X.F i).filter (fun w => orient X P w = σ ∧ ptime X P w < y),
        (scol X (σ ^^ t) w : ℝ)) - (∑ w ∈ X.F i, (scol X (σ ^^ t) w : ℝ) * muC X P w y) / 2|
      ≤ P.S * Phi X P r i := by
    intro σ
    have key : ∀ (k : Fin 4) (f : W → ℝ), (∀ w, val X k w = f w) → scl P k = P.S → (∀ w, f w ≤ P.S) →
        |(∑ w ∈ (X.F i).filter (fun w => orient X P w = σ ∧ ptime X P w < y), f w)
          - (∑ w ∈ X.F i, f w * muC X P w y) / 2| ≤ P.S * Phi X P r i := by
      intro k f e es le
      have := times_est H i1 im k (fun w => by rw [e, es]; exact le w) σ y
      simp only [e, es] at this
      exact this
    cases c : (σ ^^ t)
    · exact key 0 (fun w => (scol X false w : ℝ)) (fun _ => rfl) rfl (fun w => (H.sS w).1)
    · exact key 1 (fun w => (scol X true w : ℝ)) (fun _ => rfl) rfl (fun w => (H.sS w).2.1)
  have lhs : ∑ w ∈ X.F i, (if ptime X P w < y then (scol X (orient X P w ^^ t) w : ℝ) else 0)
      = ∑ σ : Bool, ∑ w ∈ (X.F i).filter (fun w => orient X P w = σ ∧ ptime X P w < y),
          (scol X (σ ^^ t) w : ℝ) := by
    rw [← sum_filter, ← sum_fiberwise _ (fun w => orient X P w)]
    refine sum_congr rfl fun σ _ => ?_
    rw [filter_filter]
    refine sum_congr (filter_congr fun w _ => and_comm) fun w hw => ?_
    rw [(mem_filter.1 hw).2.1]
  have rhs : (∑ w ∈ X.F i, (X.s w : ℝ) * muC X P w y) / 2
      = ∑ σ : Bool, (∑ w ∈ X.F i, (scol X (σ ^^ t) w : ℝ) * muC X P w y) / 2 := by
    rw [← sum_div, sum_comm]
    refine congrArg (· / 2) (sum_congr rfl fun w _ => ?_)
    rw [← sum_mul, Fintype.sum_bool]
    refine congrArg (· * _) ?_
    unfold scol Data.s
    cases t <;> simp [add_comm]
  rw [lhs, rhs, ← sum_sub_distrib, Fintype.sum_bool]
  refine (abs_add_le _ _).trans ?_
  linarith [one true, one false]

/-- **(11)**: the planned slots before `y` -/
theorem slot_count (H : Hyp X P D Q r h) {zs u0 : ℝ} (G : Edges X zs u0) (y : ℝ) (y0 : 0 ≤ y)
    (yT : y ≤ X.total) :
    let N := (∑ w ∈ univ.filter (fun w => ptime X P w < y), (X.e w : ℝ))
      + ∑ w ∈ univ.filter (fun w => slot X P w < y), (X.c w : ℝ)
    y - zs - delta X P r ≤ N ∧ N ≤ y + u0 + delta X P r := by
  intro N
  have S1 := H.S1
  have a : |(∑ w ∈ univ.filter (fun w => ptime X P w < y), (X.e w : ℝ)) - ∑ w, (X.e w : ℝ) * muC X P w y|
      ≤ 2 * P.S * Phis X P r := by
    rw [sum_filter, sum_families (X := X), sum_families (X := X) (fun w => (X.e w : ℝ) * muC X P w y),
      ← sum_sub_distrib, Phis, mul_sum]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
    obtain ⟨i1, im⟩ := mem_Icc.1 hi
    have one : ∀ σ : Bool, |(∑ w ∈ (X.F i).filter (fun w => orient X P w = σ ∧ ptime X P w < y), (X.e w : ℝ))
          - (∑ w ∈ X.F i, (X.e w : ℝ) * muC X P w y) / 2| ≤ P.S * Phi X P r i := by
      intro σ
      exact times_est H i1 im 2 (fun w => (H.sS w).2.2.1) σ y
    have lhs : ∑ w ∈ X.F i, (if ptime X P w < y then (X.e w : ℝ) else 0)
        = ∑ σ : Bool, ∑ w ∈ (X.F i).filter (fun w => orient X P w = σ ∧ ptime X P w < y), (X.e w : ℝ) := by
      rw [← sum_filter, ← sum_fiberwise _ (fun w => orient X P w)]
      refine sum_congr rfl fun σ _ => ?_
      rw [filter_filter]
      exact sum_congr (filter_congr fun w _ => and_comm) fun _ _ => rfl
    have rhs : ∑ w ∈ X.F i, (X.e w : ℝ) * muC X P w y
        = ∑ _σ : Bool, (∑ w ∈ X.F i, (X.e w : ℝ) * muC X P w y) / 2 := by
      rw [Fintype.sum_bool]; ring
    rw [lhs, rhs, ← sum_sub_distrib, Fintype.sum_bool]
    refine (abs_add_le _ _).trans ?_
    linarith [one true, one false]
  have c : |(∑ w ∈ univ.filter (fun w => slot X P w < y), (X.c w : ℝ)) - ∑ w, (X.c w : ℝ) * muC X P w y|
      ≤ 16 * Phis X P r := by
    rw [sum_filter, sum_families (X := X), sum_families (X := X) (fun w => (X.c w : ℝ) * muC X P w y),
      ← sum_sub_distrib, Phis, mul_sum]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
    obtain ⟨i1, im⟩ := mem_Icc.1 hi
    rw [← sum_filter]
    refine (slots_est H i1 im y).trans ?_
    unfold Phi
    have s0 : 0 ≤ slk X P i := by
      unfold slk
      split
      · next c => exact mul_nonneg (by positivity) (M_big H i1 c).2.1.le
      · exact le_rfl
    have e0 : (0:ℝ) ≤ i * (chooseErr P.N P.A r + 1) := by unfold chooseErr; positivity
    linarith
  obtain ⟨m1, m2⟩ := model_edges H G y y0 yT
  have e : ∑ w, ((X.e w : ℝ) + X.c w) * muC X P w y
      = ∑ w, (X.e w : ℝ) * muC X P w y + ∑ w, (X.c w : ℝ) * muC X P w y := by
    rw [← sum_add_distrib]; exact sum_congr rfl fun w _ => add_mul _ _ _
  rw [e] at m1 m2
  have a' := abs_le.1 a
  have c' := abs_le.1 c
  have d : delta X P r = Delta X P r + 2 * P.S * Phis X P r + 16 * Phis X P r := by unfold delta; ring
  constructor <;> simp only [N, d] <;> linarith [a'.1, a'.2, c'.1, c'.2]

end SmallPower.Plan
