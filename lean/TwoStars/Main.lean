import TwoStars.Final
import GTCStatement

/-!
# Trees with two leafy nodes are graceful

The theorem of `notes/proofs/two_stars_B_31dec.md`, §0, written out with the
project's `_root_.IsGraceful`.  Nothing here but the statement and its proof.
-/

open Finset SimpleGraph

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
  TwoStars.twoStars

#print axioms two_leafy_nodes_graceful
