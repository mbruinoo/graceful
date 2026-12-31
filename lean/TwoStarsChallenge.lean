import Mathlib

/-!
# What is claimed: large trees with two leafy nodes are graceful

The claim only, for `lake comparator --config two_stars.json`.  Nothing here is proved; the proof is in `TwoStars/`.
-/

open Finset SimpleGraph

/-- A graceful labelling of a graph on `n` vertices: an injective map to `0..n-1`
whose edge differences are pairwise distinct. -/
def IsGraceful {V : Type} [Fintype V] (G : SimpleGraph V) (f : V → ℕ) : Prop :=
  Function.Injective f ∧ (∀ v, f v < Fintype.card V) ∧
  ∀ a b c d, G.Adj a b → G.Adj c d →
    Int.natAbs ((f a : ℤ) - f b) = Int.natAbs ((f c : ℤ) - f d) → s(a, b) = s(c, d)

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- number of leaves at `v` -/
def leaves (v : V) : ℕ := ((G.neighborFinset v).filter fun w => G.degree w = 1).card

/-- number of neighbours of `v` that are not leaves -/
def inner (v : V) : ℕ := G.degree v - leaves G v

end TwoStars

/-- Fix `γ ∈ (0, 1/10]`.  There are `c > 0` and `n₀` such that a tree on `n ≥ n₀` nodes is graceful
when two of its nodes `u`, `v` each carry at least `n^(1-c)` leaves, at least `n^(1-c)` other nodes
carry at least two leaves, every other node has degree at most `n^(1/2-2γ)`, and `u`, `v` each have
at most `n^(1/2-2γ)` neighbours that are not leaves. -/
theorem two_leafy_nodes_graceful :
    ∀ γ : ℝ, 0 < γ → γ ≤ 1 / 10 → ∃ c : ℝ, 0 < c ∧ ∃ n₀ : ℕ,
      ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
        n₀ ≤ Fintype.card V → ∀ u v : V, u ≠ v →
        (Fintype.card V : ℝ) ^ (1 - c) ≤ TwoStars.leaves G u →
        (Fintype.card V : ℝ) ^ (1 - c) ≤ TwoStars.leaves G v →
        (Fintype.card V : ℝ) ^ (1 - c)
          ≤ ((univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ TwoStars.leaves G w).card : ℝ) →
        (∀ w, w ≠ u → w ≠ v → (G.degree w : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ)) →
        (TwoStars.inner G u : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ) →
        (TwoStars.inner G v : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ) →
        ∃ f : V → ℕ, IsGraceful G f :=
  sorry
