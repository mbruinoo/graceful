import Nearly.Dfs
open SimpleGraph Finset
-- second reader's own statement: for every length t, the number of edges of length at most t lies in [t - w, t]
def LenLe {V : Type} [Fintype V] {n : ℕ} (G : SimpleGraph V) (f : V → Fin n) (t : ℕ) : Set (Sym2 V) :=
  {d | d ∈ G.edgeSet ∧ ∃ u v, d = s(u, v) ∧ (f u : ℕ) ≤ (f v : ℕ) + t ∧ (f v : ℕ) ≤ (f u : ℕ) + t}
theorem mine {V : Type} [Fintype V] (G : SimpleGraph V) (hG : G.IsTree) (D : ℕ) (hD : 3 ≤ D)
    (deg : ∀ v, (G.neighborSet v).ncard ≤ D) :
    ∃ f : V ≃ Fin (Fintype.card V), ∀ t, t + 2 ≤ Fintype.card V →
      (LenLe G f t).ncard ≤ t ∧ t + 1 ≤ (LenLe G f (t + ((D - 2) * Nat.log 2 (Fintype.card V) + (D - 1)))).ncard := by
  classical
  obtain ⟨f, hf⟩ := Nearly.nearly_graceful G hG D hD (fun v => by
    have := deg v
    rwa [Set.ncard_eq_toFinset_card', ← SimpleGraph.neighborFinset_def, SimpleGraph.card_neighborFinset_eq_degree] at this)
  have key : ∀ t, (LenLe G f t).ncard = (G.edgeFinset.filter fun d => Nearly.len f d ≤ t).card := by
    intro t
    rw [← Set.ncard_coe_finset]
    congr 1
    ext d
    induction d using Sym2.ind with
    | _ u v =>
      simp only [LenLe, Set.mem_setOf_eq, coe_filter, mem_edgeFinset, Nearly.len_mk, Nat.dist]
      constructor
      · rintro ⟨h, a, b, e, h1, h2⟩
        refine ⟨h, ?_⟩
        rcases Sym2.eq_iff.1 e with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> omega
      · rintro ⟨h, h1⟩
        exact ⟨h, u, v, rfl, by omega, by omega⟩
  refine ⟨f, fun t ht => ?_⟩
  have := hf (t + 1) (by omega) (by omega)
  rw [key, key]
  simp only [Nat.add_sub_cancel] at this
  exact ⟨this.1, by have h := this.2; rwa [min_eq_left (by omega)] at h⟩
#print axioms mine
#print axioms Nearly.nearly_graceful
