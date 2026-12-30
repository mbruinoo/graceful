import Mathlib
import Cordial.Main
import Cordial.Count
import Cordial.Fill2

/-!
# Every large tree is `A`-cordial, for every finite abelian group `A`

Nothing is assumed.  `(S)` for trees with fewer than `2k` leaves at every node (`k` the size of `A`) is proved here
with some size; the step of `Main.lean`, taking `2k` leaves off at a time, then gives all large trees.
The plan is in `PLAN.md`.
-/

open SimpleGraph Finset

namespace Cordial

/-! ## Few leaves at every node are enough -/

/-- `(S)` for trees with fewer than `2·|A|` leaves at every node. -/
def SSmall (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] (K : ℕ) : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
    (∀ v, leavesAt G v < 2 * Fintype.card A) → K ≤ Fintype.card V → IsCordial A G

section
variable {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A]

theorem few_inner_of_small (K : ℕ) (S : SSmall A K) (m : ℕ) :
    ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      Fintype.card V - 1 = m → ¬ IsCordial A G →
      2 * Fintype.card A * (inner G).card ≤ 2 * Fintype.card A * (K + 1) + m := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro V _ _ G _ hG hm bad
    set k := Fintype.card A with hk
    have hk0 : 0 < k := Fintype.card_pos
    by_cases small : m ≤ K
    · have h1 : (inner G).card ≤ K + 1 := by
        have := card_le_univ (inner G)
        omega
      exact le_add_right (Nat.mul_le_mul_left _ h1)
    · have wide : ∃ v, 2 * k ≤ leavesAt G v := by
        by_contra h
        push Not at h
        exact bad (S V G hG h (by omega))
      obtain ⟨v, hv⟩ := wide
      obtain ⟨R, hRsub, hRc⟩ := Finset.exists_subset_card_eq
        (show k * 2 ≤ ((G.neighborFinset v).filter fun w => G.degree w = 1).card by rw [mul_comm]; exact hv)
      have hR : ∀ x ∈ R, G.degree x = 1 ∧ G.Adj v x := by
        intro x hx
        have := mem_filter.1 (hRsub hx)
        exact ⟨this.2, by simpa using this.1⟩
      have hvR : v ∉ R := fun h => (hR v h).2.ne rfl
      have tree' := induce_leaves_isTree G hG R v hvR (fun x hx => (hR x hx).1)
      have card' : Fintype.card {x | x ∉ R} = Fintype.card V - k * 2 := by
        have : Fintype.card {x | x ∉ R} = Fintype.card {x // ¬ x ∈ R} := Fintype.card_congr (Equiv.refl _)
        rw [this, Fintype.card_subtype_compl, Fintype.card_coe, hRc]
      have bad' : ¬ IsCordial A (G.induce {x | x ∉ R}) := fun h => bad (cordial_add_leaves G R v hvR 2 hRc hR h)
      have rm : k * 2 ≤ m := by
        have h1 : leavesAt G v ≤ G.degree v := by
          rw [← card_neighborFinset_eq_degree]; exact card_filter_le _ _
        have := G.degree_lt_card_verts v
        omega
      have step := ih (m - k * 2) (by omega) _ (G.induce {x | x ∉ R}) tree' (by omega) bad'
      have inner_le : (inner G).card ≤ (inner (G.induce {x | x ∉ R})).card + 1 := by
        have sub : (inner G).erase v ⊆ (inner (G.induce {x | x ∉ R})).map (Function.Embedding.subtype _) := by
          intro u hu
          rw [mem_erase] at hu
          have du : 2 ≤ G.degree u := (mem_filter.1 hu.2).2
          have uR : u ∉ R := fun h => by
            have := (hR u h).1
            omega
          have nb : ∀ w, G.Adj u w → w ∉ R := by
            intro w huw hw
            obtain ⟨z, _, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 (hR w hw).1
            exact hu.1 (by rw [huniq u huw.symm, huniq v (hR w hw).2.symm])
          rw [mem_map]
          refine ⟨⟨u, uR⟩, mem_filter.2 ⟨mem_univ _, ?_⟩, rfl⟩
          rw [← card_neighborFinset_eq_degree]
          rw [← card_neighborFinset_eq_degree] at du
          refine du.trans (card_le_card_of_surjOn Subtype.val ?_)
          intro w hw
          rw [mem_coe, mem_neighborFinset] at hw
          exact ⟨⟨w, nb w hw⟩, by rw [mem_coe, mem_neighborFinset]; exact hw, rfl⟩
        have := card_le_card sub
        rw [card_map] at this
        have := pred_card_le_card_erase (s := inner G) (a := v)
        omega
      have h1 := Nat.mul_le_mul_left (2 * k) inner_le
      rw [Nat.mul_add, mul_one] at h1
      omega

theorem large_of_small (K : ℕ) (S : SSmall A K) {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hG : G.IsTree) (large : 2 * Fintype.card A * (K + 1) + 3 ≤ Fintype.card V) :
    IsCordial A G := by
  by_contra bad
  have h := few_inner_of_small K S _ V G hG rfl bad
  apply bad
  refine cordial_of_few_inner G hG (by omega) ?_
  set i := (inner G).card
  set k := Fintype.card A
  set n := Fintype.card V
  have h2 : 2 * (k * i) ≤ 2 * (n - 1) := by
    rw [mul_assoc, mul_assoc] at h; rw [mul_assoc] at large; omega
  have h3 : (i - 1) * k ≤ i * k := Nat.mul_le_mul_right k (Nat.sub_le i 1)
  rw [Nat.mul_comm i k] at h3
  omega

/-! ## A good numbering of the nodes outside `I` -/

theorem card_ker {H : Type} [AddCommGroup H] [Fintype H] [DecidableEq H] [DecidableEq A] (φ : H →+ A) :
    Fintype.card H ≤ Fintype.card A * (univ.filter fun x => φ x = 0).card := by
  rw [← card_univ (α := A), mul_comm, ← card_univ (α := H)]
  refine card_le_mul_card_image_of_maps_to (f := φ) (fun _ _ => mem_univ _) _ fun a _ => ?_
  by_cases h : (univ.filter fun x => φ x = a).Nonempty
  · obtain ⟨x0, hx0⟩ := h
    rw [mem_filter] at hx0
    refine card_le_card_of_injOn (fun x => x - x0) (fun x hx => ?_) (fun _ _ _ _ h => sub_left_injective h)
    rw [mem_coe, mem_filter] at hx ⊢
    exact ⟨mem_univ _, by rw [map_sub, hx.2, hx0.2, sub_self]⟩
  · rw [not_nonempty_iff_eq_empty] at h
    simp [h]

theorem exists_good {Ω κ : Type} [Fintype Ω] [Nonempty Ω] [Fintype κ] [DecidableEq Ω] (good : Finset Ω)
    (k B t : ℕ) (hk : 0 < k) (hgood : Fintype.card Ω ≤ k * good.card) (bad : κ → Finset Ω)
    (hbad : ∀ c, (bad c).card * t ^ 2 ≤ Fintype.card Ω * (k ^ 2 * B)) (h : Fintype.card κ * k ^ 3 * B < t ^ 2) :
    ∃ x ∈ good, ∀ c, x ∉ bad c := by
  by_contra hcon
  push Not at hcon
  have sub : good ⊆ univ.biUnion bad := fun x hx => by
    obtain ⟨c, hc⟩ := hcon x hx
    exact mem_biUnion.2 ⟨c, mem_univ _, hc⟩
  have h1 : good.card * t ^ 2 ≤ Fintype.card κ * (Fintype.card Ω * (k ^ 2 * B)) := by
    refine (Nat.mul_le_mul_right _ ((card_le_card sub).trans card_biUnion_le)).trans ?_
    rw [sum_mul]
    refine (sum_le_card_nsmul _ _ _ fun c _ => hbad c).trans ?_
    rw [card_univ, smul_eq_mul]
  have hΩ : 0 < Fintype.card Ω := Fintype.card_pos
  have h2 : Fintype.card Ω * t ^ 2 ≤ Fintype.card Ω * (Fintype.card κ * k ^ 3 * B) := by
    refine (Nat.mul_le_mul_right _ hgood).trans ?_
    rw [mul_assoc]
    refine (Nat.mul_le_mul_left k h1).trans (le_of_eq ?_)
    ring
  have := Nat.le_of_mul_le_mul_left h2 hΩ
  omega

variable {V : Type} [Fintype V] [DecidableEq V]

/-- Each value of one coordinate, and of two, is equally often taken. -/
theorem coord_one (r : V) (a : A) :
    (univ.filter fun x : V → A => x r = a).card * Fintype.card A = Fintype.card (V → A) :=
  uniform (Pi.evalAddMonoidHom (fun _ : V => A) r) (fun b => ⟨Pi.single r b, by simp⟩) a

theorem coord_two (r s : V) (h : r ≠ s) (a b : A) :
    (univ.filter fun x : V → A => x r = a ∧ x s = b).card * (Fintype.card A * Fintype.card A)
      = Fintype.card (V → A) := by
  have := uniform ((Pi.evalAddMonoidHom (fun _ : V => A) r).prod (Pi.evalAddMonoidHom (fun _ : V => A) s))
    (fun p => ⟨Pi.single r p.1 + Pi.single s p.2, by simp [h, h.symm]⟩) (a, b)
  rw [Fintype.card_prod] at this
  simpa [Prod.ext_iff] using this

theorem edge_one (r s : V) (h : r ≠ s) (a : A) :
    (univ.filter fun x : V → A => x r + x s = a).card * Fintype.card A = Fintype.card (V → A) :=
  uniform (Pi.evalAddMonoidHom (fun _ : V => A) r + Pi.evalAddMonoidHom (fun _ : V => A) s)
    (fun b => ⟨Pi.single r b, by simp [h.symm]⟩) a

theorem edge_two (r s r' s' : V) (h : r ≠ s) (h' : r' ≠ s') (ne : s(r, s) ≠ s(r', s')) (a b : A) :
    (univ.filter fun x : V → A => x r + x s = a ∧ x r' + x s' = b).card * (Fintype.card A * Fintype.card A)
      = Fintype.card (V → A) := by
  -- an end of one edge that is not on the other, on each side
  have pick : ∀ r s r' s' : V, r ≠ s → r' ≠ s' → s(r, s) ≠ s(r', s') → ∃ p, (p = r ∨ p = s) ∧ p ≠ r' ∧ p ≠ s' := by
    intro r s r' s' h h' ne
    by_contra hcon
    push Not at hcon
    apply ne
    rw [Sym2.eq_iff]
    have h1 := hcon r (Or.inl rfl)
    have h2 := hcon s (Or.inr rfl)
    by_cases e1 : r = r'
    · by_cases e2 : s = r'
      · exact absurd (e1.trans e2.symm) h
      · exact Or.inl ⟨e1, h2 e2⟩
    · have := h1 e1
      by_cases e2 : s = r'
      · exact Or.inr ⟨this, e2⟩
      · exact absurd (this.trans (h2 e2).symm) h
  obtain ⟨p, hp, p1, p2⟩ := pick r s r' s' h h' ne
  obtain ⟨q, hq, q1, q2⟩ := pick r' s' r s h' h ne.symm
  set φ : (V → A) →+ A × A :=
    (Pi.evalAddMonoidHom (fun _ : V => A) r + Pi.evalAddMonoidHom (fun _ : V => A) s).prod
      (Pi.evalAddMonoidHom (fun _ : V => A) r' + Pi.evalAddMonoidHom (fun _ : V => A) s') with hφ
  have surj : Function.Surjective φ := by
    rintro ⟨u, v⟩
    refine ⟨Pi.single p u + Pi.single q v, ?_⟩
    have e1 : (Pi.single p u : V → A) r + (Pi.single p u : V → A) s = u := by
      rcases hp with rfl | rfl
      · rw [Pi.single_eq_same, Pi.single_eq_of_ne h.symm, add_zero]
      · rw [Pi.single_eq_same, Pi.single_eq_of_ne h, zero_add]
    have e2 : (Pi.single q v : V → A) r' + (Pi.single q v : V → A) s' = v := by
      rcases hq with rfl | rfl
      · rw [Pi.single_eq_same, Pi.single_eq_of_ne h'.symm, add_zero]
      · rw [Pi.single_eq_same, Pi.single_eq_of_ne h', zero_add]
    have z1 : (Pi.single p u : V → A) r' = 0 ∧ (Pi.single p u : V → A) s' = 0 :=
      ⟨Pi.single_eq_of_ne p1.symm _, Pi.single_eq_of_ne p2.symm _⟩
    have z2 : (Pi.single q v : V → A) r = 0 ∧ (Pi.single q v : V → A) s = 0 :=
      ⟨Pi.single_eq_of_ne q1.symm _, Pi.single_eq_of_ne q2.symm _⟩
    simp only [hφ, AddMonoidHom.prod_apply, AddMonoidHom.add_apply, Pi.evalAddMonoidHom_apply, Pi.add_apply,
      z1.1, z1.2, z2.1, z2.2, add_zero, zero_add, e1, e2]
  have := uniform φ surj (a, b)
  rw [Fintype.card_prod] at this
  simpa [hφ, Prod.ext_iff] using this

variable (G : SimpleGraph V) [DecidableRel G.Adj]

/-- The edges that do not touch `I`. -/
def away (I : Finset V) : Finset (Sym2 V) := G.edgeFinset.filter fun e => ∀ v ∈ e, v ∉ I

/-- The numbering of the nodes outside `I` given by free variables `x`. -/
def base (π : V → V) (c : V → A) (x : V → A) (v : V) : A := x (π v) + c v

/-- **A good numbering exists**: `Φ` holds, and the numbers, the values and the patterns are all near their means. -/
theorem good_numbering {γ : Type} [Fintype γ] [DecidableEq γ] (I : Finset V) (π : V → V) (c : V → A)
    (cls : V → γ) (par : V → V) (good : Finset (V → A)) (t B : ℕ)
    (hgood : Fintype.card (V → A) ≤ Fintype.card A * good.card)
    (h1 : ∀ a b, G.Adj a b → a ∉ I → b ∉ I → π a ≠ π b)
    (h2 : ∀ a b a' b', G.Adj a b → a ∉ I → b ∉ I → G.Adj a' b' → a' ∉ I → b' ∉ I → π a = π a' → π b = π b' →
      s(a, b) = s(a', b'))
    (h3 : ((I ×ˢ I).filter fun p => π (par p.1) = π (par p.2)).card ≤ B)
    (h4 : (((univ \ I) ×ˢ (univ \ I)).filter fun p => π p.1 = π p.2).card ≤ B)
    (h5 : (away G I).card ≤ B)
    (size : (Fintype.card A + Fintype.card A + Fintype.card γ * Fintype.card A) * Fintype.card A ^ 3 * B < t ^ 2) :
    ∃ x ∈ good,
      (∀ a, |(Fintype.card A : ℤ) * ((univ \ I).filter fun v => base π c x v = a).card - (univ \ I).card| < t) ∧
      (∀ a, |(Fintype.card A : ℤ) * ((away G I).filter fun e => edgeSum (base π c x) e = a).card
          - (away G I).card| < t) ∧
      (∀ cl a, |(Fintype.card A : ℤ) * ((I.filter fun u => cls u = cl).filter fun u => base π c x (par u) = a).card
          - (I.filter fun u => cls u = cl).card| < t) := by
  set k := Fintype.card A with hk
  have hk0 : 0 < k := Fintype.card_pos
  have ev : ∀ (x : V → A) (v : V) (a : A), base π c x v = a ↔ x (π v) = a - c v := fun x v a => by
    rw [base, eq_sub_iff_add_eq]
  let nodeBad (a : A) : Finset (V → A) := univ.filter fun x =>
    (t : ℤ) ≤ |(k : ℤ) * ((univ \ I).filter fun v => base π c x v = a).card - (univ \ I).card|
  let edgeBad (a : A) : Finset (V → A) := univ.filter fun x =>
    (t : ℤ) ≤ |(k : ℤ) * ((away G I).filter fun e => edgeSum (base π c x) e = a).card - (away G I).card|
  let patBad (p : γ × A) : Finset (V → A) := univ.filter fun x =>
    (t : ℤ) ≤ |(k : ℤ) * ((I.filter fun u => cls u = p.1).filter fun u => base π c x (par u) = p.2).card
      - (I.filter fun u => cls u = p.1).card|
  have nodeH : ∀ a, (nodeBad a).card * t ^ 2 ≤ Fintype.card (V → A) * (k ^ 2 * B) := by
    intro a
    refine chebyshev (univ \ I) (fun v x => base π c x v = a) k B t (fun v _ => ?_)
      (((univ \ I) ×ˢ (univ \ I)).filter fun p => π p.1 = π p.2) (fun v hv w hw hne => ?_) h4
    · rw [filter_congr fun x _ => ev x v a]
      exact coord_one _ _
    · have : π v ≠ π w := fun h => hne (mem_filter.2 ⟨mem_product.2 ⟨hv, hw⟩, h⟩)
      rw [filter_congr fun x _ => and_congr (ev x v a) (ev x w a)]
      exact coord_two _ _ this _ _
  have patH : ∀ p, (patBad p).card * t ^ 2 ≤ Fintype.card (V → A) * (k ^ 2 * B) := by
    rintro ⟨cl, a⟩
    refine chebyshev (I.filter fun u => cls u = cl) (fun u x => base π c x (par u) = a) k B t (fun u _ => ?_)
      ((I ×ˢ I).filter fun p => π (par p.1) = π (par p.2)) (fun v hv w hw hne => ?_) h3
    · rw [filter_congr fun x _ => ev x (par u) a]
      exact coord_one _ _
    · have : π (par v) ≠ π (par w) := fun h =>
        hne (mem_filter.2 ⟨mem_product.2 ⟨(mem_filter.1 hv).1, (mem_filter.1 hw).1⟩, h⟩)
      rw [filter_congr fun x _ => and_congr (ev x (par v) a) (ev x (par w) a)]
      exact coord_two _ _ this _ _
  have edgeH : ∀ a, (edgeBad a).card * t ^ 2 ≤ Fintype.card (V → A) * (k ^ 2 * B) := by
    intro a
    have ends : ∀ e ∈ away G I, ∃ u v, e = s(u, v) ∧ G.Adj u v ∧ u ∉ I ∧ v ∉ I := by
      intro e he
      induction e using Sym2.ind with
      | _ u v =>
        rw [away, mem_filter, mem_edgeFinset, mem_edgeSet] at he
        exact ⟨u, v, rfl, he.1, he.2 u (Sym2.mem_mk_left _ _), he.2 v (Sym2.mem_mk_right _ _)⟩
    have ee : ∀ (x : V → A) u v (b : A), edgeSum (base π c x) s(u, v) = b ↔ x (π u) + x (π v) = b - (c u + c v) := by
      intro x u v b
      rw [edgeSum_mk, base, base, eq_sub_iff_add_eq]
      constructor <;> intro h <;> rw [← h] <;> abel
    refine chebyshev (away G I) (fun e x => edgeSum (base π c x) e = a) k B t (fun e he => ?_)
      ((away G I).image fun e => (e, e)) (fun e he f hf hne => ?_) (card_image_le.trans h5)
    · obtain ⟨u, v, rfl, huv, hu, hv⟩ := ends e he
      rw [filter_congr fun x _ => ee x u v a]
      exact edge_one _ _ (h1 u v huv hu hv) _
    · obtain ⟨u, v, rfl, huv, hu, hv⟩ := ends e he
      obtain ⟨u', v', rfl, huv', hu', hv'⟩ := ends f hf
      have ne : s(π u, π v) ≠ s(π u', π v') := by
        intro h
        refine hne (mem_image.2 ⟨s(u, v), he, ?_⟩)
        rcases Sym2.eq_iff.1 h with ⟨ha, hb⟩ | ⟨ha, hb⟩
        · rw [h2 u v u' v' huv hu hv huv' hu' hv' ha hb]
        · rw [h2 u v v' u' huv hu hv huv'.symm hv' hu' ha hb, Sym2.eq_swap (a := v')]
      rw [filter_congr fun x _ => and_congr (ee x u v a) (ee x u' v' a)]
      exact edge_two _ _ _ _ (h1 u v huv hu hv) (h1 u' v' huv' hu' hv') ne _ _
  obtain ⟨x, hx, hb⟩ := exists_good (κ := A ⊕ A ⊕ (γ × A)) good k B t hk0 hgood
    (Sum.elim nodeBad (Sum.elim edgeBad patBad))
    (by rintro (a | a | p); exacts [nodeH a, edgeH a, patH p])
    (by simpa only [Fintype.card_sum, Fintype.card_prod, ← hk, add_assoc] using size)
  refine ⟨x, hx, fun a => ?_, fun a => ?_, fun cl a => ?_⟩
  · have := hb (.inl a)
    simpa [nodeBad] using this
  · have := hb (.inr (.inl a))
    simpa [edgeBad] using this
  · have := hb (.inr (.inr (cl, a)))
    simpa [patBad] using this

/-! ## Gluing the two parts -/

/-- The edges, split into those away from `I` and those from `I` to its neighbours `nb j u`. -/
theorem edges_split {h : ℕ} (I : Finset V) (nb : Fin h → V → V) (adj : ∀ u ∈ I, ∀ j, G.Adj u (nb j u))
    (all : ∀ u ∈ I, ∀ w, G.Adj u w → ∃ j, nb j u = w) (inj : ∀ u ∈ I, Function.Injective fun j => nb j u)
    (ind : ∀ u ∈ I, ∀ j, nb j u ∉ I) (p : Sym2 V → Prop) [DecidablePred p] :
    (G.edgeFinset.filter p).card = ((away G I).filter p).card
      + ∑ j, (I.filter fun u => p s(u, nb j u)).card := by
  set F : Fin h → Finset (Sym2 V) := fun j => (I.filter fun u => p s(u, nb j u)).image fun u => s(u, nb j u)
  have Fc : ∀ j, (F j).card = (I.filter fun u => p s(u, nb j u)).card := by
    intro j
    refine card_image_of_injOn fun a ha b hb hab => ?_
    rcases Sym2.eq_iff.1 hab with h | h
    · exact h.1
    · exact absurd (h.1 ▸ (mem_filter.1 ha).1) (ind b (mem_filter.1 hb).1 j)
  have disj : ((univ : Finset (Fin h)) : Set (Fin h)).PairwiseDisjoint F := by
    intro i _ j _ hij
    rw [Function.onFun, Finset.disjoint_left]
    intro e hi hj
    obtain ⟨a, ha, rfl⟩ := mem_image.1 hi
    obtain ⟨b, hb, e⟩ := mem_image.1 hj
    rw [mem_filter] at ha hb
    rcases Sym2.eq_iff.1 e with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [h1] at h2
      exact hij (inj a ha.1 h2.symm)
    · exact ind a ha.1 i (h1 ▸ hb.1)
  have eq : G.edgeFinset.filter p = (away G I).filter p ∪ univ.biUnion F := by
    ext e
    constructor
    · intro he
      rw [mem_filter] at he
      rw [mem_union]
      by_cases ha : ∀ v ∈ e, v ∉ I
      · exact Or.inl (mem_filter.2 ⟨mem_filter.2 ⟨he.1, ha⟩, he.2⟩)
      · push Not at ha
        obtain ⟨u, hue, huI⟩ := ha
        obtain ⟨w, rfl⟩ := Sym2.mem_iff_exists.1 hue
        rw [mem_edgeFinset, mem_edgeSet] at he
        obtain ⟨j, hj⟩ := all u huI w he.1
        refine Or.inr (mem_biUnion.2 ⟨j, mem_univ _, mem_image.2 ⟨u, mem_filter.2 ⟨huI, ?_⟩, by rw [hj]⟩⟩)
        rw [hj]; exact he.2
    · intro he
      rcases mem_union.1 he with he | he
      · rw [away, mem_filter, mem_filter] at he
        exact mem_filter.2 ⟨he.1.1, he.2⟩
      · obtain ⟨j, -, hj⟩ := mem_biUnion.1 he
        obtain ⟨u, hu, rfl⟩ := mem_image.1 hj
        rw [mem_filter] at hu ⊢
        exact ⟨by rw [mem_edgeFinset, mem_edgeSet]; exact adj u hu.1 j, hu.2⟩
  have dj : Disjoint ((away G I).filter p) (univ.biUnion F) := by
    rw [Finset.disjoint_left]
    intro e he hF
    obtain ⟨j, -, hj⟩ := mem_biUnion.1 hF
    obtain ⟨u, hu, rfl⟩ := mem_image.1 hj
    rw [away, mem_filter, mem_filter] at he
    exact he.1.2 u (Sym2.mem_mk_left _ _) (mem_filter.1 hu).1
  rw [eq, card_union_of_disjoint dj, card_biUnion disj]
  exact congrArg _ (sum_congr rfl fun j _ => Fc j)

/-- The nodes numbered: `y` on `I`, `b` elsewhere.  If the counts add to the balanced ones, the tree is cordial. -/
theorem cordial_of_counts {h : ℕ} (I : Finset V) (nb : Fin h → V → V) (adj : ∀ u ∈ I, ∀ j, G.Adj u (nb j u))
    (all : ∀ u ∈ I, ∀ w, G.Adj u w → ∃ j, nb j u = w) (inj : ∀ u ∈ I, Function.Injective fun j => nb j u)
    (ind : ∀ u ∈ I, ∀ j, nb j u ∉ I) (b : V → A) (y : I → A) (Ns : A → ℕ)
    (near : ∀ a, Ns a ≤ Ns 0) (near' : ∀ a, Ns 0 ≤ Ns a + 1) (pos : 1 ≤ Ns 0)
    (nodes : ∀ a, (univ.filter fun u => y u = a).card + ((univ \ I).filter fun v => b v = a).card = Ns a)
    (edges : ∀ a, ∑ j, (univ.filter fun u : I => y u + b (nb j u) = a).card
      + ((away G I).filter fun e => edgeSum b e = a).card + (if a = 0 then 1 else 0) = Ns a) :
    IsCordial A G := by
  set f : V → A := fun v => if h : v ∈ I then y ⟨v, h⟩ else b v with hf
  have fI : ∀ u : I, f u = y u := fun u => by simp [hf, u.2]
  have fO : ∀ v, v ∉ I → f v = b v := fun v hv => by simp [hf, hv]
  have onI : ∀ (p : V → Prop) [DecidablePred p], (I.filter p).card = (univ.filter fun u : I => p u).card := by
    intro p _
    symm
    refine card_bij (fun u _ => u.1) (fun u hu => ?_) (fun _ _ _ _ h => Subtype.ext h) (fun v hv => ?_)
    · rw [mem_filter] at hu ⊢
      exact ⟨u.2, hu.2⟩
    · rw [mem_filter] at hv
      exact ⟨⟨v, hv.1⟩, mem_filter.2 ⟨mem_univ _, hv.2⟩, rfl⟩
  have nc : ∀ a, (univ.filter fun v => f v = a).card = Ns a := by
    intro a
    have split : univ.filter (fun v => f v = a) = (I.filter fun v => f v = a) ∪ ((univ \ I).filter fun v => f v = a) := by
      rw [← filter_union, union_sdiff_of_subset (subset_univ _)]
    rw [split, card_union_of_disjoint (disjoint_filter_filter disjoint_sdiff), onI, ← nodes a]
    congr 1
    · exact congrArg card (filter_congr fun u _ => by rw [fI u])
    · exact congrArg card (filter_congr fun v hv => by rw [fO v (mem_sdiff.1 hv).2])
  have ec : ∀ a, (G.edgeFinset.filter fun e => edgeSum f e = a).card + (if a = 0 then 1 else 0) = Ns a := by
    intro a
    rw [edges_split G I nb adj all inj ind, ← edges a, add_comm ((away G I).filter fun e => edgeSum f e = a).card]
    congr 2
    · refine sum_congr rfl fun j _ => ?_
      rw [onI]
      refine congrArg card (filter_congr fun u _ => ?_)
      rw [edgeSum_mk, fI u, fO _ (ind u u.2 j)]
    · refine congrArg card (filter_congr fun e he => ?_)
      induction e using Sym2.ind with
      | _ u v =>
        rw [away, mem_filter] at he
        rw [edgeSum_mk, edgeSum_mk, fO u (he.2 u (Sym2.mem_mk_left _ _)), fO v (he.2 v (Sym2.mem_mk_right _ _))]
  refine ⟨f, fun x z => ⟨?_, ?_⟩⟩
  · rw [nc, nc]
    exact (near x).trans (near' z)
  · have hx := ec x
    have hz := ec z
    have n1 := near x
    have n2 := near' x
    have n3 := near z
    have n4 := near' z
    by_cases x0 : x = 0 <;> by_cases z0 : z = 0
    · subst x0; subst z0; omega
    · subst x0; rw [if_pos rfl] at hx; rw [if_neg z0] at hz; omega
    · subst z0; rw [if_neg x0] at hx; rw [if_pos rfl] at hz; omega
    · rw [if_neg x0] at hx; rw [if_neg z0] at hz; omega

/-- The counts aimed at. -/
theorem exists_target (n : ℕ) (hn : Fintype.card V = n) (hn0 : 0 < n) :
    ∃ Ns : A → ℕ, (∀ a, Ns a ≤ Ns 0) ∧ (∀ a, Ns 0 ≤ Ns a + 1) ∧ 1 ≤ Ns 0 ∧ ∑ a, Ns a = n ∧
      ∀ a, |(Fintype.card A : ℤ) * Ns a - n| ≤ Fintype.card A := by
  obtain ⟨f, -, fmax, fmin⟩ := exists_balanced (A := A) (∅ : Finset V) (by rw [card_empty]; simp; omega)
  set Ns : A → ℕ := fun a => (univ.filter fun v => f v = a).card
  have total : ∑ a, Ns a = n := by
    rw [← hn, ← card_univ, card_eq_sum_card_fiberwise (f := f) (t := univ) (by simp)]
  have up : n ≤ Fintype.card A * Ns 0 := by
    rw [← total, ← card_univ, ← smul_eq_mul]
    exact sum_le_card_nsmul _ _ _ fun a _ => fmax a
  have down : Fintype.card A * Ns 0 ≤ n + Fintype.card A := by
    have h1 : ∑ _a : A, Ns 0 ≤ ∑ a, (Ns a + 1) := sum_le_sum fun a _ => fmin a
    rw [sum_add_distrib, total, sum_const, sum_const, card_univ, smul_eq_mul, smul_eq_mul, mul_one] at h1
    exact h1
  have pos : 1 ≤ Ns 0 := by
    rcases Nat.eq_zero_or_pos (Ns 0) with h | h
    · rw [h, mul_zero] at up; omega
    · exact h
  refine ⟨Ns, fmax, fmin, pos, total, fun a => ?_⟩
  have h1 : (Fintype.card A : ℤ) * Ns a ≤ Fintype.card A * Ns 0 :=
    mul_le_mul_of_nonneg_left (by exact_mod_cast fmax a) (by positivity)
  have h2 : (Fintype.card A : ℤ) * Ns 0 ≤ Fintype.card A * Ns a + Fintype.card A := by
    have : (Ns 0 : ℤ) ≤ Ns a + 1 := by exact_mod_cast fmin a
    have := mul_le_mul_of_nonneg_left this (show (0 : ℤ) ≤ Fintype.card A by positivity)
    rwa [mul_add, mul_one] at this
  have h3 : (n : ℤ) ≤ Fintype.card A * Ns 0 := by exact_mod_cast up
  have h4 : (Fintype.card A : ℤ) * Ns 0 ≤ n + Fintype.card A := by exact_mod_cast down
  rw [abs_le]
  constructor <;> omega

/-- Sum over the values of count times value. -/
theorem sum_count {ι : Type} (s : Finset ι) (g : ι → A) :
    ∑ a, (s.filter fun i => g i = a).card • a = ∑ i ∈ s, g i := by
  rw [← sum_fiberwise_of_maps_to (g := g) (s := s) (t := univ) (by simp)]
  refine sum_congr rfl fun a _ => ?_
  rw [sum_congr rfl fun i hi => (mem_filter.1 hi).2, sum_const]

end

end Cordial
