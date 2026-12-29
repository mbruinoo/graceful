import Lobster4.Cert

/-!
# README §43.6, over words

`theorem_43_6`: for a word `v` in the eight letters, the tree of `v e` (the cap, the letters of `v`, a last bare
spine node) has a sum labelling — by `GT.exists_isAlpha_iff` an α-labelling, see `Lobster4.Graph` — exactly when
it is not a parity word (`kind v = 3`) and not one of the listed exception words (24 trees).
-/

namespace Lobster4

theorem checkLetters_true : checkLetters () = true := by decide

/-- Whatever the certificates are: if they pass the tests, every word that is neither a parity word nor listed
is built. -/
theorem built_of (C : Ctx) (rows lm lcov sm scov find missed)
    (h : checkWith C rows lm lcov sm scov find missed = true)
    (v : List Nat) (hv : ∀ l ∈ v, l < C.L.length) (hk : kind C.L v ≠ 3) (he : v ∉ exceptionWords) :
    HasSum C.L v := by
  unfold checkWith at h
  simp only [Bool.and_eq_true] at h
  obtain ⟨⟨⟨⟨⟨hA, hC⟩, hlong⟩, hclean⟩, hex⟩, hmiss⟩ := h
  have hS := autoOK_sound hA
  rcases long_sound hC hS hlong v hv with h | h | h
  · exact h
  · have key := explore_sound hC hS hclean _ _ _ [] _ 0 1 (init_valid hC hS) rfl rfl hex v hv
      (by simpa using h)
    simp only [List.nil_append] at key
    rcases key with key | key | key
    · exact key
    · exact absurd key hk
    · have := (List.all_eq_true.1 hmiss) v key
      rw [Bool.or_eq_true, List.contains_iff_mem] at this
      rcases this with this | this
      · exact absurd this he
      · obtain ⟨e, -, h⟩ := List.any_eq_true.1 this
        rw [Bool.and_eq_true] at h
        exact witness_sound h.2
  · exact absurd h hk

theorem ctx_L (L : Letters) (A : Auto) : (Gen.ctx L A).L = L := rfl

/-- Every word that is neither a parity word nor listed is built. -/
theorem built (v : List Nat) (hv : ∀ l ∈ v, l < 8) (hk : kind abc8 v ≠ 3) (he : v ∉ exceptionWords) :
    HasSum abc8 v := by
  have h := checkBuilt_true
  unfold checkBuilt at h
  have key := built_of _ _ _ _ _ _ _ _ h v
  rw [ctx_L] at key
  exact key hv hk he

theorem parity_none (v : List Nat) (hv : ∀ l ∈ v, l < 8) (hk : kind abc8 v = 3) : ¬ HasSum abc8 v := by
  have h := checkLetters_true
  simp only [checkLetters, Bool.and_eq_true, beq_iff_eq] at h
  exact parity_not_hasSum h.1 h.2 v hv hk

theorem exceptions_none (v : List Nat) (he : v ∈ exceptionWords) : ¬ HasSum abc8 v := by
  have h := List.all_eq_true.1 checkNone_true v he
  exact no_hasSum _ _ (by simpa using h)

/-- **README §43.6**, over words. -/
theorem theorem_43_6 (v : List Nat) (hv : ∀ l ∈ v, l < 8) :
    HasSum abc8 v ↔ kind abc8 v ≠ 3 ∧ v ∉ exceptionWords :=
  ⟨fun h => ⟨fun hk => parity_none v hv hk h, fun he => exceptions_none v he h⟩,
   fun ⟨hk, he⟩ => built v hv hk he⟩

end Lobster4

#print axioms Lobster4.built
#print axioms Lobster4.parity_none
#print axioms Lobster4.theorem_43_6
