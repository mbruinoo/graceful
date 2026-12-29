import ThreeSteps.Cert

/-!
# README §43.7, over words

`theorem_43_7`: for a word `v` in the eleven letters, the tree of `v e` (the cap, the letters of `v`, a last bare
spine node) has a sum labelling — by `GT.exists_isAlpha_iff` an α-labelling, see `ThreeSteps.Graph` — exactly when
it is not a parity word (`kind v = 3`) and not one of the listed exception words (5 trees).
-/

namespace ThreeSteps

open List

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
      unfold settled at this
      rw [Bool.or_eq_true, List.contains_iff_mem] at this
      rcases this with this | this
      · exact absurd this he
      · split at this
        · exact witness_sound this
        · cases this
  · exact absurd h hk

theorem ctx_L (L : Letters) (A : Auto) : (Gen.ctx L A).L = L := rfl

/-- Every word that is neither a parity word nor listed is built. -/
theorem built (v : List Nat) (hv : ∀ l ∈ v, l < 11) (hk : kind abj11 v ≠ 3) (he : v ∉ exceptionWords) :
    HasSum abj11 v := by
  have h := checkBuilt_true
  unfold checkBuilt at h
  have key := built_of _ _ _ _ _ _ _ _ h v
  rw [ctx_L] at key
  exact key hv hk he

theorem exceptions_none (v : List Nat) (he : v ∈ exceptionWords) : ¬ HasSum abj11 v := by
  have h := List.all_eq_true.1 checkNone_true v he
  exact no_hasSum _ _ (by simpa using h)

/-- Parity words have no labelling: the parity walk, read on the sums. -/
theorem parity_none (v : List Nat) (hv : ∀ l ∈ v, l < 11) (hk : kind abj11 v = 3) : ¬ HasSum abj11 v := by
  rintro ⟨s, hs, hsp⟩
  cases s with
  | nil => exact hs.ne rfl
  | cons a s =>
    obtain ⟨ha, hsp⟩ := hsp
    have h0 : letter abj11 0 = [] := rfl
    rw [h0] at ha
    have hbrs : a.brs = [] := by simpa [shape] using ha.eq_nil
    cases s with
    | nil => cases v <;> simp [Spells] at hsp
    | cons b s =>
      obtain ⟨i1, i2, i3, i4⟩ := parity_walk h0 v 0 (b :: s) hk (by omega) hv hsp
      have hsum : sums (a :: b :: s) = (a.x + b.x) :: sums (b :: s) := by simp [sums, nsums, hbrs]
      have howns : owns false (a :: b :: s) = a.x :: owns true (b :: s) := by simp [owns, own, hbrs]
      have howns' : owns true (a :: b :: s) = owns false (b :: s) := by simp [owns, own, hbrs]
      have hsz0 : size false (a :: b :: s) = 1 + size true (b :: s) := by simp [size, howns]; omega
      have hsz1 : size true (a :: b :: s) = size false (b :: s) := by simp [size, howns']
      have hc : oddCol 0 = true := rfl
      rw [hc] at i1 i2 i3
      simp only [Bool.not_true] at i2
      have e1 := hs.edges.sum_nat
      have e2 := hs.col0.sum_nat
      rw [hsum, sum_cons] at e1
      rw [howns, sum_cons] at e2
      have hbx : headX (b :: s) = b.x := rfl
      rw [hbx] at i1
      have key : (range (size false (a :: b :: s) + size true (a :: b :: s) - 1)).sum % 2
          = (range (size false (a :: b :: s))).sum % 2 := by
        rw [← e1, ← e2]; omega
      have hv3 : v.length % 4 = 3 := by simpa using i4
      have hm : size false (a :: b :: s) + size true (a :: b :: s) - 1
          = (size false (a :: b :: s) + 2) + 4 * (v.length / 4) := by omega
      rw [hm, sum_range_mod] at key
      exact sum_range_shift2 _ (by omega) key

/-- **README §43.7**, over words. -/
theorem theorem_43_7 (v : List Nat) (hv : ∀ l ∈ v, l < 11) :
    HasSum abj11 v ↔ kind abj11 v ≠ 3 ∧ v ∉ exceptionWords :=
  ⟨fun h => ⟨fun hk => parity_none v hv hk h, fun he => exceptions_none v he h⟩,
   fun ⟨hk, he⟩ => built v hv hk he⟩

end ThreeSteps

#print axioms ThreeSteps.theorem_43_7
