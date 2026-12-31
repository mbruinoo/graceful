import TwoStars.Base
import TwoStars.Graceful

/-!
# Trees with two leafy nodes are graceful — the statement

`notes/proofs/two_stars_B_31dec.md`, the theorem of §0.  **Stated only**; see `PLAN.md`.
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- number of leaves at `v` -/
def leaves (v : V) : ℕ := ((G.neighborFinset v).filter fun w => G.degree w = 1).card

/-- number of neighbours of `v` that are not leaves -/
def inner (v : V) : ℕ := G.degree v - leaves G v

def TwoStarsStatement : Prop :=
  ∀ γ : ℝ, 0 < γ → γ ≤ 1 / 10 → ∃ c : ℝ, 0 < c ∧ ∃ n₀ : ℕ,
    ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      n₀ ≤ Fintype.card V → ∀ u v : V, u ≠ v →
      (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G u → (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G v →
      (Fintype.card V : ℝ) ^ (1 - c) ≤ ((univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w).card : ℝ) →
      (∀ w, w ≠ u → w ≠ v → (G.degree w : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ)) →
      (inner G u : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ) →
      (inner G v : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ) →
      ∃ f : V → ℕ, IsGraceful G f

end TwoStars
