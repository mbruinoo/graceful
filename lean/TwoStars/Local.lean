import TwoStars.Lemma4

/-!
# Tests whose factors each look at one fold pair

This covers the follower tests: `ι`, `1[· ∈ Z]` and `V` are each a constant times an event of one pair.
-/

open Finset

namespace TwoStars

namespace Start

variable (B : Start) {I φ : Type}

/-- how the factors are read: the pair looked at, the good outcomes, the value on them -/
structure Fac (φ : Type) where
  pos : φ → ℕ
  ok : φ → Fin 4 → Bool
  val : φ → ℝ

variable {B} (Φ : Fac φ) (J : Finset I) (κ : I → ℝ) (F : I → Finset φ)

noncomputable def fv (ω : B.Ω) (x : φ) : ℝ := if h : Φ.pos x < B.H then (if Φ.ok x (ω ⟨Φ.pos x, h⟩) then Φ.val x else 0) else 0

noncomputable def lt_ (ω : B.Ω) : ℝ := ∑ j ∈ J, κ j * ∏ x ∈ F j, fv Φ ω x

noncomputable def ltop (j : I) : ℝ := κ j * ∏ x ∈ F j, Φ.val x

/-- the conditions on a local test -/
structure LOk (B : Start) (Φ : Fac φ) (J : Finset I) (κ : I → ℝ) (F : I → Finset φ) : Prop where
  val : ∀ j ∈ J, ∀ x ∈ F j, 0 ≤ Φ.val x
  pos : ∀ j ∈ J, ∀ x ∈ F j, Φ.pos x < B.H
  κ : ∀ j ∈ J, 0 ≤ κ j
  card : ∀ j ∈ J, (F j).card ≤ 8

theorem fv_range (L : LOk B Φ J κ F) (ω : B.Ω) {j : I} (hj : j ∈ J) {x : φ} (hx : x ∈ F j) :
    0 ≤ fv Φ ω x ∧ fv Φ ω x ≤ Φ.val x := by
  have v := L.val j hj x hx
  unfold fv
  rw [dif_pos (L.pos j hj x hx)]
  split
  exacts [⟨v, le_rfl⟩, ⟨le_rfl, v⟩]

theorem lterm_range (L : LOk B Φ J κ F) (ω : B.Ω) {j : I} (hj : j ∈ J) :
    0 ≤ κ j * ∏ x ∈ F j, fv Φ ω x ∧ κ j * ∏ x ∈ F j, fv Φ ω x ≤ ltop Φ κ F j :=
  ⟨mul_nonneg (L.κ j hj) (prod_nonneg fun _ h => (fv_range Φ J κ F L ω hj h).1),
    mul_le_mul_of_nonneg_left (prod_le_prod₀ (fun _ h => (fv_range Φ J κ F L ω hj h).1)
      (fun _ h => (fv_range Φ J κ F L ω hj h).2)) (L.κ j hj)⟩

theorem local_dev (O : B.Ok) (L : LOk B Φ J κ F) (τ W : ℝ) (τ0 : 0 < τ) (W0 : 0 < W)
    (hτ : ∀ i < B.H, ∑ j ∈ J.filter (fun j => ∃ x ∈ F j, Φ.pos x = i), ltop Φ κ F j ≤ τ)
    (hW : ∑ j ∈ J, ltop Φ κ F j ≤ W) (t : ℝ) (t0 : 0 ≤ t) :
    ex (indep B.prob) B.H (fun ω => if t ≤ |lt_ Φ J κ F ω - ex (indep B.prob) B.H (lt_ Φ J κ F)| then 1 else 0)
      ≤ 2 * Real.exp (-(t^2 / (2 * (8 * τ * W)))) := by
  classical
  set c : Fin B.H → ℝ := fun i => ∑ j ∈ J.filter (fun j => ∃ x ∈ F j, Φ.pos x = i.1), ltop Φ κ F j with hc
  have top0 : ∀ j ∈ J, 0 ≤ ltop Φ κ F j := fun j hj =>
    mul_nonneg (L.κ j hj) (prod_nonneg fun x h => L.val j hj x h)
  have c0 : ∀ i, 0 ≤ c i := fun i => sum_nonneg fun j hj => top0 j (mem_filter.1 hj).1
  have total : ∑ i : Fin B.H, c i ≤ 8 * W := by
    have : ∑ i : Fin B.H, c i
        = ∑ j ∈ J, ltop Φ κ F j * ∑ i : Fin B.H, (if ∃ x ∈ F j, Φ.pos x = i.1 then (1:ℝ) else 0) := by
      simp only [hc, sum_filter, mul_sum, mul_ite, mul_one, mul_zero]
      rw [sum_comm]
    rw [this]
    have each : ∀ j ∈ J, ltop Φ κ F j * ∑ i : Fin B.H, (if ∃ x ∈ F j, Φ.pos x = i.1 then (1:ℝ) else 0)
        ≤ 8 * ltop Φ κ F j := by
      intro j hj
      have : ∑ i : Fin B.H, (if ∃ x ∈ F j, Φ.pos x = i.1 then (1:ℝ) else 0) ≤ 8 := by
        rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
        have : (univ.filter fun i : Fin B.H => ∃ x ∈ F j, Φ.pos x = i.1).card ≤ 8 := by
          have sub : (univ.filter fun i : Fin B.H => ∃ x ∈ F j, Φ.pos x = i.1).image Fin.val
              ⊆ (F j).image Φ.pos := by
            intro y hy
            obtain ⟨i, hi, rfl⟩ := mem_image.1 hy
            obtain ⟨x, h, q⟩ := (mem_filter.1 hi).2
            exact mem_image.2 ⟨x, h, q⟩
          have := card_le_card sub
          rw [card_image_of_injective _ Fin.val_injective] at this
          exact this.trans (card_image_le.trans (L.card j hj))
        exact_mod_cast this
      have := mul_le_mul_of_nonneg_left this (top0 j hj)
      linarith
    refine (sum_le_sum each).trans ?_
    rw [← mul_sum]
    linarith
  have sq : ∑ i, c i ^ 2 ≤ 8 * τ * W := by
    have : ∀ i ∈ (univ : Finset (Fin B.H)), c i ^ 2 ≤ τ * c i := by
      intro i _
      rw [sq]
      exact mul_le_mul_of_nonneg_right (hτ i.1 i.2) (c0 i)
    refine (sum_le_sum this).trans ?_
    rw [← mul_sum]
    have := mul_le_mul_of_nonneg_left total τ0.le
    linarith
  refine mcdiarmid B.prob B.H c (lt_ Φ J κ F) (fun j hj a => prob_nn O j hj a) (fun j _ => prob_one j) c0
    (fun i u a => ?_) t _ t0 (by positivity) sq
  unfold lt_
  rw [← sum_sub_distrib]
  simp only [hc, sum_filter]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j hj => ?_)
  by_cases q : ∃ x ∈ F j, Φ.pos x = i.1
  · rw [if_pos q]
    have a1 := lterm_range Φ J κ F L (Function.update u i a) hj
    have a2 := lterm_range Φ J κ F L u hj
    rw [abs_le]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
  · rw [if_neg q]
    have : ∀ x ∈ F j, fv Φ (Function.update u i a) x = fv Φ u x := by
      intro x h
      unfold fv
      by_cases p : Φ.pos x < B.H
      · have ne : (⟨Φ.pos x, p⟩ : Fin B.H) ≠ i := fun e => q ⟨x, h, congrArg Fin.val e⟩
        rw [dif_pos p, dif_pos p, Function.update_of_ne ne]
      · rw [dif_neg p, dif_neg p]
    rw [prod_congr rfl this, sub_self, abs_zero]

/-- the chance of a factor being on -/
noncomputable def pf (x : φ) : ℝ := ∑ a, B.prob (Φ.pos x) a * (if Φ.ok x a then 1 else 0)

/-- factors on different pairs are independent -/
theorem term_mean_local (L : LOk B Φ J κ F) {j : I} (hj : j ∈ J)
    (inj : ∀ x ∈ F j, ∀ y ∈ F j, Φ.pos x = Φ.pos y → x = y) :
    ex (indep B.prob) B.H (fun ω => ∏ x ∈ F j, fv Φ ω x) = ∏ x ∈ F j, Φ.val x * pf (B := B) Φ x := by
  classical
  set g : ℕ → Fin 4 → ℝ := fun i a => ∏ x ∈ (F j).filter (fun x => Φ.pos x = i), if Φ.ok x a then Φ.val x else 0
    with hg
  have lt : ∀ x ∈ F j, Φ.pos x ∈ range B.H := fun x h => mem_range.2 (L.pos j hj x h)
  have ind : (fun ω : B.Ω => ∏ x ∈ F j, fv Φ ω x) = fun ω => ∏ i : Fin B.H, g i (ω i) := by
    funext ω
    set f : ℕ → ℝ := fun i => if h : i < B.H then g i (ω ⟨i, h⟩) else 1 with hf
    have r : ∏ i : Fin B.H, g i (ω i) = ∏ i ∈ range B.H, f i := by
      rw [← Fin.prod_univ_eq_prod_range]
      refine prod_congr rfl fun i _ => ?_
      simp only [hf, dif_pos i.2, Fin.eta]
    rw [r, ← prod_fiberwise_of_maps_to lt]
    refine prod_congr rfl fun i hi => ?_
    have ib := mem_range.1 hi
    simp only [hf, dif_pos ib, hg]
    refine prod_congr rfl fun x hx => ?_
    obtain ⟨_, q⟩ := mem_filter.1 hx
    subst q
    unfold fv
    rw [dif_pos ib]
  rw [ind, ex_prod B.prob B.H (fun i a => g i a)]
  have each : ∀ i : Fin B.H, ∑ a, B.prob i a * g i a
      = ∏ x ∈ (F j).filter (fun x => Φ.pos x = i.1), Φ.val x * pf (B := B) Φ x := by
    intro i
    by_cases em : (F j).filter (fun x => Φ.pos x = i.1) = ∅
    · simp [hg, em, prob_one]
    obtain ⟨x, hx⟩ := Finset.nonempty_iff_ne_empty.2 em
    have one : (F j).filter (fun x => Φ.pos x = i.1) = {x} := by
      refine eq_singleton_iff_unique_mem.2 ⟨hx, fun y hy => ?_⟩
      obtain ⟨a, b'⟩ := mem_filter.1 hx
      obtain ⟨c, d⟩ := mem_filter.1 hy
      exact inj y c x a (d.trans b'.symm)
    have q := (mem_filter.1 hx).2
    simp only [hg, one, prod_singleton]
    unfold pf
    rw [q, mul_sum]
    refine sum_congr rfl fun a _ => ?_
    split <;> ring
  set f : ℕ → ℝ := fun i => ∏ x ∈ (F j).filter (fun x => Φ.pos x = i), Φ.val x * pf (B := B) Φ x with hf
  rw [prod_congr rfl fun i _ => each i, Fin.prod_univ_eq_prod_range f]
  exact prod_fiberwise_of_maps_to lt _

end Start

end TwoStars
