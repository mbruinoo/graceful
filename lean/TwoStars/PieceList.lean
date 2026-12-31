import TwoStars.Pieces

/-!
# §4: the list of pieces, with the order and the counts
-/

open Finset SimpleGraph

namespace TwoStars

namespace Cut

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {R : Rooted V} {A Xl : Finset V} (K : Cut G R A Xl)

/-- the piece holds a node of even degree -/
def evenP (t : V) : Prop := ∃ z ∈ R.piece K.S' t, Even (G.degree z)

/-- the pieces, those with a node of even degree at the end -/
noncomputable def order : List V := by
  classical
  exact (R.tops K.S').toList.filter (fun t => decide (¬ K.evenP t))
    ++ (R.tops K.S').toList.filter (fun t => decide (K.evenP t))

theorem order_perm : K.order.Perm (R.tops K.S').toList := by
  classical
  unfold order
  have := List.filter_append_perm (fun t => decide (¬ K.evenP t)) (R.tops K.S').toList
  simpa only [decide_not, Bool.not_not] using this

theorem order_nodup : K.order.Nodup := K.order_perm.nodup_iff.2 (nodup_toList _)

theorem mem_order {t : V} : t ∈ K.order ↔ t ∈ R.tops K.S' := K.order_perm.mem_iff.trans mem_toList

theorem order_length : K.order.length = (R.tops K.S').card := by
  rw [K.order_perm.length_eq, length_toList]

/-- if some piece has a node of even degree, the last piece has one -/
theorem last_even (h : ∃ t ∈ K.order, K.evenP t) (ne : K.order ≠ []) : K.evenP (K.order.getLast ne) := by
  classical
  have e : (R.tops K.S').toList.filter (fun t => decide (K.evenP t)) ≠ [] := by
    obtain ⟨t, tm, et⟩ := h
    refine List.ne_nil_of_mem (a := t) (List.mem_filter.2 ⟨?_, by simpa using et⟩)
    exact mem_toList.2 (K.mem_order.1 tm)
  have : K.order.getLast ne = ((R.tops K.S').toList.filter (fun t => decide (K.evenP t))).getLast e := by
    unfold order
    exact List.getLast_append_of_right_ne_nil _ _ e
  rw [this]
  have := (List.mem_filter.1 (List.getLast_mem e)).2
  simpa using this

/-- pieces do not overlap, so their sizes add up to at most the number of nodes -/
theorem sum_size : ∑ t ∈ R.tops K.S', (R.piece K.S' t).card ≤ Fintype.card V := by
  rw [← card_biUnion (R.piece_disjoint K.S')]
  exact card_le_univ _

/-- **the number of pieces**: each hangs at a node of `S`, by a neighbour that is not a removed leaf -/
theorem card_tops (Δ : ℕ) (hΔ : ∀ s ∈ R.closure A, ((G.neighborFinset s).filter (· ∉ Xl)).card ≤ Δ) :
    (R.tops K.S').card ≤ (R.closure A).card * Δ := by
  have sub : R.tops K.S' ⊆ (R.closure A).biUnion fun s => (G.neighborFinset s).filter (· ∉ Xl) := by
    intro t ht
    obtain ⟨tS, tX, tr, pS⟩ := K.top_par ht
    refine mem_biUnion.2 ⟨R.par t, pS, mem_filter.2 ⟨(mem_neighborFinset ..).2 ?_, tX⟩⟩
    exact (K.adj _ _).2 (Or.inr ⟨tr, rfl⟩)
  refine (card_le_card sub).trans (card_biUnion_le.trans ?_)
  refine (sum_le_card_nsmul _ _ Δ hΔ).trans (by rw [smul_eq_mul])

/-- the pieces that touch one of the nodes `E` -/
theorem card_special (E : Finset V) (EA : E ⊆ R.closure A) (Δ : ℕ)
    (hΔ : ∀ s ∈ E, ((G.neighborFinset s).filter (· ∉ Xl)).card ≤ Δ) (T : Finset V) (TT : T ⊆ R.tops K.S')
    (touch : ∀ t ∈ T, ∃ z ∈ R.piece K.S' t, ∃ s ∈ E, G.Adj z s) : T.card ≤ E.card * Δ := by
  classical
  -- the neighbour of `s` through which the piece is reached
  have key : ∀ t ∈ T, ∃ s ∈ E, ∃ z ∈ R.piece K.S' t, z ∈ (G.neighborFinset s).filter (· ∉ Xl) := by
    intro t ht
    obtain ⟨z, zP, s, sE, a⟩ := touch t ht
    refine ⟨s, sE, z, zP, mem_filter.2 ⟨(mem_neighborFinset ..).2 a.symm, fun c => ?_⟩⟩
    exact K.not_mem_of_piece zP (mem_union_right _ c)
  choose s sE z zP zn using key
  set f : {t // t ∈ T} → V := fun t => z t.1 t.2 with hf
  have inj : Function.Injective f := by
    rintro ⟨t, ht⟩ ⟨t', ht'⟩ e
    by_contra ne
    have d := R.piece_disjoint K.S' (mem_coe.2 (TT ht)) (mem_coe.2 (TT ht')) (fun c => ne (Subtype.ext c))
    have h1 := zP t ht
    have h2 := zP t' ht'
    simp only [hf] at e
    rw [← e] at h2
    exact disjoint_left.1 d h1 h2
  have : (univ.image f) ⊆ E.biUnion fun s => (G.neighborFinset s).filter (· ∉ Xl) := by
    intro y hy
    obtain ⟨⟨t, ht⟩, _, rfl⟩ := mem_image.1 hy
    exact mem_biUnion.2 ⟨s t ht, sE t ht, zn t ht⟩
  have := (card_le_card this).trans (card_biUnion_le.trans (sum_le_card_nsmul _ _ Δ hΔ))
  rw [card_image_of_injective _ inj, card_univ, Fintype.card_coe, smul_eq_mul] at this
  exact this

end Cut

end TwoStars
