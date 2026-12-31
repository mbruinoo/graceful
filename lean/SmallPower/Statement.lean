import Mathlib
import Nearly.Order

/-!
# Every tree: every length right up to an arbitrarily small power of n — the statements

`notes/proofs/small_power_B_31dec.md`, Theorem 1.

**Main theorem, proved** (`SmallPower.small_power` in `Main.lean`): `SmallPowerEps`, and the stronger
`SmallPowerLayers` (`small_power_layers`): for every `D` the error is at most `n^(1/D)` times a power of `log n`,
with constants depending on `D` in any way.

**Not proved in Lean:** `SmallPowerStatement`, the page's explicit form (one constant `K` for all `D`, and the
exponent `expo D`).  The constants of the Lean proof are larger than the page's, so it does not follow.
-/

open SimpleGraph Finset

namespace SmallPower

/-- `log₂ n`. -/
noncomputable def lam (n : ℕ) : ℝ := Real.logb 2 n

/-- The exponent of the logarithm. -/
def expo (D : ℕ) : ℕ := (2 * D + 2) * (2 ^ (D + 2) + 1)

/-- Every tree: the `k`-th shortest edge has length within `n^(1/D)` times a power of `log n` of `k`. -/
def SmallPowerLayers : Prop :=
  ∀ D : ℕ, 1 ≤ D → ∃ C E : ℕ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∃ f : V ≃ Fin (Fintype.card V),
      let l := (G.edgeSet.toFinite.toFinset.val.map (Nearly.len f)).sort (· ≤ ·)
      ∀ (i : ℕ) (hi : i < l.length),
        |(l[i] : ℝ) - (i + 1)| ≤
          (Fintype.card V : ℝ) ^ ((1 : ℝ) / D) * (C * (Nat.clog 2 (Fintype.card V) : ℝ) ^ E)

/-- Every tree: every length right up to an arbitrarily small power of `n`. -/
def SmallPowerEps : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∃ f : V ≃ Fin (Fintype.card V),
      let l := (G.edgeSet.toFinite.toFinset.val.map (Nearly.len f)).sort (· ≤ ·)
      ∀ (i : ℕ) (hi : i < l.length), |(l[i] : ℝ) - (i + 1)| ≤ K * (Fintype.card V : ℝ) ^ ε

/-- Theorem 1 of the page, with its explicit constants.  Stated only. -/
def SmallPowerStatement : Prop :=
  ∃ K : ℝ, 0 < K ∧ ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∀ D : ℕ, 1 ≤ D → ∃ f : V ≃ Fin (Fintype.card V),
      let l := (G.edgeSet.toFinite.toFinset.val.map (Nearly.len f)).sort (· ≤ ·)
      ∀ (i : ℕ) (hi : i < l.length),
        |(l[i] : ℝ) - (i + 1)| ≤
          (Fintype.card V : ℝ) ^ ((1 : ℝ) / D) * (K * D * lam (Fintype.card V)) ^ expo D

end SmallPower
