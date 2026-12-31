import TwoStars.Main

/-!
# Hanging leaves on two nodes of a tree

The corollary of `notes/proofs/two_stars_B_31dec.md`, §0.
-/

open Finset SimpleGraph Filter

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- the edges of `hang` -/
def hangAdj (u v : V) (a b : ℕ) : V ⊕ (Fin a ⊕ Fin b) → V ⊕ (Fin a ⊕ Fin b) → Prop
  | .inl x, .inl y => G.Adj x y
  | .inl x, .inr (.inl _) => x = u
  | .inr (.inl _), .inl x => x = u
  | .inl x, .inr (.inr _) => x = v
  | .inr (.inr _), .inl x => x = v
  | .inr _, .inr _ => False

/-- `G` with `a` new leaves on `u` and `b` new leaves on `v` -/
def hang (u v : V) (a b : ℕ) : SimpleGraph (V ⊕ (Fin a ⊕ Fin b)) where
  Adj := hangAdj G u v a b
  symm := ⟨fun x y => by
    rcases x with x | x | x <;> rcases y with y | y | y <;> simp [hangAdj, G.adj_comm]⟩
  loopless := ⟨fun x => by rcases x with x | x | x <;> simp [hangAdj]⟩

instance (u v : V) (a b : ℕ) : DecidableRel (hang G u v a b).Adj := fun x y =>
  match x, y with
  | .inl x, .inl y => inferInstanceAs (Decidable (G.Adj x y))
  | .inl x, .inr (.inl _) => inferInstanceAs (Decidable (x = u))
  | .inr (.inl _), .inl x => inferInstanceAs (Decidable (x = u))
  | .inl x, .inr (.inr _) => inferInstanceAs (Decidable (x = v))
  | .inr (.inr _), .inl x => inferInstanceAs (Decidable (x = v))
  | .inr (.inl _), .inr (.inl _) => isFalse id
  | .inr (.inl _), .inr (.inr _) => isFalse id
  | .inr (.inr _), .inr (.inl _) => isFalse id
  | .inr (.inr _), .inr (.inr _) => isFalse id

theorem hang_isTree (T : G.IsTree) (u v : V) (a b : ℕ) : (hang G u v a b).IsTree := by
  rw [isTree_iff_connected_and_card]
  have inl : ∀ x y : V, (hang G u v a b).Reachable (.inl x) (.inl y) := fun x y =>
    (T.1.preconnected x y).map (⟨Sum.inl, fun h => h⟩ : G →g hang G u v a b)
  have all : ∀ z, (hang G u v a b).Reachable z (.inl u) := by
    rintro (x | i | j)
    · exact inl x u
    · exact Adj.reachable (show (hang G u v a b).Adj (.inr (.inl i)) (.inl u) from rfl)
    · exact (Adj.reachable (show (hang G u v a b).Adj (.inr (.inr j)) (.inl v) from rfl)).trans (inl v u)
  have : Nonempty (V ⊕ (Fin a ⊕ Fin b)) := ⟨.inl u⟩
  refine ⟨⟨fun x y => (all x).trans (all y).symm⟩, ?_⟩
  -- count the edges
  set g : G.edgeSet ⊕ (Fin a ⊕ Fin b) → (hang G u v a b).edgeSet := fun e =>
    match e with
    | .inl e => ⟨e.1.map Sum.inl, by
        obtain ⟨e, he⟩ := e
        induction e with
        | _ x y => exact he⟩
    | .inr (.inl i) => ⟨s(.inl u, .inr (.inl i)), show u = u from rfl⟩
    | .inr (.inr j) => ⟨s(.inl v, .inr (.inr j)), show v = v from rfl⟩ with hg
  have noinl : ∀ (e : Sym2 V) (x : V) (y : Fin a ⊕ Fin b), e.map Sum.inl ≠ s(Sum.inl x, Sum.inr y) := by
    intro e x y h
    have : (Sum.inr y : V ⊕ (Fin a ⊕ Fin b)) ∈ e.map Sum.inl := h ▸ Sym2.mem_mk_right _ _
    obtain ⟨_, _, c⟩ := Sym2.mem_map.1 this
    exact Sum.inl_ne_inr c
  have bij : Function.Bijective g := by
    constructor
    · rintro (e | i | i) (f | j | j) h <;> replace h := congrArg Subtype.val h <;> simp only [hg] at h
      · exact congrArg _ (Subtype.ext (Sym2.map.injective Sum.inl_injective h))
      · exact absurd h (noinl _ _ _)
      · exact absurd h (noinl _ _ _)
      · exact absurd h.symm (noinl _ _ _)
      · rcases Sym2.eq_iff.1 h with ⟨_, h⟩ | ⟨h, _⟩
        · simp only [Sum.inr.injEq, Sum.inl.injEq] at h; rw [h]
        · exact absurd h Sum.inl_ne_inr
      · rcases Sym2.eq_iff.1 h with ⟨_, h⟩ | ⟨h, _⟩
        · simp at h
        · exact absurd h Sum.inl_ne_inr
      · exact absurd h.symm (noinl _ _ _)
      · rcases Sym2.eq_iff.1 h with ⟨_, h⟩ | ⟨h, _⟩
        · simp at h
        · exact absurd h Sum.inl_ne_inr
      · rcases Sym2.eq_iff.1 h with ⟨_, h⟩ | ⟨h, _⟩
        · simp only [Sum.inr.injEq] at h; rw [h]
        · exact absurd h Sum.inl_ne_inr
    · rintro ⟨e, he⟩
      induction e with
      | _ x y =>
        rcases x with x | i | i <;> rcases y with y | j | j <;> rw [mem_edgeSet] at he <;> simp only [hang, hangAdj] at he
        · exact ⟨.inl ⟨s(x, y), he⟩, Subtype.ext rfl⟩
        · subst he; exact ⟨.inr (.inl j), Subtype.ext rfl⟩
        · subst he; exact ⟨.inr (.inr j), Subtype.ext rfl⟩
        · subst he; exact ⟨.inr (.inl i), Subtype.ext Sym2.eq_swap⟩
        · subst he; exact ⟨.inr (.inr i), Subtype.ext Sym2.eq_swap⟩
  have c := (isTree_iff_connected_and_card.1 T).2
  rw [← Nat.card_congr (Equiv.ofBijective g bij)]
  simp only [Nat.card_sum]
  omega

/-- **Hang leaves on two nodes of a tree**: the result is graceful. -/
theorem hang_graceful :
    ∀ γ : ℝ, 0 < γ → γ ≤ 1 / 10 → ∃ c : ℝ, 0 < c ∧ ∃ m₀ : ℕ,
      ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
        m₀ ≤ Fintype.card V →
        (∀ w, (G.degree w : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ)) →
        (Fintype.card V : ℝ) ^ (1 - c) ≤ ((univ.filter fun w => 2 ≤ leaves G w).card : ℝ) →
        ∀ u v : V, u ≠ v → ∀ a b : ℕ,
          (Fintype.card V : ℝ) ^ (1 - c) ≤ a → (a : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 + c) →
          (Fintype.card V : ℝ) ^ (1 - c) ≤ b → (b : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 + c) →
          ∃ f : V ⊕ (Fin a ⊕ Fin b) → ℕ, _root_.IsGraceful (hang G u v a b) f := by
  intro γ γ0 γ1
  obtain ⟨c₀, c0, n₀, H⟩ := two_leafy_nodes_graceful γ γ0 γ1
  set c := min c₀ (1/2) with hc
  have cpos : 0 < c := lt_min c0 (by norm_num)
  have chalf : c ≤ 1/2 := min_le_right _ _
  have big : ∀ᶠ m : ℕ in atTop, (7:ℝ) ≤ (m:ℝ) ^ (c/3) :=
    ((tendsto_rpow_atTop (show 0 < c/3 by positivity)).comp tendsto_natCast_atTop_atTop).eventually_ge_atTop _
  have big' : ∀ᶠ m : ℕ in atTop, (7:ℝ) ≤ (m:ℝ) ^ (1 - 2*c/3) :=
    ((tendsto_rpow_atTop (show 0 < 1 - 2*c/3 by linarith)).comp tendsto_natCast_atTop_atTop).eventually_ge_atTop _
  obtain ⟨m₁, B⟩ := eventually_atTop.1 (big.and (big'.and (eventually_ge_atTop (max n₀ 1))))
  refine ⟨c/3, by positivity, m₁, ?_⟩
  intro V _ _ G _ T hm deg two u v uv a b al au bl bu
  obtain ⟨B1, B2, B3⟩ := B _ hm
  set m := Fintype.card V with hmV
  have m1 : (1:ℝ) ≤ m := by exact_mod_cast (le_max_right _ _).trans B3
  have m0 : (0:ℝ) < m := by linarith
  set n := Fintype.card (V ⊕ (Fin a ⊕ Fin b)) with hn
  have en : n = m + (a + b) := by rw [hn, Fintype.card_sum, Fintype.card_sum, Fintype.card_fin, Fintype.card_fin]
  have mn : (m:ℝ) ≤ n := by exact_mod_cast (show m ≤ n by omega)
  have n1 : (1:ℝ) ≤ n := m1.trans mn
  -- the size of the new tree
  have nu : (n:ℝ) ≤ 3 * (m:ℝ) ^ (1 + c/3) := by
    have h1 : (m:ℝ) ≤ (m:ℝ) ^ (1 + c/3) := by
      have := Real.rpow_le_rpow_of_exponent_le m1 (show (1:ℝ) ≤ 1 + c/3 by linarith)
      rwa [Real.rpow_one] at this
    have : (n:ℝ) = m + (a + b) := by exact_mod_cast en
    linarith
  -- the number asked of the new tree is small against the old one
  have key : (n:ℝ) ^ (1 - c) + 4 ≤ (m:ℝ) ^ (1 - c/3) := by
    have h1 : (n:ℝ) ^ (1 - c) ≤ 3 * (m:ℝ) ^ (1 - 2*c/3) := by
      refine (Real.rpow_le_rpow (by positivity) nu (by linarith)).trans ?_
      rw [Real.mul_rpow (by norm_num) (by positivity), ← Real.rpow_mul m0.le]
      have h3 : (3:ℝ) ^ (1 - c) ≤ 3 := by
        have := Real.rpow_le_rpow_of_exponent_le (show (1:ℝ) ≤ 3 by norm_num) (show 1 - c ≤ 1 by linarith)
        rwa [Real.rpow_one] at this
      refine mul_le_mul h3 (Real.rpow_le_rpow_of_exponent_le m1 ?_) (by positivity) (by norm_num)
      have := sq_nonneg c
      nlinarith
    have e : (m:ℝ) ^ (1 - c/3) = (m:ℝ) ^ (1 - 2*c/3) * (m:ℝ) ^ (c/3) := by
      rw [← Real.rpow_add m0]; congr 1; ring
    have h4 := mul_le_mul_of_nonneg_left B1 (Real.rpow_nonneg m0.le (1 - 2*c/3))
    rw [e]
    linarith
  have weaker : (n:ℝ) ^ (1 - c₀) ≤ (n:ℝ) ^ (1 - c) :=
    Real.rpow_le_rpow_of_exponent_le n1 (by have := min_le_left c₀ (1/2); linarith)
  have mono : (m:ℝ) ^ (1/2 - 2*γ) ≤ (n:ℝ) ^ (1/2 - 2*γ) :=
    Real.rpow_le_rpow m0.le mn (by linarith)
  set G' := hang G u v a b with hG'
  -- degrees of the old nodes, and their leaves
  have nbr : ∀ w : V, w ≠ u → w ≠ v → G'.neighborFinset (.inl w) = (G.neighborFinset w).image Sum.inl := by
    intro w wu wv
    ext z
    rw [mem_neighborFinset, mem_image]
    rcases z with z | i | j
    · change G.Adj w z ↔ _
      simp
    · change w = u ↔ _
      simp [wu]
    · change w = v ↔ _
      simp [wv]
  have degOld : ∀ w : V, w ≠ u → w ≠ v → G'.degree (.inl w) = G.degree w := by
    intro w wu wv
    rw [← card_neighborFinset_eq_degree, ← card_neighborFinset_eq_degree, nbr w wu wv,
      card_image_of_injective _ Sum.inl_injective]
  have degNewA : ∀ i : Fin a, G'.degree (.inr (.inl i)) = 1 := by
    intro i
    rw [← card_neighborFinset_eq_degree, card_eq_one]
    refine ⟨.inl u, ?_⟩
    ext z
    rw [mem_neighborFinset, mem_singleton]
    rcases z with z | z | z
    · change z = u ↔ _; simp
    · change False ↔ _; simp
    · change False ↔ _; simp
  have degNewB : ∀ i : Fin b, G'.degree (.inr (.inr i)) = 1 := by
    intro i
    rw [← card_neighborFinset_eq_degree, card_eq_one]
    refine ⟨.inl v, ?_⟩
    ext z
    rw [mem_neighborFinset, mem_singleton]
    rcases z with z | z | z
    · change z = v ↔ _; simp
    · change False ↔ _; simp
    · change False ↔ _; simp
  have lu : a ≤ leaves G' (.inl u) := by
    have : (univ.image fun i : Fin a => (Sum.inr (Sum.inl i) : V ⊕ (Fin a ⊕ Fin b)))
        ⊆ (G'.neighborFinset (.inl u)).filter fun w => G'.degree w = 1 := by
      intro z hz
      obtain ⟨i, _, rfl⟩ := mem_image.1 hz
      exact mem_filter.2 ⟨(mem_neighborFinset ..).2 (show u = u from rfl), degNewA i⟩
    have h := card_le_card this
    rwa [card_image_of_injective (f := fun i : Fin a => (Sum.inr (Sum.inl i) : V ⊕ (Fin a ⊕ Fin b))) univ
      (fun i j e => Sum.inl_injective (Sum.inr_injective e)), card_univ, Fintype.card_fin] at h
  have lv : b ≤ leaves G' (.inl v) := by
    have : (univ.image fun i : Fin b => (Sum.inr (Sum.inr i) : V ⊕ (Fin a ⊕ Fin b)))
        ⊆ (G'.neighborFinset (.inl v)).filter fun w => G'.degree w = 1 := by
      intro z hz
      obtain ⟨i, _, rfl⟩ := mem_image.1 hz
      exact mem_filter.2 ⟨(mem_neighborFinset ..).2 (show v = v from rfl), degNewB i⟩
    have h := card_le_card this
    rwa [card_image_of_injective (f := fun i : Fin b => (Sum.inr (Sum.inr i) : V ⊕ (Fin a ⊕ Fin b))) univ
      (fun i j e => Sum.inr_injective (Sum.inr_injective e)), card_univ, Fintype.card_fin] at h
  have inn : ∀ x : V, inner G' (.inl x) ≤ G.degree x := by
    intro x
    have sub : ((G'.neighborFinset (.inl x)).filter fun w => ¬ G'.degree w = 1)
        ⊆ (G.neighborFinset x).image Sum.inl := by
      intro z hz
      obtain ⟨h1, h2⟩ := mem_filter.1 hz
      rw [mem_neighborFinset] at h1
      rcases z with z | i | j
      · exact mem_image.2 ⟨z, (mem_neighborFinset ..).2 h1, rfl⟩
      · exact absurd (degNewA i) h2
      · exact absurd (degNewB j) h2
    have h := (card_le_card sub).trans card_image_le
    have s := card_filter_add_card_filter_not (s := G'.neighborFinset (.inl x)) (fun w => G'.degree w = 1)
    unfold inner leaves
    rw [← card_neighborFinset_eq_degree, ← card_neighborFinset_eq_degree]
    omega
  -- the nodes with two leaves
  set S := univ.filter fun w => 2 ≤ leaves G w with hS
  have one : ∀ x : V, (S.filter fun w => G.degree x = 1 ∧ G.Adj x w).card ≤ 1 := by
    intro x
    refine card_le_one.2 fun p hp q hq => ?_
    obtain ⟨_, d, ap⟩ := mem_filter.1 hp
    obtain ⟨_, _, aq⟩ := mem_filter.1 hq
    exact deg_one_only G d ap aq
  set bad : Finset V := {u, v} ∪ (S.filter fun w => G.degree u = 1 ∧ G.Adj u w)
    ∪ (S.filter fun w => G.degree v = 1 ∧ G.Adj v w) with hbad
  have badc : bad.card ≤ 4 := by
    have h1 := card_union_le ({u, v} ∪ (S.filter fun w => G.degree u = 1 ∧ G.Adj u w))
      (S.filter fun w => G.degree v = 1 ∧ G.Adj v w)
    have h2 := card_union_le {u, v} (S.filter fun w => G.degree u = 1 ∧ G.Adj u w)
    have h3 : ({u, v} : Finset V).card ≤ 2 := card_le_two
    have := one u
    have := one v
    rw [← hbad] at h1
    omega
  have keep : (S \ bad).image Sum.inl ⊆ univ.filter fun w : V ⊕ (Fin a ⊕ Fin b) =>
      w ≠ .inl u ∧ w ≠ .inl v ∧ 2 ≤ leaves G' w := by
    intro z hz
    obtain ⟨w, hw, rfl⟩ := mem_image.1 hz
    obtain ⟨wS, nb⟩ := Finset.mem_sdiff.1 hw
    have wu : w ≠ u := fun h => nb (mem_union_left _ (mem_union_left _ (h ▸ mem_insert_self _ _)))
    have wv : w ≠ v := fun h => nb (mem_union_left _ (mem_union_left _
      (h ▸ mem_insert_of_mem (mem_singleton_self _))))
    refine mem_filter.2 ⟨mem_univ _, fun h => wu (Sum.inl_injective h), fun h => wv (Sum.inl_injective h), ?_⟩
    have two' : 2 ≤ leaves G w := (mem_filter.1 wS).2
    refine two'.trans ?_
    unfold leaves
    rw [← card_image_of_injective ((G.neighborFinset w).filter fun y => G.degree y = 1)
      (Sum.inl_injective (β := Fin a ⊕ Fin b))]
    refine card_le_card fun z hz => ?_
    obtain ⟨y, hy, rfl⟩ := mem_image.1 hz
    obtain ⟨ay, dy⟩ := mem_filter.1 hy
    rw [mem_neighborFinset] at ay
    have yu : y ≠ u := fun h => nb (mem_union_left _ (mem_union_right _
      (mem_filter.2 ⟨wS, h ▸ dy, h ▸ ay.symm⟩)))
    have yv : y ≠ v := fun h => nb (mem_union_right _ (mem_filter.2 ⟨wS, h ▸ dy, h ▸ ay.symm⟩))
    exact mem_filter.2 ⟨(mem_neighborFinset ..).2 ay, (degOld y yu yv).trans dy⟩
  have many : (n:ℝ) ^ (1 - c₀)
      ≤ ((univ.filter fun w : V ⊕ (Fin a ⊕ Fin b) => w ≠ .inl u ∧ w ≠ .inl v ∧ 2 ≤ leaves G' w).card : ℝ) := by
    have h1 := card_le_card keep
    rw [card_image_of_injective _ Sum.inl_injective] at h1
    have h2 : S.card ≤ (S \ bad).card + 4 :=
      card_le_card_sdiff_add_card.trans (Nat.add_le_add_left badc _)
    have h3 : (S.card : ℝ) ≤ ((univ.filter fun w : V ⊕ (Fin a ⊕ Fin b) =>
        w ≠ .inl u ∧ w ≠ .inl v ∧ 2 ≤ leaves G' w).card : ℝ) + 4 := by
      exact_mod_cast h2.trans (Nat.add_le_add_right h1 4)
    linarith
  have leafy : ∀ k l : ℕ, (m:ℝ) ^ (1 - c/3) ≤ k → k ≤ l → (n:ℝ) ^ (1 - c₀) ≤ l := by
    intro k l h1 h2
    have : (k:ℝ) ≤ l := by exact_mod_cast h2
    linarith
  refine H _ G' (hang_isTree G T u v a b) ?_ (.inl u) (.inl v) (fun h => uv (Sum.inl_injective h))
    (leafy a _ al lu) (leafy b _ bl lv) many ?_ ?_ ?_
  · have : n₀ ≤ m := (le_max_left _ _).trans B3
    omega
  · rintro (w | i | j) h1 h2
    · rw [degOld w (fun h => h1 (h ▸ rfl)) (fun h => h2 (h ▸ rfl))]
      exact (deg w).trans mono
    · rw [degNewA, Nat.cast_one]
      exact Real.one_le_rpow n1 (by linarith)
    · rw [degNewB, Nat.cast_one]
      exact Real.one_le_rpow n1 (by linarith)
  · exact le_trans (by exact_mod_cast inn u) ((deg u).trans mono)
  · exact le_trans (by exact_mod_cast inn v) ((deg v).trans mono)

#print axioms hang_graceful

end TwoStars
