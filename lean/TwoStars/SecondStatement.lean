import TwoStars.Main

/-
Written by the acting helm (31 Dec 2026) from the page `notes/proofs/two_stars_B_31dec.md`, section 0, with sets and
`Set.ncard`, to check that `two_leafy_nodes_graceful` says what the page says. Leaves are nodes with one neighbour.
-/
open SimpleGraph
/-- the statement once more, by an independent hand: sets and `Set.ncard`, `n - 1` different edge lengths. -/
theorem TwoStars.second_statement (γ : ℝ) (h0 : 0 < γ) (h1 : γ ≤ 1 / 10) : ∃ c : ℝ, 0 < c ∧ ∃ n₀ : ℕ,
    ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → n₀ ≤ Nat.card V → ∀ u v : V, u ≠ v →
    (Nat.card V : ℝ) ^ (1 - c) ≤ {w | T.Adj u w ∧ (T.neighborSet w).ncard = 1}.ncard →
    (Nat.card V : ℝ) ^ (1 - c) ≤ {w | T.Adj v w ∧ (T.neighborSet w).ncard = 1}.ncard →
    (Nat.card V : ℝ) ^ (1 - c) ≤ {x | x ≠ u ∧ x ≠ v ∧ 2 ≤ {w | T.Adj x w ∧ (T.neighborSet w).ncard = 1}.ncard}.ncard →
    (∀ x, x ≠ u → x ≠ v → ((T.neighborSet x).ncard : ℝ) ≤ (Nat.card V : ℝ) ^ (1 / 2 - 2 * γ)) →
    ({w | T.Adj u w ∧ (T.neighborSet w).ncard ≠ 1}.ncard : ℝ) ≤ (Nat.card V : ℝ) ^ (1 / 2 - 2 * γ) →
    ({w | T.Adj v w ∧ (T.neighborSet w).ncard ≠ 1}.ncard : ℝ) ≤ (Nat.card V : ℝ) ^ (1 / 2 - 2 * γ) →
    ∃ f : V → ℕ, Function.Injective f ∧ (∀ x, f x < Nat.card V) ∧
      ∀ a b c d, T.Adj a b → T.Adj c d → Nat.dist (f a) (f b) = Nat.dist (f c) (f d) → s(a, b) = s(c, d) := by
  classical
  obtain ⟨c, hc, n₀, H⟩ := two_leafy_nodes_graceful γ h0 h1
  refine ⟨c, hc, n₀, ?_⟩
  intro V _ T hT hn u v huv hu hv hm hd hiu hiv
  have hdeg : ∀ w, (T.neighborSet w).ncard = T.degree w := fun w => by
    rw [Set.ncard_eq_toFinset_card', ← SimpleGraph.neighborFinset_def, SimpleGraph.card_neighborFinset_eq_degree]
  have hl : ∀ x, {w | T.Adj x w ∧ (T.neighborSet w).ncard = 1}.ncard = TwoStars.leaves T x := fun x => by
    rw [TwoStars.leaves, Set.ncard_eq_toFinset_card']; congr 1; ext w; simp [hdeg]
  have hi : ∀ x, {w | T.Adj x w ∧ (T.neighborSet w).ncard ≠ 1}.ncard = TwoStars.inner T x := fun x => by
    have h2 : {w | T.Adj x w ∧ (T.neighborSet w).ncard ≠ 1}.ncard
        = ((T.neighborFinset x).filter fun w => ¬ T.degree w = 1).card := by
      rw [Set.ncard_eq_toFinset_card']; congr 1; ext w; simp [hdeg]
    have h3 := Finset.card_filter_add_card_filter_not (s := T.neighborFinset x) (fun w => T.degree w = 1)
    rw [h2, TwoStars.inner, TwoStars.leaves, ← SimpleGraph.card_neighborFinset_eq_degree]; omega
  have hset : {x | x ≠ u ∧ x ≠ v ∧ 2 ≤ {w | T.Adj x w ∧ (T.neighborSet w).ncard = 1}.ncard}.ncard
      = (Finset.univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ TwoStars.leaves T w).card := by
    rw [← Set.ncard_coe_finset]; congr 1; ext x
    rw [Set.mem_ofPred_eq, hl x]; simp
  rw [Nat.card_eq_fintype_card] at hn hu hv hm hiu hiv
  rw [hl] at hu hv
  rw [hi] at hiu hiv
  rw [hset] at hm
  have hd' : ∀ w, w ≠ u → w ≠ v → (T.degree w : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ) := by
    intro w h1 h2
    have := hd w h1 h2
    rwa [hdeg, Nat.card_eq_fintype_card] at this
  obtain ⟨f, h1, h2, h3⟩ := H V T hT hn u v huv hu hv hm hd' hiu hiv
  rw [Nat.card_eq_fintype_card]
  refine ⟨f, h1, h2, fun a b c d hab hcd h => h3 a b c d hab hcd ?_⟩
  simp only [Nat.dist] at h; omega
#print axioms TwoStars.second_statement
