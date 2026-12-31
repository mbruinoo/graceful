import TwoStars.Order
import TwoStars.Step

/-!
# The pieces of a tree as `Piece`s
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- a tree with `S = closure A` and a set `Xl` of leaves taken out of the pieces -/
structure Cut (R : Rooted V) (A Xl : Finset V) : Prop where
  adj : ∀ a b, G.Adj a b ↔ (a ≠ R.root ∧ R.par a = b) ∨ (b ≠ R.root ∧ R.par b = a)
  rA : R.root ∈ A
  leaf : ∀ x ∈ Xl, G.degree x = 1
  dis : Disjoint Xl (R.closure A)

namespace Cut

variable {G} {R : Rooted V} {A Xl : Finset V}

/-- what is taken out -/
def S' (_ : Cut G R A Xl) : Finset V := R.closure A ∪ Xl

variable (K : Cut G R A Xl)

theorem root_S (K : Cut G R A Xl) : R.root ∈ R.closure A := mem_union_left _ K.rA

/-- the parent of a top is in `S`, not a removed leaf -/
theorem top_par {t : V} (h : t ∈ R.tops K.S') : t ∉ R.closure A ∧ t ∉ Xl ∧ t ≠ R.root ∧ R.par t ∈ R.closure A := by
  obtain ⟨_, tS, pS⟩ := mem_filter.1 h
  rw [S', mem_union, not_or] at tS
  have tr : t ≠ R.root := fun q => tS.1 (q ▸ K.root_S)
  refine ⟨tS.1, tS.2, tr, (mem_union.1 pS).resolve_right fun pX => ?_⟩
  -- a leaf has one neighbour, and that is its parent
  have d1 := K.leaf _ pX
  have pr : R.par t ≠ R.root := fun q => by
    have : R.par t ∈ R.closure A := q ▸ K.root_S
    exact disjoint_left.1 K.dis pX this
  have a1 : G.Adj (R.par t) t := (K.adj _ _).2 (Or.inr ⟨tr, rfl⟩)
  have a2 : G.Adj (R.par t) (R.par (R.par t)) := (K.adj _ _).2 (Or.inl ⟨pr, rfl⟩)
  have : t = R.par (R.par t) := by
    rw [← card_neighborFinset_eq_degree] at d1
    obtain ⟨z, hz⟩ := card_eq_one.1 d1
    have h1 : t ∈ G.neighborFinset (R.par t) := (mem_neighborFinset ..).2 a1
    have h2 : R.par (R.par t) ∈ G.neighborFinset (R.par t) := (mem_neighborFinset ..).2 a2
    rw [hz, mem_singleton] at h1 h2
    exact h1.trans h2.symm
  have d1 := R.d_par t tr
  have d2 := R.d_par _ pr
  rw [← this] at d2
  omega

theorem piece_sub {t : V} : R.piece K.S' t ⊆ R.piece (R.closure A) t := by
  intro z hz
  obtain ⟨_, zt, clean⟩ := mem_filter.1 hz
  exact mem_filter.2 ⟨mem_univ _, zt, fun y ys => clean y (mem_union_left _ ys)⟩

theorem not_mem_of_piece {t z : V} (h : z ∈ R.piece K.S' t) : z ∉ K.S' := by
  intro c
  obtain ⟨_, zt, clean⟩ := mem_filter.1 h
  exact clean z c (R.le_refl z) zt

/-- the neighbours in `S` of a node -/
def nb (_ : Cut G R A Xl) (z : V) : Finset V := (R.closure A).filter (G.Adj z)

/-- the pairs (node of the piece, neighbour in `S`) -/
def ends (t : V) : Finset (V × V) := (R.piece K.S' t ×ˢ R.closure A).filter fun p => G.Adj p.1 p.2

/-- **a piece has at most two edges to `S`**, one up from its top and at most one down -/
theorem card_ends {t : V} (h : t ∈ R.tops K.S') :
    (t, R.par t) ∈ K.ends t ∧ (K.ends t).card ≤ 2 := by
  obtain ⟨tS, tX, tr, pS⟩ := K.top_par h
  have tS' : t ∉ K.S' := by rw [S', mem_union, not_or]; exact ⟨tS, tX⟩
  have up : (t, R.par t) ∈ K.ends t :=
    mem_filter.2 ⟨mem_product.2 ⟨R.mem_piece_top tS', pS⟩, (K.adj _ _).2 (Or.inl ⟨tr, rfl⟩)⟩
  refine ⟨up, ?_⟩
  set down := (K.ends t).erase (t, R.par t) with hd
  have dn : ∀ p ∈ down, p.2 ≠ R.root ∧ R.par p.2 = p.1 ∧ p.1 ∈ R.piece K.S' t ∧ p.2 ∈ R.closure A := by
    intro p hp
    obtain ⟨ne, hp⟩ := mem_erase.1 hp
    obtain ⟨m, a⟩ := mem_filter.1 hp
    obtain ⟨m1, m2⟩ := mem_product.1 m
    rcases (K.adj _ _).1 a with ⟨r, q⟩ | ⟨r, q⟩
    swap
    · exact ⟨r, q, m1, m2⟩
    -- the neighbour is the parent of a node of the piece
    by_cases c : p.1 = t
    · exact absurd (Prod.ext c (by rw [← q, c])) ne
    · have := (R.piece_par tS' m1 c).1
      rw [q] at this
      exact absurd (mem_union_left _ m2) (K.not_mem_of_piece this)
  have one : down.card ≤ 1 := by
    refine card_le_one.2 fun p hp q hq => ?_
    obtain ⟨r1, e1, m1, s1⟩ := dn p hp
    obtain ⟨r2, e2, m2, s2⟩ := dn q hq
    have := R.one_down A K.rA t p.1 p.2 q.1 q.2 (K.piece_sub m1) (K.piece_sub m2) s1 s2 r1 r2 e1 e2
    exact Prod.ext (by rw [← e1, ← e2, this]) this
  have := card_erase_add_one up
  rw [← hd] at this
  omega

/-- the number of neighbours in `S` over all nodes of a piece -/
theorem sum_nb {t : V} : ∑ z ∈ R.piece K.S' t, (K.nb z).card = (K.ends t).card := by
  unfold ends
  rw [card_filter, sum_product]
  exact sum_congr rfl fun z _ => by rw [nb, card_filter]

variable (g : V → ℤ)

/-- the piece below `t` -/
noncomputable def toPiece {t : V} (O : R.Order K.S' t) : Piece where
  size := O.k
  par := O.up
  lt := O.lt
  tch j := if h : j < O.k then (K.nb (O.node ⟨j, h⟩)).toList.map g else []

theorem sum_nodes {t : V} (O : R.Order K.S' t) : ∑ j : Fin O.k, (K.nb (O.node j)).card = (K.ends t).card := by
  rw [← K.sum_nb]
  have : R.piece K.S' t = univ.image O.node := by
    ext z
    rw [O.mem, mem_image]
    simp
  rw [this, sum_image fun a _ b _ e => O.inj e]

/-- the node other than the top which has a neighbour in `S`, or the size if there is none -/
noncomputable def second {t : V} (O : R.Order K.S' t) : ℕ := by
  classical
  exact if h : ∃ j : Fin O.k, 0 < j.1 ∧ (K.nb (O.node j)).Nonempty then h.choose.1 else O.k

theorem mem_opts {G0 : Finset ℤ} {l : List ℤ} (len : l.length ≤ 2) (nd : l.Nodup) (m : ∀ x ∈ l, x ∈ G0) :
    l ∈ opts G0 := by
  unfold opts
  match l, len, nd, m with
  | [], _, _, _ => exact mem_insert_self _ _
  | [a], _, _, m => exact mem_insert_of_mem (mem_union_left _ (mem_image.2 ⟨a, m a (by simp), rfl⟩))
  | [a, b], _, nd, m =>
    refine mem_insert_of_mem (mem_union_right _ (mem_image.2 ⟨(a, b), mem_offDiag.2 ⟨m a (by simp), m b (by simp), ?_⟩, rfl⟩))
    simpa using nd

/-- **the piece has the shape the run needs** -/
theorem shape {t : V} (h : t ∈ R.tops K.S') (O : R.Order K.S' t) (G0 : Finset ℤ)
    (gm : ∀ s ∈ R.closure A, (∃ z ∈ R.piece K.S' t, G.Adj z s) → g s ∈ G0)
    (gi : Set.InjOn g (R.closure A)) : Shape2 G0 (K.toPiece g O) (K.second O) := by
  classical
  obtain ⟨up, two⟩ := K.card_ends h
  have tS' : t ∉ K.S' := by
    obtain ⟨a, b, _⟩ := K.top_par h
    rw [S', mem_union, not_or]; exact ⟨a, b⟩
  have inP : ∀ j, O.node j ∈ R.piece K.S' t := fun j => (O.mem _).2 ⟨j, rfl⟩
  have total := (K.sum_nodes O).trans_le two
  have top0 : 1 ≤ (K.nb (O.node ⟨0, O.k0⟩)).card := by
    rw [O.top]
    exact card_pos.2 ⟨R.par t, mem_filter.2 ⟨(mem_product.1 (mem_filter.1 up).1).2, (mem_filter.1 up).2⟩⟩
  have pair : ∀ i j : Fin O.k, i ≠ j →
      (K.nb (O.node i)).card + (K.nb (O.node j)).card ≤ 2 := by
    intro i j ne
    refine le_trans ?_ total
    rw [← sum_pair (f := fun j => (K.nb (O.node j)).card) ne]
    exact sum_le_sum_of_subset (subset_univ _)
  have single : ∀ i : Fin O.k, (K.nb (O.node i)).card ≤ 2 := fun i =>
    (single_le_sum (f := fun j => (K.nb (O.node j)).card) (fun _ _ => Nat.zero_le _) (mem_univ i)).trans total
  have tchv : ∀ j (hj : j < O.k), (K.toPiece g O).tch j = (K.nb (O.node ⟨j, hj⟩)).toList.map g :=
    fun j hj => dif_pos hj
  have len : ∀ j (hj : j < O.k), ((K.toPiece g O).tch j).length = (K.nb (O.node ⟨j, hj⟩)).card := fun j hj => by
    rw [tchv j hj, List.length_map, length_toList]
  refine ⟨fun j => ?_, O.k0, fun j j0 js jr => ?_, fun rs => ?_⟩
  · by_cases hj : j < O.k
    · rw [tchv j hj]
      refine mem_opts (by rw [List.length_map, length_toList]; exact single _) ?_ fun x hx => ?_
      · refine (nodup_toList _).map_on fun a ha b hb e => gi ?_ ?_ e
        · exact (mem_filter.1 (mem_toList.1 ha)).1
        · exact (mem_filter.1 (mem_toList.1 hb)).1
      · obtain ⟨s, hs, rfl⟩ := List.mem_map.1 hx
        obtain ⟨a, b⟩ := mem_filter.1 (mem_toList.1 hs)
        exact gm s a ⟨_, inP _, b⟩
    · rw [show (K.toPiece g O).tch j = [] from dif_neg hj]
      exact mem_insert_self _ _
  · change j < O.k at js
    rw [tchv j js]
    refine List.map_eq_nil_iff.2 (toList_eq_nil.2 (not_nonempty_iff_eq_empty.1 fun ne => jr ?_))
    have ex : ∃ j : Fin O.k, 0 < j.1 ∧ (K.nb (O.node j)).Nonempty := ⟨⟨j, js⟩, j0, ne⟩
    unfold second
    rw [dif_pos ex]
    obtain ⟨c0, cne⟩ := ex.choose_spec
    by_contra q
    have d1 : (⟨j, js⟩ : Fin O.k) ≠ ex.choose := fun e => q (congrArg Fin.val e)
    have d2 : (⟨0, O.k0⟩ : Fin O.k) ≠ ex.choose := fun e => by
      have := congrArg Fin.val e; simp at this; omega
    have d3 : (⟨0, O.k0⟩ : Fin O.k) ≠ ⟨j, js⟩ := fun e => by
      have := congrArg Fin.val e; simp at this; omega
    have : ∑ i ∈ ({⟨0, O.k0⟩, ⟨j, js⟩, ex.choose} : Finset (Fin O.k)), (K.nb (O.node i)).card ≤ 2 :=
      (sum_le_sum_of_subset (subset_univ _)).trans total
    rw [sum_insert (by simp [d2, d3]), sum_insert (by simpa using d1), sum_singleton] at this
    have := card_pos.2 cne
    have := card_pos.2 ne
    omega
  · have rs' : K.second O < O.k := rs
    unfold second at rs' ⊢
    by_cases ex : ∃ j : Fin O.k, 0 < j.1 ∧ (K.nb (O.node j)).Nonempty
    swap
    · rw [dif_neg ex] at rs'; omega
    rw [dif_pos ex]
    obtain ⟨c0, cne⟩ := ex.choose_spec
    have ne : (⟨0, O.k0⟩ : Fin O.k) ≠ ex.choose := fun e => by
      have := congrArg Fin.val e; simp at this; omega
    have := pair _ _ ne
    have := card_pos.2 cne
    refine ⟨c0, ?_, ?_⟩
    · rw [len 0 O.k0]; omega
    · rw [len _ ex.choose.2]
      simp only [Fin.eta]
      omega

end Cut

end TwoStars
