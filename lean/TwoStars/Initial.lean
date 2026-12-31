import TwoStars.Core
import TwoStars.Lemma4

/-!
# The state after the random start and the placing of `S`, and how it sees the start
-/

open Finset

namespace TwoStars

open Env State

variable (B : Start)

/-- the availability to begin with -/
noncomputable def A0 (el : Bool × ℤ) : ℝ :=
  if el.1 then b B.M B.w B.z el.2 * B.ξ else B.ξ * (1 - B.cy (B.fold el.2) / 2)

/-- the state before anything of the rest is placed; `UN`, `UL` are the numbers and lengths used by `S` -/
noncomputable def state0 (ω : B.Ω) (n' : ℝ) (q : ℕ) (UN UL : Finset ℤ) : State where
  M := B.M
  w := B.w
  z := B.z
  n' := n'
  A x := A0 B (false, x)
  s := B.ξ
  avN := B.Xn.filter fun x => B.avail ω (false, x) ∧ x ∉ UN
  avL := B.Xn.filter fun l => B.avail ω (true, l) ∧ B.z < B.M - l ∧ l ∉ UL
  ρ := q
  cher := ∅

theorem Xn_X {x : ℤ} (h : x ∈ B.Xn) : x ∈ X B.M := (mem_filter.1 h).1

/-- without `S`, `ι` of a state is `ι0` of the start, for the lengths that are far from `M` -/
theorem ι_state0 (ω : B.Ω) (n' : ℝ) (q : ℕ) (el : Elem) (far : el.1 = true → B.z < B.M - el.2)
    (avX : B.avail ω el → el.2 ∈ B.Xn) :
    (state0 B ω n' q ∅ ∅).ι el = Start.ι0 (A0 B) ω el := by
  obtain ⟨c, x⟩ := el
  have key : (x ∈ B.Xn ∧ B.avail ω (c, x)) ↔ B.avail ω (c, x) := ⟨fun h => h.2, fun h => ⟨avX h, h⟩⟩
  unfold State.ι Start.ι0
  cases c
  · change (if x ∈ B.Xn.filter (fun x => B.avail ω (false, x) ∧ x ∉ (∅ : Finset ℤ)) then (A0 B (false, x))⁻¹ else 0) = _
    refine if_congr ?_ rfl rfl
    rw [mem_filter]
    simpa using key
  · change (if x ∈ B.Xn.filter (fun l => B.avail ω (true, l) ∧ B.z < B.M - l ∧ l ∉ (∅ : Finset ℤ))
      then (b B.M B.w B.z x * B.ξ)⁻¹ else 0) = _
    have f : B.z < B.M - x := far rfl
    refine if_congr ?_ rfl rfl
    rw [mem_filter]
    constructor
    · exact fun h => h.2.1
    · exact fun h => ⟨avX h, h, f, by simp⟩

/-- removing what `S` uses takes away at most the terms through those elements -/
theorem ev_drop {I : Type} [DecidableEq I] (ω : B.Ω) (n' : ℝ) (q : ℕ) (UN UL : Finset ℤ) (Φ : CTest I) (σ : ℝ)
    (κ0 : ∀ j ∈ Φ.J, 0 ≤ Φ.κ j) (ι0 : ∀ el, 0 ≤ (state0 B ω n' q ∅ ∅).ι el)
    (hσ : ∀ el, Φ.at (state0 B ω n' q ∅ ∅) el ≤ σ) :
    |Φ.ev (state0 B ω n' q UN UL) - Φ.ev (state0 B ω n' q ∅ ∅)| ≤ (UN.card + UL.card) * σ := by
  set S := state0 B ω n' q UN UL with hS
  set T := state0 B ω n' q ∅ ∅ with hT
  set U : Finset Elem := UN.image (fun x => ((false, x) : Elem)) ∪ UL.image (fun x => ((true, x) : Elem)) with hU
  have same : ∀ el, el ∉ U → S.ι el = T.ι el := by
    intro el n
    obtain ⟨c, x⟩ := el
    rw [hU, mem_union, not_or] at n
    cases c
    · have nx : x ∉ UN := fun h => n.1 (mem_image_of_mem _ h)
      change (if x ∈ B.Xn.filter (fun x => B.avail ω (false, x) ∧ x ∉ UN) then _ else (0:ℝ))
        = if x ∈ B.Xn.filter (fun x => B.avail ω (false, x) ∧ x ∉ (∅ : Finset ℤ)) then _ else 0
      refine if_congr ?_ rfl rfl
      simp [mem_filter, nx]
    · have nx : x ∉ UL := fun h => n.2 (mem_image_of_mem _ h)
      change (if x ∈ B.Xn.filter (fun l => B.avail ω (true, l) ∧ B.z < B.M - l ∧ l ∉ UL) then _ else (0:ℝ))
        = if x ∈ B.Xn.filter (fun l => B.avail ω (true, l) ∧ B.z < B.M - l ∧ l ∉ (∅ : Finset ℤ)) then _ else 0
      refine if_congr ?_ rfl rfl
      simp [mem_filter, nx]
  have zero : ∀ el ∈ U, S.ι el = 0 := by
    intro el h
    rcases mem_union.1 h with h | h
    · obtain ⟨x, hx, rfl⟩ := mem_image.1 h
      change (if x ∈ B.Xn.filter (fun x => B.avail ω (false, x) ∧ x ∉ UN) then _ else (0:ℝ)) = 0
      exact if_neg fun c => (mem_filter.1 c).2.2 hx
    · obtain ⟨x, hx, rfl⟩ := mem_image.1 h
      change (if x ∈ B.Xn.filter (fun l => B.avail ω (true, l) ∧ B.z < B.M - l ∧ l ∉ UL) then _ else (0:ℝ)) = 0
      exact if_neg fun c => (mem_filter.1 c).2.2.2 hx
  have tT : ∀ F : Finset Elem, 0 ≤ term T F := fun F => prod_nonneg fun e _ => ι0 e
  have each : ∀ j ∈ Φ.J, |Φ.κ j * term S (Φ.F j) - Φ.κ j * term T (Φ.F j)|
      ≤ Φ.κ j * term T (Φ.F j) * ∑ el ∈ U, if el ∈ Φ.F j then (1:ℝ) else 0 := by
    intro j hj
    have c := mul_nonneg (κ0 j hj) (tT (Φ.F j))
    have nn : (0:ℝ) ≤ ∑ el ∈ U, if el ∈ Φ.F j then (1:ℝ) else 0 := sum_nonneg fun _ _ => by split <;> norm_num
    by_cases h : ∃ el ∈ U, el ∈ Φ.F j
    · obtain ⟨el, eU, eF⟩ := h
      have z : term S (Φ.F j) = 0 := prod_eq_zero eF (zero el eU)
      rw [z, mul_zero, zero_sub, abs_neg, abs_of_nonneg c]
      have one : (1:ℝ) ≤ ∑ el ∈ U, if el ∈ Φ.F j then (1:ℝ) else 0 := by
        refine le_trans (by rw [if_pos eF]) (single_le_sum (f := fun el => if el ∈ Φ.F j then (1:ℝ) else 0)
          (fun _ _ => by split <;> norm_num) eU)
      simpa using mul_le_mul_of_nonneg_left one c
    · push Not at h
      have : term S (Φ.F j) = term T (Φ.F j) :=
        prod_congr rfl fun el he => same el fun c => h el c he
      rw [this, sub_self, abs_zero]
      exact mul_nonneg c nn
  have card : (U.card:ℝ) ≤ UN.card + UL.card := by
    have := (card_union_le _ _).trans (Nat.add_le_add (card_image_le (s := UN) (f := fun x => ((false, x) : Elem)))
      (card_image_le (s := UL) (f := fun x => ((true, x) : Elem))))
    exact_mod_cast this
  have σ0 : 0 ≤ σ := by
    refine le_trans (sum_nonneg fun j hj => ?_) (hσ (false, 0))
    exact mul_nonneg (κ0 j (mem_filter.1 hj).1) (tT _)
  unfold CTest.ev
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum each).trans ?_)
  have swap : ∑ j ∈ Φ.J, Φ.κ j * term T (Φ.F j) * (∑ el ∈ U, if el ∈ Φ.F j then (1:ℝ) else 0)
      = ∑ el ∈ U, Φ.at T el := by
    simp only [mul_sum, mul_ite, mul_one, mul_zero]
    rw [sum_comm]
    refine sum_congr rfl fun el _ => ?_
    unfold CTest.at
    rw [sum_filter]
  rw [swap]
  refine (sum_le_card_nsmul _ _ σ fun el _ => hσ el).trans ?_
  rw [nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right card σ0

end TwoStars
