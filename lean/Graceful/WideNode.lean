import Graceful.Balance
import Mathlib.Analysis.Real.Sqrt

/-!
# A node adjacent to nearly all of the other class (note, §3, Proposition 3)

`z` is the node, `a` the size of its class, `k` the number of nodes of the other class not adjacent to `z`, `h` the
number of neighbours of `z` that are not leaves.  An α-labelling needs `h ≤ 2 + k + √(2k(a-1))`.
-/

open SimpleGraph Finset

namespace GT

variable {V : Type} [Fintype V]

open _root_.Classical in
/-- Edges `x y`, the end `x` in the class of `z` and below `z`, with sum at least `p z` ("middle" edges). -/
noncomputable def midE (G : SimpleGraph V) (c : V → Bool) (p : V → ℕ) (z : V) : Finset (V × V) :=
  univ.filter fun e => G.Adj e.1 e.2 ∧ c e.1 = c z ∧ p e.1 < p z ∧ p z ≤ p e.1 + p e.2

open _root_.Classical in
/-- Edges `x y`, the end `x` in the class of `z`, with sum below `p z` ("small" edges). -/
noncomputable def smallE (G : SimpleGraph V) (c : V → Bool) (p : V → ℕ) (z : V) : Finset (V × V) :=
  univ.filter fun e => G.Adj e.1 e.2 ∧ c e.1 = c z ∧ p e.1 + p e.2 < p z

theorem mem_midE {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} {z : V} {e : V × V} :
    e ∈ midE G c p z ↔ G.Adj e.1 e.2 ∧ c e.1 = c z ∧ p e.1 < p z ∧ p z ≤ p e.1 + p e.2 := by
  classical simp [midE]

theorem mem_smallE {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} {z : V} {e : V × V} :
    e ∈ smallE G c p z ↔ G.Adj e.1 e.2 ∧ c e.1 = c z ∧ p e.1 + p e.2 < p z := by
  classical simp [smallE]

/-- Two edges written with the same class first are equal as pairs if they have the same sum. -/
theorem PosAlpha.pair_inj {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) {e e' : V × V}
    (h1 : G.Adj e.1 e.2) (h2 : G.Adj e'.1 e'.2) (h3 : c e.1 = c e'.1) (h4 : p e.1 + p e.2 = p e'.1 + p e'.2) :
    e = e' := by
  rcases Sym2.eq_iff.1 (h.sums _ _ _ _ h1 h2 h4) with ⟨a, b⟩ | ⟨a, b⟩
  · exact Prod.ext a b
  · exact absurd (h3.trans (congrArg c b.symm)) (h.proper _ _ h1)

/-- Different naturals add up to at least `0 + 1 + …`. -/
theorem card_le_sum (S : Finset ℕ) : S.card * (S.card - 1) ≤ 2 * ∑ x ∈ S, x := by
  induction S using Finset.induction_on_max with
  | empty => simp
  | insert m S hm ih =>
    have hn : m ∉ S := fun h => lt_irrefl _ (hm m h)
    have hc : S.card ≤ m := by
      have := card_le_card (show S ⊆ range m from fun x hx => mem_range.2 (hm x hx))
      rwa [card_range] at this
    rw [card_insert_of_notMem hn, sum_insert hn, Nat.add_sub_cancel]
    rcases hS : S.card with _ | k
    · simp
    · rw [hS, Nat.add_sub_cancel] at ih; rw [hS] at hc
      nlinarith

theorem sum_image_le' {α : Type} (S : Finset α) (f : α → ℕ) : ∑ x ∈ S.image f, x ≤ ∑ e ∈ S, f e := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | insert a S ha ih =>
    rw [image_insert, sum_insert ha]
    by_cases h : f a ∈ S.image f
    · rw [insert_eq_of_mem h]; omega
    · rw [sum_insert h]; omega

/-- The count for the small edges: the squared number of their far ends not at position 0 is at most `2 k₁ r`. -/
theorem small_count {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected) (z : V) :
    (((smallE G c p z).image fun e => p e.2).erase 0).card ^ 2 ≤ 2 * ((midE G c p z).card * p z) := by
  classical
  set S := smallE G c p z with hS
  set M := midE G c p z with hM
  set r := p z with hr
  -- total of the small sums
  have t1 : 2 * ∑ e ∈ S, (p e.1 + p e.2) ≤ r * (r - 1) := by
    have inj : Set.InjOn (fun e : V × V => p e.1 + p e.2) S := by
      intro e he e' he' hs
      have he := mem_smallE.1 he; have he' := mem_smallE.1 he'
      exact h.pair_inj he.1 he'.1 (he.2.1.trans he'.2.1.symm) hs
    rw [← sum_image (f := fun x => x) inj, ← Finset.sum_range_id_mul_two, mul_comm]
    refine Nat.mul_le_mul_right _ (sum_le_sum_of_subset ?_)
    intro x hx
    obtain ⟨e, he, rfl⟩ := mem_image.1 hx
    exact mem_range.2 (mem_smallE.1 he).2.2
  -- the ends in the class of `z`
  have t2 : ∑ x ∈ S.image (fun e => p e.1), x ≤ ∑ e ∈ S, p e.1 := sum_image_le' _ _
  have t3 : ∑ x ∈ (S.image fun e => p e.2).erase 0, x ≤ ∑ e ∈ S, p e.2 :=
    (sum_le_sum_of_subset (erase_subset _ _)).trans (sum_image_le' _ _)
  -- the other ends: different and positive
  have t4 : ((S.image fun e => p e.2).erase 0).card * (((S.image fun e => p e.2).erase 0).card + 1) ≤
      2 * ∑ x ∈ (S.image fun e => p e.2).erase 0, x := by
    have := card_le_sum (insert 0 ((S.image fun e => p e.2).erase 0))
    rw [card_insert_of_notMem (notMem_erase _ _), sum_insert (notMem_erase _ _)] at this
    simpa [mul_comm] using this
  -- every node of the class below `z` has an edge
  have t5 : r ≤ (S.image fun e => p e.1).card + M.card := by
    have hsub : range r ⊆ (S.image fun e => p e.1) ∪ (M.image fun e => p e.1) := by
      intro t ht
      have ht := mem_range.1 ht
      have himg : t ∈ (univ.filter fun v => c v = c z).image p := by
        have hinj : Set.InjOn p (univ.filter fun v => c v = c z : Finset V) := by
          intro x hx y hy hxy
          have hx := (mem_filter.1 (mem_coe.1 hx)).2; have hy := (mem_filter.1 (mem_coe.1 hy)).2
          exact h.inj x y (hx.trans hy.symm) hxy
        have he : (univ.filter fun v => c v = c z).image p = range (cls c (c z)) := by
          refine eq_of_subset_of_card_le ?_ ?_
          · intro t ht
            obtain ⟨v, hv, rfl⟩ := mem_image.1 ht
            have := h.lt v
            rw [(mem_filter.1 hv).2] at this
            exact mem_range.2 this
          · rw [card_image_of_injOn hinj, card_range]; rfl
        rw [he]; have := h.lt z; exact mem_range.2 (by omega)
      obtain ⟨x, hx, rfl⟩ := mem_image.1 himg
      have hx := (mem_filter.1 hx).2
      have hne : x ≠ z := fun e => by rw [e] at ht; omega
      have : Nontrivial V := ⟨x, z, hne⟩
      obtain ⟨y, hy⟩ := hG.preconnected.exists_adj_of_nontrivial x
      by_cases hs : p x + p y < r
      · exact mem_union_left _ (mem_image.2 ⟨(x, y), mem_smallE.2 ⟨hy, hx, hs⟩, rfl⟩)
      · exact mem_union_right _ (mem_image.2 ⟨(x, y), mem_midE.2 ⟨hy, hx, ht, not_lt.1 hs⟩, rfl⟩)
    have := (card_le_card hsub).trans (card_union_le _ _)
    rw [card_range] at this
    exact this.trans (Nat.add_le_add_left card_image_le _)
  have t6 := card_le_sum (S.image fun e => p e.1)
  rw [sum_add_distrib] at t1
  generalize ((S.image fun e => p e.2).erase 0).card = u at *
  generalize (S.image fun e => p e.1).card = w at *
  generalize M.card = m at *
  have t7 : w * (w - 1) + u * (u + 1) ≤ r * (r - 1) := by omega
  clear t1 t2 t3 t4 t6
  clear_value r
  -- arithmetic
  rcases le_or_gt r m with hm | hm
  · have : r * (r - 1) ≤ r * m := Nat.mul_le_mul_left _ (by omega)
    nlinarith
  · obtain ⟨d, rfl⟩ : ∃ d, r = m + d + 1 := ⟨r - m - 1, by omega⟩
    have hw : (d + 1) * d ≤ w * (w - 1) := Nat.mul_le_mul (by omega) (by omega)
    rw [show m + d + 1 - 1 = m + d by omega] at t7
    nlinarith

open _root_.Classical in
/-- The neighbours of `z` that are not leaves. -/
noncomputable def innerNbrs (G : SimpleGraph V) (z : V) : Finset V :=
  univ.filter fun y => G.Adj z y ∧ ∃ x, x ≠ z ∧ G.Adj x y

/-- **Proposition 3**, without the square root: `h ≤ 2 + k + s` with `s² ≤ 2k(a-1)`. -/
theorem wideNode {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected) (z : V) :
    ∃ s, (innerNbrs G z).card ≤ 2 + (cls c (!c z) - deg G z) + s ∧
      s ^ 2 ≤ 2 * ((cls c (!c z) - deg G z) * (cls c (c z) - 1)) := by
  classical
  have hf := h.flip
  set b := cls c (!c z) with hb
  set a := cls c (c z) with ha
  have hab : a + b = Fintype.card V := cls_add' c (c z)
  have hz := h.lt z
  -- facts on one edge
  have edge : ∀ x y, G.Adj x y → c x = c z → c y = !c z ∧ p x < a ∧ p y < b ∧
      flip c p x = a - 1 - p x ∧ flip c p y = b - 1 - p y := by
    intro x y hxy hx
    have h1 := h.proper x y hxy
    have h2 : c y = !c z := by rw [← hx]; cases h3 : c x <;> cases h4 : c y <;> simp_all
    have h5 := h.lt x; have h6 := h.lt y
    rw [hx] at h5; rw [h2] at h6
    exact ⟨h2, h5, h6, by simp only [flip, hx, ha], by simp only [flip, h2, hb]⟩
  have hfz : flip c p z = a - 1 - p z := rfl
  let N := univ.filter fun y => G.Adj z y
  have hN : deg G z = N.card := by
    rw [deg, Set.ncard_eq_toFinset_card']; congr 1; ext y; simp [N]
  let M₁ := midE G c p z
  let M₂ := midE G c (flip c p) z
  -- the middle edges
  have hk : M₁.card + M₂.card + deg G z ≤ b := by
    let Z := N.image fun y => (z, y)
    have hZ : Z.card = N.card := card_image_of_injective _ fun x y e => (Prod.ext_iff.1 e).2
    have memZ : ∀ e, e ∈ Z → G.Adj e.1 e.2 ∧ e.1 = z := by
      intro e he
      obtain ⟨y, hy, rfl⟩ := mem_image.1 he
      exact ⟨(mem_filter.1 hy).2, rfl⟩
    have m1 : ∀ e, e ∈ M₁ → G.Adj e.1 e.2 ∧ c e.1 = c z ∧ p e.1 < p z ∧ p z ≤ p e.1 + p e.2 ∧
        p e.1 + p e.2 < p z + b := by
      intro e he
      have he := mem_midE.1 he
      have := edge _ _ he.1 he.2.1
      exact ⟨he.1, he.2.1, he.2.2.1, he.2.2.2, by omega⟩
    have m2 : ∀ e, e ∈ M₂ → G.Adj e.1 e.2 ∧ c e.1 = c z ∧ p z < p e.1 ∧ p z ≤ p e.1 + p e.2 ∧
        p e.1 + p e.2 < p z + b := by
      intro e he
      have he := mem_midE.1 he
      have := edge _ _ he.1 he.2.1
      exact ⟨he.1, he.2.1, by omega, by omega, by omega⟩
    have d1 : Disjoint M₁ M₂ := Finset.disjoint_left.2 fun e x y => by
      have := m1 e x; have := m2 e y; omega
    have d2 : Disjoint (M₁ ∪ M₂) Z := Finset.disjoint_left.2 fun e x y => by
      have h1 := (memZ e y).2
      rcases mem_union.1 x with x | x
      · have := m1 e x; rw [h1] at this; omega
      · have := m2 e x; rw [h1] at this; omega
    rw [hN, ← hZ, ← card_union_of_disjoint d1, ← card_union_of_disjoint d2, ← Nat.add_sub_cancel_left (n := p z) (m := b),
      ← Nat.card_Ico]
    have all : ∀ e ∈ M₁ ∪ M₂ ∪ Z, G.Adj e.1 e.2 ∧ c e.1 = c z ∧ p e.1 + p e.2 ∈ Ico (p z) (p z + b) := by
      intro e he
      rcases mem_union.1 he with he | he
      · rcases mem_union.1 he with he | he
        · have := m1 e he; exact ⟨this.1, this.2.1, mem_Ico.2 this.2.2.2⟩
        · have := m2 e he; exact ⟨this.1, this.2.1, mem_Ico.2 this.2.2.2⟩
      · obtain ⟨h1, h2⟩ := memZ e he
        have := edge _ _ h1 (by rw [h2])
        rw [h2] at this ⊢
        exact ⟨by rw [← h2]; exact h1, rfl, mem_Ico.2 ⟨by omega, by omega⟩⟩
    refine card_le_card_of_injOn (fun e => p e.1 + p e.2) (fun e he => (all e he).2.2) ?_
    intro e he e' he' hs
    have h1 := all e he; have h2 := all e' he'
    exact h.pair_inj h1.1 h2.1 (h1.2.1.trans h2.2.1.symm) hs
  -- the two counts
  let H₁ := ((smallE G c p z).image fun e => p e.2).erase 0
  let H₂ := ((smallE G c (flip c p) z).image fun e => flip c p e.2).erase 0
  have c1 : H₁.card ^ 2 ≤ 2 * (M₁.card * p z) := small_count h hG z
  have c2 : H₂.card ^ 2 ≤ 2 * (M₂.card * (a - 1 - p z)) := by have := small_count hf hG z; rwa [hfz] at this
  -- where the inner neighbours are
  let toV : (V → ℕ) → Finset ℕ → Finset V := fun q S => univ.filter fun y => c y = !c z ∧ q y ∈ S
  have cV : ∀ q : V → ℕ, PosAlpha G c q → ∀ S : Finset ℕ, (toV q S).card ≤ S.card := by
    intro q hq S
    refine card_le_card_of_injOn q (fun y hy => (mem_filter.1 hy).2.2) ?_
    intro y hy y' hy' e
    have h1 := (mem_filter.1 (mem_coe.1 hy)).2; have h2 := (mem_filter.1 (mem_coe.1 hy')).2
    exact hq.inj y y' (h1.1.trans h2.1.symm) e
  have cover : innerNbrs G z ⊆ toV p {0} ∪ toV (flip c p) {0} ∪ M₁.image Prod.snd ∪ M₂.image Prod.snd ∪
      toV p H₁ ∪ toV (flip c p) H₂ := by
    intro y hy
    obtain ⟨hzy, x, hxz, hxy⟩ := (mem_filter.1 hy).2
    have ez := edge z y hzy rfl
    have hx : c x = c z := by
      have h1 := h.proper x y hxy
      rw [ez.1] at h1; cases h2 : c x <;> cases h3 : c z <;> simp_all
    have ex := edge x y hxy hx
    have hne : p x ≠ p z := fun e => hxz (h.inj x z hx e)
    simp only [mem_union, mem_image, toV, mem_filter, mem_univ, true_and, mem_singleton, H₁, H₂, mem_erase, M₁, M₂,
      mem_midE, mem_smallE, Prod.exists, exists_eq_right]
    by_cases y0 : p y = 0
    · exact .inl (.inl (.inl (.inl (.inl ⟨ez.1, y0⟩))))
    by_cases y1 : flip c p y = 0
    · exact .inl (.inl (.inl (.inl (.inr ⟨ez.1, y1⟩))))
    rcases lt_or_gt_of_ne hne with hlt | hlt
    · by_cases hs : p x + p y < p z
      · exact .inl (.inr ⟨ez.1, y0, x, y, ⟨hxy, hx, hs⟩, rfl⟩)
      · exact .inl (.inl (.inl (.inr ⟨x, hxy, hx, hlt, by omega⟩)))
    · by_cases hs : flip c p x + flip c p y < flip c p z
      · exact .inr ⟨ez.1, y1, x, y, ⟨hxy, hx, hs⟩, rfl⟩
      · exact .inl (.inl (.inr ⟨x, hxy, hx, by omega, by omega⟩))
  have cc := card_le_card cover
  have u1 := card_union_le (toV p {0} ∪ toV (flip c p) {0} ∪ M₁.image Prod.snd ∪ M₂.image Prod.snd ∪
      toV p H₁) (toV (flip c p) H₂)
  have u2 := card_union_le (toV p {0} ∪ toV (flip c p) {0} ∪ M₁.image Prod.snd ∪ M₂.image Prod.snd) (toV p H₁)
  have u3 := card_union_le (toV p {0} ∪ toV (flip c p) {0} ∪ M₁.image Prod.snd) (M₂.image Prod.snd)
  have u4 := card_union_le (toV p {0} ∪ toV (flip c p) {0}) (M₁.image Prod.snd)
  have u5 := card_union_le (toV p {0}) (toV (flip c p) {0})
  have v1 := cV p h {0}
  have v2 := cV _ hf {0}
  have v3 := cV p h H₁
  have v4 := cV _ hf H₂
  have v5 : (M₁.image Prod.snd).card ≤ M₁.card := card_image_le
  have v6 : (M₂.image Prod.snd).card ≤ M₂.card := card_image_le
  rw [card_singleton] at v1 v2
  refine ⟨H₁.card + H₂.card, by omega, ?_⟩
  -- Cauchy–Schwarz
  have hk' : M₁.card + M₂.card ≤ b - deg G z := by omega
  have har : p z + (a - 1 - p z) = a - 1 := by omega
  refine le_trans ?_ (Nat.mul_le_mul_left 2 (Nat.mul_le_mul_right (a - 1) hk'))
  rw [← har]
  generalize a - 1 - p z = r' at *
  generalize H₁.card = x at *
  generalize H₂.card = y at *
  generalize M₁.card = k₁ at *
  generalize M₂.card = k₂ at *
  generalize p z = r at *
  have hxy : x * y ≤ k₁ * r' + k₂ * r := by
    refine (Nat.pow_le_pow_iff_left (n := 2) (by decide)).1 ?_
    have h1 := Nat.mul_le_mul c1 c2
    have h2 : 4 * ((k₁ * r') * (k₂ * r)) ≤ (k₁ * r' + k₂ * r) ^ 2 := by
      zify; nlinarith [sq_nonneg ((k₁ * r' : ℤ) - k₂ * r)]
    calc (x * y) ^ 2 = x ^ 2 * y ^ 2 := by ring
      _ ≤ _ := h1
      _ = 4 * ((k₁ * r') * (k₂ * r)) := by ring
      _ ≤ _ := h2
  nlinarith

/-- **Proposition 3** as printed. -/
theorem wideNode_sqrt {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected) (z : V) :
    ((innerNbrs G z).card : ℝ) ≤ 2 + (cls c (!c z) - deg G z : ℕ) +
      √(2 * (cls c (!c z) - deg G z : ℕ) * (cls c (c z) - 1 : ℕ)) := by
  obtain ⟨s, h1, h2⟩ := wideNode h hG z
  have h1' : ((innerNbrs G z).card : ℝ) ≤ 2 + (cls c (!c z) - deg G z : ℕ) + s := by exact_mod_cast h1
  have h2' : (s : ℝ) ≤ √(2 * (cls c (!c z) - deg G z : ℕ) * (cls c (c z) - 1 : ℕ)) := by
    refine Real.le_sqrt_of_sq_le ?_
    rw [mul_assoc]; exact_mod_cast h2
  linarith

/-- For `k = 0`: a node adjacent to its whole opposite class has at most two neighbours that are not leaves. -/
theorem wideNode_zero {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected) (z : V)
    (hk : deg G z = cls c (!c z)) : (innerNbrs G z).card ≤ 2 := by
  obtain ⟨s, h1, h2⟩ := wideNode h hG z
  rw [hk, Nat.sub_self, Nat.zero_mul, Nat.mul_zero] at h2
  have : s = 0 := by nlinarith
  omega

end GT

#print axioms GT.wideNode
#print axioms GT.wideNode_sqrt
#print axioms GT.wideNode_zero
