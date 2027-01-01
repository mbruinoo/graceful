import Cut.Graceful
/-! Our own statement, in our own words (same definition as lean/GTCStatement.lean in our repository). -/
open SimpleGraph
def IsGraceful {V : Type} [Fintype V] (G : SimpleGraph V) (f : V → ℕ) : Prop :=
  Function.Injective f ∧ (∀ v, f v < Fintype.card V) ∧
  ∀ a b c d, G.Adj a b → G.Adj c d →
    Int.natAbs ((f a : ℤ) - f b) = Int.natAbs ((f c : ℤ) - f d) → s(a, b) = s(c, d)

def LargeTreesGraceful : Prop :=
  ∃ n₀ : ℕ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V),
    G.IsTree → n₀ ≤ Fintype.card V → ∃ f : V → ℕ, IsGraceful G f

theorem large_trees_graceful : LargeTreesGraceful := by
  obtain ⟨N, h⟩ := Cut.rainbow_spanning.{0}
  refine ⟨N + 1, fun V _ G ht hn => ?_⟩
  obtain ⟨f, hf, hd⟩ := h G ht (by omega)
  exact ⟨fun v => (f v).val, fun a b e => hf (Fin.ext e), fun v => (f v).isLt,
    fun a b c d hab hcd e => hd a b c d hab hcd e⟩
#print axioms large_trees_graceful
