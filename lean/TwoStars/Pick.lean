import TwoStars.Coincide

/-!
# Choosing one `t`: enough candidates beat the spoiled ones
-/

open Finset

namespace TwoStars

/-- the `t` for which one of the formulas lands in a forbidden fold pair -/
def spoiled (M : ℤ) (l : List (ℤ × ℤ)) (P : Finset ℤ) : Finset ℤ :=
  l.toFinset.biUnion fun q => P.biUnion fun p => {(2 * p - q.1) / q.2, (2 * (M - p) - q.1) / q.2}

theorem card_spoiled (M : ℤ) (l : List (ℤ × ℤ)) (P : Finset ℤ) : (spoiled M l P).card ≤ 2 * l.length * P.card := by
  refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ (2 * P.card) fun q _ => ?_).trans ?_)
  · refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 2 fun p _ => card_le_two).trans ?_)
    rw [smul_eq_mul, mul_comm]
  · rw [smul_eq_mul]
    calc l.toFinset.card * (2 * P.card) ≤ l.length * (2 * P.card) :=
          Nat.mul_le_mul (List.toFinset_card_le _) le_rfl
      _ = 2 * l.length * P.card := by ring

theorem not_spoiled {M t x : ℤ} {l : List (ℤ × ℤ)} {P : Finset ℤ} (nt : t ∉ spoiled M l P) {q : ℤ × ℤ} (hq : q ∈ l)
    (s0 : q.2 ≠ 0) (e : 2 * x = q.1 + q.2 * t) : canon M x ∉ P := by
  intro c
  apply nt
  refine mem_biUnion.2 ⟨q, List.mem_toFinset.2 hq, mem_biUnion.2 ⟨_, c, ?_⟩⟩
  rw [mem_insert, mem_singleton]
  have : canon M x = x ∨ canon M x = M - x := by unfold canon; exact min_choice _ _
  rcases this with h | h
  · refine Or.inl ?_
    rw [h, e, add_sub_cancel_left, Int.mul_ediv_cancel_left _ s0]
  · refine Or.inr ?_
    rw [h, show M - (M - x) = x by ring, e, add_sub_cancel_left, Int.mul_ediv_cancel_left _ s0]

/-- **the choice**: more candidates than clashes, spoiled values and values to avoid -/
theorem pick (M : ℤ) (l : List (ℤ × ℤ)) (P A G : Finset ℤ)
    (more : (clashes M l).card + (spoiled M l P).card + A.card < G.card) :
    ∃ t ∈ G, t ∉ clashes M l ∧ t ∉ spoiled M l P ∧ t ∉ A := by
  have : (clashes M l ∪ spoiled M l P ∪ A).card < G.card :=
    lt_of_le_of_lt ((card_union_le _ _).trans (Nat.add_le_add_right (card_union_le _ _) _)) more
  obtain ⟨t, tG, tn⟩ := exists_mem_notMem_of_card_lt_card this
  simp only [mem_union, not_or] at tn
  exact ⟨t, tG, tn.1.1, tn.1.2, tn.2⟩

end TwoStars
