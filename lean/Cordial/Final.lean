import Mathlib
import Cordial.Theorem

/-!
# The free nodes in a tree, and the theorem
-/

open SimpleGraph Finset

namespace Cordial

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-! ## Facts about trees -/

theorem no_square (hG : G.IsTree) {b u x y : V} (bx : G.Adj b x) (by' : G.Adj b y) (ux : G.Adj u x)
    (uy : G.Adj u y) (xy : x ≠ y) : b = u := by
  by_contra bu
  let p : G.Walk x y := .cons bx.symm (.cons by' .nil)
  let q : G.Walk x y := .cons ux.symm (.cons uy .nil)
  have hp : p.IsPath := by
    simp [p, Walk.cons_isPath_iff, xy, bx.ne', by'.ne]
  have hq : q.IsPath := by
    simp [q, Walk.cons_isPath_iff, xy, ux.ne', uy.ne]
  have := hG.isAcyclic.path_unique ⟨p, hp⟩ ⟨q, hq⟩
  have := congrArg (fun w : G.Path x y => w.1.support) this
  simp [p, q] at this
  exact bu this

theorem no_triangle (hG : G.IsTree) {u a b : V} (ua : G.Adj u a) (ub : G.Adj u b) : ¬ G.Adj a b := by
  intro ab
  let p : G.Walk a b := .cons ab .nil
  let q : G.Walk a b := .cons ua.symm (.cons ub .nil)
  have hp : p.IsPath := by
    simp [p, Walk.cons_isPath_iff, ab.ne]
  have hq : q.IsPath := by
    simp [q, Walk.cons_isPath_iff, ua.ne', ub.ne, ab.ne]
  have := hG.isAcyclic.path_unique ⟨p, hp⟩ ⟨q, hq⟩
  have := congrArg (fun w : G.Path a b => w.1.length) this
  simp [p, q] at this

/-- The leaves. -/
def leaves : Finset V := univ.filter fun v => G.degree v = 1

theorem degree_pos_tree (hG : G.IsTree) (h : 2 ≤ Fintype.card V) (v : V) : 0 < G.degree v := by
  have : Nontrivial V := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  exact hG.connected.preconnected.degree_pos_of_nontrivial v

/-! ## Few leaves: many nodes deep inside long paths -/

/-- All nodes within 2 steps of `u` have degree 2. -/
def Deep (u : V) : Prop :=
  G.degree u = 2 ∧ ∀ v, G.Adj u v → G.degree v = 2 ∧ ∀ w, G.Adj v w → G.degree w = 2

/-- The nodes next to a set. -/
def nbhd (S : Finset V) : Finset V := S.biUnion fun s => G.neighborFinset s

theorem card_nbhd (S : Finset V) : (nbhd G S).card ≤ ∑ s ∈ S, G.degree s :=
  card_biUnion_le.trans (le_of_eq (sum_congr rfl fun s _ => card_neighborFinset_eq_degree G s))

theorem many_deep (hG : G.IsTree) (h2 : 2 ≤ Fintype.card V) [DecidablePred (Deep G)] :
    Fintype.card V ≤ (univ.filter (Deep G)).card + 18 * (leaves G).card := by
  set L := (leaves G).card with hL
  set B0 : Finset V := univ.filter fun v => G.degree v ≠ 2 with hB0
  set hi : Finset V := univ.filter fun v => 3 ≤ G.degree v with hhi
  have split : B0 = leaves G ∪ hi := by
    ext v
    have := degree_pos_tree G hG h2 v
    simp only [hB0, hhi, leaves, mem_filter, mem_univ, true_and, mem_union]
    omega
  have disj : Disjoint (leaves G) hi := by
    rw [Finset.disjoint_left]
    intro v h1 h3
    simp only [hhi, leaves, mem_filter, mem_univ, true_and] at h1 h3
    omega
  -- the sum of `degree - 2` over all nodes is `-2`
  have total : ∑ v, ((G.degree v : ℤ) - 2) = -2 := by
    rw [sum_sub_distrib, sum_const, card_univ]
    have h1 := G.sum_degrees_eq_twice_card_edges
    have h3 := hG.card_edgeFinset
    have h4 : ∑ v, (G.degree v : ℤ) = 2 * (G.edgeFinset.card : ℤ) := by exact_mod_cast h1
    rw [h4, nsmul_eq_mul]
    omega
  have part : ∑ v ∈ leaves G, ((G.degree v : ℤ) - 2) + ∑ v ∈ hi, ((G.degree v : ℤ) - 2) = -2 := by
    rw [← sum_union disj, ← split, ← total]
    refine sum_subset (subset_univ _) fun v _ hv => ?_
    simp only [hB0, mem_filter, mem_univ, true_and, ne_eq, not_not] at hv
    rw [hv]; rfl
  have lsum : ∑ v ∈ leaves G, ((G.degree v : ℤ) - 2) = -L := by
    rw [sum_congr rfl (g := fun _ => (-1 : ℤ)) fun v hv => by rw [(mem_filter.1 hv).2]; rfl]
    simp [hL]
  have hsum : ∑ v ∈ hi, ((G.degree v : ℤ) - 2) = L - 2 := by omega
  have hdeg : ∑ v ∈ hi, G.degree v + 6 ≤ 3 * L := by
    have h1 : ∑ v ∈ hi, (G.degree v : ℤ) ≤ ∑ v ∈ hi, 3 * ((G.degree v : ℤ) - 2) := by
      refine sum_le_sum fun v hv => ?_
      have := (mem_filter.1 hv).2
      omega
    rw [← mul_sum, hsum] at h1
    have h3 : ((∑ v ∈ hi, G.degree v : ℕ) : ℤ) = ∑ v ∈ hi, (G.degree v : ℤ) := by push_cast; rfl
    omega
  have hicard : hi.card ≤ L := by
    have h1 : ∑ _v ∈ hi, (1 : ℤ) ≤ ∑ v ∈ hi, ((G.degree v : ℤ) - 2) := by
      refine sum_le_sum fun v hv => ?_
      have := (mem_filter.1 hv).2
      omega
    rw [hsum, sum_const, nsmul_eq_mul, mul_one] at h1
    omega
  have B0deg : ∑ v ∈ B0, G.degree v ≤ 4 * L := by
    rw [split, sum_union disj]
    have : ∑ v ∈ leaves G, G.degree v = L := by
      rw [hL, card_eq_sum_ones]
      exact sum_congr rfl fun v hv => (mem_filter.1 hv).2
    omega
  have B0card : B0.card ≤ 2 * L := by
    rw [split]
    exact (card_union_le _ _).trans (by omega)
  set B1 := B0 ∪ nbhd G B0 with hB1
  have N0 : (nbhd G B0).card ≤ 4 * L := (card_nbhd G B0).trans B0deg
  have B1card : B1.card ≤ 6 * L := (card_union_le _ _).trans (by omega)
  have B1deg : ∑ v ∈ B1, G.degree v ≤ 12 * L := by
    have e : B1 = B0 ∪ (nbhd G B0 \ B0) := by rw [hB1, union_sdiff_self_eq_union]
    rw [e, sum_union disjoint_sdiff]
    have h1 : ∑ v ∈ nbhd G B0 \ B0, G.degree v ≤ (nbhd G B0 \ B0).card * 2 := by
      refine sum_le_card_nsmul _ _ 2 fun v hv => ?_
      have := (mem_sdiff.1 hv).2
      simp only [hB0, mem_filter, mem_univ, true_and, ne_eq, not_not] at this
      omega
    have h3 : (nbhd G B0 \ B0).card ≤ 4 * L := (card_le_card sdiff_subset).trans N0
    omega
  set B2 := B1 ∪ nbhd G B1 with hB2
  have B2card : B2.card ≤ 18 * L :=
    (card_union_le _ _).trans (by have := (card_nbhd G B1).trans B1deg; omega)
  have cover : univ ⊆ univ.filter (Deep G) ∪ B2 := by
    intro u _
    rw [mem_union, mem_filter]
    by_cases hu : u ∈ B2
    · exact Or.inr hu
    refine Or.inl ⟨mem_univ _, ?_⟩
    have two : ∀ v, v ∉ B0 → G.degree v = 2 := fun v hv => by
      by_contra h
      exact hv (mem_filter.2 ⟨mem_univ _, h⟩)
    have u1 : u ∉ B1 := fun h => hu (mem_union_left _ h)
    have step : ∀ (S : Finset V) v w, v ∈ S → G.Adj v w → w ∈ nbhd G S := fun S v w hv h =>
      mem_biUnion.2 ⟨v, hv, by simpa using h⟩
    refine ⟨two u fun h => u1 (mem_union_left _ h), fun v uv => ?_⟩
    have v1 : v ∉ B1 := fun h => hu (mem_union_right _ (step _ _ _ h uv.symm))
    refine ⟨two v fun h => v1 (mem_union_left _ h), fun w vw => two w fun h => ?_⟩
    exact v1 (mem_union_right _ (step _ _ _ h vw.symm))
  have := (card_le_card cover).trans (card_union_le _ _)
  rw [card_univ] at this
  omega

/-- Within 3 steps of `u`. -/
def ball (u : V) : Finset V :=
  {u} ∪ nbhd G {u} ∪ nbhd G (nbhd G {u}) ∪ nbhd G (nbhd G (nbhd G {u}))

theorem card_ball (u : V) (hu : Deep G u) : (ball G u).card ≤ 15 := by
  have n1 : ∀ v ∈ nbhd G {u}, G.Adj u v := by
    intro v hv
    simpa [nbhd] using hv
  have c1 : (nbhd G {u}).card ≤ 2 := (card_nbhd G _).trans (by simp [hu.1])
  have c2 : (nbhd G (nbhd G {u})).card ≤ 4 := by
    refine (card_nbhd G _).trans ((sum_le_card_nsmul _ _ 2 fun v hv => ?_).trans ?_)
    · exact (hu.2 v (n1 v hv)).1.le
    · rw [smul_eq_mul]; omega
  have c3 : (nbhd G (nbhd G (nbhd G {u}))).card ≤ 8 := by
    refine (card_nbhd G _).trans ((sum_le_card_nsmul _ _ 2 fun w hw => ?_).trans ?_)
    · obtain ⟨v, hv, hvw⟩ := mem_biUnion.1 hw
      exact ((hu.2 v (n1 v hv)).2 w (by simpa using hvw)).le
    · rw [smul_eq_mul]; omega
  unfold ball
  refine (card_union_le _ _).trans ?_
  refine le_trans (Nat.add_le_add_right (card_union_le _ _) _) ?_
  refine le_trans (Nat.add_le_add_right (Nat.add_le_add_right (card_union_le _ _) _) _) ?_
  rw [card_singleton]; omega

theorem mem_ball1 {u a : V} (h : G.Adj u a) : a ∈ ball G u := by
  have : a ∈ nbhd G {u} := by simpa [nbhd] using h
  exact mem_union_left _ (mem_union_left _ (mem_union_right _ this))

theorem mem_ball2 {u a b : V} (h : G.Adj u a) (h' : G.Adj a b) : b ∈ ball G u := by
  have : a ∈ nbhd G {u} := by simpa [nbhd] using h
  have : b ∈ nbhd G (nbhd G {u}) := mem_biUnion.2 ⟨a, this, by simpa using h'⟩
  exact mem_union_left _ (mem_union_right _ this)

theorem mem_ball3 {u a b c : V} (h : G.Adj u a) (h' : G.Adj a b) (h'' : G.Adj b c) : c ∈ ball G u := by
  have : a ∈ nbhd G {u} := by simpa [nbhd] using h
  have : b ∈ nbhd G (nbhd G {u}) := mem_biUnion.2 ⟨a, this, by simpa using h'⟩
  have : c ∈ nbhd G (nbhd G (nbhd G {u})) := mem_biUnion.2 ⟨b, this, by simpa using h''⟩
  exact mem_union_right _ this

theorem ball_symm {u v : V} (h : v ∈ ball G u) : u ∈ ball G v := by
  unfold ball at h
  rcases mem_union.1 h with h | h
  rcases mem_union.1 h with h | h
  rcases mem_union.1 h with h | h
  · rw [mem_singleton] at h
    subst h
    exact mem_union_left _ (mem_union_left _ (mem_union_left _ (mem_singleton_self _)))
  · exact mem_ball1 G (by simpa [nbhd] using h : G.Adj u v).symm
  · obtain ⟨a, ha, hv⟩ := mem_biUnion.1 h
    have ua : G.Adj u a := by simpa [nbhd] using ha
    have av : G.Adj a v := by simpa using hv
    exact mem_ball2 G av.symm ua.symm
  · obtain ⟨b, hb, hv⟩ := mem_biUnion.1 h
    obtain ⟨a, ha, hab⟩ := mem_biUnion.1 hb
    have ua : G.Adj u a := by simpa [nbhd] using ha
    have ab : G.Adj a b := by simpa using hab
    have bv : G.Adj b v := by simpa using hv
    exact mem_ball3 G bv.symm ab.symm ua.symm

/-- Many deep nodes, far apart. -/
theorem exists_spread [DecidablePred (Deep G)] :
    ∃ I : Finset V, (∀ u ∈ I, Deep G u) ∧ (∀ u ∈ I, ∀ v ∈ I, v ∈ ball G u → u = v) ∧
      (univ.filter (Deep G)).card ≤ 15 * I.card := by
  classical
  set C : Finset (Finset V) := univ.filter fun I => (∀ u ∈ I, Deep G u) ∧ ∀ u ∈ I, ∀ v ∈ I, v ∈ ball G u → u = v
  obtain ⟨I, hI, hmax⟩ := exists_max_image C card ⟨∅, by simp [C]⟩
  rw [mem_filter] at hI
  refine ⟨I, hI.2.1, hI.2.2, ?_⟩
  have cover : univ.filter (Deep G) ⊆ I.biUnion (ball G) := by
    intro w hw
    rw [mem_filter] at hw
    by_contra hcon
    have far : ∀ u ∈ I, w ∉ ball G u := fun u hu h => hcon (mem_biUnion.2 ⟨u, hu, h⟩)
    have wI : w ∉ I := fun h => far w h (mem_union_left _ (mem_union_left _ (mem_union_left _ (mem_singleton_self _))))
    have : insert w I ∈ C := by
      refine mem_filter.2 ⟨mem_univ _, ?_, ?_⟩
      · intro u hu
        rcases mem_insert.1 hu with rfl | hu
        exacts [hw.2, hI.2.1 u hu]
      · intro u hu v hv h
        rcases mem_insert.1 hu with e1 | hu <;> rcases mem_insert.1 hv with e2 | hv
        · rw [e1, e2]
        · rw [e1] at h
          exact absurd (ball_symm G h) (far v hv)
        · rw [e2] at h
          exact absurd h (far u hu)
        · exact hI.2.2 u hu v hv h
    have := hmax _ this
    rw [card_insert_of_notMem wI] at this
    omega
  refine (card_le_card cover).trans (card_biUnion_le.trans ?_)
  refine (sum_le_card_nsmul _ _ 15 fun u hu => card_ball G u (hI.2.1 u hu)).trans ?_
  rw [smul_eq_mul, mul_comm]

/-! ## The arithmetic -/

theorem down {k s x lo : ℕ} (hk : 0 < k) (h1 : s ≤ lo / k) (h2 : lo ≤ k * x) : s ≤ x := by
  have h3 : k * s ≤ k * x := (Nat.mul_le_mul_left k h1).trans ((Nat.mul_div_le lo k).trans h2)
  exact Nat.le_of_mul_le_mul_left h3 hk

/-- A quotient with what it leaves. -/
theorem quot (a k : ℕ) (hk : 0 < k) : k * (a / k) ≤ a ∧ a < k * (a / k) + k :=
  ⟨Nat.mul_div_le a k, by have := Nat.lt_mul_div_succ a hk; rwa [Nat.mul_add, mul_one] at this⟩

theorem near_bounds {k x t : ℕ} {m : ℕ} (h : |(k : ℤ) * x - m| < t) : m < k * x + t ∧ k * x < m + t := by
  rw [abs_lt] at h
  constructor
  · have : (m : ℤ) < (k * x + t : ℕ) := by push_cast; omega
    exact_mod_cast this
  · have : ((k * x : ℕ) : ℤ) < (m + t : ℕ) := by push_cast; omega
    exact_mod_cast this

end Cordial
