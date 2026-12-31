import Mathlib
import SmallPower.Count7

/-!
# From the clock of a family to the last clock
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-! ## Spreading -/

/-- the part of `[s, s + l]` that is before `y` -/
noncomputable def ramp (s l y : ℝ) : ℝ := max 0 (min (y - s) l) / l

theorem ov_ramp (S : St W) (ℓ j a : ℕ) (y : ℝ) (l0 : 0 ≤ Len S ℓ j a) :
    ov S ℓ j a y / Len S ℓ j a = ramp (Start S ℓ j a) (Len S ℓ j a) y := by
  rw [ov_clamp S ℓ j a y l0]; rfl

theorem ramp_nonneg {s l y : ℝ} (l0 : 0 ≤ l) : 0 ≤ ramp s l y := div_nonneg (le_max_left _ _) l0

theorem ramp_mono {s l y y' : ℝ} (l0 : 0 ≤ l) (yy : y ≤ y') : ramp s l y ≤ ramp s l y' :=
  div_le_div_of_nonneg_right (max_le_max le_rfl (min_le_min (by linarith) le_rfl)) l0

theorem ramp_zero {s l y : ℝ} (l0 : 0 ≤ l) (ys : y ≤ s) : ramp s l y = 0 := by
  unfold ramp
  rw [max_eq_left ((min_le_left _ _).trans (by linarith)), zero_div]

theorem ramp_one {s l y : ℝ} (l0 : 0 < l) (ys : s + l ≤ y) : ramp s l y = 1 := by
  unfold ramp
  rw [min_eq_right (by linarith), max_eq_right l0.le, div_self l0.ne']

theorem ramp_le_one {s l y : ℝ} (l0 : 0 < l) : ramp s l y ≤ 1 := by
  unfold ramp
  rw [div_le_one l0]
  exact max_le l0.le (min_le_right _ _)

/-- **A stretch whose ends move little** changes what is before `y` little, and only near `y`. -/
theorem ramp_move {s l s' l' τ ε y : ℝ} (τ0 : 0 < τ) (ε0 : 0 ≤ ε) (ετ : ε ≤ τ / 50) (lo : τ / 2 ≤ l)
    (hi : l ≤ 3 * τ) (ds : |s' - s| ≤ ε) (de : |(s' + l') - (s + l)| ≤ ε) :
    |ramp s' l' y - ramp s l y| ≤ 10 * ε / τ * (ramp s l (y + 4 * τ) - ramp s l (y - 4 * τ)) := by
  have d1 := abs_le.1 ds
  have d2 := abs_le.1 de
  have l0 : 0 < l := by linarith
  have l'0 : 0 < l' := by linarith [d1.1, d1.2, d2.1, d2.2]
  have rhs : 0 ≤ 10 * ε / τ * (ramp s l (y + 4 * τ) - ramp s l (y - 4 * τ)) :=
    mul_nonneg (div_nonneg (by linarith) τ0.le) (sub_nonneg.2 (ramp_mono l0.le (by linarith)))
  rcases le_or_gt y (s - ε) with c | c
  · rw [ramp_zero (s := s') (y := y) l'0.le (by linarith [d1.1]), ramp_zero (s := s) (y := y) l0.le (by linarith), sub_zero, abs_zero]
    exact rhs
  rcases le_or_gt (s + l + ε) y with c' | c'
  · rw [ramp_one (s := s') (y := y) l'0 (by linarith [d2.2]), ramp_one (s := s) (y := y) l0 (by linarith), sub_self, abs_zero]
    exact rhs
  rw [ramp_one (s := s) (y := y + 4 * τ) l0 (by linarith), ramp_zero (s := s) (y := y - 4 * τ) l0.le (by linarith), sub_zero, mul_one]
  have l'lo : 23 / 50 * τ ≤ l' := by linarith [d1.1, d1.2, d2.1, d2.2]
  have one : |ramp s' l' y - ramp s l y| ≤ |max 0 (min (y - s') l') * l - max 0 (min (y - s) l) * l'| / (l * l') := by
    refine le_of_eq ?_
    unfold ramp
    rw [div_sub_div _ _ l'0.ne' l0.ne', abs_div, abs_of_pos (mul_pos l'0 l0), mul_comm l' l]
    congr 2
    ring
  have lip : ∀ a b c d : ℝ, |max 0 (min a b) - max 0 (min c d)| ≤ max |a - c| |b - d| := fun a b c d => by
    have h1 := abs_max_sub_max_le_max 0 (min a b) 0 (min c d)
    rw [sub_self, abs_zero] at h1
    exact (h1.trans (max_le ((abs_nonneg _).trans (le_refl _)) le_rfl)).trans (abs_min_sub_min_le_max _ _ _ _)
  have dl : |l' - l| ≤ 2 * ε := by
    rw [abs_le]; constructor <;> linarith [d1.1, d1.2, d2.1, d2.2]
  have num : |max 0 (min (y - s') l') * l - max 0 (min (y - s) l) * l'| ≤ 2 * ε * l + l * (2 * ε) := by
    have e : max 0 (min (y - s') l') * l - max 0 (min (y - s) l) * l'
        = (max 0 (min (y - s') l') - max 0 (min (y - s) l)) * l + max 0 (min (y - s) l) * (l - l') := by ring
    rw [e]
    refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
    · rw [abs_mul, abs_of_pos l0]
      refine mul_le_mul_of_nonneg_right ((lip _ _ _ _).trans (max_le ?_ dl)) l0.le
      rw [show y - s' - (y - s) = -(s' - s) by ring, abs_neg]; linarith
    · rw [abs_mul, abs_of_nonneg (le_max_left _ _), abs_sub_comm]
      exact mul_le_mul (max_le l0.le (min_le_right _ _)) dl (abs_nonneg _) l0.le
  refine one.trans ((div_le_div_of_nonneg_right num (mul_pos l0 l'0).le).trans ?_)
  rw [show 2 * ε * l + l * (2 * ε) = l * (4 * ε) by ring, mul_div_mul_left _ _ l0.ne',
    div_le_div_iff₀ l'0 τ0]
  nlinarith

/-! ## What is before a moment -/

theorem mu_eq (S : St W) (ℓ : ℕ) (c0 : ∀ b < S.J ℓ, 0 ≤ S.c b) (w : W) (y : ℝ) :
    mu X S ℓ w y = ∑ a ∈ range (S.J (X.cls w)), betaP X S w a
      * ramp (Start S ℓ (X.cls w) a) (Len S ℓ (X.cls w) a) y :=
  sum_congr rfl fun a _ => by rw [ov_ramp S ℓ _ a y (len_nonneg S c0 _ _)]

theorem betaP_nn (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {w : W} (hw : w ∈ X.F i) (a : ℕ) :
    0 ≤ betaP X (clk X P i) w a := by
  have C := clockOK H i1 im
  rw [C.same w hw a]
  exact betaP_nonneg C.K hw a

theorem mu_mono (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {w : W} (hw : w ∈ X.F i) {y y' : ℝ}
    (yy : y ≤ y') : mu X (clk X P i) i w y ≤ mu X (clk X P i) i w y' := by
  have C := clockOK H i1 im
  have c0 : ∀ b < (clk X P i).J i, 0 ≤ (clk X P i).c b := fun b hb => (C.c0 b hb).le
  rw [mu_eq _ _ c0, mu_eq _ _ c0]
  exact sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (ramp_mono (len_nonneg _ c0 _ _) yy)
    (betaP_nn H i1 im hw a)

/-- (a), summed: how fast the sets of an inner family come -/
theorem growth (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (imi : i ≤ X.mi) (u v : ℝ) (uv : u ≤ v) :
    ∑ w ∈ X.F i, (mu X (clk X P i) i w v - mu X (clk X P i) i w u)
      ≤ 2 * (v - u) * (X.F i).card / X.total := by
  obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
  have im : k + 1 ≤ X.m := le_trans imi X.mi_le
  have km : k < X.mi := by omega
  have C := clockOK H i1 im
  have I := inv_all H k km.le
  have ec : clk X P (k + 1) = cut X P (k + 1) := if_pos imi
  set S := clk X P (k + 1) with hS
  set T : ℝ := (X.total : ℝ) with hT
  have n0 : (0:ℝ) < T := by rw [hT]; exact_mod_cast H.n0
  have c0 : ∀ b < S.J (k + 1), 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
  -- nothing happens outside `[0, n']`
  have clip : ∀ w ∈ X.F (k + 1), ∀ y, mu X S (k + 1) w (max 0 (min y T)) = mu X S (k + 1) w y := by
    intro w hw y
    rw [mu_eq _ _ c0, mu_eq _ _ c0]
    refine sum_congr rfl fun a _ => ?_
    by_cases z : betaP X S w a = 0
    · rw [z, zero_mul, zero_mul]
    have aJ : a < S.J (X.cls w) := by
      by_contra c
      apply z
      have cl : X.cls w < k + 1 := by
        have := X.cls_lt w; rwa [(mem_filter.1 hw).2] at this
      rw [C.same w hw a]
      cases e : X.p w with
      | none =>
        rw [cls_none e, C.AN 0 (by omega), C.K.one] at c
        rw [betaP_none _ e, if_neg (by omega)]
      | some v =>
        have ok := C.K.ok w hw v e
        rw [cls_some e] at c cl
        rw [betaP_some _ e]
        refine beta_zero _ v a ok.2.2.1 ?_
        rw [C.AN _ cl] at c; omega
    have cl : X.cls w ≤ k + 1 := by
      have := X.cls_lt w; rw [(mem_filter.1 hw).2] at this; omega
    have s0 : 0 ≤ Start S (k + 1) (X.cls w) a := by
      have := start_mono S c0 (X.cls w) (Nat.zero_le a)
      rwa [start_zero] at this
    have e1 : Start S (k + 1) (X.cls w) a + Len S (k + 1) (X.cls w) a ≤ T := by
      have := start_mono S c0 (X.cls w) (show a + 1 ≤ S.J (X.cls w) by omega)
      rw [start_succ, start_top S C.lev _ cl, C.tot] at this
      exact this
    have l0 := len_nonneg S c0 (X.cls w) a
    congr 1
    unfold ramp
    congr 1
    set s := Start S (k + 1) (X.cls w) a
    set l := Len S (k + 1) (X.cls w) a
    rcases le_total y 0 with c | c
    · rw [max_eq_left ((min_le_left _ _).trans c), max_eq_left ((min_le_left _ _).trans (by linarith)),
        max_eq_left ((min_le_left _ _).trans (by linarith))]
    rcases le_total T y with c' | c'
    · rw [min_eq_right c', max_eq_right n0.le, min_eq_right (by linarith : l ≤ T - s),
        min_eq_right (by linarith : l ≤ y - s)]
    · rw [min_eq_left c', max_eq_right c]
  set u' := max 0 (min u T) with hu'
  set v' := max 0 (min v T) with hv'
  have uv' : u' ≤ v' := max_le_max le_rfl (min_le_min uv le_rfl)
  have d : v' - u' ≤ v - u := by
    have h1 := abs_max_sub_max_le_max 0 (min v T) 0 (min u T)
    have h2 := abs_min_sub_min_le_max v T u T
    rw [sub_self, abs_zero] at h1
    rw [sub_self, abs_zero, abs_of_nonneg (sub_nonneg.2 uv), max_eq_left (sub_nonneg.2 uv)] at h2
    have h3 : max (0:ℝ) |min v T - min u T| ≤ v - u := max_le (sub_nonneg.2 uv) h2
    exact (le_abs_self _).trans (h1.trans h3)
  have e : ∑ w ∈ X.F (k + 1), (mu X S (k + 1) w v - mu X S (k + 1) w u)
      = 2 * (pie X S (k + 1) (k + 1) (fun _ => 1) v' - pie X S (k + 1) (k + 1) (fun _ => 1) u') := by
    rw [pie_mu, pie_mu]
    simp only [one_mul]
    rw [sum_sub_distrib, sum_congr rfl fun w hw => (clip w hw v).symm,
      sum_congr rfl fun w hw => (clip w hw u).symm]
    ring
  have g := pie_growth H I km (fun _ => 1) Test.one (fun w _ => by simpa using H.L1) u' v' (le_max_left _ _) uv'
    (max_le n0.le (min_le_right _ _))
  rw [← ec] at g
  try rw [← hT] at g
  rw [sum_const, nsmul_eq_mul, mul_one] at g
  obtain ⟨z0, z1⟩ := zeta_small H (H.h1 _ i1 imi) (H.hD _ i1 im)
  have z2 : zeta D Q h (k + 1) ≤ 1 := z1.trans (by
    rw [div_le_one (by linarith [H.Q100])]; linarith [H.Q100])
  set F : ℝ := ((X.F (k + 1)).card : ℝ) with hF
  have F0 : 0 ≤ F := Nat.cast_nonneg _
  set c := (v' - u') / (2 * T) * F with hc
  have c00 : 0 ≤ c := mul_nonneg (div_nonneg (sub_nonneg.2 uv') (by positivity)) F0
  have g' := (abs_le.1 g).2
  try rw [← hc] at g'
  have := mul_le_of_le_one_right c00 z2
  rw [e]
  refine le_trans (show _ ≤ 4 * c by linarith) ?_
  rw [hc, show 4 * ((v' - u') / (2 * T) * F) = 2 * (v' - u') * F / T by ring]
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right (by linarith) F0) n0.le

/-! ## Boundaries in two clocks -/

/-- a boundary of a coarse level as a boundary of a finer one -/
theorem start_level (st : St W) (ℓ i j a : ℕ) (lev : Levels st.J st.up ℓ) (ji : j ≤ i) (il : i ≤ ℓ) :
    Start st ℓ j a = Start st ℓ i (((range (st.J i)).filter fun b => anc st.up i j b < a).card) := by
  have e : (range (st.J i)).filter (fun b => anc st.up i j b < a)
      = range (((range (st.J i)).filter fun b => anc st.up i j b < a).card) := by
    refine downclosed_eq_range fun x y xy hy => ?_
    rw [mem_filter, mem_range] at hy ⊢
    exact ⟨by omega, lt_of_le_of_lt (lev.anc_mono i il j xy) hy.2⟩
  rw [start_eq, start_eq]
  congr 1
  refine filter_congr fun b hb => ?_
  have bl := mem_range.1 hb
  have m := lev.anc_lt ℓ le_rfl i il b bl
  rw [← lev.anc_anc ℓ le_rfl j i ji il b]
  set c := anc st.up ℓ i b
  have h1 : c ∈ (range (st.J i)).filter (fun b => anc st.up i j b < a) ↔ anc st.up i j c < a := by
    rw [mem_filter, mem_range]
    exact ⟨fun x => x.2, fun x => ⟨m, x⟩⟩
  rw [← h1]
  conv_lhs => rw [e]
  rw [mem_range]

/-- between the clock of an inner family and the last one the boundaries it knows move very little -/
theorem moved (H : Hyp X P D Q r h) {i j : ℕ} (i1 : 1 ≤ i) (imi : i ≤ X.mi) (ji : j ≤ i) (a : ℕ)
    (ha : a ≤ (clk X P i).J j) :
    |Start (run X P X.mi) X.mi j a - Start (clk X P i) i j a| ≤ tau X P i / 100 := by
  have im : i ≤ X.m := le_trans imi X.mi_le
  have C := clockOK H i1 im
  have I := inv_all H X.mi le_rfl
  have ec : clk X P i = cut X P i := if_pos imi
  set S := clk X P i with hS
  set R := run X P X.mi with hR
  set b := ((range (S.J i)).filter fun b => anc S.up i j b < a).card with hb
  have bJ : b ≤ S.J i := (card_filter_le _ _).trans_eq (card_range _)
  have JR : ∀ c ≤ i, R.J c = S.J c ∧ R.up c = S.up c := by
    intro c ci
    have := (run_keep X P imi).1 c ci
    rw [ec]
    obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
    exact this
  have e1 : Start S i j a = Start S i i b := start_level S i i j a C.lev ji le_rfl
  have eb : ((range (R.J i)).filter fun x => anc R.up i j x < a).card = b := by
    rw [hb, (JR i le_rfl).1]
    exact congrArg card (filter_congr fun x _ => by rw [anc_congr (fun c ci => (JR c ci).2)])
  have e2 : Start R X.mi j a = Start R X.mi i b := by
    rw [start_level R X.mi i j a I.levels ji imi, eb]
  have JRi : b ≤ (run X P i).J i := by
    have := ((run_keep X P imi).1 i le_rfl).1
    rw [← this, ← hR, (JR i le_rfl).1]; exact bJ
  have m := I.moves i i1 imi b JRi
  try rw [← hR] at m
  try rw [← ec] at m
  rw [e1, e2]
  refine m.trans ?_
  have D2 := D_pos H i1 imi
  rcases moves_small H imi le_rfl with ⟨a1, a2⟩ | c
  · have T : T X P i = tau X P i := if_neg (by omega)
    rw [T] at a1
    have τ0 := tau_pos H i1 imi
    have := mul_le_mul_of_nonneg_left a2 τ0.le
    push_cast at a1 ⊢
    linarith
  · omega

/-- the length of a stretch of family `j`, in the clock of a later family -/
theorem stretch_len (H : Hyp X P D Q r h) {i j : ℕ} (i1 : 1 ≤ i) (imi : i ≤ X.mi) (j1 : 1 ≤ j) (ji : j < i)
    (a : ℕ) (ha : a < (clk X P i).J j) :
    tau X P j / 2 ≤ Len (clk X P i) i j a ∧ Len (clk X P i) i j a ≤ 3 * tau X P j := by
  obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
  have im : k + 1 ≤ X.m := le_trans imi X.mi_le
  have C := clockOK H i1 im
  have I := inv_all H k (by omega)
  have jk : j ≤ k := by omega
  have jm : j ≤ X.mi := by omega
  have eb : baseSt X P (k + 1) = run X P k := by
    have : baseSt X P (k + 1) = run X P (k + 1 - 1) := if_pos imi
    simpa using this
  have J : (clk X P (k + 1)).J j = (run X P j).J j := by
    rw [C.AN j ji, eb, ((run_keep X P jk).1 j le_rfl).1]
  have F := I.fam j j1 jk
  rw [J] at ha
  have len := F.len a ha
  have L : Len (clk X P (k + 1)) (k + 1) j a = Len (run X P k) k j a := by
    rw [(C.start j ji a).2, eb, Nat.add_sub_cancel]
  have m1 := abs_le.1 (I.moves j j1 jk a ha.le)
  have m2 := abs_le.1 (I.moves j j1 jk (a + 1) (by omega))
  rw [start_succ, start_succ] at m2
  have τ0 := tau_pos H j1 jm
  have small : ((k - j + 1 : ℕ) : ℝ) * mv X P D Q j ≤ tau X P j / 100 := by
    have D2 := D_pos H i1 imi
    rcases moves_small H jk (show k ≤ X.mi by omega) with ⟨a1, a2⟩ | c
    · have T : T X P j = tau X P j := if_neg (by omega)
      rw [T] at a1
      have := mul_le_mul_of_nonneg_left a2 τ0.le
      linarith
    · omega
  rw [L]
  constructor <;> linarith [len.1, len.2, m1.1, m1.2, m2.1, m2.2]

/-- **The transfer**: the sets of an inner family have nearly the same part before `y` in the two clocks. -/
theorem transfer (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (imi : i ≤ X.mi) (y : ℝ) :
    ∑ w ∈ X.F i, |mu X (run X P X.mi) X.mi w y - mu X (clk X P i) i w y| ≤ 4 * i * P.M i := by
  have im : i ≤ X.m := le_trans imi X.mi_le
  have C := clockOK H i1 im
  have I := inv_all H X.mi le_rfl
  have ec : clk X P i = cut X P i := if_pos imi
  set S := clk X P i with hS
  set R := run X P X.mi with hR
  set τ := tau X P i with hτ
  have τ0 : 0 < τ := tau_pos H i1 imi
  have n0 : (0:ℝ) < X.total := by exact_mod_cast H.n0
  have card := card_pos H i1 im
  have τF : τ * (X.F i).card / X.total = 2 * P.M i := tau_F H i1 imi
  have Mpos := (M_big H i1 imi).2.1
  have c0 : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
  have c0R : ∀ b < R.J X.mi, 0 ≤ R.c b := fun b hb => (I.cpos b hb).le
  have JR : ∀ j < i, R.J j = S.J j := by
    intro j ji
    have := ((run_keep X P imi).1 j ji.le).1
    rw [ec]
    obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
    exact this
  have clsi : ∀ w ∈ X.F i, X.cls w < i := fun w hw => by
    have := X.cls_lt w
    rwa [(mem_filter.1 hw).2] at this
  have betaR : ∀ w ∈ X.F i, ∀ a, betaP X R w a = betaP X S w a := by
    intro w hw a
    rw [C.same w hw a]
    cases e : X.p w with
    | none => rw [betaP_none _ e, betaP_none _ e]
    | some v =>
      have cl := clsi w hw
      rw [cls_some e] at cl
      have vm : X.fam v ≤ X.mi := by omega
      have vF : v ∈ X.F (X.fam v) := mem_filter.2 ⟨mem_univ _, rfl⟩
      obtain ⟨_, agree⟩ := C.agree _ (X.fam_pos v).1 cl vm
      rw [betaP_some _ e, betaP_some _ e, (agree v vF).1, hR, beta_keep X P vm v le_rfl]
  have per : ∀ j < i, ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), |mu X R X.mi w y - mu X S i w y|
      ≤ 4 * P.M i := by
    intro j ji
    set cl := (X.F i).filter (fun w => X.cls w = j) with hcl
    have cw : ∀ w ∈ cl, w ∈ X.F i ∧ X.cls w = j := fun w hw => mem_filter.1 hw
    rcases Nat.eq_zero_or_pos j with j0 | j1
    · have : ∀ w ∈ cl, |mu X R X.mi w y - mu X S i w y| = 0 := by
        intro w hw
        obtain ⟨wF, wc⟩ := cw w hw
        have J1 : S.J 0 = 1 := by rw [C.AN 0 (by omega), C.K.one]
        have eT : ∀ (s : St W) (ℓ : ℕ), Levels s.J s.up ℓ → ∑ b ∈ range (s.J ℓ), s.c b = X.total →
            s.J 0 = 1 → Start s ℓ 0 0 = 0 ∧ Len s ℓ 0 0 = X.total := by
          intro s ℓ lv tot one
          refine ⟨start_zero _ _ _, ?_⟩
          have := start_top s lv 0 (Nat.zero_le _)
          rw [one, start_succ, start_zero, zero_add, tot] at this
          exact this
        have RJ : R.J 0 = 1 := I.levels.one
        obtain ⟨s1, l1⟩ := eT S i C.lev C.tot J1
        obtain ⟨s2, l2⟩ := eT R X.mi I.levels I.tot RJ
        rw [mu_eq _ _ c0, mu_eq _ _ c0R, wc, j0, RJ, J1, sum_range_one, sum_range_one, s1, l1, s2, l2,
          betaR w wF, sub_self, abs_zero]
      rw [sum_eq_zero this]
      positivity
    have jm : j ≤ X.mi := by omega
    set τj := tau X P j with hτj
    have τj0 : 0 < τj := tau_pos H j1 jm
    have ττ : τ ≤ τj := H.order j i j1 ji.le imi
    have each : ∀ w ∈ cl, |mu X R X.mi w y - mu X S i w y|
        ≤ 10 * (τ / 100) / τj * (mu X S i w (y + 4 * τj) - mu X S i w (y - 4 * τj)) := by
      intro w hw
      obtain ⟨wF, wc⟩ := cw w hw
      rw [mu_eq _ _ c0R, mu_eq _ _ c0, mu_eq _ _ c0, mu_eq _ _ c0, wc, JR j ji, ← sum_sub_distrib,
        ← sum_sub_distrib, mul_sum]
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun a ha => ?_)
      have aJ := mem_range.1 ha
      have b0 : 0 ≤ betaP X S w a := betaP_nn H i1 im wF a
      rw [betaR w wF, ← mul_sub, abs_mul, abs_of_nonneg b0, ← mul_sub, mul_left_comm]
      refine mul_le_mul_of_nonneg_left ?_ b0
      have len := stretch_len H i1 imi j1 ji a aJ
      rw [← hS, ← hτj] at len
      have m1 := moved H i1 imi ji.le a aJ.le
      have m2 := moved H i1 imi ji.le (a + 1) aJ
      rw [← hR, ← hS, ← hτ] at m1 m2
      rw [start_succ, start_succ] at m2
      exact ramp_move τj0 (by positivity) (by linarith) len.1 len.2 m1 m2
    refine (sum_le_sum each).trans ?_
    rw [← mul_sum]
    have g := growth H i1 imi (y - 4 * τj) (y + 4 * τj) (by linarith)
    rw [← hS] at g
    have sub : ∑ w ∈ cl, (mu X S i w (y + 4 * τj) - mu X S i w (y - 4 * τj))
        ≤ ∑ w ∈ X.F i, (mu X S i w (y + 4 * τj) - mu X S i w (y - 4 * τj)) :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun w hw _ =>
        sub_nonneg.2 (mu_mono H i1 im hw (by linarith))
    refine (mul_le_mul_of_nonneg_left (sub.trans g) (div_nonneg (by positivity) τj0.le)).trans ?_
    have e : 10 * (τ / 100) / τj * (2 * (y + 4 * τj - (y - 4 * τj)) * (X.F i).card / X.total)
        = 160 / 100 * (τ * (X.F i).card / X.total) := by field_simp; ring
    rw [e, τF]
    linarith
  rw [← sum_fiberwise_of_maps_to (g := X.cls) (t := range i) (s := X.F i)
    (fun w hw => mem_range.2 (clsi w hw))]
  refine (sum_le_sum fun j hj => per j (mem_range.1 hj)).trans (le_of_eq ?_)
  rw [sum_const, card_range, nsmul_eq_mul]
  ring

end SmallPower.Plan
