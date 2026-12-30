import Mathlib

/-!
# What is claimed about large trees: A-cordial and k-gracious

The claims only, for `lake comparator --config cordial.json`.  Nothing here is proved; the proofs are in `Cordial/`.
-/

open SimpleGraph Finset

namespace Cordial

/-- The sum of the two labels of an edge. -/
def edgeSum {V A : Type} [AddCommMonoid A] (f : V → A) : Sym2 V → A :=
  Sym2.lift ⟨fun a b => f a + f b, fun _ _ => add_comm _ _⟩

/-- `A`-cordial: any two elements of `A` are used equally often, within 1, on the nodes, and also as the sums on the
edges. -/
def IsCordial (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] {V : Type} [Fintype V] (G : SimpleGraph V)
    [Fintype G.edgeSet] : Prop :=
  ∃ f : V → A, ∀ x y : A,
    (univ.filter fun v => f v = x).card ≤ (univ.filter fun v => f v = y).card + 1 ∧
    (G.edgeFinset.filter fun e => edgeSum f e = x).card ≤ (G.edgeFinset.filter fun e => edgeSum f e = y).card + 1

/-- `k`-gracious: two colours `c` with every edge between them, a number mod `k` on each node, such that the numbers
are `0, …, m` reduced mod `k` and the differences (`true` end minus `false` end) are `1, …, m` reduced mod `k`. -/
def IsGracious (k : ℕ) {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  ∃ (c : V → Bool) (f : V → ZMod k), (∀ a b, G.Adj a b → c a ≠ c b) ∧
    univ.val.map f = (Multiset.range (Fintype.card V)).map (fun i : ℕ => (i : ZMod k)) ∧
    ((univ ×ˢ univ).filter fun p : V × V => G.Adj p.1 p.2 ∧ c p.1 = true).val.map (fun p => f p.1 - f p.2)
      = (Multiset.range (Fintype.card V - 1)).map (fun i : ℕ => ((i + 1 : ℕ) : ZMod k))

theorem conjecture_6_3 (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] :
    ∃ N, ∀ n ≥ N, ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.IsTree → IsCordial A G := sorry

theorem all_large_trees_gracious (k : ℕ) (hk : 1 ≤ k) :
    ∃ N, ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      N ≤ Fintype.card V → IsGracious k G := sorry

end Cordial
