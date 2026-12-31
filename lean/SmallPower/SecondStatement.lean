import SmallPower.Main
/-- the claim once more, written out by hand, with Mathlib notions only -/
example : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∃ f : V ≃ Fin (Fintype.card V), ∀ (i : ℕ)
      (hi : i < ((G.edgeSet.toFinite.toFinset.val.map (Sym2.lift ⟨fun u v => Nat.dist (f u) (f v), fun _ _ => Nat.dist_comm _ _⟩)).sort (· ≤ ·)).length),
      |((((G.edgeSet.toFinite.toFinset.val.map (Sym2.lift ⟨fun u v => Nat.dist (f u) (f v), fun _ _ => Nat.dist_comm _ _⟩)).sort (· ≤ ·))[i] : ℕ) : ℝ) - (i + 1)| ≤ K * (Fintype.card V : ℝ) ^ ε :=
  SmallPower.small_power
#print axioms SmallPower.small_power
