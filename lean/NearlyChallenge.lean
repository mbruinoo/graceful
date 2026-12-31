import Mathlib

/-!
# What is claimed: in a tree of bounded degree the `k`-th shortest edge has length `k + O(log n)`

The claims only, for `lake comparator --config nearly.json`.  Nothing here is proved; the proofs are in `Nearly/`.
-/

open SimpleGraph Finset

namespace Nearly

/-- The length of an edge when the nodes are numbered by `f`: the distance between the numbers at its two ends. -/
def len {V : Type} {n : ℕ} (f : V → Fin n) : Sym2 V → ℕ :=
  Sym2.lift ⟨fun u v => Nat.dist (f u) (f v), fun _ _ => Nat.dist_comm _ _⟩

/-- A tree on `n` nodes with all degrees at most `D` can be numbered `0, …, n - 1` so that, for every `k` from `1` to
`n - 1`, at most `k - 1` edges are shorter than `k`, and at least `k` edges have length at most `k - 1 + w`, where
`w = (D - 2)·⌊log₂ n⌋ + D - 1`. -/
theorem nearly_graceful {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : G.IsTree) (D : ℕ) (hD : 3 ≤ D) (deg : ∀ v, G.degree v ≤ D) :
    ∃ f : V ≃ Fin (Fintype.card V), ∀ k, 1 ≤ k → k ≤ Fintype.card V - 1 →
      (G.edgeFinset.filter fun d => len f d ≤ k - 1).card ≤ k - 1 ∧
      min k (Fintype.card V - 1)
        ≤ (G.edgeFinset.filter fun d => len f d ≤ k - 1 + ((D - 2) * Nat.log 2 (Fintype.card V) + (D - 1))).card :=
  sorry

/-- Control: on the path the lengths are exactly `1, …, n - 1`. -/
theorem path_exact (n : ℕ) (n1 : 1 ≤ n) :
    ∃ f : Fin n ≃ Fin n, ∀ t ≤ n - 1, ((pathGraph n).edgeFinset.filter fun d => len f d ≤ t).card = t := sorry

end Nearly
