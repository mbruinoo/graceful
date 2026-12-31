import Mathlib

/-!
# What is claimed: every tree is graceful up to an error below every power of `n`

The claim only, for `lake comparator --config small_power.json`.  Nothing here is proved; the proof is in `SmallPower/`.
-/

open SimpleGraph Finset

namespace Nearly

/-- The length of an edge when the nodes are numbered by `f`: the distance between the numbers at its two ends. -/
def len {V : Type} {n : ℕ} (f : V → Fin n) : Sym2 V → ℕ :=
  Sym2.lift ⟨fun u v => Nat.dist (f u) (f v), fun _ _ => Nat.dist_comm _ _⟩

end Nearly

namespace SmallPower

/-- For every `ε > 0` there is a `K` such that the nodes of every tree with `n ≥ 2` nodes can be numbered `0, …, n - 1`,
each number used once, so that in the list `l` of all edge lengths, shortest first, the `k`-th one (`k = i + 1`) is
within `K · n ^ ε` of `k`. -/
def SmallPowerEps : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∃ f : V ≃ Fin (Fintype.card V),
      let l := (G.edgeSet.toFinite.toFinset.val.map (Nearly.len f)).sort (· ≤ ·)
      ∀ (i : ℕ) (hi : i < l.length), |(l[i] : ℝ) - (i + 1)| ≤ K * (Fintype.card V : ℝ) ^ ε

theorem small_power : SmallPowerEps :=
  sorry

end SmallPower
