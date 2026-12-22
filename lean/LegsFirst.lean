import Mathlib.Combinatorics.SimpleGraph.Acyclic
import Mathlib.Combinatorics.SimpleGraph.Metric
import Mathlib.Data.Finset.Card

/-!
# Legs first, leaves last: the order lemma (README §38, src/join/WRITEUP.md §1, Lemma 1)

Take a tree `G` and a node `v`.  Nodes are taken off one at a time; `S` is the set of nodes still there, and all
words below (degree, leaf, …) are about the graph on `S`.

* If some leaf not on `v` sits on a node with another branch (degree 3 or more), take such a leaf off
  (`InnerStep`).
* If there is no such leaf, take off any leaf not on `v` (`TipStep`); its node then has degree 2, so it is a tip.

Nothing here is about labels.
-/

open SimpleGraph

namespace LegsFirst

open scoped Classical

variable {V : Type} {G : SimpleGraph V} {v : V} {S S' : Finset V}

/-- Degree of `x` in the graph on `S`. -/
noncomputable def deg (G : SimpleGraph V) (S : Finset V) (x : V) : ℕ := (S.filter (G.Adj x)).card

/-- `y` is a leaf of the graph on `S`. -/
def Leaf (G : SimpleGraph V) (S : Finset V) (y : V) : Prop := y ∈ S ∧ deg G S y = 1

/-- `y` is a leaf that is not on `v`: it is not `v` itself and not joined to `v`. -/
def OffLeaf (G : SimpleGraph V) (v : V) (S : Finset V) (y : V) : Prop := Leaf G S y ∧ y ≠ v ∧ ¬ G.Adj v y

/-- `y` is a leaf not on `v`, and its node `p` has another branch. -/
def Branchy (G : SimpleGraph V) (v : V) (S : Finset V) (y : V) : Prop :=
  OffLeaf G v S y ∧ ∃ p ∈ S, G.Adj y p ∧ 3 ≤ deg G S p

/-- First rule: take off a leaf not on `v` whose node has another branch. -/
def InnerStep (G : SimpleGraph V) (v : V) (S S' : Finset V) : Prop := ∃ y, Branchy G v S y ∧ S' = S.erase y

/-- Second rule, only when the first does not apply: take off a leaf not on `v`. -/
def TipStep (G : SimpleGraph V) (v : V) (S S' : Finset V) : Prop :=
  (∀ z, ¬ Branchy G v S z) ∧ ∃ y, OffLeaf G v S y ∧ S' = S.erase y

/-- One step of the order. -/
def Step (G : SimpleGraph V) (v : V) (S S' : Finset V) : Prop := InnerStep G v S S' ∨ TipStep G v S S'

/-- The graph on `S` is a tree and contains `v`. -/
def TreeOn (G : SimpleGraph V) (v : V) (S : Finset V) : Prop := v ∈ S ∧ (G.induce (S : Set V)).IsTree

/-- The graph on `S` is a star at `v`: every other node is joined to `v`. -/
def Star (G : SimpleGraph V) (v : V) (S : Finset V) : Prop := ∀ x ∈ S, x ≠ v → G.Adj v x

/-! ### Small facts -/

theorem Step.exists_leaf (h : Step G v S S') : ∃ y, OffLeaf G v S y ∧ S' = S.erase y := by
  rcases h with ⟨y, hy, e⟩ | ⟨-, y, hy, e⟩
  · exact ⟨y, hy.1, e⟩
  · exact ⟨y, hy, e⟩

/-- A leaf has exactly one neighbour in `S`. -/
theorem Leaf.nbr {y : V} (h : Leaf G S y) : ∃ p ∈ S, G.Adj y p ∧ ∀ z ∈ S, G.Adj y z → z = p := by
  obtain ⟨p, hp⟩ := Finset.card_eq_one.1 h.2
  have h1 : ∀ z, z ∈ S ∧ G.Adj y z ↔ z = p := fun z => by
    rw [← Finset.mem_filter, hp, Finset.mem_singleton]
  exact ⟨p, ((h1 p).2 rfl).1, ((h1 p).2 rfl).2, fun z a b => (h1 z).1 ⟨a, b⟩⟩

/-- Taking `y` off lowers the degree of its neighbours by one and changes no other degree. -/
theorem deg_erase (G : SimpleGraph V) (S : Finset V) {y : V} (hy : y ∈ S) (x : V) :
    deg G S x = deg G (S.erase y) x + if G.Adj x y then 1 else 0 := by
  unfold deg
  rw [Finset.filter_erase]
  split_ifs with h
  · rw [Finset.card_erase_add_one (Finset.mem_filter.2 ⟨hy, h⟩)]
  · rw [Finset.erase_eq_of_notMem (by simp [h]), add_zero]

/-- In a connected graph a set of nodes containing one of them and closed under neighbours contains all. -/
theorem closed_all (h : (G.induce (S : Set V)).Connected) {P : V → Prop} {a b : V} (ha : a ∈ S) (hb : b ∈ S)
    (hP : P a) (hc : ∀ x ∈ S, P x → ∀ z ∈ S, G.Adj x z → P z) : P b := by
  obtain ⟨w⟩ := h.preconnected ⟨a, ha⟩ ⟨b, hb⟩
  have key : ∀ (x z : (S : Set V)) (_ : (G.induce (S : Set V)).Walk x z), P x → P z := by
    intro x z w
    induction w with
    | nil => exact id
    | @cons x y z hxy _ ih => exact fun hx => ih (hc x x.2 hx y y.2 hxy)
  exact key _ _ w hP

/-! ### What one step keeps -/

/-- Taking off a leaf not on `v` leaves a tree that contains `v`. -/
theorem TreeOn.erase {y : V} (h : TreeOn G v S) (hy : OffLeaf G v S y) : TreeOn G v (S.erase y) := by
  obtain ⟨hv, hT⟩ := h
  obtain ⟨⟨hyS, hd⟩, hyv, -⟩ := hy
  obtain ⟨p, hpS, hyp, hu⟩ := Leaf.nbr ⟨hyS, hd⟩
  refine ⟨Finset.mem_erase.2 ⟨hyv.symm, hv⟩, ?_, ?_⟩
  · have hdeg : (G.induce (S : Set V)).degree ⟨y, hyS⟩ = 1 := by
      rw [degree_eq_one_iff_existsUnique_adj]
      exact ⟨⟨p, hpS⟩, hyp, fun z hz => Subtype.ext (hu z z.2 hz)⟩
    have hc := hT.1.induce_compl_singleton_of_degree_eq_one hdeg
    refine hc.map (H := G.induce ((S.erase y : Finset V) : Set V))
      ⟨fun x => ⟨x.1.1, ?_⟩, fun h => h⟩ ?_
    · have := x.2
      simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at this
      exact Finset.mem_coe.2 (Finset.mem_erase.2 ⟨fun e => this (Subtype.ext e), x.1.2⟩)
    · rintro ⟨x, hx⟩
      have hx' := Finset.mem_erase.1 (Finset.mem_coe.1 hx)
      exact ⟨⟨⟨x, hx'.2⟩, fun e => hx'.1 (congrArg Subtype.val e)⟩, rfl⟩
  · exact hT.2.comap (G := G.induce ((S.erase y : Finset V) : Set V))
      ⟨fun x => ⟨x.1, Finset.mem_of_mem_erase x.2⟩, fun h => h⟩
      (fun a b h => Subtype.ext (Subtype.mk.inj h))

theorem Step.treeOn (h : TreeOn G v S) (hs : Step G v S S') : TreeOn G v S' := by
  obtain ⟨y, hy, rfl⟩ := hs.exists_leaf
  exact h.erase hy

/-- **No step changes the degree of `v`.** -/
theorem Step.deg_eq (hs : Step G v S S') : deg G S' v = deg G S v := by
  obtain ⟨y, hy, rfl⟩ := hs.exists_leaf
  rw [deg_erase G S hy.1.1 v, ite_eq_right hy.2.2, add_zero]

/-- After an inner step the node `p` that lost its leaf is not a leaf (it keeps two neighbours). -/
theorem InnerStep.not_leaf (hs : InnerStep G v S S') :
    ∃ y p, OffLeaf G v S y ∧ S' = S.erase y ∧ p ∈ S' ∧ G.Adj y p ∧ 2 ≤ deg G S' p := by
  obtain ⟨y, ⟨hy, p, hp, hyp, h3⟩, rfl⟩ := hs
  have := deg_erase G S hy.1.1 p
  rw [ite_eq_left hyp.symm] at this
  exact ⟨y, p, hy, rfl, Finset.mem_erase.2 ⟨hyp.ne', hp⟩, hyp, by omega⟩

/-- In a tip step the leaf taken off really is a tip: its node has degree 2, and becomes a leaf. -/
theorem TipStep.tip (h : TreeOn G v S) (hs : TipStep G v S S') :
    ∃ y p, OffLeaf G v S y ∧ S' = S.erase y ∧ p ∈ S' ∧ G.Adj y p ∧ p ≠ v ∧ deg G S p = 2 ∧ deg G S' p = 1 := by
  obtain ⟨hno, y, hy, rfl⟩ := hs
  obtain ⟨p, hpS, hyp, hu⟩ := hy.1.nbr
  have hpv : p ≠ v := fun e => hy.2.2 (e ▸ hyp.symm)
  have h2 : ¬ 3 ≤ deg G S p := fun h3 => hno y ⟨hy, p, hpS, hyp, h3⟩
  have hd := deg_erase G S hy.1.1 p
  rw [ite_eq_left hyp.symm] at hd
  have h0 : deg G (S.erase y) p ≠ 0 := by
    intro h0
    have hP : v = y ∨ v = p := by
      refine closed_all h.2.1 (P := fun x => x = y ∨ x = p) hy.1.1 h.1 (Or.inl rfl) ?_
      rintro x - (rfl | rfl) z hz hxz
      · exact Or.inr (hu z hz hxz)
      · by_contra hne
        have : z ∈ (S.erase y).filter (G.Adj x) :=
          Finset.mem_filter.2 ⟨Finset.mem_erase.2 ⟨fun e => hne (Or.inl e), hz⟩, hxz⟩
        rw [Finset.card_eq_zero.1 h0] at this
        exact absurd this (Finset.notMem_empty z)
    exact hP.elim (fun e => hy.2.1 e.symm) (fun e => hpv e.symm)
  exact ⟨y, p, hy, rfl, Finset.mem_erase.2 ⟨hyp.ne', hpS⟩, hyp, hpv, by omega, by omega⟩

/-- **After a tip step no node but `v` has two leaf neighbours** (leaves other than `v` itself). -/
theorem TipStep.no_two_leaves (h : TreeOn G v S) (hs : TipStep G v S S') {w a b : V} (hw : w ∈ S')
    (hwv : w ≠ v) (ha : Leaf G S' a) (hb : Leaf G S' b) (hav : a ≠ v) (hbv : b ≠ v)
    (hwa : G.Adj w a) (hwb : G.Adj w b) : a = b := by
  by_contra hab
  obtain ⟨y, p, hy, rfl, hpS', hyp, hpv, hp2, hp1⟩ := hs.tip h
  obtain ⟨hno, -⟩ := hs
  obtain ⟨p', hp'S, hyp', hu⟩ := hy.1.nbr
  obtain rfl : p = p' := hu p (Finset.mem_of_mem_erase hpS') hyp
  -- one of `a`, `b` is not `p`; call it `b`
  wlog hbp : b ≠ p generalizing a b
  · push Not at hbp
    exact this (a := b) (b := a) (ha := hb) (hb := ha) (hav := hbv) (hbv := hav) (hwa := hwb) (hwb := hwa)
      (hab := Ne.symm hab) (hbp := fun e => hab (e.trans hbp.symm))
  have hwS := Finset.mem_of_mem_erase hw
  have haS := Finset.mem_of_mem_erase ha.1
  have hbS := Finset.mem_of_mem_erase hb.1
  -- `b` was already a leaf of `S`, not on `v`
  have hby : ¬ G.Adj b y := fun e => hbp (hu b hbS e.symm)
  have hbL : Leaf G S b := by
    refine ⟨hbS, ?_⟩
    rw [deg_erase G S hy.1.1 b, ite_eq_right hby, add_zero]; exact hb.2
  obtain ⟨w', hw'S, hbw', hub⟩ := hbL.nbr
  obtain rfl : w = w' := hub w hwS hwb.symm
  have hbO : OffLeaf G v S b := ⟨hbL, hbv, fun e => hwv (hub v h.1 e.symm).symm⟩
  -- so `w` has no third neighbour
  have hw2 : ¬ 3 ≤ deg G S w := fun h3 => hno b ⟨hbO, w, hwS, hwb.symm, h3⟩
  have hwn : ∀ z ∈ S, G.Adj w z → z = a ∨ z = b := by
    intro z hz hwz
    by_contra hne
    push Not at hne
    apply hw2
    have hsub : ({z, a, b} : Finset V) ⊆ S.filter (G.Adj w) := by
      intro x hx
      simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl | rfl <;> simp_all
    have hc : ({z, a, b} : Finset V).card = 3 := by
      rw [Finset.card_insert_of_notMem (by simp [hne.1, hne.2]), Finset.card_pair hab]
    rw [← hc]
    exact Finset.card_le_card hsub
  -- `a` has only the neighbours `w` and (if `a = p`) `y`
  obtain ⟨w'', -, haw'', hua⟩ := ha.nbr
  obtain rfl : w = w'' := hua w hw hwa.symm
  have hP : v = w ∨ v = a ∨ v = b ∨ (v = y ∧ p = a) := by
    refine closed_all h.2.1 (P := fun x => x = w ∨ x = a ∨ x = b ∨ (x = y ∧ p = a)) hwS h.1 (Or.inl rfl) ?_
    rintro x - (rfl | rfl | rfl | ⟨rfl, e⟩) z hz hxz
    · rcases hwn z hz hxz with e | e
      · exact .inr (.inl e)
      · exact .inr (.inr (.inl e))
    · by_cases e : z = y
      · exact .inr (.inr (.inr ⟨e, (hu _ haS (e ▸ hxz.symm)).symm⟩))
      · exact .inl (hua z (Finset.mem_erase.2 ⟨e, hz⟩) hxz)
    · exact .inl (hub z hz hxz)
    · exact .inr (.inl ((hu z hz hxz).trans e))
  rcases hP with e | e | e | ⟨e, -⟩
  · exact hwv e.symm
  · exact hav e.symm
  · exact hbv e.symm
  · exact hy.2.1 e.symm

/-! ### The order never stops before the star -/

/-- A tree that is not a star at `v` has a leaf not on `v`: take a node farthest from `v`. -/
theorem exists_offLeaf (h : TreeOn G v S) (hs : ¬ Star G v S) : ∃ y, OffLeaf G v S y := by
  obtain ⟨hv, hT⟩ := h
  set H := G.induce (S : Set V) with hH
  let v' : (S : Set V) := ⟨v, hv⟩
  obtain ⟨z, -, hz⟩ := (Finset.univ : Finset (S : Set V)).exists_max_image (H.dist v') ⟨v', Finset.mem_univ _⟩
  have hz' : ∀ x, H.dist v' x ≤ H.dist v' z := fun x => hz x (Finset.mem_univ x)
  -- the farthest node is at distance 2 or more
  have h2 : 2 ≤ H.dist v' z := by
    unfold Star at hs
    push Not at hs
    obtain ⟨x, hx, hxv, hvx⟩ := hs
    refine le_trans ?_ (hz' ⟨x, hx⟩)
    have h0 : H.dist v' ⟨x, hx⟩ ≠ 0 := fun e =>
      hxv (congrArg Subtype.val (hT.1.dist_eq_zero_iff.1 e)).symm
    have h1 : H.dist v' ⟨x, hx⟩ ≠ 1 := fun e =>
      hvx (show H.Adj v' ⟨x, hx⟩ from dist_eq_one_iff_adj.1 e)
    omega
  -- a path from `v` to a neighbour of `z` does not pass through `z`
  have key : ∀ a, H.Adj z a → ∃ p : H.Walk v' z, p.IsPath ∧ p.penultimate = a := by
    intro a hza
    obtain ⟨p, hp, hl⟩ := hT.1.exists_path_of_dist v' a
    have hzp : z ∉ p.support := by
      intro hm
      have e1 := dist_le (p.takeUntil z hm)
      have e2 := congrArg Walk.length (p.take_spec hm)
      rw [Walk.length_append] at e2
      have e3 : (p.dropUntil z hm).length ≠ 0 := fun e => hza.ne (Walk.eq_of_length_eq_zero e)
      have := hz' a
      omega
    exact ⟨p.concat hza.symm, hp.concat hzp hza.symm, p.penultimate_concat hza.symm⟩
  have huniq : ∀ a b, H.Adj z a → H.Adj z b → a = b := by
    intro a b ha hb
    obtain ⟨p, hp, rfl⟩ := key a ha
    obtain ⟨q, hq, rfl⟩ := key b hb
    rw [(hT.existsUnique_path v' z).unique hp hq]
  obtain ⟨a, ha⟩ : ∃ a, H.Adj z a := by
    obtain ⟨p, -⟩ := hT.1.exists_path_of_dist z v'
    cases p with
    | nil => simp at h2
    | cons h _ => exact ⟨_, h⟩
  refine ⟨z, ⟨z.2, Finset.card_eq_one.2 ⟨a, ?_⟩⟩, ?_, ?_⟩
  · ext x
    simp only [Finset.mem_filter, Finset.mem_singleton]
    constructor
    · rintro ⟨hx, hzx⟩
      exact congrArg Subtype.val (huniq ⟨x, hx⟩ a hzx ha)
    · rintro rfl
      exact ⟨a.2, ha⟩
  · intro e
    have : z = v' := Subtype.ext e
    rw [this, SimpleGraph.dist_self] at h2; omega
  · intro e
    have : H.dist v' z = 1 := dist_eq_one_iff_adj.2 e
    omega

theorem exists_step (h : TreeOn G v S) (hs : ¬ Star G v S) : ∃ S', Step G v S S' := by
  by_cases hb : ∃ z, Branchy G v S z
  · obtain ⟨z, hz⟩ := hb
    exact ⟨_, .inl ⟨z, hz, rfl⟩⟩
  · push Not at hb
    obtain ⟨y, hy⟩ := exists_offLeaf h hs
    exact ⟨_, .inr ⟨hb, y, hy, rfl⟩⟩

/-- At a star no step is possible, so the order stops exactly there. -/
theorem Star.no_step (hs : Star G v S) : ¬ Step G v S S' := by
  intro h
  obtain ⟨y, hy, -⟩ := h.exists_leaf
  exact hy.2.2 (hs y hy.1.1 hy.2.1)

theorem Step.card (hs : Step G v S S') : S'.card + 1 = S.card := by
  obtain ⟨y, hy, rfl⟩ := hs.exists_leaf
  exact Finset.card_erase_add_one hy.1.1

/-! ### The lemma -/

/-- **The order lemma, along the whole way down.**  Start from a tree `G` and follow the order in any way it
allows.  At every stage `S` the graph is a tree containing `v`; `v` has the degree it had in `G`; unless the
graph is a star at `v` there is a next step; and after every tip step no node but `v` has two leaf neighbours. -/
theorem order_lemma [Fintype V] (hG : G.IsTree) (v : V) {S : Finset V}
    (hS : Relation.ReflTransGen (Step G v) Finset.univ S) :
    TreeOn G v S ∧ deg G S v = G.degree v ∧ (¬ Star G v S → ∃ S', Step G v S S') ∧
    ∀ S', TipStep G v S S' → ∀ w ∈ S', w ≠ v → ∀ a b, Leaf G S' a → Leaf G S' b → a ≠ v → b ≠ v →
      G.Adj w a → G.Adj w b → a = b := by
  have h : TreeOn G v S ∧ deg G S v = G.degree v := by
    induction hS with
    | refl =>
      refine ⟨⟨Finset.mem_univ v, ?_⟩, ?_⟩
      · rw [Finset.coe_univ]
        exact (induceUnivIso G).isTree_iff.2 hG
      · rw [← card_neighborFinset_eq_degree, neighborFinset_eq_filter]; rfl
    | tail _ hs ih => exact ⟨hs.treeOn ih.1, hs.deg_eq.trans ih.2⟩
  exact ⟨h.1, h.2, exists_step h.1, fun S' hs w hw hwv a b ha hb hav hbv =>
    hs.no_two_leaves h.1 hw hwv ha hb hav hbv⟩

/-- With `deg v ≥ 2` the node `v` is never a leaf, so "leaf neighbours" needs no exception. -/
theorem order_lemma_two_le [Fintype V] (hG : G.IsTree) (v : V) (hv : 2 ≤ G.degree v) {S S' : Finset V}
    (hS : Relation.ReflTransGen (Step G v) Finset.univ S) (hs : TipStep G v S S') {w a b : V}
    (hw : w ∈ S') (hwv : w ≠ v) (ha : Leaf G S' a) (hb : Leaf G S' b) (hwa : G.Adj w a) (hwb : G.Adj w b) :
    a = b := by
  have hd := (order_lemma hG v (hS.tail (.inr hs))).2.1
  have hne : ∀ x, Leaf G S' x → x ≠ v := by
    rintro x hx rfl
    have := hx.2
    omega
  exact (order_lemma hG v hS).2.2.2 S' hs w hw hwv a b ha hb (hne a ha) (hne b hb) hwa hwb

/-- The order can be followed down to the star at `v`. -/
theorem reaches_star [Fintype V] (hG : G.IsTree) (v : V) :
    ∃ S, Relation.ReflTransGen (Step G v) Finset.univ S ∧ Star G v S := by
  have key : ∀ n (S : Finset V), S.card = n → Relation.ReflTransGen (Step G v) Finset.univ S →
      ∃ S', Relation.ReflTransGen (Step G v) Finset.univ S' ∧ Star G v S' := by
    intro n
    induction n with
    | zero =>
      intro S hc hS
      have := (order_lemma hG v hS).1.1
      rw [Finset.card_eq_zero.1 hc] at this
      exact absurd this (Finset.notMem_empty v)
    | succ n ih =>
      intro S hc hS
      by_cases hs : Star G v S
      · exact ⟨S, hS, hs⟩
      · obtain ⟨S', h'⟩ := (order_lemma hG v hS).2.2.1 hs
        have := h'.card
        exact ih S' (by omega) (hS.tail h')
  exact key _ _ rfl .refl

end LegsFirst

#print axioms LegsFirst.order_lemma
#print axioms LegsFirst.order_lemma_two_le
#print axioms LegsFirst.reaches_star
#print axioms LegsFirst.Star.no_step
#print axioms LegsFirst.TipStep.tip
#print axioms LegsFirst.InnerStep.not_leaf
