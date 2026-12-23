import Graceful.WideNode
import Graceful.Classical.Rosa
import Graceful.Classical.Gluing
import Mathlib.Combinatorics.SimpleGraph.Diam

/-!
# Diameter 4: only caterpillars have an α-labelling (Rosa 1967, Theorem 3; Huang–Kotzig–Rosa 1982, Theorem 4.1)

The middle node `z` is joined to its whole opposite class, so `wideNode_zero` leaves it at most two neighbours that are
not leaves.  Then those two and `z` are a path that every node is on or joined to.
-/

open SimpleGraph Finset

namespace GT

variable {V : Type}

/-- In a tree: two nodes in different branches at `z` are as far apart as their distances to `z` add up to. -/
theorem dist_add_of_branches {T : SimpleGraph V} (hT : T.IsTree) {z s t u w : V} (hs : T.Adj z s) (ht : T.Adj z t)
    (hst : s ≠ t) (hu : T.dist s u + 1 = T.dist z u) (hw : T.dist t w + 1 = T.dist z w) :
    T.dist u w = T.dist z u + T.dist z w := by
  classical
  obtain ⟨p, hp, lp⟩ := hT.1.exists_path_of_dist s u
  obtain ⟨q, hq, lq⟩ := hT.1.exists_path_of_dist t w
  have zp : z ∉ p.support := fun h => by
    have := (dist_le (p.dropUntil z h)).trans (p.length_dropUntil_le_length h); omega
  have zq : z ∉ q.support := fun h => by
    have := (dist_le (q.dropUntil z h)).trans (q.length_dropUntil_le_length h); omega
  have disj : ∀ x ∈ p.support, x ∉ q.support := by
    intro x hx hx'
    let r := ((p.takeUntil x hx).append (q.takeUntil x hx').reverse).bypass
    have zr : z ∉ r.support := by
      intro h
      have h := Walk.support_bypass_subset_support _ h
      rw [Walk.mem_support_append_iff, Walk.support_reverse, List.mem_reverse] at h
      rcases h with h | h
      · exact zp (p.support_takeUntil_subset_support hx h)
      · exact zq (q.support_takeUntil_subset_support hx' h)
    have h2 : (Walk.cons hs.symm (Walk.cons ht Walk.nil)).IsPath := by
      simp [Walk.cons_isPath_iff, hs.ne', ht.ne, hst]
    have := congrArg Subtype.val ((hT.2.subsingleton_path _ _).elim ⟨r, Walk.bypass_isPath _⟩ ⟨_, h2⟩)
    dsimp only at this
    rw [this] at zr
    simp at zr
  have hpath : (p.reverse.append (Walk.cons hs.symm (Walk.cons ht q))).IsPath := by
    rw [Walk.isPath_def, Walk.support_append, List.nodup_append]
    refine ⟨by rw [Walk.support_reverse, List.nodup_reverse]; exact hp.support_nodup, ?_, ?_⟩
    · simp only [Walk.support_cons, List.tail_cons, List.nodup_cons]
      exact ⟨zq, hq.support_nodup⟩
    · intro x hx y hy e
      subst e
      rw [Walk.support_reverse, List.mem_reverse] at hx
      simp only [Walk.support_cons, List.tail_cons, List.mem_cons] at hy
      rcases hy with rfl | hy
      · exact zp hx
      · exact disj x hx hy
  obtain ⟨r, hr, lr⟩ := hT.1.exists_path_of_dist u w
  have := congrArg (fun x => x.1.length) ((hT.2.subsingleton_path _ _).elim ⟨r, hr⟩ ⟨_, hpath⟩)
  simp only [Walk.length_append, Walk.length_reverse, Walk.length_cons] at this
  omega

/-- The first step towards `w`. -/
theorem exists_step {T : SimpleGraph V} (hT : T.Connected) {z w : V} (h : z ≠ w) :
    ∃ t, T.Adj z t ∧ T.dist t w + 1 = T.dist z w := by
  obtain ⟨p, hp⟩ := hT.exists_walk_length_eq_dist z w
  cases p with
  | nil => exact absurd rfl h
  | cons hzt q =>
    rename_i t
    refine ⟨t, hzt, ?_⟩
    have h1 := dist_le q
    have h2 := hT.dist_triangle (u := z) (v := t) (w := w)
    rw [Walk.length_cons] at hp
    rw [dist_eq_one_iff_adj.2 hzt] at h2
    omega

/-- **Rosa 1967, Theorem 3** = Huang–Kotzig–Rosa 1982, Theorem 4.1. -/
theorem rosa3 : Classical.Rosa1967_Theorem3 := by
  classical
  intro V _ T hT hd hcat hα
  obtain ⟨c, p, hp⟩ := exists_isAlpha_iff.1 hα
  have : Nonempty V := hT.1.nonempty
  have hle : ∀ x y, T.dist x y ≤ 4 := fun x y =>
    hd ▸ dist_le_diam (connected_iff_ediam_ne_top.1 hT.1)
  obtain ⟨u, v, huv⟩ := T.exists_dist_eq_diam
  rw [hd] at huv
  obtain ⟨P, hP⟩ := hT.1.exists_walk_length_eq_dist u v
  rw [huv] at hP
  -- the path `u a z b v`
  obtain ⟨a, z, b, h1, h2, h3, h4⟩ : ∃ a z b, T.Adj u a ∧ T.Adj a z ∧ T.Adj z b ∧ T.Adj b v := by
    match P, hP with
    | .cons h1 (.cons h2 (.cons h3 (.cons h4 .nil))), _ => exact ⟨_, _, _, h1, h2, h3, h4⟩
  have d1 := dist_eq_one_iff_adj.2 h1
  have d2 := dist_eq_one_iff_adj.2 h2
  have d3 := dist_eq_one_iff_adj.2 h3
  have d4 := dist_eq_one_iff_adj.2 h4
  have t1 := hT.1.dist_triangle (u := u) (v := a) (w := z)
  have t2 := hT.1.dist_triangle (u := z) (v := b) (w := v)
  have t3 := hT.1.dist_triangle (u := u) (v := z) (w := v)
  have t4 := hT.1.dist_triangle (u := u) (v := a) (w := v)
  have hab : a ≠ b := by rintro rfl; omega
  have ua : T.dist a u + 1 = T.dist z u := by rw [dist_comm, dist_comm (u := z)]; omega
  have vb : T.dist b v + 1 = T.dist z v := by omega
  have hzu : T.dist z u = 2 := by rw [dist_comm]; omega
  -- `z` is the centre
  have hz : ∀ w, T.dist z w ≤ 2 := by
    intro w
    by_contra hw
    have hne : z ≠ w := by rintro rfl; simp at hw
    obtain ⟨t, ht, e⟩ := exists_step hT.1 hne
    by_cases hat : a = t
    · have := dist_add_of_branches hT h3 ht (fun h => hab (hat.trans h.symm)) vb e
      have := hle v w; omega
    · have := dist_add_of_branches hT h2.symm ht hat ua e
      have := hle u w; omega
  -- `z` is joined to its whole opposite class
  have hk : deg T z = cls c (!c z) := by
    rw [deg, Set.ncard_eq_toFinset_card']
    unfold cls; congr 1
    ext w
    simp only [Set.mem_toFinset, mem_neighborSet, mem_filter, mem_univ, true_and]
    constructor
    · intro h; exact Bool.eq_not.2 (hp.proper z w h).symm
    · intro h
      have h5 := (hp.proper.iff_even hT.1 z w).not.1 (Bool.eq_not.1 h)
      have h6 := hz w
      rw [Nat.not_even_iff_odd] at h5
      obtain ⟨k, hk⟩ := h5
      exact dist_eq_one_iff_adj.1 (by omega)
  have hN := wideNode_zero hp hT.1 z hk
  have ha : a ∈ innerNbrs T z := mem_filter.2 ⟨mem_univ _, h2.symm, u, by rintro rfl; simp at hzu, h1⟩
  have hb : b ∈ innerNbrs T z := mem_filter.2 ⟨mem_univ _, h3, v, by rintro rfl; simp at vb, h4.symm⟩
  have hNab : ({a, b} : Finset V) = innerNbrs T z :=
    eq_of_subset_of_card_le (by intro x hx; rcases mem_insert.1 hx with rfl | hx
                                · exact ha
                                · rwa [mem_singleton.1 hx])
      (by rw [card_pair hab]; exact hN)
  -- the path `a z b`
  refine hcat ⟨hT, a, b, .cons h2 (.cons h3 .nil), by simp [Walk.cons_isPath_iff, h2.ne, h3.ne, hab], fun w => ?_⟩
  simp only [Walk.support_cons, Walk.support_nil, List.mem_cons, List.not_mem_nil, or_false]
  by_cases hw : z = w
  · exact .inl (.inr (.inl hw.symm))
  obtain ⟨t, ht, e⟩ := exists_step hT.1 hw
  have := hz w
  rcases Nat.lt_or_ge (T.dist z w) 2 with h5 | h5
  · have : t = w := hT.1.dist_eq_zero_iff.1 (by omega)
    subst this
    exact .inr ⟨z, .inr (.inl rfl), ht.symm⟩
  · have htw : T.Adj t w := dist_eq_one_iff_adj.1 (by omega)
    have : t ∈ innerNbrs T z := mem_filter.2 ⟨mem_univ _, ht, w, Ne.symm hw, htw.symm⟩
    rw [← hNab, mem_insert, mem_singleton] at this
    exact .inr ⟨t, by tauto, htw.symm⟩

/-- The same statement, under its other name. -/
theorem hkr41 : Classical.HuangKotzigRosa1982_Theorem41 := rosa3

end GT

#print axioms GT.rosa3
#print axioms GT.hkr41
