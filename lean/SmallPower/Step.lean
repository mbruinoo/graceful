import Mathlib
import SmallPower.Drafts

/-!
# One step: (a), the shares, the amounts of the sets just treated, (b), and the induction
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-- the error of a sum over the sets drafted before a moment -/
noncomputable def E1 (X : Data W) (P : Par) (r : ℕ) : ℝ := (2 * X.m * chooseErr P.N P.A r + 1) * P.L

theorem chooseErr_nonneg (N A d : ℕ) : 0 ≤ chooseErr N A d := by unfold chooseErr; positivity

theorem E1_nonneg (H : Hyp X P D Q r h) : 0 ≤ E1 X P r := by
  have := chooseErr_nonneg P.N P.A r
  exact mul_nonneg (by positivity) (Lpos H).le

theorem E1_le (H : Hyp X P D Q r h) : E1 X P r ≤ Q ^ 2 := H.E

/-! ## Small numbers -/

theorem rL (H : Hyp X P D Q r h) : (r:ℝ) * P.L * Real.sqrt P.L ≤ Q / 100 := by
  have := H.QL; linarith

theorem r_sqrtL (H : Hyp X P D Q r h) : (r:ℝ) * Real.sqrt P.L ≤ Q / 100 := by
  refine le_trans ?_ (rL H)
  refine mul_le_mul_of_nonneg_right ?_ (Real.sqrt_nonneg _)
  exact le_mul_of_one_le_right (Nat.cast_nonneg _) H.L1

theorem r_le (H : Hyp X P D Q r h) : (r:ℝ) ≤ Q / 100 := by
  refine le_trans ?_ (r_sqrtL H)
  refine le_mul_of_one_le_right (Nat.cast_nonneg _) ?_
  rw [Real.le_sqrt zero_le_one (Lpos H).le, one_pow]
  exact H.L1

theorem sqrt_rL (H : Hyp X P D Q r h) : Real.sqrt r * Real.sqrt P.L ≤ Q / 100 := by
  refine le_trans ?_ (r_sqrtL H)
  refine mul_le_mul_of_nonneg_right ?_ (Real.sqrt_nonneg _)
  have r1 : (1:ℝ) ≤ r := by exact_mod_cast H.r1
  rw [Real.sqrt_le_left (by linarith)]
  nlinarith

theorem eta_pos (H : Hyp X P D Q r h) : 0 < eta D Q := one_div_pos.2 (pow_pos (Qpos H) _)

/-- `Q ^ n η ≤ 1 / Q` for `n < D` -/
theorem pow_eta (H : Hyp X P D Q r h) {n : ℕ} (nD : n + 1 ≤ D) : Q ^ n * eta D Q ≤ 1 / Q := by
  have q := Qpos H
  unfold eta
  rw [mul_one_div, div_le_div_iff₀ (pow_pos q _) q, one_mul, ← pow_succ]
  exact pow_le_pow_right₀ (by linarith [H.Q100]) (by omega)

theorem zeta_small (H : Hyp X P D Q r h) {i : ℕ} (hi : 1 ≤ h i) (hD : h i + 1 ≤ D) :
    0 ≤ zeta D Q h i ∧ zeta D Q h i ≤ 1 / (2 * Q) := by
  have q := Qpos H
  unfold zeta
  refine ⟨div_nonneg (mul_nonneg (pow_pos q _).le (eta_pos H).le) two_pos.le, ?_⟩
  have := pow_eta H (show D - h i + 1 ≤ D by omega)
  rw [show (1:ℝ) / (2 * Q) = (1 / Q) / 2 by ring]
  exact div_le_div_of_nonneg_right this two_pos.le

theorem M_big (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.mi) :
    Q ^ (2 * D + 10) ≤ P.M i ∧ 0 < P.M i ∧ E1 X P r * Q ^ 8 ≤ P.M i := by
  have q := Qpos H
  have q1 : 1 ≤ Q := by linarith [H.Q100]
  have a := (H.M i i1 im).1
  refine ⟨a, lt_of_lt_of_le (pow_pos q _) a, le_trans ?_ a⟩
  refine (mul_le_mul_of_nonneg_right (E1_le H) (pow_pos q _).le).trans ?_
  rw [← pow_add]
  exact pow_le_pow_right₀ q1 (by omega)

/-- `|F| τ / n' = 2 M` -/
theorem tau_F (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.mi) :
    tau X P i * (X.F i).card / X.total = 2 * P.M i := by
  have n : (X.total:ℝ) ≠ 0 := by have := H.n0; positivity
  have c := (card_pos H i1 (le_trans im X.mi_le)).ne'
  unfold tau; field_simp

theorem card_le_total (H : Hyp X P D Q r h) (i : ℕ) : ((X.F i).card : ℝ) ≤ X.total := by
  have : (X.F i).card ≤ X.total := by
    rw [card_eq_sum_ones]
    exact (sum_le_sum fun w _ => H.s1 w).trans (sum_le_sum_of_subset (subset_univ _))
  exact_mod_cast this

theorem tau_ge_two (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.mi) : 2 ≤ tau X P i := by
  have c := card_pos H i1 (le_trans im X.mi_le)
  have n := card_le_total H i
  have M := (M_big H i1 im).1
  have M1 : (1:ℝ) ≤ P.M i := le_trans (one_le_pow₀ (by linarith [H.Q100])) M
  unfold tau
  rw [le_div_iff₀ c]
  have n0 : (0:ℝ) ≤ X.total := Nat.cast_nonneg _
  nlinarith

/-! ## Shares and chances of the families treated -/

theorem grp_keep {j k : ℕ} (jk : j ≤ k) (v : W) (hv : X.fam v ≤ j) :
    grp X (run X P k) v = grp X (run X P j) v ∧ (run X P k).th v = (run X P j).th v
      ∧ (run X P k).J (X.fam v) = (run X P j).J (X.fam v) ∧ (run X P k).sig v = (run X P j).sig v := by
  obtain ⟨k1, k2⟩ := run_keep X P jk
  obtain ⟨s, d, t⟩ := k2 v hv
  have J := (k1 _ hv).1
  exact ⟨by simp only [grp, s, d, J], t, J, s⟩

theorem parOK {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) :
    ParOK X P (run X P k) (k + 1) := by
  have A1 : 1 ≤ P.A := le_trans H.n0 H.An
  refine ⟨I.levels.one, fun j hj => ?_, fun w hw v e => ?_⟩
  · rcases Nat.eq_zero_or_pos j with c | c
    · rw [c, I.levels.one]; exact A1
    · rw [((run_keep X P (show j ≤ k by omega)).1 j le_rfl).1]
      exact (I.fam j c (by omega)).JA
  · have fw : X.fam w = k + 1 := (mem_filter.1 hw).2
    have p := X.par_lt w v e
    set j := X.fam v with hj
    have j1 : 1 ≤ j := (X.fam_pos v).1
    have jk : j ≤ k := by omega
    have F := I.fam j j1 jk
    have vF : v ∈ X.F j := mem_filter.2 ⟨mem_univ _, hj.symm⟩
    obtain ⟨g, t, J, _⟩ := grp_keep (X := X) (P := P) jk v (le_of_eq hj.symm)
    rw [← hj] at J
    rw [g, t, J]
    exact ⟨(F.th v vF).1, (F.th v vF).2, F.grpJ v vF, F.JA, F.th1 v vF⟩

theorem betaP_keep {k : ℕ} {w : W} (hw : X.fam w ≤ k + 1) (S : St W)
    (keep : ∀ v, X.fam v ≤ k → ∀ a, beta X S v a = beta X (run X P k) v a) (a : ℕ) :
    betaP X S w a = betaP X (run X P k) w a := by
  cases e : X.p w with
  | none => rw [betaP_none _ e, betaP_none _ e]
  | some v =>
    have := (X.par_lt w v e).1
    rw [betaP_some _ e, betaP_some _ e, keep v (by omega)]

/-- the cut state has the chances of the state before -/
theorem beta_cut {k : ℕ} (v : W) (hv : X.fam v ≤ k) (a : ℕ) :
    beta X (cut X P (k + 1)) v a = beta X (run X P k) v a := by
  have J : (cut X P (k + 1)).J (X.fam v) = (run X P k).J (X.fam v) := refine_J_old _ _ _ _ hv
  have s : (cut X P (k + 1)).sig = (run X P k).sig := rfl
  have d : (cut X P (k + 1)).dint = (run X P k).dint := rfl
  have t : (cut X P (k + 1)).th = (run X P k).th := rfl
  simp only [beta, extra, grp, J, s, d, t]
  split_ifs <;> first | rfl | omega

/-! ## The cut state -/

structure CutOK (X : Data W) (P : Par) (k : ℕ) : Prop where
  lev : Levels (cut X P (k + 1)).J (cut X P (k + 1)).up (k + 1)
  c0 : ∀ b < (cut X P (k + 1)).J (k + 1), 0 < (cut X P (k + 1)).c b
  J : ∀ j ≤ k, (cut X P (k + 1)).J j = (run X P k).J j
  len : ∀ j ≤ k, ∀ a, Len (cut X P (k + 1)) (k + 1) j a = Len (run X P k) k j a
  start : ∀ j ≤ k, ∀ a, Start (cut X P (k + 1)) (k + 1) j a = Start (run X P k) k j a
  tot : ∑ b ∈ range ((cut X P (k + 1)).J (k + 1)), (cut X P (k + 1)).c b = X.total
  old : ∀ j ≤ k, ∀ a < (run X P k).J j, 3 / 4 * tau X P (k + 1) ≤ Len (run X P k) k j a
  newl : ∀ a < (cut X P (k + 1)).J (k + 1),
    3 / 4 * tau X P (k + 1) ≤ Len (cut X P (k + 1)) (k + 1) (k + 1) a ∧
    Len (cut X P (k + 1)) (k + 1) (k + 1) a ≤ 2 * tau X P (k + 1)
  JA : (cut X P (k + 1)).J (k + 1) ≤ P.A

theorem len_top {W' : Type} [Fintype W'] [DecidableEq W'] (st : St W') (ℓ a : ℕ) (ha : a < st.J ℓ) :
    Len st ℓ ℓ a = st.c a := by
  unfold Len
  have : (range (st.J ℓ)).filter (fun b => anc st.up ℓ ℓ b = a) = {a} := by
    ext x
    rw [mem_filter, mem_singleton, mem_range, anc_self]
    exact ⟨fun h => h.2, fun h => ⟨h ▸ ha, h⟩⟩
  rw [this, sum_singleton]

theorem D_pos (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.mi) : 2 ≤ D := by
  have := H.h1 i i1 im
  have := H.hD i i1 (le_trans im X.mi_le)
  omega

theorem eta_small (H : Hyp X P D Q r h) (D0 : 1 ≤ D) : eta D Q ≤ 1 / 100 := by
  unfold eta
  exact one_div_le_one_div_of_le (by norm_num) (Q_pow_big H (2 * D) (by omega))

/-- every interval of the levels there are is at least three quarters of the next unit long -/
theorem long {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) (j : ℕ) (hj : j ≤ k)
    (a : ℕ) (ha : a < (run X P k).J j) : 3 / 4 * tau X P (k + 1) ≤ Len (run X P k) k j a := by
  have D2 := D_pos H (show 1 ≤ k + 1 by omega) km
  have c0 : ∀ b < (run X P k).J k, 0 ≤ (run X P k).c b := fun b hb => (I.cpos b hb).le
  obtain ⟨b, hb, e⟩ := I.levels.anc_surj k le_rfl j hj a ha
  have le : Len (run X P k) k k b ≤ Len (run X P k) k j a := by
    rw [len_top _ _ _ hb]
    exact single_le_sum (f := (run X P k).c) (fun x hx => c0 x (mem_range.1 (mem_filter.1 hx).1))
      (mem_filter.2 ⟨mem_range.2 hb, e⟩)
  refine le_trans ?_ le
  obtain ⟨j', hj', q⟩ := I.lb b hb
  refine le_trans ?_ q
  have ms := moves_small H hj' km.le
  rcases ms with ⟨m1, m2⟩ | c
  swap
  · omega
  have T0 := T_pos H (show j' ≤ X.mi by omega)
  have Ta := T_anti H (show j' ≤ k + 1 by omega) (show 1 ≤ k + 1 by omega) km
  have : T X P j' * eta D Q ≤ T X P j' * (1 / 100) := mul_le_mul_of_nonneg_left m2 T0.le
  linarith

theorem cutOK {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) : CutOK X P k := by
  have i1 : 1 ≤ k + 1 := by omega
  have im : k + 1 ≤ X.mi := km
  set st := run X P k with hst
  set τ := tau X P (k + 1) with hτ
  have τ0 : 0 < τ := tau_pos H i1 im
  have lev : Levels (cut X P (k + 1)).J (cut X P (k + 1)).up (k + 1) := refine_levels st k τ I.levels
  have c0 : ∀ b < (cut X P (k + 1)).J (k + 1), 0 < (cut X P (k + 1)).c b := refine_c_pos st k τ I.cpos
  have J : ∀ j ≤ k, (cut X P (k + 1)).J j = st.J j := fun j hj => refine_J_old st k τ j hj
  have len : ∀ j ≤ k, ∀ a, Len (cut X P (k + 1)) (k + 1) j a = Len st k j a :=
    fun j hj a => refine_len st k τ I.levels j a hj
  have start : ∀ j ≤ k, ∀ a, Start (cut X P (k + 1)) (k + 1) j a = Start st k j a := fun j hj a =>
    sum_congr rfl fun a' _ => len j hj a'
  have tot : ∑ b ∈ range ((cut X P (k + 1)).J (k + 1)), (cut X P (k + 1)).c b = X.total := by
    have a := start_top _ lev 0 (by omega)
    have b := start_top _ I.levels 0 (by omega)
    rw [← a, J 0 (by omega), start 0 (by omega), b]
    exact I.tot
  have old : ∀ j ≤ k, ∀ a < st.J j, 3 / 4 * τ ≤ Len st k j a := fun j hj a ha => long H I km j hj a ha
  have newl : ∀ a < (cut X P (k + 1)).J (k + 1),
      3 / 4 * τ ≤ Len (cut X P (k + 1)) (k + 1) (k + 1) a ∧
      Len (cut X P (k + 1)) (k + 1) (k + 1) a ≤ 2 * τ := by
    intro a ha
    rw [len_top _ _ _ ha]
    have ha' := ha
    rw [show (cut X P (k + 1)).J (k + 1) = before st τ (st.J k) from refine_J_top st k τ] at ha'
    have u := refine_up_lt st k τ a ha'
    rw [show (cut X P (k + 1)).c a = _ from refine_c st k τ a]
    refine part_len st τ τ0 _ ?_
    have := old k le_rfl _ u
    rwa [len_top _ _ _ u] at this
  refine ⟨lev, c0, J, len, start, tot, old, newl, ?_⟩
  -- not more intervals than nodes
  have h1 : ((cut X P (k + 1)).J (k + 1) : ℝ) ≤ X.total := by
    have : ∑ b ∈ range ((cut X P (k + 1)).J (k + 1)), (1:ℝ)
        ≤ ∑ b ∈ range ((cut X P (k + 1)).J (k + 1)), (cut X P (k + 1)).c b := by
      refine sum_le_sum fun b hb => ?_
      rw [mem_range] at hb
      have l := (newl b hb).1
      rw [len_top _ _ _ hb] at l
      have := tau_ge_two H i1 im
      linarith
    rw [tot] at this
    simpa using this
  exact le_trans (by exact_mod_cast h1) H.An

/-! ## (a): the drafts grow at the expected rate -/

/-- the lengths of a level now against its lengths when it was cut -/
theorem len_near {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) {j : ℕ} (j1 : 1 ≤ j)
    (jk : j ≤ k) (a : ℕ) (ha : a < (run X P j).J j) :
    |Len (cut X P j) j j a - Len (run X P k) k j a| ≤ 2 * eta D Q * Len (run X P k) k j a := by
  have D2 := D_pos H (show 1 ≤ k + 1 by omega) km
  have η0 := eta_pos H
  have η1 := eta_small H (show 1 ≤ D by omega)
  have F := I.fam j j1 jk
  have l := (F.len a ha).1
  have τ0 := tau_pos H j1 (show j ≤ X.mi by omega)
  have m1 := I.moves j j1 jk a (by omega)
  have m2 := I.moves j j1 jk (a + 1) (by omega)
  rw [start_succ, start_succ] at m2
  have ms : 2 * (k - j + 1 : ℕ) * mv X P D Q j ≤ tau X P j * eta D Q := by
    rcases moves_small H jk km.le with ⟨m, _⟩ | c
    · have : T X P j = tau X P j := if_neg (by omega)
      rwa [this] at m
    · omega
  have close : |Len (cut X P j) j j a - Len (run X P k) k j a| ≤ tau X P j * eta D Q := by
    rw [abs_le] at m1 m2 ⊢
    constructor <;> linarith [m1.1, m1.2, m2.1, m2.2]
  refine close.trans ?_
  have c := (abs_le.1 close).2
  have : tau X P j * eta D Q ≤ tau X P j * (1 / 100) := mul_le_mul_of_nonneg_left η1 τ0.le
  have : 37 / 50 * tau X P j ≤ Len (run X P k) k j a := by linarith
  nlinarith

set_option maxHeartbeats 2000000 in
theorem pie_growth {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) (χ : W → ℝ)
    (hχ : Test X (k + 1) χ) (hB : ∀ w ∈ X.F (k + 1), |χ w| ≤ P.L) (u v : ℝ) (u0 : 0 ≤ u) (uv : u ≤ v)
    (vT : v ≤ X.total) :
    |pie X (cut X P (k + 1)) (k + 1) (k + 1) χ v - pie X (cut X P (k + 1)) (k + 1) (k + 1) χ u
        - (v - u) / (2 * X.total) * ∑ w ∈ X.F (k + 1), χ w|
      ≤ (v - u) / (2 * X.total) * (X.F (k + 1)).card * zeta D Q h (k + 1) := by
  set i := k + 1 with hi
  have i1 : 1 ≤ i := by omega
  have imi : i ≤ X.mi := km
  have im : i ≤ X.m := le_trans imi X.mi_le
  have C := cutOK H I km
  set S := cut X P (k + 1) with hS
  have D2 := D_pos H i1 imi
  have n0 : (0:ℝ) < X.total := by exact_mod_cast H.n0
  have q := Qpos H
  have L0 := Lpos H
  have η0 := eta_pos H
  have η1 := eta_small H (show 1 ≤ D by omega)
  have K := parOK H I km
  have bk : ∀ w ∈ X.F i, ∀ a, betaP X S w a = betaP X (run X P k) w a := fun w hw a =>
    betaP_keep (le_of_eq (mem_filter.1 hw).2) S (fun v hv a => beta_cut v hv a) a
  have c0 : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
  have len0 : ∀ j ≤ i, ∀ a < S.J j, 0 < Len S i j a := by
    intro j hj a ha
    obtain ⟨b, hb, e⟩ := C.lev.anc_surj i le_rfl j hj a ha
    exact sum_pos (fun x hx => C.c0 x (mem_range.1 (mem_filter.1 hx).1)) ⟨b, mem_filter.2 ⟨mem_range.2 hb, e⟩⟩
  have ovs : ∀ j ≤ i, ∑ a ∈ range (S.J j), (ov S i j a v - ov S i j a u) = v - u := by
    intro j hj
    rw [sum_sub_distrib, ov_sum S C.lev j hj _ C.tot v (u0.trans uv) vT,
      ov_sum S C.lev j hj _ C.tot u u0 (uv.trans vT)]
  set cls := fun j => (X.F i).filter (fun w => X.cls w = j) with hcls
  set Y : ℕ → ℕ → ℝ := fun j a => ∑ w ∈ cls j, betaP X S w a * χ w with hY
  set Sj : ℕ → ℝ := fun j => ∑ w ∈ cls j, χ w with hSj
  have clsi : ∀ w ∈ X.F i, X.cls w ∈ range i := fun w hw => by
    rw [mem_range]
    have := X.cls_lt w
    rwa [(mem_filter.1 hw).2] at this
  have tot : ∑ w ∈ X.F i, χ w = ∑ j ∈ range i, Sj j := (sum_fiberwise_of_maps_to clsi χ).symm
  have card : ((X.F i).card : ℝ) = ∑ j ∈ range i, ((cls j).card : ℝ) := by
    rw [← Nat.cast_sum, ← card_eq_sum_card_fiberwise clsi]
  have key : ∀ j < i, ∀ a < S.J j, |Y j a - Len S i j a / X.total * Sj j|
      ≤ Len S i j a / X.total * (cls j).card * zeta D Q h i := by
    intro j hj a ha
    have zz := (zeta_small H (H.h1 i i1 imi) (H.hD i i1 im)).1
    rcases Nat.eq_zero_or_pos j with j0 | j1
    · subst j0
      have J0 : S.J 0 = 1 := C.lev.one
      obtain rfl : a = 0 := by omega
      have l : Len S i 0 0 = X.total := by
        have := start_top S C.lev 0 (by omega)
        rw [J0, C.tot] at this
        simpa [Start] using this
      have : Y 0 0 = Sj 0 := by
        refine sum_congr rfl fun w hw => ?_
        have e := (mem_filter.1 hw).2
        have : X.p w = none := by
          cases e' : X.p w with
          | none => rfl
          | some v =>
            rw [cls_some e'] at e
            have := (X.fam_pos v).1
            omega
        rw [betaP_none _ this, if_pos rfl, one_mul]
      rw [this, l, div_self n0.ne', one_mul, sub_self, abs_zero]
      exact mul_nonneg (by rw [one_mul]; exact Nat.cast_nonneg _) zz
    · have jk : j ≤ k := by omega
      have jm : j ≤ X.m := by omega
      have F := I.fam j j1 jk
      have Jj : S.J j = (run X P j).J j := by
        rw [C.J j jk, ((run_keep X P jk).1 j le_rfl).1]
      have ha' : a < (run X P j).J j := by rwa [← Jj]
      have regroup : ∀ g : W → ℝ, ∑ v ∈ X.F j, g v * child X i χ v
          = ∑ w ∈ cls j, (match X.p w with | none => 0 | some v => g v) * χ w := by
        intro g
        have maps : ∀ w ∈ cls j, X.p w ∈ (X.F j).image some := by
          intro w hw
          have e := (mem_filter.1 hw).2
          cases e' : X.p w with
          | none => rw [cls_none e'] at e; omega
          | some v =>
            rw [cls_some e'] at e
            exact mem_image.2 ⟨v, mem_filter.2 ⟨mem_univ _, e⟩, rfl⟩
        rw [← sum_fiberwise_of_maps_to maps, sum_image (fun a _ b _ e => Option.some_injective _ e)]
        refine sum_congr rfl fun v hv => ?_
        unfold child
        rw [mul_sum]
        have fv := (mem_filter.1 hv).2
        refine sum_congr ?_ fun w hw => ?_
        · ext w
          simp only [hcls, mem_filter, mem_univ, true_and]
          constructor
          · rintro ⟨e, f⟩
            exact ⟨⟨mem_filter.2 ⟨mem_univ _, f⟩, by rw [cls_some e]; exact fv⟩, e⟩
          · rintro ⟨⟨f, _⟩, e⟩
            exact ⟨e, (mem_filter.1 f).2⟩
        · rw [(mem_filter.1 hw).2]
      have Yc : Y j a = ∑ v ∈ X.F j, beta X (run X P j) v a * child X i χ v := by
        have : ∑ v ∈ X.F j, beta X (run X P j) v a * child X i χ v
            = ∑ v ∈ X.F j, beta X (run X P k) v a * child X i χ v :=
          sum_congr rfl fun v hv => by rw [beta_keep X P jk v (le_of_eq (mem_filter.1 hv).2)]
        rw [this, regroup]
        refine sum_congr rfl fun w hw => ?_
        have hw1 := (mem_filter.1 hw).1
        rw [bk w hw1]
        have e := (mem_filter.1 hw).2
        cases e' : X.p w with
        | none => rw [cls_none e'] at e; omega
        | some v => rw [betaP_some _ e']
      have Sc : Sj j = ∑ v ∈ X.F j, child X i χ v := by
        have := regroup (fun _ => 1)
        simp only [one_mul] at this
        rw [this]
        refine sum_congr rfl fun w hw => ?_
        have e := (mem_filter.1 hw).2
        cases e' : X.p w with
        | none => rw [cls_none e'] at e; omega
        | some v => simp
      have Kc : ((cls j).card : ℝ) = ∑ v ∈ X.F j, child X i (fun _ => 1) v := by
        have e1 : ∑ v ∈ X.F j, child X i (fun _ => 1) v
            = ∑ v ∈ X.F j, ∑ w ∈ univ.filter (fun w => X.p w = some v ∧ X.fam w = i), (1:ℝ) := rfl
        rw [e1, card_eq_sum_ones, Nat.cast_sum]
        have maps : ∀ w ∈ cls j, X.p w ∈ (X.F j).image some := by
          intro w hw
          have e := (mem_filter.1 hw).2
          cases e' : X.p w with
          | none => rw [cls_none e'] at e; omega
          | some v =>
            rw [cls_some e'] at e
            exact mem_image.2 ⟨v, mem_filter.2 ⟨mem_univ _, e⟩, rfl⟩
        rw [← sum_fiberwise_of_maps_to maps, sum_image (fun a _ b _ e => Option.some_injective _ e)]
        refine sum_congr rfl fun v hv => sum_congr ?_ fun _ _ => by simp
        ext w
        have fv := (mem_filter.1 hv).2
        simp only [hcls, mem_filter, mem_univ, true_and]
        constructor
        · rintro ⟨⟨f, _⟩, e⟩
          exact ⟨e, (mem_filter.1 f).2⟩
        · rintro ⟨e, f⟩
          exact ⟨⟨mem_filter.2 ⟨mem_univ _, f⟩, by rw [cls_some e]; exact fv⟩, e⟩
      rcases Nat.eq_zero_or_pos (cls j).card with c | c
      · have e := card_eq_zero.1 c
        have a1 : Y j a = 0 := by simp [hY, e]
        have a2 : Sj j = 0 := by simp [hSj, e]
        rw [a1, a2, e]; simp
      -- there is a child set, so the parents are higher
      have hh : h i < h j := by
        obtain ⟨w, hw⟩ := Finset.card_pos.1 c
        obtain ⟨hw1, e⟩ := mem_filter.1 hw
        cases e' : X.p w with
        | none => rw [cls_none e'] at e; omega
        | some v =>
          have := H.par w v e'
          rw [cls_some e'] at e
          rwa [(mem_filter.1 hw1).2, e] at this
      have hDj := H.hD j j1 jm
      obtain ⟨α, hα, hcoef⟩ := child_coeff H j1 hj im χ hχ P.L L0.le hB
      have amt := F.amt a ha' α
      have e1 : ∑ v ∈ X.F j, beta X (run X P j) v a * lin X j α v = Y j a := by
        rw [Yc]; exact sum_congr rfl fun v hv => by rw [hα v hv]
      have e2 : ∑ v ∈ X.F j, lin X j α v = Sj j := by
        rw [Sc]; exact sum_congr rfl fun v hv => (hα v hv).symm
      rw [e1, e2] at amt
      rw [← Kc] at hcoef
      set l := Len (cut X P j) j j a with hl
      set l' := Len S i j a with hl'
      have l'st : l' = Len (run X P k) k j a := C.len j jk a
      have near : |l - l'| ≤ 2 * eta D Q * l' := by rw [l'st]; exact len_near H I km j1 jk a ha'
      have l'0 : 0 < l' := len0 j hj.le a ha
      have l0 : 0 ≤ l := by
        have := (F.len a ha').1
        have := tau_pos H j1 (show j ≤ X.mi by omega)
        linarith
      have lle : l ≤ (1 + 2 * eta D Q) * l' := by
        have := (abs_le.1 near).2; linarith
      have Sb : |Sj j| ≤ P.L * (cls j).card := by
        refine (abs_sum_le_sum_abs _ _).trans ?_
        rw [mul_comm, ← nsmul_eq_mul]
        exact sum_le_card_nsmul _ _ _ fun w hw => hB w (mem_filter.1 hw).1
      have e0 : 0 ≤ eps D Q h j := add_nonneg (mul_nonneg (pow_pos q _).le η0.le) η0.le
      -- the two errors
      have A1 : |Y j a - l / X.total * Sj j|
          ≤ l / X.total * (Real.sqrt r * Real.sqrt P.L * P.L * (cls j).card) * eps D Q h j := by
        refine amt.trans ?_
        rw [show l * (X.F j).card / X.total * (∑ k ∈ range (X.d j), |α k|) * eps D Q h j
          = l / X.total * ((∑ k ∈ range (X.d j), |α k|) * (X.F j).card) * eps D Q h j by ring]
        exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hcoef (div_nonneg l0 n0.le)) e0
      have A2 : |l / X.total * Sj j - l' / X.total * Sj j|
          ≤ l' / X.total * (2 * eta D Q * P.L * (cls j).card) := by
        rw [← sub_mul, abs_mul, ← sub_div, abs_div, abs_of_pos n0]
        have := mul_le_mul (div_le_div_of_nonneg_right near n0.le) Sb (abs_nonneg _)
          (div_nonneg (mul_nonneg (mul_nonneg two_pos.le η0.le) l'0.le) n0.le)
        exact this.trans_eq (by ring)
      have A3 : Real.sqrt r * Real.sqrt P.L * P.L * eps D Q h j * (1 + 2 * eta D Q) + 2 * eta D Q * P.L
          ≤ zeta D Q h i := by
        set n := D - h i with hn
        have n1 : 1 ≤ n := by have := H.hD i i1 im; omega
        have eb : eps D Q h j ≤ 2 * Q ^ (n - 1) * eta D Q := by
          have p1 : Q ^ (D - h j) ≤ Q ^ (n - 1) := pow_le_pow_right₀ (by linarith [H.Q100]) (by omega)
          have p2 : 1 ≤ Q ^ (n - 1) := one_le_pow₀ (by linarith [H.Q100])
          unfold eps
          nlinarith [mul_le_mul_of_nonneg_right p1 η0.le, mul_le_mul_of_nonneg_right p2 η0.le]
        have sl : Real.sqrt r * Real.sqrt P.L * P.L ≤ Q / 100 := by
          refine le_trans ?_ (rL H)
          have r1 : (1:ℝ) ≤ r := by exact_mod_cast H.r1
          have : Real.sqrt r ≤ r := by rw [Real.sqrt_le_left (by linarith)]; nlinarith
          calc Real.sqrt r * Real.sqrt P.L * P.L = Real.sqrt r * P.L * Real.sqrt P.L := by ring
            _ ≤ r * P.L * Real.sqrt P.L :=
              mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right this L0.le) (Real.sqrt_nonneg _)
        have Ls : P.L ≤ Q / 100 := by
          refine le_trans ?_ (rL H)
          have r1 : (1:ℝ) ≤ r := by exact_mod_cast H.r1
          have s1 : (1:ℝ) ≤ Real.sqrt P.L := by
            rw [Real.le_sqrt zero_le_one L0.le, one_pow]; exact H.L1
          have : P.L ≤ r * P.L := le_mul_of_one_le_left L0.le r1
          exact this.trans (le_mul_of_one_le_right (mul_nonneg (Nat.cast_nonneg _) L0.le) s1)
        have Qn : Q ^ n = Q * Q ^ (n - 1) := by rw [← pow_succ']; congr 1; omega
        have p2 : 1 ≤ Q ^ (n - 1) := one_le_pow₀ (by linarith [H.Q100])
        set p := Q ^ (n - 1) with hp
        have zi : zeta D Q h i = Q * p * eta D Q / 2 := by unfold zeta; rw [← hn, Qn]
        have t1 : Real.sqrt r * Real.sqrt P.L * P.L * eps D Q h j ≤ Q / 100 * (2 * p * eta D Q) :=
          mul_le_mul sl eb e0 (by positivity)
        have t2 : Real.sqrt r * Real.sqrt P.L * P.L * eps D Q h j * (1 + 2 * eta D Q)
            ≤ Q / 100 * (2 * p * eta D Q) * (51 / 50) :=
          mul_le_mul t1 (by linarith) (by linarith) (by positivity)
        have t3 : 2 * eta D Q * P.L ≤ 2 * eta D Q * (Q / 100) * p := by
          refine (mul_le_mul_of_nonneg_left Ls (by positivity)).trans ?_
          exact le_mul_of_one_le_right (by positivity) p2
        have : 0 ≤ Q * p * eta D Q := by positivity
        rw [zi]
        nlinarith
      have mid := abs_sub_le (Y j a) (l / X.total * Sj j) (l' / X.total * Sj j)
      refine mid.trans ((add_le_add A1 A2).trans ?_)
      have step1 : l / X.total * (Real.sqrt r * Real.sqrt P.L * P.L * (cls j).card) * eps D Q h j
          ≤ (1 + 2 * eta D Q) * l' / X.total * (Real.sqrt r * Real.sqrt P.L * P.L * (cls j).card)
            * eps D Q h j := by
        refine mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
          (div_le_div_of_nonneg_right lle n0.le) (by positivity)) e0
      refine (add_le_add step1 le_rfl).trans ?_
      have fin := mul_le_mul_of_nonneg_left A3
        (show 0 ≤ l' / X.total * (cls j).card from mul_nonneg (div_nonneg l'0.le n0.le) (Nat.cast_nonneg _))
      refine le_trans (le_of_eq ?_) fin
      ring
  -- add over the classes and their stretches
  have diff : pie X S i i χ v - pie X S i i χ u - (v - u) / (2 * X.total) * ∑ w ∈ X.F i, χ w
      = (∑ j ∈ range i, ∑ a ∈ range (S.J j), (ov S i j a v - ov S i j a u) / Len S i j a
          * (Y j a - Len S i j a / X.total * Sj j)) / 2 := by
    rw [pie_classes, pie_classes, tot]
    have : ∀ j ∈ range i, ∑ a ∈ range (S.J j), (ov S i j a v - ov S i j a u) / Len S i j a
          * (Y j a - Len S i j a / X.total * Sj j)
        = (∑ a ∈ range (S.J j), Y j a * (ov S i j a v / Len S i j a))
          - (∑ a ∈ range (S.J j), Y j a * (ov S i j a u / Len S i j a)) - (v - u) / X.total * Sj j := by
      intro j hj
      have hj' := mem_range.1 hj
      have : ∀ a ∈ range (S.J j), (ov S i j a v - ov S i j a u) / Len S i j a
            * (Y j a - Len S i j a / X.total * Sj j)
          = Y j a * (ov S i j a v / Len S i j a) - Y j a * (ov S i j a u / Len S i j a)
            - (ov S i j a v - ov S i j a u) * (Sj j / X.total) := by
        intro a ha
        have := (len0 j hj'.le a (mem_range.1 ha)).ne'
        field_simp

      rw [sum_congr rfl this, sum_sub_distrib, sum_sub_distrib, ← sum_mul, ovs j hj'.le]
      ring
    rw [sum_congr rfl this, sum_sub_distrib, sum_sub_distrib, ← mul_sum]
    simp only [hY, hcls]
    ring
  rw [diff, abs_div, abs_two]
  have bound : ∀ j ∈ range i, |∑ a ∈ range (S.J j), (ov S i j a v - ov S i j a u) / Len S i j a
        * (Y j a - Len S i j a / X.total * Sj j)| ≤ (v - u) / X.total * (cls j).card * zeta D Q h i := by
    intro j hj
    have hj' := mem_range.1 hj
    have each : ∀ a ∈ range (S.J j), |(ov S i j a v - ov S i j a u) / Len S i j a
          * (Y j a - Len S i j a / X.total * Sj j)|
        ≤ (ov S i j a v - ov S i j a u) * ((cls j).card * zeta D Q h i / X.total) := by
      intro a ha
      have ha' := mem_range.1 ha
      have l0 := len0 j hj'.le a ha'
      have o0 : 0 ≤ ov S i j a v - ov S i j a u := sub_nonneg.2 (ov_mono S c0 j a uv)
      rw [abs_mul, abs_div, abs_of_nonneg o0, abs_of_pos l0]
      refine (mul_le_mul_of_nonneg_left (key j hj' a ha') (div_nonneg o0 l0.le)).trans_eq ?_
      field_simp
    refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum each).trans_eq ?_)
    rw [← sum_mul, ovs j hj'.le]
    ring
  have := (abs_sum_le_sum_abs _ _).trans (sum_le_sum bound)
  refine (div_le_div_of_nonneg_right this two_pos.le).trans_eq ?_
  rw [← sum_mul, ← mul_sum, ← card]
  ring

end SmallPower.Plan
