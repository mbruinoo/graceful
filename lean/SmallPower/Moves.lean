import Mathlib
import SmallPower.Shares

/-!
# The amounts of the sets just treated, (b) "the clock hardly moves", and the induction
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-! ## The beta of a set add up to its whole weight -/

/-- what the family just treated gets -/
theorem famOK {k : ℕ} (H : Hyp X P D Q r h) (I : Inv X P D Q h k) (km : k < X.mi) :
    FamOK X P D Q h (k + 1) ∧
    ∀ n ≤ (cut X P (k + 1)).J (k + 1), ∀ α : ℕ → ℝ,
      |(∑ a ∈ range n, ∑ v ∈ X.F (k + 1), beta X (run X P (k + 1)) v a * lin X (k + 1) α v)
          - 2 * pie X (cut X P (k + 1)) (k + 1) (k + 1) (lin X (k + 1) α)
              (Start (cut X P (k + 1)) (k + 1) (k + 1) n)|
        ≤ 2 * ((∑ m ∈ range (X.d (k + 1)), |α m|) * E1 X P r) := by
  set i := k + 1 with hi
  have i1 : 1 ≤ i := by omega
  have imi : i ≤ X.mi := km
  have im : i ≤ X.m := le_trans imi X.mi_le
  have C := cutOK H I km
  have Dr := drafted_ok H I km
  have Sh := shared_ok H I km
  set S := cut X P i with hS
  set st := run X P i with hst
  have D2 := D_pos H i1 imi
  have J : st.J = S.J := Dr.J
  have Ji : st.J i = S.J i := by rw [J]
  have dJ : ∀ w ∈ X.F i, st.dint w < st.J i := fun w hw => by rw [Ji]; exact Dr.dint w hw
  have gJ : ∀ v ∈ X.F i, grp X st v < st.J i := fun v hv => by rw [Ji]; exact Sh.grpJ v hv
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
  have fam : ∀ v ∈ X.F i, X.fam v = i := fun v hv => (mem_filter.1 hv).2
  -- what the sets of the family pass into each stretch
  have sg : ∀ v, ¬ extra X st v → st.sig v = parity (grp X st v) → True := fun _ _ _ => trivial
  have sigg : ∀ v ∈ X.F i, ¬ extra X st v → st.sig v = parity (grp X st v) := by
    intro v hv ne
    have d := dJ v hv
    unfold extra at ne
    rw [fam v hv] at ne
    unfold grp
    rw [fam v hv]
    split
    · assumption
    · next c =>
      have flip : parity (st.dint v + 1) = !parity (st.dint v) := by
        unfold parity
        rcases Nat.mod_two_eq_zero_or_one (st.dint v) with c | c <;> simp [c, Nat.add_mod]
      rw [if_pos (show st.dint v + 1 < st.J i by
        have : st.dint v + 1 ≠ st.J i := fun x => ne ⟨c, x⟩
        omega), flip]
      revert c; cases st.sig v <;> cases parity (st.dint v) <;> simp
  set g := fun j => (X.F i).filter (fun v => ¬ extra X st v ∧ grp X st v = j) with hg
  -- the sum over the family of what goes into an inner stretch, for one orientation
  have inner : ∀ a, a + 1 < S.J i → ∀ α : ℕ → ℝ, ∀ σ : Bool,
      ∑ v ∈ (X.F i).filter (fun v => st.sig v = σ), beta X st v a * lin X i α v = xm X st i a (lin X i α) := by
    intro a ha α σ
    set f := lin X i α with hf
    have split : ∀ v ∈ X.F i, (if st.sig v = σ then beta X st v a * f v else 0)
        = (if ¬ extra X st v ∧ grp X st v = a then (if parity a = σ then st.th v * f v else 0) else 0)
          + (if ¬ extra X st v ∧ grp X st v = a + 1 then (if parity (a + 1) = σ then (1 - st.th v) * f v else 0)
              else 0) := by
      intro v hv
      by_cases ex : extra X st v
      · have b0 : beta X st v a = 0 := by
          unfold beta
          rw [if_pos ex, if_neg (by rw [fam v hv, Ji]; omega)]
        simp [ex, b0]
      have s := sigg v hv ex
      unfold beta
      rw [if_neg ex]
      by_cases c1 : grp X st v = a
      · have c2 : ¬ grp X st v = a + 1 := by omega
        rw [if_pos c1.symm, if_neg (show ¬ a + 1 = grp X st v by omega), add_zero,
          if_neg (show ¬ (¬ extra X st v ∧ grp X st v = a + 1) from fun x => c2 x.2), add_zero,
          if_pos (show ¬ extra X st v ∧ grp X st v = a from ⟨ex, c1⟩), s, c1]
      by_cases c2 : grp X st v = a + 1
      · rw [if_neg (show ¬ a = grp X st v by omega), if_pos c2.symm, zero_add,
          if_neg (show ¬ (¬ extra X st v ∧ grp X st v = a) from fun x => c1 x.2), zero_add,
          if_pos (show ¬ extra X st v ∧ grp X st v = a + 1 from ⟨ex, c2⟩), s, c2]
      · rw [if_neg (show ¬ a = grp X st v by omega), if_neg (show ¬ a + 1 = grp X st v by omega)]
        simp [c1, c2]
    have x1 : ∑ v ∈ g a, st.th v * f v = xm X st i a f := Sh.xj a (by change a < S.J i; omega) α
    have x2 : ∑ v ∈ g (a + 1), st.th v * f v = xm X st i (a + 1) f := Sh.xj (a + 1) ha α
    have flip : (!parity (a + 1)) = parity a := by
      unfold parity
      rcases Nat.mod_two_eq_zero_or_one a with c | c <;> simp [c, Nat.add_mod]
    have sum2 : ∑ v ∈ g (a + 1), f v = xm X st i (a + 1) f + xm X st i a f := by
      rw [group_sum X st i (a + 1) f dJ (by rw [Ji]; exact ha)]
      have pf : (!parity a) = parity (a + 1) := by rw [← flip, Bool.not_not]
      unfold xm
      rw [flip, pf, Nat.add_sub_cancel]
      ring
    have y2 : ∑ v ∈ g (a + 1), (1 - st.th v) * f v = xm X st i a f := by
      have : ∀ v ∈ g (a + 1), (1 - st.th v) * f v = f v - st.th v * f v := fun v _ => by ring
      rw [sum_congr rfl this, sum_sub_distrib, sum2, x2]
      ring
    have s1 : ∑ v ∈ X.F i, (if ¬ extra X st v ∧ grp X st v = a then (if parity a = σ then st.th v * f v else 0) else 0)
        = if parity a = σ then xm X st i a f else 0 := by
      rw [← sum_filter]
      split
      · exact x1
      · exact sum_const_zero
    have s2 : ∑ v ∈ X.F i, (if ¬ extra X st v ∧ grp X st v = a + 1 then
          (if parity (a + 1) = σ then (1 - st.th v) * f v else 0) else 0)
        = if parity (a + 1) = σ then xm X st i a f else 0 := by
      rw [← sum_filter]
      split
      · exact y2
      · exact sum_const_zero
    rw [sum_filter, sum_congr rfl split, sum_add_distrib, s1, s2]
    have fl : parity (a + 1) = !parity a := by rw [← flip, Bool.not_not]
    rw [fl]
    cases parity a <;> cases σ <;> simp
  have both : ∀ (f : W → ℝ) (a : ℕ), ∑ v ∈ X.F i, beta X st v a * f v
      = ∑ σ : Bool, ∑ v ∈ (X.F i).filter (fun v => st.sig v = σ), beta X st v a * f v := fun f a =>
    (sum_fiberwise _ _ _).symm
  have whole : ∀ a, a + 1 < S.J i → ∀ α : ℕ → ℝ,
      ∑ v ∈ X.F i, beta X st v a * lin X i α v = 2 * xm X st i a (lin X i α) := by
    intro a ha α
    rw [both, Fintype.sum_bool, inner a ha α true, inner a ha α false]
    ring
  have J0 : 0 < S.J i := by
    by_contra c
    have c' : S.J i = 0 := by omega
    have := C.tot
    rw [← hi, c', sum_range_zero] at this
    linarith
  have total : ∀ f : W → ℝ, ∑ a ∈ range (S.J i), ∑ v ∈ X.F i, beta X st v a * f v = ∑ v ∈ X.F i, f v := by
    intro f
    rw [sum_comm]
    refine sum_congr rfl fun v hv => ?_
    rw [← sum_mul, sum_beta st v _ (by rw [fam v hv]; exact gJ v hv) (by rw [fam v hv, Ji]) (Sh.th1 v hv), one_mul]
  -- every draft lies before the end
  have all : ∀ f : W → ℝ, ∑ v ∈ X.F i, f v = Pm X st i false (S.J i) f + Pm X st i true (S.J i) f := by
    intro f
    unfold Pm
    rw [← sum_fiberwise (X.F i) st.sig f, Fintype.sum_bool, add_comm]
    congr 1 <;> refine sum_congr (filter_congr fun w hw => ?_) fun _ _ => rfl
    · exact ⟨fun x => ⟨x, Dr.dint w hw⟩, fun x => x.1⟩
    · exact ⟨fun x => ⟨x, Dr.dint w hw⟩, fun x => x.1⟩
  -- the amounts, against the expected sums at the two ends of a stretch
  have c0' : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (C.c0 b hb).le
  have amt : ∀ a < S.J i, ∀ α : ℕ → ℝ,
      |∑ v ∈ X.F i, beta X st v a * lin X i α v - Len S i i a / X.total * ∑ v ∈ X.F i, lin X i α v|
        ≤ Len S i i a * (X.F i).card / X.total * (∑ n ∈ range (X.d i), |α n|) * eps D Q h i := by
    intro a ha α
    set f := lin X i α with hf
    set A := ∑ n ∈ range (X.d i), |α n| with hA
    have A0 : 0 ≤ A := sum_nonneg fun _ _ => abs_nonneg _
    set t0 := Start S i i a with ht0
    set t1 := Start S i i (a + 1) with ht1
    set l := Len S i i a with hl
    have d1 : t1 - t0 = l := by rw [ht1, start_succ]; ring
    have lb : 3 / 4 * τ ≤ l := (C.newl a ha).1
    have l0 : 0 ≤ l := by linarith
    have T0 : 0 ≤ t0 := by
      have := start_mono S c0' i (Nat.zero_le a)
      rwa [start_zero] at this
    have T1 : t1 ≤ X.total := by
      have := start_mono S c0' i (show a + 1 ≤ S.J i by omega)
      rwa [start_top S C.lev i le_rfl, C.tot] at this
    have T01 : t0 ≤ t1 := by linarith
    -- (a) for the linear function
    have ga : |pie X S i i f t1 - pie X S i i f t0 - l / (2 * X.total) * ∑ w ∈ X.F i, f w|
        ≤ l / (2 * X.total) * (X.F i).card * A * zeta D Q h i := by
      have each : ∀ n < X.d i, |(pie X S i i (fun w => X.u w n) t1 - pie X S i i (fun w => X.u w n) t0)
            - l / (2 * X.total) * ∑ w ∈ X.F i, X.u w n|
          ≤ l / (2 * X.total) * (X.F i).card * zeta D Q h i := by
        intro n hn
        have bnd : ∀ w ∈ X.F i, |X.u w n| ≤ P.L := by
          intro w hw
          refine (abs_u H i1 im hn hw).trans ?_
          rw [Real.sqrt_le_left L0.le]; nlinarith [H.L1]
        have := pie_growth H I km _ (Test.u n hn) bnd t0 t1 T0 T01 T1
        rwa [d1] at this
      have c := abs_comb α (fun n => pie X S i i (fun w => X.u w n) t1 - pie X S i i (fun w => X.u w n) t0)
        (fun n => l / (2 * X.total) * ∑ w ∈ X.F i, X.u w n) _ each
      have e1 : ∑ n ∈ range (X.d i), α n * (pie X S i i (fun w => X.u w n) t1 - pie X S i i (fun w => X.u w n) t0)
          = pie X S i i f t1 - pie X S i i f t0 := by
        rw [hf, pie_lin, pie_lin, ← sum_sub_distrib]
        exact sum_congr rfl fun _ _ => by ring
      have e2 : ∑ n ∈ range (X.d i), α n * (l / (2 * X.total) * ∑ w ∈ X.F i, X.u w n)
          = l / (2 * X.total) * ∑ w ∈ X.F i, f w := by
        have s := sum_lin (X := X) (X.F i) i (fun _ => 1) α
        simp only [one_mul] at s
        rw [hf, s, mul_sum]
        exact sum_congr rfl fun _ _ => by ring
      rw [e1, e2] at c
      exact c.trans_eq (by ring)
    have five : ∀ σ : Bool, ∀ b ≤ S.J i, |Pm X st i σ b f - pie X S i i f (Start S i i b)| ≤ A * E1 X P r :=
      fun σ b hb => Dr.five σ b hb α
    have key : |∑ v ∈ X.F i, beta X st v a * f v - 2 * (pie X S i i f t1 - pie X S i i f t0)|
        ≤ 4 * (A * E1 X P r) := by
      rcases Nat.lt_or_ge (a + 1) (S.J i) with c | c
      · rw [whole a c α]
        unfold xm
        have f1 := five (parity a) (a + 1) (by omega)
        have f2 := five (!parity a) a (by omega)
        rw [abs_le] at f1 f2 ⊢
        constructor <;> linarith [f1.1, f1.2, f2.1, f2.2]
      · have last : a + 1 = S.J i := by omega
        have before : ∑ b ∈ range a, ∑ v ∈ X.F i, beta X st v b * f v
            = 2 * Pm X st i (!parity a) a f := by
          have : ∀ b ∈ range a, ∑ v ∈ X.F i, beta X st v b * f v = 2 * xm X st i b f := fun b hb =>
            whole b (by have := mem_range.1 hb; omega) α
          rw [sum_congr rfl this, ← mul_sum, sum_xm]
        have e : ∑ v ∈ X.F i, beta X st v a * f v
            = Pm X st i false (a + 1) f + Pm X st i true (a + 1) f - 2 * Pm X st i (!parity a) a f := by
          have t := total f
          rw [← last, sum_range_succ, before] at t
          have al := all f
          rw [← last] at al
          linarith
        rw [e]
        have f0 := five false (a + 1) (by omega)
        have f1 := five true (a + 1) (by omega)
        have f2 := five (!parity a) a (by omega)
        rw [abs_le] at f0 f1 f2 ⊢
        constructor <;> linarith [f0.1, f0.2, f1.1, f1.2, f2.1, f2.2]
    -- together
    set Fc : ℝ := ((X.F i).card : ℝ) with hF
    have big : 3 / 2 * P.M i ≤ l * Fc / X.total := by
      have : τ * Fc / X.total = 2 * P.M i := τF
      have m := div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right lb (show (0:ℝ) ≤ Fc from card.le)) n0.le
      rw [show 3 / 4 * τ * Fc / X.total = 3 / 4 * (τ * Fc / X.total) by ring, this] at m
      linarith
    have small : 4 * E1 X P r ≤ l * Fc / X.total * eta D Q := by
      have h1 : E1 X P r ≤ Q ^ 2 := E1_le H
      have h2 : Q ^ (2 * D + 10) * eta D Q = Q ^ 10 := by
        unfold eta; rw [pow_add]; field_simp
      have h3 : Q ^ 10 ≤ l * Fc / X.total * eta D Q := by
        rw [← h2]
        exact mul_le_mul_of_nonneg_right (by linarith) η0.le
      have h4 : 4 * Q ^ 2 ≤ Q ^ 10 := by
        rw [show Q ^ 10 = Q ^ 8 * Q ^ 2 by rw [← pow_add]]
        refine mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)
        exact le_trans (by norm_num) (Q_pow_big H 8 (by norm_num))
      linarith
    have mid := abs_sub_le (∑ v ∈ X.F i, beta X st v a * f v) (2 * (pie X S i i f t1 - pie X S i i f t0))
      (l / X.total * ∑ v ∈ X.F i, f v)
    refine mid.trans ?_
    have g2 : |2 * (pie X S i i f t1 - pie X S i i f t0) - l / X.total * ∑ v ∈ X.F i, f v|
        ≤ l * Fc / X.total * A * zeta D Q h i := by
      rw [show 2 * (pie X S i i f t1 - pie X S i i f t0) - l / X.total * ∑ v ∈ X.F i, f v
        = 2 * (pie X S i i f t1 - pie X S i i f t0 - l / (2 * X.total) * ∑ v ∈ X.F i, f v) by ring,
        abs_mul, abs_two]
      exact (mul_le_mul_of_nonneg_left ga two_pos.le).trans_eq (by ring)
    have k4 : 4 * (A * E1 X P r) ≤ l * Fc / X.total * A * eta D Q := by
      have := mul_le_mul_of_nonneg_left small A0
      linarith
    refine (add_le_add (key.trans k4) g2).trans ?_
    have z0 := (zeta_small H (H.h1 i i1 imi) (H.hD i i1 im)).1
    have nn : 0 ≤ l * Fc / X.total * A := mul_nonneg (div_nonneg (mul_nonneg l0 (show (0:ℝ) ≤ Fc from card.le)) n0.le) A0
    rw [← mul_add]
    refine mul_le_mul_of_nonneg_left ?_ nn
    have : eta D Q + zeta D Q h i ≤ eps D Q h i := by
      unfold eps zeta at *
      have : 0 ≤ Q ^ (D - h i) * eta D Q := mul_nonneg (pow_pos q _).le η0.le
      linarith
    exact this
  have part : ∀ n ≤ S.J i, ∀ α : ℕ → ℝ,
      |(∑ a ∈ range n, ∑ v ∈ X.F i, beta X st v a * lin X i α v)
          - 2 * pie X S i i (lin X i α) (Start S i i n)|
        ≤ 2 * ((∑ m ∈ range (X.d i), |α m|) * E1 X P r) := by
    intro n hn α
    set f := lin X i α with hf
    have five : ∀ σ : Bool, ∀ b ≤ S.J i, |Pm X st i σ b f - pie X S i i f (Start S i i b)|
        ≤ (∑ m ∈ range (X.d i), |α m|) * E1 X P r := fun σ b hb => Dr.five σ b hb α
    rcases lt_or_eq_of_le hn with c | c
    · have : ∀ a ∈ range n, ∑ v ∈ X.F i, beta X st v a * f v = 2 * xm X st i a f := fun a ha =>
        whole a (by have := mem_range.1 ha; omega) α
      rw [sum_congr rfl this, ← mul_sum, sum_xm, ← mul_sub, abs_mul, abs_two]
      exact mul_le_mul_of_nonneg_left (five _ n hn) two_pos.le
    · rw [c, total, all]
      have f0 := five false (S.J i) le_rfl
      have f1 := five true (S.J i) le_rfl
      rw [abs_le] at f0 f1 ⊢
      constructor <;> linarith [f0.1, f0.2, f1.1, f1.2]
  refine ⟨⟨Sh.th, gJ, Sh.th1, ?_, ?_, ?_, ?_⟩, part⟩
  · rw [Ji]; exact C.JA
  · intro a ha α σ
    rw [Ji] at ha
    rw [inner a ha α σ, whole a ha α]; ring
  · intro a ha
    rw [Ji] at ha
    exact C.newl a ha
  · intro a ha α
    rw [Ji] at ha
    exact amt a ha α

/-! ## (b): the clock hardly moves -/

/-- the amounts spread evenly give the time itself, at every boundary -/
theorem dens_cum (st : St W) (ℓ : ℕ) (z : ℕ → ℕ → ℝ) (lev : Levels st.J st.up ℓ)
    (c0 : ∀ b < st.J ℓ, 0 ≤ st.c b)
    (dens : ∀ b < st.J ℓ, ∑ j ∈ range (ℓ + 1), z j (anc st.up ℓ j b) / Len st ℓ j (anc st.up ℓ j b) = 1)
    (n : ℕ) (hn : n ≤ st.J ℓ) :
    ∑ j ∈ range (ℓ + 1), ∑ a ∈ range (st.J j), z j a * ov st ℓ j a (cum st n) / Len st ℓ j a = cum st n := by
  have inner : ∀ j ∈ range (ℓ + 1), ∑ a ∈ range (st.J j), z j a * ov st ℓ j a (cum st n) / Len st ℓ j a
      = ∑ b ∈ range n, st.c b * (z j (anc st.up ℓ j b) / Len st ℓ j (anc st.up ℓ j b)) := by
    intro j hj
    have jl : j ≤ ℓ := by have := mem_range.1 hj; omega
    rw [← sum_fiberwise_of_maps_to (g := anc st.up ℓ j) (t := range (st.J j)) (s := range n)
      (fun b hb => mem_range.2 (lev.anc_lt ℓ le_rfl j jl b (by have := mem_range.1 hb; omega)))]
    refine sum_congr rfl fun a _ => ?_
    have : ∀ b ∈ (range n).filter (fun b => anc st.up ℓ j b = a),
        st.c b * (z j (anc st.up ℓ j b) / Len st ℓ j (anc st.up ℓ j b)) = st.c b * (z j a / Len st ℓ j a) :=
      fun b hb => by rw [(mem_filter.1 hb).2]
    rw [sum_congr rfl this, ← sum_mul, ov_cum lev c0 _ _ _ hn]
    ring
  rw [sum_congr rfl inner, sum_comm]
  refine sum_congr rfl fun b hb => ?_
  rw [← mul_sum, dens b (by have := mem_range.1 hb; omega), mul_one]

/-- the number of intervals of level `ℓ` before a boundary of level `j` -/
theorem start_pre (st : St W) (ℓ j a : ℕ) (lev : Levels st.J st.up ℓ) :
    Start st ℓ j a = Start st ℓ ℓ (pre st ℓ j a) ∧ pre st ℓ j a ≤ st.J ℓ := by
  refine ⟨?_, pre_le _ _ _⟩
  rw [start_cum lev, start_cum lev ℓ]
  congr 1
  unfold pre
  have : (range (st.J ℓ)).filter (fun b => anc st.up ℓ ℓ b < pre st ℓ j a) = range (pre st ℓ j a) := by
    ext b
    rw [mem_filter, mem_range, mem_range, anc_self]
    exact ⟨fun x => x.2, fun x => ⟨lt_of_lt_of_le x (pre_le _ _ _), x⟩⟩
  change pre st ℓ j a = ((range (st.J ℓ)).filter fun b => anc st.up ℓ ℓ b < pre st ℓ j a).card
  rw [this, card_range]

set_option maxHeartbeats 2000000 in
/-- **The boundaries move little** when the amounts change in a controlled way. `S` has the old clock, `N` the new
one, on the same intervals; `z` and `z'` are the amounts spread evenly in them. -/
theorem boundaries (S N : St W) (i : ℕ) (J : N.J = S.J) (up : N.up = S.up) (lev : Levels S.J S.up i)
    (c0 : ∀ b < S.J i, 0 < S.c b) (c0' : ∀ b < N.J i, 0 < N.c b) (z z' μ : ℕ → ℕ → ℝ) (ν : ℕ → ℝ) (M : ℝ → ℝ)
    (dens : ∀ b < S.J i, ∑ j ∈ range (i + 1), z j (anc S.up i j b) / Len S i j (anc S.up i j b) = 1)
    (dens' : ∀ b < N.J i, ∑ j ∈ range (i + 1), z' j (anc N.up i j b) / Len N i j (anc N.up i j b) = 1)
    (old : ∀ j < i, ∀ a, z' j a = z j a - μ j a) (zi : ∀ a, z i a = 0) (mi : ∀ a, μ i a = 0)
    (new : ∀ a, z' i a = ν a) (z'0 : ∀ j ≤ i, ∀ a, 0 ≤ z' j a) (ν0 : ∀ a < S.J i, 0 < ν a)
    (T : ℝ) (tot : ∑ b ∈ range (S.J i), S.c b = T) (tot' : ∑ b ∈ range (N.J i), N.c b = T)
    (hM : ∀ u, M u = ∑ j ∈ range (i + 1), ∑ a ∈ range (S.J j), μ j a * ov S i j a u / Len S i j a)
    (δ β : ℝ) (δ0 : 0 ≤ δ) (β0 : 0 ≤ β)
    (near : ∀ n ≤ S.J i, |∑ a ∈ range n, ν a - M (Start S i i n)| ≤ δ)
    (grow : ∀ k < i, ∀ I < S.J k,
      4 * δ ≤ M (Start S i k (I + 1)) - M (Start S i k I) ∧
      8 * δ * Len S i k I ≤ β * (M (Start S i k (I + 1)) - M (Start S i k I))) :
    ∀ k ≤ i, ∀ a ≤ S.J k, |Start N i k a - Start S i k a| ≤ k * β := by
  have levN : Levels N.J N.up i := by rw [J, up]; exact lev
  have c00 : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (c0 b hb).le
  have c00' : ∀ b < N.J i, 0 ≤ N.c b := fun b hb => (c0' b hb).le
  have totS : ∀ k ≤ i, Start S i k (S.J k) = T := fun k hk => by rw [start_top S lev k hk, tot]
  have totN : ∀ k ≤ i, Start N i k (S.J k) = T := fun k hk => by rw [← J, start_top N levN k hk, tot']
  intro k
  induction k with
  | zero =>
    intro _ a ha
    have J0 : S.J 0 = 1 := lev.one
    rcases Nat.eq_zero_or_pos a with c | c
    · rw [c, start_zero, start_zero]; simp
    · obtain rfl : a = S.J 0 := by omega
      rw [totS 0 (Nat.zero_le _), totN 0 (Nat.zero_le _)]; simp
  | succ k ih =>
    intro ki x hx
    have kb : 0 ≤ ((k + 1 : ℕ) : ℝ) * β := mul_nonneg (Nat.cast_nonneg _) β0
    rcases lt_or_eq_of_le hx with xJ | xJ
    swap
    · rw [xJ, totS _ ki, totN _ ki]; simpa using kb
    have klt : k < i := by omega
    set I := S.up (k + 1) x with hI
    have IJ : I < S.J k := lev.maps k klt x xJ
    set y := ((range (S.J (k + 1))).filter fun a' => S.up (k + 1) a' ≤ I).card with hy
    -- the end of the interval `I`, as a boundary of level `k + 1`
    have ymem : ∀ a' < S.J (k + 1), (a' < y ↔ S.up (k + 1) a' ≤ I) := by
      intro a' ha'
      have e : (range (S.J (k + 1))).filter (fun a' => S.up (k + 1) a' ≤ I) = range y := by
        refine downclosed_eq_range fun a b ab hb => ?_
        rw [mem_filter, mem_range] at hb ⊢
        exact ⟨by omega, (lev.mono k klt ab).trans hb.2⟩
      rw [← mem_range, ← e, mem_filter, mem_range]
      exact ⟨fun q => q.2, fun q => ⟨ha', q⟩⟩
    have yJ : y ≤ S.J (k + 1) := (card_filter_le _ _).trans_eq (card_range _)
    have end_eq : ∀ st : St W, st.J = S.J → st.up = S.up → Levels st.J st.up i →
        Start st i (k + 1) y = Start st i k (I + 1) := by
      intro st eJ eu lv
      rw [start_cum lv, start_cum lv]
      congr 1
      unfold pre
      congr 1
      refine filter_congr fun b hb => ?_
      have hb' := mem_range.1 hb
      have two : anc st.up i k b = S.up (k + 1) (anc st.up i (k + 1) b) := by
        rw [← lv.anc_anc i le_rfl k (k + 1) (by omega) (by omega), anc_succ st.up k k _ le_rfl, anc_self, eu]
      have lt : anc st.up i (k + 1) b < S.J (k + 1) := by
        rw [← eJ]; exact lv.anc_lt i le_rfl (k + 1) (by omega) b hb'
      rw [two, ymem _ lt]
      omega
    have hI1 : ∀ a' < x, S.up (k + 1) a' ≤ I := fun a' c => lev.mono k klt c.le
    have hI2 : ∀ a' < S.J (k + 1), x ≤ a' → I ≤ S.up (k + 1) a' := fun a' _ c => lev.mono k klt c
    have hJ1 : ∀ a' < y, S.up (k + 1) a' ≤ I := fun a' c => (ymem a' (by omega)).1 c
    have hJ2 : ∀ a' < S.J (k + 1), y ≤ a' → I ≤ S.up (k + 1) a' := fun a' ha' c => by
      by_contra q
      have := (ymem a' ha').2 (by omega)
      omega
    -- coarse densities
    set G := ∑ j ∈ range (k + 1), z j (anc S.up k j I) / Len S i j (anc S.up k j I) with hG
    set G' := ∑ j ∈ range (k + 1), z' j (anc S.up k j I) / Len N i j (anc S.up k j I) with hG'
    set κ := ∑ j ∈ range (k + 1), μ j (anc S.up k j I) / Len S i j (anc S.up k j I) with hκ
    set fine := fun (y' : ℕ → ℕ → ℝ) (u : ℕ) => ∑ j ∈ Ico (k + 1) (i + 1),
      ∑ a' ∈ (range (S.J j)).filter (fun a' => anc S.up j k a' = I ∧ anc S.up j (k + 1) a' < u), y' j a'
      with hfine
    set s := Start S i k I with hs
    set s' := Start N i k I with hs'
    have two : ∀ b, anc S.up i k b = S.up (k + 1) (anc S.up i (k + 1) b) := fun b => by
      rw [← lev.anc_anc i le_rfl k (k + 1) (by omega) (by omega), anc_succ S.up k k _ le_rfl, anc_self]
    -- the finer levels of the three sorts of amounts
    have top : ∀ (y' : ℕ → ℕ → ℝ) (u : ℕ), fine y' u = (∑ j ∈ Ico (k + 1) i,
          ∑ a' ∈ (range (S.J j)).filter (fun a' => anc S.up j k a' = I ∧ anc S.up j (k + 1) a' < u), y' j a')
        + ∑ a' ∈ (range (S.J i)).filter (fun a' => anc S.up i k a' = I ∧ anc S.up i (k + 1) a' < u), y' i a' :=
      fun y' u => sum_Ico_succ_top (by omega) _
    have low : ∀ u, (∑ j ∈ Ico (k + 1) i,
          ∑ a' ∈ (range (S.J j)).filter (fun a' => anc S.up j k a' = I ∧ anc S.up j (k + 1) a' < u), z' j a')
        = (∑ j ∈ Ico (k + 1) i,
          ∑ a' ∈ (range (S.J j)).filter (fun a' => anc S.up j k a' = I ∧ anc S.up j (k + 1) a' < u), z j a')
          - ∑ j ∈ Ico (k + 1) i,
          ∑ a' ∈ (range (S.J j)).filter (fun a' => anc S.up j k a' = I ∧ anc S.up j (k + 1) a' < u), μ j a' := by
      intro u
      rw [← sum_sub_distrib]
      refine sum_congr rfl fun j hj => ?_
      rw [← sum_sub_distrib]
      exact sum_congr rfl fun a' _ => old j (mem_Ico.1 hj).2 a'
    -- what is known at a boundary `u` of level `k + 1` inside `I`
    have key : ∀ u ≤ S.J (k + 1), (∀ a' < u, S.up (k + 1) a' ≤ I) →
        (∀ a' < S.J (k + 1), u ≤ a' → I ≤ S.up (k + 1) a') →
        (Start S i (k + 1) u - s) = fine z u + G * (Start S i (k + 1) u - s) ∧
        (Start N i (k + 1) u - s') = fine z' u + G' * (Start N i (k + 1) u - s') ∧
        |fine z' u - (1 - G + κ) * (Start S i (k + 1) u - s)| ≤ 2 * δ ∧
        M (Start S i (k + 1) u) - M s = fine μ u + κ * (Start S i (k + 1) u - s) := by
      intro u uJ u1 u2
      set t := Start S i (k + 1) u with ht
      set t' := Start N i (k + 1) u with ht'
      have sp := fun (y' : ℕ → ℕ → ℝ) => (split_at (st := S) lev c0 y' k klt I u u1 u2).2
      have sp' := (split_at (st := N) levN c0' z' k klt I u (by rw [up]; exact u1) (by rw [J, up]; exact u2)).2
      have dS : ∀ (st : St W) (y' : ℕ → ℕ → ℝ) (lv : Levels st.J st.up i), (∀ b < st.J i, 0 ≤ st.c b) →
          (∀ b < st.J i, ∑ j ∈ range (i + 1), y' j (anc st.up i j b) / Len st i j (anc st.up i j b) = 1) →
          ∑ j ∈ range (i + 1), ∑ a' ∈ range (st.J j),
              y' j a' * (ov st i j a' (Start st i (k + 1) u) - ov st i j a' (Start st i k I)) / Len st i j a'
            = Start st i (k + 1) u - Start st i k I := by
        intro st y' lv cc dd
        rw [start_cum lv, start_cum lv]
        have e1 := dens_cum st i y' lv cc dd _ (pre_le (st := st) i (k + 1) u)
        have e2 := dens_cum st i y' lv cc dd _ (pre_le (st := st) i k I)
        conv_rhs => rw [← e1, ← e2]
        rw [← sum_sub_distrib]
        refine sum_congr rfl fun j _ => ?_
        rw [← sum_sub_distrib]
        exact sum_congr rfl fun a' _ => by ring
      have ez : t - s = fine z u + G * (t - s) := by
        have a := sp z
        rw [dS S z lev c00 dens] at a
        exact a
      have ez' : t' - s' = fine z' u + G' * (t' - s') := by
        have a := sp'
        rw [dS N z' levN c00' dens', up, J] at a
        exact a
      have eμ : M t - M s = fine μ u + κ * (t - s) := by
        have a := sp μ
        rw [hM, hM, ← sum_sub_distrib]
        have : ∀ j ∈ range (i + 1), ∑ a' ∈ range (S.J j), μ j a' * ov S i j a' t / Len S i j a'
              - ∑ a' ∈ range (S.J j), μ j a' * ov S i j a' s / Len S i j a'
            = ∑ a' ∈ range (S.J j), μ j a' * (ov S i j a' t - ov S i j a' s) / Len S i j a' := by
          intro j _
          rw [← sum_sub_distrib]
          exact sum_congr rfl fun a' _ => by ring
        rw [sum_congr rfl this]
        exact a
      refine ⟨ez, ez', ?_, eμ⟩
      -- the finer levels: the old amounts less what moved, plus the new level
      have m12 : pre S i k I ≤ pre S i (k + 1) u := by
        refine card_le_card fun b hb => ?_
        rw [mem_filter] at hb ⊢
        refine ⟨hb.1, ?_⟩
        by_contra c
        have := u2 _ (lev.anc_lt i le_rfl (k + 1) (by omega) b (mem_range.1 hb.1)) (not_lt.1 c)
        rw [← two] at this
        exact absurd hb.2 (not_lt.2 this)
      have hi : ∑ a' ∈ (range (S.J i)).filter (fun a' => anc S.up i k a' = I ∧ anc S.up i (k + 1) a' < u), z' i a'
          = ∑ a ∈ range (pre S i (k + 1) u), ν a - ∑ a ∈ range (pre S i k I), ν a := by
        have set_eq : (range (S.J i)).filter (fun a' => anc S.up i k a' = I ∧ anc S.up i (k + 1) a' < u)
            = Ico (pre S i k I) (pre S i (k + 1) u) := by
          ext b
          rw [mem_filter, mem_range, mem_Ico]
          constructor
          · rintro ⟨bJ, e1, e2⟩
            refine ⟨not_lt.1 fun c => ?_, (mem_pre lev _ _ _).2 ⟨bJ, e2⟩⟩
            have := ((mem_pre lev _ _ _).1 c).2
            omega
          · rintro ⟨x1, x2⟩
            have q := (mem_pre lev _ _ _).1 x2
            have n1 : ¬ anc S.up i k b < I := fun c => by
              have := (mem_pre lev _ _ _).2 ⟨q.1, c⟩
              omega
            have : anc S.up i k b ≤ I := by rw [two]; exact u1 _ q.2
            exact ⟨q.1, by omega, q.2⟩
        rw [set_eq, sum_congr rfl fun a _ => new a, sum_Ico_eq_sub _ m12]
      have split : fine z' u = fine z u - fine μ u + (∑ a ∈ range (pre S i (k + 1) u), ν a
          - ∑ a ∈ range (pre S i k I), ν a) := by
        rw [top z', top z, top μ, low, hi, sum_eq_zero (fun a _ => zi a), sum_eq_zero (fun a _ => mi a)]
        ring
      have n1 := near _ (pre_le (st := S) i (k + 1) u)
      have n2 := near _ (pre_le (st := S) i k I)
      rw [← (start_pre S i (k + 1) u lev).1, ← ht] at n1
      rw [← (start_pre S i k I lev).1, ← hs] at n2
      have e : fine z' u - (1 - G + κ) * (t - s)
          = (∑ a ∈ range (pre S i (k + 1) u), ν a - M t) - (∑ a ∈ range (pre S i k I), ν a - M s) := by
        have h1 : fine z u = (t - s) - G * (t - s) := by linarith
        have h2 : fine μ u = M t - M s - κ * (t - s) := by linarith
        rw [split, h1, h2]; ring
      rw [e]
      exact (abs_sub _ _).trans (by linarith)
    have xy : x ≤ y := by
      by_contra c
      have yx : y < x := not_le.1 c
      have := (ymem y (lt_trans yx xJ)).2 (hI1 y yx)
      omega
    obtain ⟨a1, a2, a3, -⟩ := key x xJ.le hI1 hI2
    obtain ⟨b1, b2, b3, b4⟩ := key y yJ hJ1 hJ2
    rw [end_eq S rfl rfl lev] at b1 b3 b4
    rw [end_eq N J up levN] at b2
    set t := Start S i (k + 1) x with ht
    set t' := Start N i (k + 1) x with ht'
    set e := Start S i k (I + 1) with he
    set e' := Start N i k (I + 1) with he'
    have ds : |s' - s| ≤ k * β := ih klt.le I IJ.le
    have de : |e' - e| ≤ k * β := ih klt.le (I + 1) IJ
    have lenpos : ∀ (st : St W), st.J = S.J → st.up = S.up → Levels st.J st.up i → (∀ b < st.J i, 0 < st.c b) →
        0 < Start st i k (I + 1) - Start st i k I := by
      intro st eJ eu lv cc
      rw [start_succ]
      obtain ⟨b, hb, eb⟩ := lv.anc_surj i le_rfl k klt.le I (by rw [eJ]; exact IJ)
      have : 0 < Len st i k I := sum_pos (fun w hw => cc w (mem_range.1 (mem_filter.1 hw).1))
        ⟨b, mem_filter.2 ⟨mem_range.2 hb, eb⟩⟩
      linarith
    have L : 0 < e - s := lenpos S rfl rfl lev c0
    have L' : 0 < e' - s' := lenpos N J up levN c0'
    have ts : s ≤ t ∧ t ≤ e := by
      refine ⟨(split_at (st := S) lev c0 z k klt I x hI1 hI2).1, ?_⟩
      rw [he, ← end_eq S rfl rfl lev]
      have h1 := (start_pre S i (k + 1) x lev).1
      have h2 := (start_pre S i (k + 1) y lev).1
      rw [ht, h1, h2]
      refine start_mono S c00 i (card_le_card fun b hb => ?_)
      rw [mem_filter] at hb ⊢
      exact ⟨hb.1, lt_of_lt_of_le hb.2 xy⟩
    have ts' : s' ≤ t' ∧ t' ≤ e' := by
      refine ⟨(split_at (st := N) levN c0' z' k klt I x (by rw [up]; exact hI1) (by rw [J, up]; exact hI2)).1, ?_⟩
      rw [he', ← end_eq N J up levN]
      have h1 := (start_pre N i (k + 1) x levN).1
      have h2 := (start_pre N i (k + 1) y levN).1
      rw [ht', h1, h2]
      refine start_mono N c00' i (card_le_card fun b hb => ?_)
      rw [mem_filter] at hb ⊢
      exact ⟨hb.1, lt_of_lt_of_le hb.2 xy⟩
    -- the whole of `I` has something of the new level
    have Hy : 0 < fine z' y := by
      rw [top z' y]
      refine add_pos_of_nonneg_of_pos (sum_nonneg fun j hj => sum_nonneg fun a _ => ?_) ?_
      · exact z'0 j (by have := mem_Ico.1 hj; omega) a
      obtain ⟨b, hb, eb⟩ := lev.anc_surj i le_rfl k klt.le I IJ
      have lt : anc S.up i (k + 1) b < S.J (k + 1) := lev.anc_lt i le_rfl (k + 1) (by omega) b hb
      have : anc S.up i (k + 1) b < y := (ymem _ lt).2 (by rw [← two, eb])
      refine sum_pos (fun a ha => ?_) ⟨b, mem_filter.2 ⟨mem_range.2 hb, eb, this⟩⟩
      rw [new]; exact ν0 a (mem_range.1 (mem_filter.1 ha).1)
    have low0 : 0 ≤ fine z y - fine μ y := by
      have : fine z y - fine μ y = ∑ j ∈ Ico (k + 1) i,
          ∑ a' ∈ (range (S.J j)).filter (fun a' => anc S.up j k a' = I ∧ anc S.up j (k + 1) a' < y), z' j a' := by
        rw [top z, top μ, low, sum_eq_zero (fun a _ => zi a), sum_eq_zero (fun a _ => mi a)]
        ring
      rw [this]
      exact sum_nonneg fun j hj => sum_nonneg fun a _ => z'0 j (by have := mem_Ico.1 hj; omega) a
    set Qd := 1 - G + κ with hQd
    set R := Qd * (e - s) with hR
    have RM : M e - M s ≤ R := by
      have h1 : fine z y = (e - s) - G * (e - s) := by linarith
      have h2 : fine μ y = M e - M s - κ * (e - s) := by linarith
      have : R = (e - s) - G * (e - s) + κ * (e - s) := by rw [hR, hQd]; ring
      linarith
    obtain ⟨g1, g2⟩ := grow k klt I IJ
    change 4 * δ ≤ M e - M s at g1
    rw [show Len S i k I = e - s by rw [he, start_succ]; ring] at g2
    change 8 * δ * (e - s) ≤ β * (M e - M s) at g2
    have c3 := abs_le.1 b3
    have c4 := abs_le.1 a3
    have R0 : 0 < R := by
      rcases eq_or_lt_of_le δ0 with c | c
      · linarith [c3.2]
      · linarith
    have half : R / 2 ≤ fine z' y := by linarith [c3.1]
    -- the two fractions
    set φ := (t - s) / (e - s) with hφ
    set φ' := (t' - s') / (e' - s') with hφ'
    have φ01 : 0 ≤ φ ∧ φ ≤ 1 :=
      ⟨div_nonneg (by linarith [ts.1]) L.le, by rw [hφ, div_le_one L]; linarith [ts.2]⟩
    have φ'01 : 0 ≤ φ' ∧ φ' ≤ 1 :=
      ⟨div_nonneg (by linarith [ts'.1]) L'.le, by rw [hφ', div_le_one L']; linarith [ts'.2]⟩
    have G'1 : 0 < 1 - G' := by
      have : fine z' y = (1 - G') * (e' - s') := by linarith
      rw [this] at Hy
      exact pos_of_mul_pos_left Hy L'.le
    have ratio : φ' = fine z' x / fine z' y := by
      have h1 : fine z' x = (1 - G') * (t' - s') := by linarith
      have h2 : fine z' y = (1 - G') * (e' - s') := by linarith
      rw [h1, h2, hφ', mul_div_mul_left _ _ G'1.ne']
    have dφ : |φ' - φ| * (e - s) ≤ β := by
      have num : fine z' x - φ * fine z' y
          = (fine z' x - Qd * (t - s)) - φ * (fine z' y - Qd * (e - s)) := by
        have : φ * (e - s) = t - s := by rw [hφ]; exact div_mul_cancel₀ _ L.ne'
        linear_combination (-Qd) * this
      have nb : |fine z' x - φ * fine z' y| ≤ 4 * δ := by
        rw [num]
        refine (abs_sub _ _).trans ?_
        rw [abs_mul, abs_of_nonneg φ01.1]
        have := mul_le_of_le_one_left (abs_nonneg (fine z' y - Qd * (e - s))) φ01.2
        linarith
      have d : |φ' - φ| ≤ 8 * δ / R := by
        have : φ' - φ = (fine z' x - φ * fine z' y) / fine z' y := by
          rw [ratio]; field_simp
        rw [this, abs_div, abs_of_pos Hy, div_le_div_iff₀ Hy R0]
        have h1 := mul_le_mul_of_nonneg_right nb R0.le
        have h2 := mul_le_mul_of_nonneg_left half (show 0 ≤ 8 * δ by linarith)
        nlinarith
      refine (mul_le_mul_of_nonneg_right d L.le).trans ?_
      rw [div_mul_eq_mul_div, div_le_iff₀ R0]
      exact g2.trans (mul_le_mul_of_nonneg_left RM β0)
    have move : t' - t = (1 - φ') * (s' - s) + φ' * (e' - e) + (φ' - φ) * (e - s) := by
      have h1 : φ * (e - s) = t - s := by rw [hφ]; exact div_mul_cancel₀ _ L.ne'
      have h2 : φ' * (e' - s') = t' - s' := by rw [hφ']; exact div_mul_cancel₀ _ L'.ne'
      linear_combination h1 - h2
    rw [move]
    refine (abs_add_three _ _ _).trans ?_
    rw [abs_mul, abs_mul, abs_mul, abs_of_nonneg (show 0 ≤ 1 - φ' by linarith [φ'01.2]),
      abs_of_nonneg φ'01.1, abs_of_pos L]
    have h1 := mul_le_mul_of_nonneg_left ds (show 0 ≤ 1 - φ' by linarith [φ'01.2])
    have h2 := mul_le_mul_of_nonneg_left de φ'01.1
    have : (1 - φ') * (k * β) + φ' * (k * β) = k * β := by ring
    push_cast
    linarith

end SmallPower.Plan
