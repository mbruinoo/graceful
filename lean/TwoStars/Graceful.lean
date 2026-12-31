import TwoStars.Base

/-!
# Graceful labellings

A verbatim copy of `IsGraceful` from `GTCStatement.lean`, inside the namespace.  (Importing that file from deep inside
this library makes `lake` replay its import warnings once per import path, which runs out of memory.  `Main.lean`
imports it once and checks that the two definitions agree.)
-/

namespace TwoStars

open SimpleGraph

def IsGraceful {V : Type} [Fintype V] (G : SimpleGraph V) (f : V → ℕ) : Prop :=
  Function.Injective f ∧ (∀ v, f v < Fintype.card V) ∧
  ∀ a b c d, G.Adj a b → G.Adj c d →
    Int.natAbs ((f a : ℤ) - f b) = Int.natAbs ((f c : ℤ) - f d) → s(a, b) = s(c, d)

end TwoStars
