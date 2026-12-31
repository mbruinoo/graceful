import Mathlib

/-!
# What is claimed: in every tree the `k`-th shortest edge can be kept within `4√n` of `k`

The claim only, for `lake comparator --config every.json`.  Nothing here is proved; the proof is in `Nearly/Every*.lean`.
-/

open SimpleGraph Finset

namespace Nearly

/-- The length of an edge when the nodes are numbered by `f`: the distance between the numbers at its two ends. -/
def len {V : Type} {n : ℕ} (f : V → Fin n) : Sym2 V → ℕ :=
  Sym2.lift ⟨fun u v => Nat.dist (f u) (f v), fun _ _ => Nat.dist_comm _ _⟩

/-- Every tree on `n` nodes can be numbered `0, …, n - 1`, each number used once, so that for every `k` from `1` to
`n - 1`, at most `k - 1` edges have length below `k - E`, and at least `k` edges have length at most `k + E`,
where `E² ≤ 16 n`. -/
theorem every_tree {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : G.IsTree) :
    ∃ (E : ℕ) (f : V ≃ Fin (Fintype.card V)), E * E ≤ 16 * Fintype.card V ∧
      ∀ k, 1 ≤ k → k ≤ Fintype.card V - 1 →
        (G.edgeFinset.filter fun d => len f d + E < k).card ≤ k - 1 ∧
        min k (Fintype.card V - 1) ≤ (G.edgeFinset.filter fun d => len f d ≤ k + E).card :=
  sorry

end Nearly
