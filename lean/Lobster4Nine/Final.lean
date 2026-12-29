import Lobster4.Final
import Lobster4Nine.Theorem
import Lobster4Nine.ExceptionIsos

/-!
# The letters `0123abcde`, with no word in the statement

`theorem_nine_trees`: a tree of the class `InClass abc9` has an α-labelling exactly when it does not have the parity
property and is not isomorphic to one of 30 listed trees.  `question_6_2_nine`: from 16 nodes on, exactly when it does
not have the parity property.  Everything generic (`InClass`, `ParityProperty`, `class_theorem`, …) is that of
`Lobster4`.
-/

namespace Lobster4.Nine

open List SimpleGraph Lobster4

theorem closed_abc9 : Closed abc9 := ⟨rfl, by decide, by decide⟩

theorem graph_words (v : List Nat) (hv : ∀ l ∈ v, l < 9) :
    (∃ f, GT.IsAlpha (tree abc9 v) f) ↔ kind abc9 v ≠ 3 ∧ v ∉ exceptionWords :=
  (alpha_iff_hasSum abc9 (by decide) v hv).trans (theorem_43_6_nine v hv)

/-- The first word of each line of `exceptionTrees`: the 30 trees. -/
def exceptionReps : List (List Nat) := exceptionTrees.filterMap fun g => g.head?.map ofString

/-- Every exception word has a certificate onto one of the 30. -/
def allIsosCheck : Bool :=
  exceptionWords.all fun v => exceptionIsos.any fun e =>
    v == ofString e.1 && exceptionReps.contains (ofString e.2.1) && isoCheck abc9 (ofString e.1) (ofString e.2.1) e.2.2

theorem allIsos_true : allIsosCheck = true := by native_decide

theorem exception_iso {v : List Nat} (h : v ∈ exceptionWords) :
    ∃ r ∈ exceptionReps, Nonempty (tree abc9 v ≃g tree abc9 r) := by
  have := all_eq_true.1 allIsos_true v h
  obtain ⟨e, -, he⟩ := any_eq_true.1 this
  simp only [Bool.and_eq_true, beq_iff_eq, List.contains_iff_mem] at he
  obtain ⟨⟨rfl, h2⟩, h3⟩ := he
  exact ⟨_, h2, isoCheck_sound h3⟩

theorem reps_facts : (∀ r ∈ exceptionReps, r ∈ exceptionWords ∧ 8 ≤ order abc9 r ∧ order abc9 r ≤ 15) ∧
    exceptionReps.length = 30 := by native_decide

theorem words_not_parity : ∀ v ∈ exceptionWords, kind abc9 v ≠ 3 ∧ ∀ l ∈ v, l < 9 := by native_decide

theorem reps_invariants : (exceptionReps.map fun r => invariant (tree abc9 r)).Nodup := by native_decide

/-- No two of the 30 are isomorphic. -/
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abc9 r ≃g tree abc9 r') := by
  have := pairwise_map.1 (nodup_iff_pairwise_ne.1 reps_invariants)
  exact this.imp fun h => ⟨fun e => h (invariant_iso e)⟩

section
variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

/-- A tree of the class has an α-labelling exactly when it does not have the parity property and is not isomorphic
to one of the 30 listed trees. -/
theorem theorem_nine_trees (h : InClass abc9 G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abc9 r) :=
  class_theorem closed_abc9 (by decide) exceptionWords exceptionReps theorem_43_6_nine (fun _ => exception_iso)
    (fun r hr => ⟨(reps_facts.1 r hr).1, (words_not_parity r (reps_facts.1 r hr).1).2⟩) h

/-- **Question 6.2, part 1, of Brinkmann et al., for this class:** from 16 nodes on the parity property is the only
obstacle. -/
theorem question_6_2_nine (h : InClass abc9 G) (h16 : 16 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G := by
  rw [theorem_nine_trees h, and_iff_left_iff_imp]
  intro _ r hr
  refine ⟨fun e => ?_⟩
  have := Fintype.card_congr e.toEquiv
  rw [Fintype.card_fin] at this
  have := (reps_facts.1 r hr).2.2
  omega

end

end Lobster4.Nine

#print axioms Lobster4.Nine.theorem_43_6_nine
#print axioms Lobster4.Nine.theorem_nine_trees
#print axioms Lobster4.Nine.question_6_2_nine
#print axioms Lobster4.Nine.reps_different
