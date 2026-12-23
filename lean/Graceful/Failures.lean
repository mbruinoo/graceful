import Graceful.Balance
import Mathlib.Tactic.IntervalCases

/-!
# The path of 5 nodes against Cattell 2007, Theorems 2 and 3, as quoted in our notes

* `path5_label`: no graceful labelling of the path of 5 nodes has 2 on the centre (Theorem 3 as quoted says one has).
* `path5_depth`: the centre can only be at position 1 (Theorem 2 as quoted says it misses position 0 alone).
-/

open SimpleGraph Finset

namespace GT

theorem path5_label : ¬ CanCarry (pathGraph 5) 2 2 := by
  rintro ⟨f, ⟨hi, hl, he⟩, h2⟩
  rw [Fintype.card_fin] at hl
  have adj : ∀ i j : Fin 5, i.1 + 1 = j.1 → (pathGraph 5).Adj i j := fun i j h => pathGraph_adj.2 (Or.inl h)
  have ne : ∀ i j : Fin 5, i ≠ j → f i ≠ f j := fun i j h e => h (hi e)
  have a := he 0 1 1 2 (adj 0 1 rfl) (adj 1 2 rfl)
  have b := he 0 1 2 3 (adj 0 1 rfl) (adj 2 3 rfl)
  have c := he 0 1 3 4 (adj 0 1 rfl) (adj 3 4 rfl)
  have d := he 1 2 2 3 (adj 1 2 rfl) (adj 2 3 rfl)
  have e := he 1 2 3 4 (adj 1 2 rfl) (adj 3 4 rfl)
  have g := he 2 3 3 4 (adj 2 3 rfl) (adj 3 4 rfl)
  have a := mt a (by decide)
  have b := mt b (by decide)
  have c := mt c (by decide)
  have d := mt d (by decide)
  have e := mt e (by decide)
  have g := mt g (by decide)
  have n1 := ne 0 1 (by decide)
  have n2 := ne 0 2 (by decide)
  have n3 := ne 0 3 (by decide)
  have n4 := ne 0 4 (by decide)
  have n5 := ne 1 2 (by decide)
  have n6 := ne 1 3 (by decide)
  have n7 := ne 1 4 (by decide)
  have n8 := ne 2 3 (by decide)
  have n9 := ne 2 4 (by decide)
  have n10 := ne 3 4 (by decide)
  have l0 := hl 0
  have l1 := hl 1
  have l3 := hl 3
  have l4 := hl 4
  rw [h2] at *
  generalize f 0 = x at *
  generalize f 1 = y at *
  generalize f 3 = z at *
  generalize f 4 = w at *
  clear he hi hl adj ne h2
  interval_cases x <;> interval_cases y <;> interval_cases z <;> interval_cases w <;> omega

theorem path5_far : far (pathGraph 5) 2 = 3 := by
  have hc : Proper (pathGraph 5) (fun v => decide (v.1 % 2 = 0)) := by
    intro a b hab; have := pathGraph_adj.1 hab
    simp only [ne_eq, decide_eq_decide]; omega
  rw [hc.far_eq (connected_pathGraph_add_one 4)]; decide

theorem path5_depth {t : ℕ} (h : t ∈ depthSet (pathGraph 5) 2) : t = 1 := by
  have hG := connected_pathGraph_add_one 4
  have hf := path5_far
  have two : 2 ∉ depthSet (pathGraph 5) 2 := by
    rintro ⟨c, p, hp, e⟩
    refine path5_label ⟨_, hp.isAlpha.1, ?_⟩
    simp only [toLabel, Fintype.card_fin, e]; split_ifs <;> rfl
  have h1 := depthSet_lt hG h
  have h2 := depthSet_symm hG h
  rw [hf] at h1 h2
  interval_cases t
  · exact absurd h2 two
  · rfl
  · exact absurd h two

end GT

#print axioms GT.path5_label
#print axioms GT.path5_depth
