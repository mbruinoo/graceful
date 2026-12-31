import TwoStars.StartHD
import TwoStars.Walk
import TwoStars.Exist

/-!
# The events of the random start, in one form
-/

open Finset

namespace TwoStars

variable {B : Start} {G0 : Finset ℤ} {P : ℝ}

/-- an event of chance at most `δ` outside which `Q` holds -/
def Whp (B : Start) (δ : ℝ) (Q : B.Ω → Prop) : Prop :=
  ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
    ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0) ≤ δ ∧ ∀ ω, ¬ Bd ω → Q ω

theorem Whp.sure (O : B.Ok) {δ : ℝ} (δ0 : 0 ≤ δ) {Q : B.Ω → Prop} (h : ∀ ω, Q ω) : Whp B δ Q := by
  refine ⟨fun _ => False, inferInstance, ?_, fun ω _ => h ω⟩
  have L := indep_law B.prob B.H (fun j hj a => Start.prob_nn O j hj a) (fun j _ => Start.prob_one (B := B) j)
  simp only [if_false]
  rw [ex_const L]
  exact δ0

/-- **one outcome for all of them** -/
theorem whp_all (O : B.Ok) {T : Type} [Fintype T] (Q : T → B.Ω → Prop) (δ : ℝ) (h : ∀ t, Whp B δ (Q t))
    (lt : (Fintype.card T : ℝ) * δ < 1) :
    ∃ ω : B.Ω, (∀ j : Fin B.H, 0 < B.prob j (ω j)) ∧ ∀ t, Q t ω := by
  choose Bd dec hb hq using h
  have sum : ∑ _t : T, δ < 1 := by rwa [sum_const, card_univ, nsmul_eq_mul]
  obtain ⟨ω, pos, good⟩ := exists_good B.prob B.H (fun j hj a => Start.prob_nn O j hj a)
    (fun j _ => Start.prob_one (B := B) j) Bd (fun _ => δ) hb sum
  exact ⟨ω, pos, fun t => hq t ω (good t)⟩

/-- the error of a core test at the start -/
noncomputable def eC (B : Start) (P t : ℝ) : ℝ := t + 96 / (B.w:ℝ) + 206 * ((1 / (B.z:ℝ)) * (P^4 + 1)) + 206 * (1 / (B.z:ℝ))

/-- **every core test at the start** -/
theorem core_event (S : Setup B G0 P) (n' : ℝ) (q : ℕ) (ω0 : B.Ω) (zn : (B.z:ℝ) ≤ n')
    (total : n' = ∑ x ∈ X B.M, h B.M B.w B.z x) (t : ℝ) (t0 : 0 ≤ t) (c : Tc (state0 B ω0 n' q ∅ ∅) G0) :
    Whp B (2 * Real.exp (-(t^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (3 * P^4))))))
      (fun ω => |(coreT (state0 B ω0 n' q ∅ ∅) G0 c).ev (state0 B ω n' q ∅ ∅) - coreφ (state0 B ω0 n' q ∅ ∅) G0 c|
        ≤ eC B P t) := by
  have zr : (0:ℝ) < B.z := by exact_mod_cast (show 0 < B.z by have := S.z1; omega)
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by have := S.w8; omega)
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one S.P1
  have e0le : e0 B P t ≤ eC B P t := by
    unfold e0 eC
    have a : 0 ≤ (1 / (B.z:ℝ)) * (P^4 + 1) := by positivity
    have b : 0 ≤ 1 / (B.z:ℝ) := by positivity
    linarith
  have ec0 : 0 ≤ eC B P t := by unfold eC; positivity
  have weak : ∀ {I : Type} (Φ : CTest I) (φ e : ℝ), e ≤ eC B P t → Near0 B n' q Φ φ t 3 P e →
      Whp B (2 * Real.exp (-(t^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (3 * P^4))))))
        (fun ω => |Φ.ev (state0 B ω n' q ∅ ∅) - φ| ≤ eC B P t) := by
    intro I Φ φ e le ⟨Bd, dec, hb, hq⟩
    exact ⟨Bd, dec, hb, fun ω nb => (hq ω nb).trans le⟩
  have empty : ∀ {I : Type} (Φ : CTest I), Φ.J = ∅ →
      Whp B (2 * Real.exp (-(t^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (3 * P^4))))))
        (fun ω => |Φ.ev (state0 B ω n' q ∅ ∅) - 0| ≤ eC B P t) := by
    intro I Φ e
    refine Whp.sure S.ok (mul_nonneg (by norm_num) (Real.exp_pos _).le) fun ω => ?_
    unfold CTest.ev
    rw [e, sum_empty, sub_zero, abs_zero]
    exact ec0
  obtain ⟨gs, kd⟩ := c
  rcases kd with u | x | l | u
  · exact weak _ _ _ e0le (start_R S n' q ω0 zn total gs t t0)
  · by_cases c : x.1 ∈ gs.1
    · have e1 : coreT (state0 B ω0 n' q ∅ ∅) G0 (gs, .inr (.inl x)) = ⟨∅, fun _ => 0, fun _ => ∅⟩ := if_pos c
      have e2 : coreφ (state0 B ω0 n' q ∅ ∅) G0 (gs, .inr (.inl x)) = 0 := if_pos c
      rw [e1, e2]
      exact empty _ rfl
    · have e1 : coreT (state0 B ω0 n' q ∅ ∅) G0 (gs, .inr (.inl x))
          = testF (state0 B ω0 n' q ∅ ∅) x.1 gs.1 := if_neg c
      have e2 : coreφ (state0 B ω0 n' q ∅ ∅) G0 (gs, .inr (.inl x)) = 2 * h B.M B.w B.z x.1 := if_neg c
      rw [e1, e2]
      exact weak _ _ _ e0le (start_F S n' q ω0 zn gs x.1 x.2 c t t0)
  · by_cases c : l.1 ∈ gs.1 ∨ B.M - l.1 ∈ gs.1 ∨ B.M - l.1 ≤ B.z
    · have e1 : coreT (state0 B ω0 n' q ∅ ∅) G0 (gs, .inr (.inr (.inl l)))
          = (⟨∅, fun _ => 0, fun _ => ∅⟩ : CTest (ℤ × ℤ)) := if_pos c
      have e2 : coreφ (state0 B ω0 n' q ∅ ∅) G0 (gs, .inr (.inr (.inl l))) = 0 := if_pos c
      rw [e1, e2]
      exact empty _ rfl
    · have e1 : coreT (state0 B ω0 n' q ∅ ∅) G0 (gs, .inr (.inr (.inl l)))
          = testH (state0 B ω0 n' q ∅ ∅) l.1 gs.1 := if_neg c
      have e2 : coreφ (state0 B ω0 n' q ∅ ∅) G0 (gs, .inr (.inr (.inl l))) = 2 := if_neg c
      rw [e1, e2]
      rw [not_or, not_or, not_le] at c
      have le : TwoStars.e1 B P t ≤ eC B P t := by unfold TwoStars.e1 eC; exact le_rfl
      exact weak _ _ _ le (start_H S n' q ω0 zn gs l.1 l.2 c.1 c.2.1 c.2.2 t t0)
  · exact weak _ _ _ e0le (start_D S n' q ω0 zn total u.1 u.2 t t0)

/-- all of them, and one more property of a fair chance -/
theorem whp_all_and {B : Start} (O : B.Ok) {T : Type} [Fintype T] (Q : T → B.Ω → Prop) (δ : ℝ)
    (h : ∀ t, Whp B δ (Q t)) (Pa : B.Ω → Prop) [DecidablePred Pa] (p : ℝ)
    (hp : p ≤ ex (indep B.prob) B.H (fun ω => if Pa ω then 1 else 0)) (few : (Fintype.card T : ℝ) * δ < p) :
    ∃ ω : B.Ω, (∀ j : Fin B.H, 0 < B.prob j (ω j)) ∧ (∀ t, Q t ω) ∧ Pa ω := by
  classical
  have L := indep_law B.prob B.H (fun j hj a => Start.prob_nn O j hj a) (fun j _ => Start.prob_one (B := B) j)
  set bad : Option T → B.Ω → Prop := fun o ω => Option.elim o (¬ Pa ω) (fun t => ¬ Q t ω) with hbad
  have hb : ∀ o : Option T, ex (indep B.prob) B.H (fun ω => if bad o ω then 1 else 0)
      ≤ (Option.elim o (1 - p) fun _ => δ) := by
    rintro (_ | t)
    · have sum : ex (indep B.prob) B.H (fun ω => if bad none ω then (1:ℝ) else 0)
          + ex (indep B.prob) B.H (fun ω => if Pa ω then (1:ℝ) else 0) = 1 := by
        rw [← ex_add]
        refine Eq.trans (congrArg _ (funext fun ω => ?_)) (ex_const L 1)
        by_cases c : Pa ω <;> simp [hbad, c]
      change _ ≤ 1 - p
      linarith
    · obtain ⟨Bd, dec, hb, hq⟩ := h t
      refine le_trans (ex_le L fun ω => ?_) hb
      by_cases a : bad (some t) ω
      · have b : Bd ω := by
          by_contra b
          exact a (hq ω b)
        rw [if_pos a, if_pos b]
      · rw [if_neg a]
        split_ifs
        exacts [zero_le_one, le_rfl]
  have tot : ∑ o : Option T, (Option.elim o (1 - p) fun _ => δ) < 1 := by
    rw [Fintype.sum_option]
    change 1 - p + ∑ _t : T, δ < 1
    rw [sum_const, card_univ, nsmul_eq_mul]
    linarith
  obtain ⟨ω, pos, good⟩ := exists_good B.prob B.H (fun j hj a => Start.prob_nn O j hj a)
    (fun j _ => Start.prob_one (B := B) j) bad _ hb tot
  exact ⟨ω, pos, fun t => not_not.1 (good (some t)), not_not.1 (good none)⟩

end TwoStars
