import Nearly.Every
open SimpleGraph

/-- The lengths of all edges, shortest first. -/
noncomputable def sortedLengths {V : Type} [Fintype V] (G : SimpleGraph V) (f : V ≃ Fin (Fintype.card V)) : List ℕ := by
  classical
  exact (G.edgeFinset.val.map
    (Sym2.lift ⟨fun u v => ((f u : ℕ) - (f v : ℕ)) + ((f v : ℕ) - (f u : ℕ)), fun _ _ => Nat.add_comm _ _⟩)).sort (· ≤ ·)

/-- Every tree on `n` nodes has a one-to-one numbering by `0, …, n-1` such that the list of its `n-1` edge lengths,
shortest first, `a₁ ≤ a₂ ≤ …`, satisfies `|a_k - k| ≤ 4 √n` for every `k`. -/
theorem every_tree_sorted {V : Type} [Fintype V] (G : SimpleGraph V) (hG : G.IsTree) :
    ∃ f : V ≃ Fin (Fintype.card V), (sortedLengths G f).length = Fintype.card V - 1 ∧
      ∀ i (hi : i < (sortedLengths G f).length),
        |(((sortedLengths G f)[i] : ℕ) : ℝ) - ((i : ℝ) + 1)| ≤ 4 * Real.sqrt (Fintype.card V) := by
  classical
  obtain ⟨E, f, hE, hf⟩ := Nearly.every_tree G hG
  have hl : (Sym2.lift ⟨fun u v => ((f u : ℕ) - (f v : ℕ)) + ((f v : ℕ) - (f u : ℕ)), fun _ _ => Nat.add_comm _ _⟩ :
      Sym2 V → ℕ) = Nearly.len f := by
    funext d; induction d using Sym2.ind with
    | _ u v => simp [Nearly.len_mk, Nat.dist]
  have cnt : ∀ p : ℕ → Prop, ∀ [DecidablePred p],
      ((sortedLengths G f).filter (fun a => decide (p a))).length = (G.edgeFinset.filter fun d => p (Nearly.len f d)).card := by
    intro p _
    have h1 : ((sortedLengths G f : List ℕ) : Multiset ℕ) = G.edgeFinset.val.map (Nearly.len f) := by
      unfold sortedLengths; rw [hl]; convert Multiset.sort_eq _ _
    rw [← Multiset.coe_card, ← Multiset.filter_coe, h1, Multiset.filter_map, Multiset.card_map]
    rfl
  have len1 : (sortedLengths G f).length = Fintype.card V - 1 := by
    have h := cnt (fun _ => True)
    have c := hG.card_edgeFinset
    simp only [decide_true, List.filter_true, Finset.filter_true] at h
    have : G.edgeFinset.card + 1 = Fintype.card V := by convert c
    omega
  have srt : (sortedLengths G f).Pairwise (· ≤ ·) := by
    unfold sortedLengths; exact Multiset.pairwise_sort _ _
  refine ⟨f, len1, fun i hi => ?_⟩
  have hk := hf (i + 1) (by omega) (by omega)
  set l := sortedLengths G f with hL
  have mono : ∀ a b (ha : a < l.length) (hb : b < l.length), a ≤ b → l[a] ≤ l[b] := by
    intro a b ha hb hab
    rcases Nat.lt_or_eq_of_le hab with h | h
    · exact List.pairwise_iff_getElem.1 srt a b ha hb h
    · subst h; exact le_rfl
  have low : i + 1 ≤ l[i] + E := by
    by_contra h
    have c := cnt (fun a => a + E < i + 1)
    have s : (l.take (i + 1)).length ≤ (l.filter (fun a => decide (a + E < i + 1))).length := by
      have : l.take (i + 1) = (l.take (i + 1)).filter (fun a => decide (a + E < i + 1)) := by
        refine (List.filter_eq_self.2 ?_).symm
        intro a ha
        obtain ⟨j, hj, rfl⟩ := List.getElem_of_mem ha
        rw [List.getElem_take]
        rw [List.length_take] at hj
        have := mono j i (by omega) hi (by omega)
        simp only [decide_eq_true_eq]; omega
      rw [this]
      exact ((List.take_sublist _ _).filter _).length_le
    rw [List.length_take] at s
    have := hk.1
    omega
  have high : l[i] ≤ i + 1 + E := by
    by_contra h
    have c := cnt (fun a => a ≤ i + 1 + E)
    have s : (l.filter (fun a => decide (a ≤ i + 1 + E))).length ≤ i := by
      conv_lhs => rw [← List.take_append_drop i l]
      rw [List.filter_append, List.length_append]
      have z : (l.drop i).filter (fun a => decide (a ≤ i + 1 + E)) = [] := by
        rw [List.filter_eq_nil_iff]
        intro a ha
        obtain ⟨j, hj, rfl⟩ := List.getElem_of_mem ha
        rw [List.getElem_drop]
        rw [List.length_drop] at hj
        have := mono i (i + j) hi (by omega) (by omega)
        simp only [decide_eq_true_eq]; omega
      rw [z, List.length_nil, Nat.add_zero]
      exact (List.length_filter_le _ _).trans (by rw [List.length_take]; omega)
    have := hk.2
    omega
  have e4 : (E : ℝ) ≤ 4 * Real.sqrt (Fintype.card V) := by
    have h1 : (E : ℝ) ^ 2 ≤ 16 * (Fintype.card V : ℝ) := by rw [pow_two]; exact_mod_cast hE
    have h2 : (0 : ℝ) ≤ 4 * Real.sqrt (Fintype.card V) := by positivity
    refine abs_le_of_sq_le_sq' ?_ h2 |>.2
    rw [mul_pow, Real.sq_sqrt (by positivity)]; linarith
  refine le_trans (abs_le.2 ⟨?_, ?_⟩) e4
  · have : ((i + 1 : ℕ) : ℝ) ≤ ((l[i] + E : ℕ) : ℝ) := by exact_mod_cast low
    push_cast at this; linarith
  · have : ((l[i] : ℕ) : ℝ) ≤ ((i + 1 + E : ℕ) : ℝ) := by exact_mod_cast high
    push_cast at this; linarith

#print axioms every_tree_sorted
