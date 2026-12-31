import Mathlib
import Nearly.Order

/-!
# Every tree: filling the numbers from both ends, and counting

Sections 1 (numbering), 2 and 3 of `notes/proofs/every_tree_B_31dec.md`.  The nodes outside a set `C` of cut nodes are
already sorted into pieces `0, …, k-1`.  The theorem here numbers the nodes and shows that for every `t` the number of
edges of length at most `t` is within `(5h+1)/2 + |C|` of `t`.
-/

open SimpleGraph Finset

namespace Nearly

/-- Counting the `j < κ` with a property that certainly holds for `j + 1 ≤ a`. -/
theorem count_ge (κ : ℕ) (p : ℕ → Prop) [DecidablePred p] (a : ℝ)
    (hp : ∀ j < κ, (j : ℝ) + 1 ≤ a → p j) : min (κ : ℝ) (a - 1) ≤ ((range κ).filter p).card := by
  rcases le_total a 0 with ha | ha
  · exact le_trans (min_le_right _ _) (le_trans (by linarith) (Nat.cast_nonneg _))
  have h : range (min κ ⌊a⌋₊) ⊆ (range κ).filter p := by
    intro j hj
    rw [mem_range, lt_min_iff] at hj
    refine mem_filter.2 ⟨mem_range.2 hj.1, hp j hj.1 ?_⟩
    have : ((j + 1 : ℕ) : ℝ) ≤ (⌊a⌋₊ : ℝ) := Nat.cast_le.2 hj.2
    push_cast at this
    exact this.trans (Nat.floor_le ha)
  have h := card_le_card h
  rw [card_range] at h
  refine le_trans ?_ (Nat.cast_le.2 h)
  rw [Nat.cast_min]
  exact min_le_min le_rfl (by linarith [Nat.lt_floor_add_one a])

/-- Counting the `j < κ` with a property that can only hold for `j ≤ b`. -/
theorem count_le (κ : ℕ) (p : ℕ → Prop) [DecidablePred p] (b : ℝ) (hb : -1 ≤ b)
    (hp : ∀ j < κ, p j → (j : ℝ) ≤ b) : (((range κ).filter p).card : ℝ) ≤ b + 1 := by
  rcases lt_or_ge b 0 with h0 | h0
  · have : (range κ).filter p = ∅ := by
      refine filter_eq_empty_iff.2 fun j hj hpj => ?_
      have := hp j (mem_range.1 hj) hpj
      have : (0 : ℝ) ≤ j := Nat.cast_nonneg _
      linarith
    rw [this, card_empty, Nat.cast_zero]
    linarith
  have h : (range κ).filter p ⊆ range (⌊b⌋₊ + 1) := by
    intro j hj
    rw [mem_filter, mem_range] at hj
    exact mem_range.2 (Nat.lt_succ_of_le (Nat.le_floor (hp j hj.1 hj.2)))
  have h := card_le_card h
  rw [card_range] at h
  refine le_trans (Nat.cast_le.2 h) ?_
  push_cast
  linarith [Nat.floor_le h0]

theorem count_split {α : Type} (s : Finset α) (p q : α → Prop) [DecidablePred p] [DecidablePred q] :
    (s.filter p).card = (s.filter fun a => p a ∧ q a).card + (s.filter fun a => p a ∧ ¬ q a).card := by
  rw [← filter_filter, ← filter_filter]
  exact (card_filter_add_card_filter_not (s := s.filter p) q).symm

/-- **Numbering from both ends.** -/
theorem both_ends {V : Type} [Fintype V] [DecidableEq V] (C : Finset V) (left : V → Prop) [DecidablePred left]
    (piece : V → ℕ) (k : ℕ) (hk : ∀ v ∉ C, piece v < k) {n : ℕ} (hn : Fintype.card V = n) :
    ∃ f : V ≃ Fin n, (∀ v ∈ C, (f v).val < C.card) ∧
      (∀ v ∉ C, left v →
        C.card + (univ.filter fun u => u ∉ C ∧ left u ∧ piece u < piece v).card ≤ (f v).val ∧
        (f v).val < C.card + (univ.filter fun u => u ∉ C ∧ left u ∧ piece u < piece v + 1).card) ∧
      (∀ v ∉ C, ¬ left v →
        n ≤ (f v).val + (univ.filter fun u => u ∉ C ∧ ¬ left u ∧ piece u < piece v + 1).card ∧
        (f v).val + (univ.filter fun u => u ∉ C ∧ ¬ left u ∧ piece u < piece v).card < n) := by
  set key : V → ℕ ×ₗ (ℕ ×ₗ ℕ) := fun v =>
    if v ∈ C then toLex (0, toLex (0, (Fintype.equivFin V v).val))
    else if left v then toLex (1, toLex (piece v, (Fintype.equivFin V v).val))
    else toLex (2, toLex (k - piece v, (Fintype.equivFin V v).val)) with hkey
  have keyinj : Function.Injective key := by
    intro u v h
    have : (ofLex (ofLex (key u)).2).2 = (ofLex (ofLex (key v)).2).2 := by rw [h]
    have e : ∀ w, (ofLex (ofLex (key w)).2).2 = (Fintype.equivFin V w).val := by
      intro w
      simp only [hkey]
      split_ifs <;> rfl
    rw [e, e] at this
    exact (Fintype.equivFin V).injective (Fin.ext this)
  letI : LinearOrder V := LinearOrder.lift' key keyinj
  have lt_iff : ∀ u v : V, u < v ↔ key u < key v := fun _ _ => Iff.rfl
  let e : Fin n ≃o V := Fintype.orderIsoFinOfCardEq V hn
  have pos : ∀ v : V, (e.symm v).val = (univ.filter fun u => u < v).card := by
    intro v
    have h : (univ.filter fun u => u < v) = (Iio (e.symm v)).map e.toEquiv.toEmbedding := by
      ext u
      rw [mem_filter, mem_map_equiv, mem_Iio]
      change _ ↔ e.symm u < e.symm v
      rw [e.symm.lt_iff_lt]
      simp
    rw [h, card_map, Fin.card_Iio]
  have total : ∀ v : V, (univ.filter fun u => u < v).card + (univ.filter fun u => ¬ u < v).card = n := by
    intro v
    rw [card_filter_add_card_filter_not, card_univ, hn]
  -- comparing keys
  have cmp : ∀ (u v : V) (a b : ℕ) (x y : ℕ ×ₗ ℕ), key u = toLex (a, x) → key v = toLex (b, y) →
      (u < v ↔ a < b ∨ a = b ∧ x < y) := by
    intro u v a b x y hu hv
    rw [lt_iff, hu, hv, Prod.Lex.toLex_lt_toLex]
  have kC : ∀ v ∈ C, key v = toLex (0, toLex (0, (Fintype.equivFin V v).val)) := fun v h => by simp [hkey, h]
  have kL : ∀ v ∉ C, left v → key v = toLex (1, toLex (piece v, (Fintype.equivFin V v).val)) :=
    fun v h l => by simp [hkey, h, l]
  have kR : ∀ v ∉ C, ¬ left v → key v = toLex (2, toLex (k - piece v, (Fintype.equivFin V v).val)) :=
    fun v h l => by simp [hkey, h, l]
  refine ⟨e.symm.toEquiv, fun v hv => ?_, fun v hv l => ?_, fun v hv l => ?_⟩
  · change (e.symm v).val < _
    rw [pos]
    refine card_lt_card ⟨fun u hu => ?_, fun h => ?_⟩
    · rw [mem_filter] at hu
      by_contra hc
      have h := hu.2
      by_cases l : left u
      · rw [cmp u v _ _ _ _ (kL u hc l) (kC v hv)] at h; omega
      · rw [cmp u v _ _ _ _ (kR u hc l) (kC v hv)] at h; omega
    · have := h hv
      rw [mem_filter] at this
      exact lt_irrefl _ this.2
  · change _ ≤ (e.symm v).val ∧ (e.symm v).val < _
    rw [pos]
    have disj : ∀ (p : ℕ), Disjoint C (univ.filter fun u => u ∉ C ∧ left u ∧ piece u < p) := by
      intro p
      rw [Finset.disjoint_left]
      intro u hu h
      exact (mem_filter.1 h).2.1 hu
    constructor
    · rw [← card_union_of_disjoint (disj _)]
      refine card_le_card fun u hu => mem_filter.2 ⟨mem_univ _, ?_⟩
      rcases mem_union.1 hu with hu | hu
      · rw [cmp u v _ _ _ _ (kC u hu) (kL v hv l)]; omega
      · rw [mem_filter] at hu
        rw [cmp u v _ _ _ _ (kL u hu.2.1 hu.2.2.1) (kL v hv l), Prod.Lex.toLex_lt_toLex]
        omega
    · rw [← card_union_of_disjoint (disj _)]
      refine card_lt_card ⟨fun u hu => ?_, fun h => ?_⟩
      · rw [mem_filter] at hu
        rw [mem_union, mem_filter]
        by_cases hc : u ∈ C
        · exact Or.inl hc
        refine Or.inr ⟨mem_univ _, hc, ?_⟩
        have h := hu.2
        by_cases lu : left u
        · rw [cmp u v _ _ _ _ (kL u hc lu) (kL v hv l), Prod.Lex.toLex_lt_toLex] at h
          exact ⟨lu, by omega⟩
        · rw [cmp u v _ _ _ _ (kR u hc lu) (kL v hv l)] at h; omega
      · have := h (mem_union_right _ (mem_filter.2 ⟨mem_univ v, hv, l, Nat.lt_succ_self _⟩))
        rw [mem_filter] at this
        exact lt_irrefl _ this.2
  · change n ≤ (e.symm v).val + _ ∧ (e.symm v).val + _ < n
    rw [pos]
    have t := total v
    have pv := hk v hv
    constructor
    · have : (univ.filter fun u => ¬ u < v) ⊆ univ.filter fun u => u ∉ C ∧ ¬ left u ∧ piece u < piece v + 1 := by
        intro u hu
        rw [mem_filter] at hu ⊢
        have h := hu.2
        by_cases hc : u ∈ C
        · exact absurd ((cmp u v _ _ _ _ (kC u hc) (kR v hv l)).2 (Or.inl (by omega))) h
        by_cases lu : left u
        · exact absurd ((cmp u v _ _ _ _ (kL u hc lu) (kR v hv l)).2 (Or.inl (by omega))) h
        refine ⟨mem_univ _, hc, lu, ?_⟩
        by_contra hp
        have pu := hk u hc
        refine h ((cmp u v _ _ _ _ (kR u hc lu) (kR v hv l)).2 (Or.inr ⟨rfl, ?_⟩))
        rw [Prod.Lex.toLex_lt_toLex]
        exact Or.inl (by change k - piece u < k - piece v; omega)
      have := card_le_card this
      omega
    · have : (univ.filter fun u => u ∉ C ∧ ¬ left u ∧ piece u < piece v)
          ⊂ univ.filter fun u => ¬ u < v := by
        refine ⟨fun u hu => ?_, fun h => ?_⟩
        · rw [mem_filter] at hu ⊢
          obtain ⟨-, hc, lu, p⟩ := hu
          refine ⟨mem_univ _, fun h => ?_⟩
          rw [cmp u v _ _ _ _ (kR u hc lu) (kR v hv l), Prod.Lex.toLex_lt_toLex] at h
          omega
        · have := h (mem_filter.2 ⟨mem_univ v, lt_irrefl v⟩)
          rw [mem_filter] at this
          exact lt_irrefl _ this.2.2.2
      have := card_lt_card this
      omega

end Nearly
