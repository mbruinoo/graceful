/- Second statement of the theorem, written by the acting helm from Definition 2.2 and Conjecture 6.3 of Erickson and
others (arXiv 2211.10044) without using the writer's definitions, and derived from the proof in `Small.lean`.
Run after `lake build Cordial`:  lake env lean Cordial/SecondStatement.lean -/
import Mathlib
import Cordial.Small
open Finset
/- No helper definition of theirs is used in the statement.
   Labels and edge sums are counted with Set.ncard. -/
def Even1 {A : Type} (c : A → ℕ) : Prop := ∀ x y, c x ≤ c y + 1
def Cord (A : Type) [AddCommGroup A] {n : ℕ} (G : SimpleGraph (Fin n)) : Prop :=
  ∃ f : Fin n → A, Even1 (fun a => {v | f v = a}.ncard) ∧
    Even1 (fun a => {e | e ∈ G.edgeSet ∧ ∃ u v, e = s(u,v) ∧ f u + f v = a}.ncard)
theorem finitely_many_exceptions (A : Type) [AddCommGroup A] [Finite A] :
    {n : ℕ | ∃ G : SimpleGraph (Fin n), G.IsTree ∧ ¬ Cord A G}.Finite := by
  classical
  have := Fintype.ofFinite A
  obtain ⟨N, h⟩ := Cordial.conjecture_6_3 A
  refine (Set.finite_lt_nat N).subset ?_
  rintro n ⟨G, hG, bad⟩
  by_contra hn
  obtain ⟨f, hf⟩ := h n (by simpa using hn) G hG
  apply bad
  refine ⟨f, fun x y => ?_, fun x y => ?_⟩
  · have := (hf x y).1
    simpa [Set.ncard_eq_toFinset_card'] using this
  · have key : ∀ a : A, {e | e ∈ G.edgeSet ∧ ∃ u v, e = s(u,v) ∧ f u + f v = a}.ncard
        = (G.edgeFinset.filter fun e => Cordial.edgeSum f e = a).card := by
      intro a
      rw [← Set.ncard_coe_finset]
      congr 1
      ext e
      induction e using Sym2.ind with | _ p q =>
      simp only [Set.mem_setOf_eq, coe_filter, SimpleGraph.mem_edgeFinset, Cordial.edgeSum_mk]
      refine and_congr_right fun _ => ⟨?_, fun h => ⟨p, q, rfl, h⟩⟩
      rintro ⟨u, v, e, h⟩
      rcases Sym2.eq_iff.1 e with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · exact h
      · rw [add_comm]; exact h
    show Set.ncard _ ≤ Set.ncard _ + 1
    rw [key, key]; exact (hf x y).2
#print axioms Cordial.conjecture_6_3
#print axioms Cordial.all_large_trees_cordial
#print axioms finitely_many_exceptions
