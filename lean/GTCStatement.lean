import Mathlib.Combinatorics.SimpleGraph.Acyclic
import Mathlib.Data.Fintype.Card

open SimpleGraph

/-- A graceful labelling of a graph on `n` vertices: an injective map to `0..n-1`
whose edge differences are pairwise distinct. -/
def IsGraceful {V : Type} [Fintype V] (G : SimpleGraph V) (f : V → ℕ) : Prop :=
  Function.Injective f ∧ (∀ v, f v < Fintype.card V) ∧
  ∀ a b c d, G.Adj a b → G.Adj c d →
    Int.natAbs ((f a : ℤ) - f b) = Int.natAbs ((f c : ℤ) - f d) → s(a, b) = s(c, d)

/-- The Graceful Tree Conjecture, as a statement (not proved). -/
def GracefulTreeConjecture : Prop :=
  ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → ∃ f : V → ℕ, IsGraceful G f

#check @GracefulTreeConjecture
example (V : Type) (G : SimpleGraph V) (h : G.IsTree) : G.Connected := h.1
