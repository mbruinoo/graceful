import Graceful.Balance
import Mathlib.Tactic.IntervalCases

/-!
# The paths of 5 and 9 nodes against Cattell 2007, Theorems 2 and 3, as printed

* `path5_label`: no graceful labelling of the path of 5 nodes has 2 on the centre (Theorem 3 as printed says one has).
* `path5_depth`: the centre can only be at position 1 (Theorem 2 as printed says it misses position 0 alone).
* `path9_depth`: the centre of the path of 9 nodes can only be at positions 0, 2, 4 (Theorem 2 as printed: 0 to 4).  Found and
  argued by hand by the reader of the Lean statements (`tools/meet/referee/lean_statements.md`); the proof here follows that.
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

theorem path9_proper : Proper (pathGraph 9) (fun v => decide (v.1 % 2 = 0)) := by
  intro a b hab; have := pathGraph_adj.1 hab
  simp only [ne_eq, decide_eq_decide]; omega

theorem path9_far : far (pathGraph 9) 4 = 5 := by
  rw [path9_proper.far_eq (connected_pathGraph_add_one 8)]; decide

/-- Position 1 is impossible.  The two ends have positions 0 and 4 (path ends and the total 0 + 1 + 2 + 3 + 4), so nodes
3 and 7 have 2 and 3; then no edge can have sum 1 besides an edge with sum 0. -/
theorem path9_not1 : 1 ∉ depthSet (pathGraph 9) 4 := by
  rintro ⟨c, p, h, h4⟩
  have hG := connected_pathGraph_add_one 8
  replace h := h.recolor hG path9_proper
  have e5 : cls (fun v : Fin 9 => decide (v.1 % 2 = 0)) true = 5 := by decide
  have e4 : cls (fun v : Fin 9 => decide (v.1 % 2 = 0)) false = 4 := by decide
  -- the two ends
  have hend : p 0 + p 8 = 4 := by
    have h1 : p 0 = 5 - 1 - p 8 := e5 ▸ kotzig_pathEnds 8 _ p h
    have h2 : p 8 < 5 := e5 ▸ h.lt 8
    omega
  -- the balance identity, as a sum of degree times position
  have hdeg := h.sum_deg hG
  have hall := h.sum_all
  rw [e5, e4] at hall
  have hd : ∑ v, (deg (pathGraph 9) v * p v) + p 0 + p 8 = 2 * ∑ v, p v := by
    have : ∑ v, (deg (pathGraph 9) v + (if v = 0 then 1 else 0) + (if v = Fin.last 8 then 1 else 0)) * p v =
        2 * ∑ v, p v := by simp only [deg_path 8, ← mul_sum]
    simp only [add_mul, sum_add_distrib, ite_mul, one_mul, zero_mul, sum_ite_eq', mem_univ, ite_true] at this
    exact this
  have hcl := h.sum_cls true
  rw [e5] at hcl
  have hcl : p 0 + p 2 + p 4 + p 6 + p 8 = 10 := by
    have e : univ.filter (fun v : Fin 9 => decide (v.1 % 2 = 0) = true) = {0, 2, 4, 6, 8} := by decide
    rw [e] at hcl
    simpa [add_assoc, show ∑ t ∈ range 5, t = 10 from rfl] using hcl
  have ne : ∀ i j : Fin 9, i ≠ j → i.1 % 2 = j.1 % 2 → p i ≠ p j := fun i j hij hc e =>
    hij (h.inj i j (by simp only [hc]) e)
  have n04 := ne 0 4 (by decide) rfl
  have n84 := ne 8 4 (by decide) rfl
  have n24 := ne 2 4 (by decide) rfl
  have n64 := ne 6 4 (by decide) rfl
  have n08 := ne 0 8 (by decide) rfl
  have n20 := ne 2 0 (by decide) rfl
  have n28 := ne 2 8 (by decide) rfl
  have n60 := ne 6 0 (by decide) rfl
  have n68 := ne 6 8 (by decide) rfl
  have n13 := ne 1 3 (by decide) rfl
  have n15 := ne 1 5 (by decide) rfl
  have n17 := ne 1 7 (by decide) rfl
  have n37 := ne 3 7 (by decide) rfl
  have n57 := ne 5 7 (by decide) rfl
  have edge : ∀ t < 8, ∃ i : Fin 8, p i.castSucc + p i.succ = t := by
    intro t ht
    obtain ⟨a, b, hab, e⟩ := h.sum_surj hG (t := t) (by rw [Fintype.card_fin]; omega)
    rcases pathGraph_adj.1 hab with q | q
    · refine ⟨⟨a.1, by omega⟩, ?_⟩
      rw [← e]; congr 2; exact Fin.ext q
    · refine ⟨⟨b.1, by omega⟩, ?_⟩
      rw [← e, Nat.add_comm (p a)]; congr 2; exact Fin.ext q
  obtain ⟨i, hi⟩ := edge 0 (by decide)
  obtain ⟨j, hj⟩ := edge 1 (by decide)
  clear hdeg hall hd edge ne h
  fin_cases i <;> fin_cases j <;> simp at hi hj <;> omega

theorem path9_depth {t : ℕ} (h : t ∈ depthSet (pathGraph 9) 4) : t = 0 ∨ t = 2 ∨ t = 4 := by
  have hG := connected_pathGraph_add_one 8
  have h1 := depthSet_lt hG h
  have h2 := depthSet_symm hG h
  rw [path9_far] at h1 h2
  interval_cases t
  · exact .inl rfl
  · exact absurd h path9_not1
  · exact .inr (.inl rfl)
  · exact absurd h2 path9_not1
  · exact .inr (.inr rfl)

end GT

#print axioms GT.path5_label
#print axioms GT.path5_depth
#print axioms GT.path9_depth
