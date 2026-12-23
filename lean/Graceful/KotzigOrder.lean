import Graceful.Classical.Kotzig

/-!
# Kotzig 1984, Theorem 5: adding edges longest first never gets stuck
Suppose every two labels at distance `l` were already connected.  Then every label is connected to one of
`0, …, l-1`, so `l - 1` more edges connect everything: at most `(n - l) + (l - 1) = n - 1` edges on `n + 1` nodes.
-/

open SimpleGraph Finset

namespace GT

/-- The proof never uses that the graph is a forest. -/
theorem kotzig5_strong (n l : ℕ) (F : SimpleGraph (Fin (n + 1))) (hl : 1 ≤ l) (hn : l ≤ n)
    (hlen : ∀ e ∈ F.edgeSet, l < Nest.edgeLen Fin.val e) (hinj : Set.InjOn (Nest.edgeLen Fin.val) F.edgeSet) :
    ∃ a b : Fin (n + 1), b.1 = a.1 + l ∧ ¬ F.Reachable a b := by
  classical
  by_contra hcon
  push Not at hcon
  let S : Set (Sym2 (Fin (n + 1))) := (fun i : ℕ => s(0, Fin.ofNat (n + 1) i)) '' (Set.Ico 1 l)
  let H := F ⊔ fromEdgeSet S
  have hconn : H.Connected := by
    refine (connected_iff_exists_forall_reachable _).2 ⟨0, ?_⟩
    have : ∀ k (hk : k < n + 1), H.Reachable 0 ⟨k, hk⟩ := by
      intro k
      induction k using Nat.strong_induction_on with
      | _ k ih =>
        intro hk
        by_cases h1 : l ≤ k
        · exact (ih (k - l) (by omega) (by omega)).trans
            ((hcon ⟨k - l, by omega⟩ ⟨k, hk⟩ (by dsimp only; omega)).mono le_sup_left)
        · by_cases h0 : k = 0
          · subst h0; exact Reachable.refl _
          · refine Adj.reachable (Or.inr ?_)
            rw [fromEdgeSet_adj]
            refine ⟨⟨k, ⟨by omega, by omega⟩, ?_⟩, fun e => h0 (by have := congrArg Fin.val e; simpa using this.symm)⟩
            have : Fin.ofNat (n + 1) k = ⟨k, hk⟩ := Fin.ext (Nat.mod_eq_of_lt hk)
            dsimp only; rw [this]
    exact fun v => this v.1 v.2
  have h1 := hconn.card_vert_le_card_edgeSet_add_one
  rw [Nat.card_eq_fintype_card, Fintype.card_fin, Nat.card_coe_set_eq] at h1
  have h2 : H.edgeSet ⊆ F.edgeSet ∪ S := by
    rw [edgeSet_sup, edgeSet_fromEdgeSet]
    exact Set.union_subset_union_right _ Set.sdiff_subset
  have h3 := (Set.ncard_le_ncard h2 (Set.toFinite _)).trans (Set.ncard_union_le _ _)
  have h4 : S.ncard ≤ l - 1 := by
    refine (Set.ncard_image_le (Set.finite_Ico 1 l)).trans ?_
    rw [← coe_Ico, Set.ncard_coe_finset, Nat.card_Ico]
  have h5 : F.edgeSet.ncard ≤ n - l := by
    rw [← hinj.ncard_image, ← Nat.card_Ioc l n, ← Set.ncard_coe_finset]
    refine Set.ncard_le_ncard ?_ (Set.toFinite _)
    rintro _ ⟨e, he, rfl⟩
    refine mem_coe.2 (mem_Ioc.2 ⟨hlen e he, ?_⟩)
    induction e with | _ a b
    have := a.2; have := b.2
    simp only [Nest.edgeLen, Sym2.lift_mk]; omega
  omega

theorem kotzig5 : Classical.Kotzig1984_Theorem5 := fun n l F hl hn _ h1 h2 => kotzig5_strong n l F hl hn h1 h2

end GT

#print axioms GT.kotzig5
#print axioms GT.kotzig5_strong
