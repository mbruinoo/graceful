import TwoStars.Initial

/-!
# The finitely many `y` at which two elements of a term meet
-/

open Finset

namespace TwoStars

open Env State

variable (M : ℤ)

/-- `V`: the values to avoid; `cs`: the numbers the edges go to -/
def Bad (V cs : Finset ℤ) : Finset ℤ :=
  V ∪ cs.biUnion (fun c => {c / 2, (M + c) / 2} ∪ V.image (fun v => c + v) ∪ V.image (fun v => c - v))
    ∪ cs.biUnion (fun c => cs.biUnion fun c' => {(c + c') / 2, (M + c + c') / 2, (c + c' - M) / 2})

theorem card_Bad (V cs : Finset ℤ) :
    (Bad M V cs).card ≤ V.card + cs.card * (2 + 2 * V.card) + cs.card * cs.card * 3 := by
  unfold Bad
  refine (card_union_le _ _).trans (Nat.add_le_add ((card_union_le _ _).trans (Nat.add_le_add_left ?_ _)) ?_)
  · refine card_biUnion_le.trans ?_
    refine (sum_le_card_nsmul _ _ (2 + 2 * V.card) fun c _ => ?_).trans (by rw [smul_eq_mul])
    have h1 := card_union_le ({c / 2, (M + c) / 2} ∪ V.image (fun v => c + v)) (V.image (fun v => c - v))
    have h2 := card_union_le ({c / 2, (M + c) / 2} : Finset ℤ) (V.image (fun v => c + v))
    have h3 : ({c / 2, (M + c) / 2} : Finset ℤ).card ≤ 2 := card_le_two
    have h4 := card_image_le (s := V) (f := fun v => c + v)
    have h5 := card_image_le (s := V) (f := fun v => c - v)
    omega
  · refine card_biUnion_le.trans ?_
    refine (sum_le_card_nsmul _ _ (cs.card * 3) fun c _ => ?_).trans (le_of_eq (by rw [smul_eq_mul, Nat.mul_assoc]))
    refine card_biUnion_le.trans ?_
    refine (sum_le_card_nsmul _ _ 3 fun c' _ => ?_).trans (by rw [smul_eq_mul])
    exact card_le_three

theorem not_Bad {V cs : Finset ℤ} {y : ℤ} (h : y ∉ Bad M V cs) (cX : ∀ c ∈ cs, 0 < c ∧ c < M)
    (y0 : 0 < y) (yM : y < M) :
    y ∉ V ∧ (∀ c ∈ cs, |y - c| ∉ V ∧ y ≠ |y - c| ∧ y + |y - c| ≠ M)
      ∧ ∀ c ∈ cs, ∀ c' ∈ cs, c ≠ c' → |y - c| ≠ |y - c'| ∧ |y - c| + |y - c'| ≠ M := by
  unfold Bad at h
  rw [mem_union, mem_union, not_or, not_or] at h
  obtain ⟨⟨hV, h1⟩, h2⟩ := h
  have one : ∀ c ∈ cs, y ≠ c / 2 ∧ y ≠ (M + c) / 2 ∧ (∀ v ∈ V, y ≠ c + v ∧ y ≠ c - v) := by
    intro c hc
    have : y ∉ ({c / 2, (M + c) / 2} ∪ V.image (fun v => c + v) ∪ V.image (fun v => c - v) : Finset ℤ) :=
      fun q => h1 (mem_biUnion.2 ⟨c, hc, q⟩)
    rw [mem_union, mem_union, not_or, not_or, mem_insert, mem_singleton, not_or] at this
    obtain ⟨⟨⟨a, b⟩, d⟩, e⟩ := this
    exact ⟨a, b, fun v hv => ⟨fun q => d (mem_image.2 ⟨v, hv, q.symm⟩), fun q => e (mem_image.2 ⟨v, hv, q.symm⟩)⟩⟩
  have two : ∀ c ∈ cs, ∀ c' ∈ cs, y ≠ (c + c') / 2 ∧ y ≠ (M + c + c') / 2 ∧ y ≠ (c + c' - M) / 2 := by
    intro c hc c' hc'
    have : y ∉ ({(c + c') / 2, (M + c + c') / 2, (c + c' - M) / 2} : Finset ℤ) :=
      fun q => h2 (mem_biUnion.2 ⟨c, hc, mem_biUnion.2 ⟨c', hc', q⟩⟩)
    simpa only [mem_insert, mem_singleton, not_or] using this
  refine ⟨hV, fun c hc => ⟨fun q => ?_, ?_⟩, fun c hc c' hc' ne => ?_⟩
  · obtain ⟨_, _, a⟩ := one c hc
    have := a _ q
    rcases abs_cases (y - c) with ⟨e, _⟩ | ⟨e, _⟩ <;> rw [e] at this <;> omega
  · obtain ⟨a, b, _⟩ := one c hc
    have := cX c hc
    rcases abs_cases (y - c) with ⟨e, _⟩ | ⟨e, _⟩ <;> rw [e] <;> omega
  · have := two c hc c' hc'
    have := cX c hc
    have := cX c' hc'
    rcases abs_cases (y - c) with ⟨e, _⟩ | ⟨e, _⟩ <;> rcases abs_cases (y - c') with ⟨e', _⟩ | ⟨e', _⟩ <;>
      rw [e, e'] <;> omega

end TwoStars
