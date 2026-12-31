import Mathlib
import Nearly.Order

/-!
# Every tree: every length right up to an arbitrarily small power of n — the statement

`notes/proofs/small_power_B_31dec.md`, Theorem 1.  **Only stated here** (`def … : Prop`); not proved yet.
-/

open SimpleGraph Finset

namespace SmallPower

/-- `log₂ n`. -/
noncomputable def lam (n : ℕ) : ℝ := Real.logb 2 n

/-- The exponent of the logarithm. -/
def expo (D : ℕ) : ℕ := (2 * D + 2) * (2 ^ (D + 2) + 1)

/-- Theorem 1 of the page. -/
def SmallPowerStatement : Prop :=
  ∃ K : ℝ, 0 < K ∧ ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∀ D : ℕ, 1 ≤ D → ∃ f : V ≃ Fin (Fintype.card V),
      let l := (G.edgeSet.toFinite.toFinset.val.map (Nearly.len f)).sort (· ≤ ·)
      ∀ (i : ℕ) (hi : i < l.length),
        |(l[i] : ℝ) - (i + 1)| ≤
          (Fintype.card V : ℝ) ^ ((1 : ℝ) / D) * (K * D * lam (Fintype.card V)) ^ expo D

end SmallPower
