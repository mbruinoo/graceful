import ThreeSteps.Class

/-!
# README §43.7, with no word in the statement

`theorem_43_7_trees`: a tree of the class `InClass` (`Class.lean`) has an α-labelling exactly when it does not have
the parity property and is not isomorphic to one of 5 listed trees.  `question_6_2`: from 13 nodes on, exactly when
it does not have the parity property.
-/

namespace ThreeSteps

open List SimpleGraph

/-! ## The parity property (Brinkmann, Crevals, Mélot, Rylands, Steffen 2012) -/

/-- The nodes with an odd number of edges are one side of the tree, those with an even number the other, and
`m(m-1)/2 - l(l-1)/2` is odd (`m` edges, `l` nodes with an odd number of edges; a difference of whole numbers is
odd when the sum is). -/
def ParityProperty {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  (∀ a b, G.Adj a b → (Odd (G.degree a) ↔ Even (G.degree b))) ∧
  Odd ((Fintype.card V - 1).choose 2 + (Finset.univ.filter fun x => Odd (G.degree x)).card.choose 2)

instance {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] :
    Decidable (ParityProperty G) := by unfold ParityProperty; infer_instance

theorem sum_range_choose (n : Nat) : ∑ i ∈ Finset.range n, i = n.choose 2 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Finset.sum_range_succ, ih, Nat.choose_succ_succ, Nat.choose_one_right, Nat.add_comm]

section
variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

/-- Numbers which are different on the nodes of a set and below its size are `0, 1, …`. -/
theorem sum_of_bij {α : Type} [DecidableEq α] (S : Finset α) (f : α → Nat) (hlt : ∀ x ∈ S, f x < S.card)
    (hinj : Set.InjOn f S) : ∑ x ∈ S, f x = S.card.choose 2 := by
  have : S.image f = Finset.range S.card := by
    apply Finset.eq_of_subset_of_card_le
    · intro y hy
      obtain ⟨x, hx, rfl⟩ := Finset.mem_image.1 hy
      exact Finset.mem_range.2 (hlt x hx)
    · rw [Finset.card_image_of_injOn hinj, Finset.card_range]
  rw [← sum_range_choose, ← this, Finset.sum_image (fun a ha b hb e => hinj ha hb e)]

/-- **Lemma 3** (Brinkmann et al. 2012, Theorem 1.1).  A tree with the parity property has no α-labelling. -/
theorem no_alpha_of_parity (hG : G.IsTree) (h : ParityProperty G) : ¬ ∃ f, GT.IsAlpha G f := by
  rw [GT.exists_isAlpha_iff]
  rintro ⟨c, p, hp⟩
  obtain ⟨halt, hodd⟩ := h
  -- the two sides are the two colours
  obtain ⟨c, p, hp, hc⟩ : ∃ c p, GT.PosAlpha G c p ∧ ∀ x, c x = true ↔ Odd (G.degree x) := by
    obtain ⟨r⟩ : Nonempty V := hG.1.nonempty
    have same : ∀ x, ((c x = true ↔ Odd (G.degree x)) ↔ (c r = true ↔ Odd (G.degree r))) := by
      have step : ∀ x y, G.Adj x y → ((c x = true ↔ Odd (G.degree x)) ↔ (c y = true ↔ Odd (G.degree y))) := by
        intro x y hxy
        have h1 := hp.proper x y hxy
        have h2 : Odd (G.degree x) ↔ ¬ Odd (G.degree y) := by rw [← Nat.not_even_iff_odd (n := G.degree y), not_not]; exact halt x y hxy
        have h3 : c x = true ↔ ¬ c y = true := by revert h1; cases c x <;> cases c y <;> simp
        rw [h2, h3, not_iff_not]
      have walk : ∀ {x y : V}, G.Walk x y →
          ((c x = true ↔ Odd (G.degree x)) ↔ (c y = true ↔ Odd (G.degree y))) := by
        intro x y w
        induction w with
        | nil => rfl
        | cons had _ ih => exact (step _ _ had).trans ih
      intro x
      obtain ⟨w⟩ := hG.1.preconnected x r
      exact walk w
    by_cases h0 : (c r = true ↔ Odd (G.degree r))
    · exact ⟨c, p, hp, fun x => (same x).2 h0⟩
    · refine ⟨fun x => !c x, p, hp.swap, fun x => ?_⟩
      have := mt (same x).1 h0
      cases h1 : c x <;> by_cases h2 : Odd (G.degree x) <;> simp [h1, h2] at this ⊢
  -- the edge sums are 0, 1, …
  set σ : Sym2 V → Nat := fun e => ∑ x ∈ Finset.univ.filter (· ∈ e), p x with hσ
  have σs : ∀ a b, G.Adj a b → σ s(a, b) = p a + p b := by
    intro a b hab
    have : Finset.univ.filter (· ∈ s(a, b)) = {a, b} := by ext x; simp
    simp only [hσ, this]
    exact Finset.sum_pair hab.ne
  have m1 : G.edgeFinset.card = Fintype.card V - 1 := by have := hG.card_edgeFinset; omega
  have e1 : ∑ e ∈ G.edgeFinset, σ e = (Fintype.card V - 1).choose 2 := by
    rw [← m1]
    apply sum_of_bij
    · intro e he
      induction e with
      | _ a b =>
        have hab : G.Adj a b := mem_edgeFinset.1 he
        rw [σs a b hab, m1]
        have := hp.sum_lt hab
        omega
    · intro e he e' he' h
      induction e with
      | _ a b =>
        induction e' with
        | _ a' b' =>
          have hab : G.Adj a b := mem_edgeFinset.1 he
          have hab' : G.Adj a' b' := mem_edgeFinset.1 he'
          rw [σs a b hab, σs a' b' hab'] at h
          exact hp.sums a b a' b' hab hab' h
  -- counted node by node
  have e2 : ∑ e ∈ G.edgeFinset, σ e = ∑ x, G.degree x * p x := by
    simp only [hσ, Finset.sum_filter]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [← Finset.sum_filter, Finset.sum_const, smul_eq_mul]
    rw [← card_incidenceFinset_eq_degree, incidenceFinset_eq_filter]
  have e3 : ∑ x ∈ Finset.univ.filter (fun x => Odd (G.degree x)), p x
      = (Finset.univ.filter fun x => Odd (G.degree x)).card.choose 2 := by
    have cl : (Finset.univ.filter fun x => Odd (G.degree x)).card = GT.cls c true := by
      unfold GT.cls
      congr 1
      exact Finset.filter_congr fun x _ => (hc x).symm
    apply sum_of_bij
    · intro x hx
      have hx' := (hc x).2 (Finset.mem_filter.1 hx).2
      rw [cl, ← hx']; exact hp.lt x
    · intro x hx y hy h
      have hx' := (hc x).2 (Finset.mem_filter.1 hx).2
      have hy' := (hc y).2 (Finset.mem_filter.1 hy).2
      exact hp.inj x y (by rw [hx', hy']) h
  have e4 : (∑ x, G.degree x * p x) % 2 = (∑ x ∈ Finset.univ.filter (fun x => Odd (G.degree x)), p x) % 2 := by
    rw [Finset.sum_filter, Finset.sum_nat_mod]
    conv_rhs => rw [Finset.sum_nat_mod]
    congr 1
    refine Finset.sum_congr rfl fun x _ => ?_
    by_cases hx : Odd (G.degree x)
    · rw [if_pos hx, Nat.mul_mod, Nat.odd_iff.1 hx]; simp
    · rw [if_neg hx, Nat.mul_mod, Nat.even_iff.1 (Nat.not_odd_iff_even.1 hx)]; simp
  rw [← e2, e1, e3] at e4
  rw [Nat.odd_iff] at hodd
  omega

end

/-! ## Isomorphic graphs -/

theorem isAlpha_iso {V W : Type} [Fintype V] [Fintype W] {G : SimpleGraph V} {H : SimpleGraph W} (e : H ≃g G) :
    (∃ f, GT.IsAlpha G f) → ∃ f, GT.IsAlpha H f := by
  rintro ⟨f, ⟨hi, hlt, hd⟩, g, hg⟩
  have card : Fintype.card W = Fintype.card V := Fintype.card_congr e.toEquiv
  refine ⟨fun x => f (e x), ⟨hi.comp e.injective, fun x => card ▸ hlt _, ?_⟩, g,
    fun a b hab => hg _ _ (e.map_adj_iff.2 hab)⟩
  intro a b c d hab hcd h
  have := hd _ _ _ _ (e.map_adj_iff.2 hab) (e.map_adj_iff.2 hcd) h
  have inj := Sym2.map.injective e.injective
  exact inj (by simpa using this)

theorem degree_iso {V W : Type} [Fintype V] [Fintype W] {G : SimpleGraph V} {H : SimpleGraph W}
    [DecidableRel G.Adj] [DecidableRel H.Adj] (e : H ≃g G) (x : W) : G.degree (e x) = H.degree x :=
  e.degree_eq x

theorem parity_iso {V W : Type} [Fintype V] [Fintype W] [DecidableEq V] [DecidableEq W] {G : SimpleGraph V}
    {H : SimpleGraph W} [DecidableRel G.Adj] [DecidableRel H.Adj] (e : H ≃g G) :
    ParityProperty G ↔ ParityProperty H := by
  have card : Fintype.card W = Fintype.card V := Fintype.card_congr e.toEquiv
  have odd : (Finset.univ.filter fun x => Odd (G.degree x)).card
      = (Finset.univ.filter fun x => Odd (H.degree x)).card := by
    refine (Finset.card_equiv e.toEquiv fun x => ?_).symm
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    rw [← degree_iso e x]; rfl
  unfold ParityProperty
  rw [card, odd]
  refine and_congr ⟨fun h a b hab => ?_, fun h a b hab => ?_⟩ Iff.rfl
  · rw [← degree_iso e a, ← degree_iso e b]
    exact h _ _ (e.map_adj_iff.2 hab)
  · have := h (e.symm a) (e.symm b) (e.symm.map_adj_iff.2 hab)
    rw [← degree_iso e, ← degree_iso e] at this
    simpa using this

/-! ## A parity word gives a tree with the parity property -/

theorem sum_filterMap_range {n : Nat} (g : Nat → Option Nat) :
    ((List.range n).filterMap g).sum = ∑ j ∈ Finset.range n, (g j).getD 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.range_succ, filterMap_append, sum_append, ih, Finset.sum_range_succ]
    cases h : g n <;> simp [h]

/-- The edge sums of the indicator of node `i` add up to the number of edges at `i`. -/
theorem degree_as_sum (L : Letters) (v : List Nat) (i : Fin (order L v)) (xs : List Nat)
    (hx : ∀ j : Fin (order L v), xs.getD j.1 0 = if j = i then 1 else 0) :
    (edgeSums xs (nodeList L v) 0).sum = (tree L v).degree i := by
  have lt : ∀ j p, j < order L v → parent L v j = some p → p < j := by
    intro j p hj h
    have h0 : 0 < j := by
      apply Nat.pos_of_ne_zero
      intro e; rw [e, parent_zero] at h; cases h
    obtain ⟨q, q1, q2, -⟩ := hangs' L v ⟨j, hj⟩ h0
    simp only at q2
    rw [h] at q2
    rw [Option.some.inj q2]; exact q1
  rw [edgeSums_tree, sum_filterMap_range, ← Fin.sum_univ_eq_sum_range, ← card_neighborFinset_eq_degree]
  have term : ∀ j : Fin (order L v), ((parent L v j.1).map fun p => xs.getD p 0 + xs.getD j.1 0).getD 0
      = (if parent L v j.1 = some i.1 then 1 else 0) + (if j = i then (if (parent L v j.1).isSome then 1 else 0) else 0) := by
    intro j
    cases h : parent L v j.1 with
    | none => simp
    | some p =>
      have hp := lt j.1 p j.2 h
      have h1 := hx ⟨p, by omega⟩
      simp only at h1
      simp only [Option.map_some, Option.getD_some, h1, hx j, Option.isSome_some, if_true, Option.some.injEq,
        Fin.ext_iff]
  simp only [term]
  rw [Finset.sum_add_distrib, Finset.sum_ite_eq' Finset.univ i, if_pos (Finset.mem_univ _)]
  have nb : (tree L v).neighborFinset i
      = (Finset.univ.filter fun j : Fin (order L v) => parent L v j.1 = some i.1) ∪
        (Finset.univ.filter fun j : Fin (order L v) => parent L v i.1 = some j.1) := by
    ext j
    simp only [mem_neighborFinset, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · exact fun h => h.2.symm
    · rintro (h | h)
      · refine ⟨?_, Or.inr h⟩
        rintro rfl
        exact Nat.lt_irrefl _ (lt _ _ i.2 h)
      · refine ⟨?_, Or.inl h⟩
        rintro rfl
        exact Nat.lt_irrefl _ (lt _ _ i.2 h)
  rw [nb, Finset.card_union_of_disjoint, Finset.card_filter]
  · congr 1
    cases h : parent L v i.1 with
    | none => simp
    | some p =>
      have hp := lt i.1 p i.2 h
      have : (Finset.univ.filter fun j : Fin (order L v) => some p = some j.1) = {⟨p, by omega⟩} := by
        ext j
        simp [Fin.ext_iff, eq_comm]
      rw [this]; simp
  · rw [Finset.disjoint_filter]
    intro j _ h1 h2
    have := lt _ _ j.2 h1
    have := lt _ _ i.2 h2
    omega

/-- **Lemma 4, one direction.**  The tree of a parity word has the parity property. -/
theorem parity_of_kind {L : Letters} (hb : L.head? = some []) (hS : Sorted L) (v : List Nat)
    (hv : ∀ l ∈ v, l < L.length) (hk : kind L v = 3) : ParityProperty (tree L v) := by
  have h0 : letter L 0 = [] := by
    unfold letter; cases L <;> simp_all
  let w := 0 :: (v ++ [0])
  -- for any numbers on the nodes: what the parity walk says
  have walk : ∀ xs : List Nat, xs.length = order L v →
      (edgeSums xs (nodeList L v) 0).sum % 2 = (colourNums xs false (nodeList L v) 0).sum % 2 ∧
      ∃ T, T % 2 = 1 ∧ v.length % 4 = 3 ∧
        (colourNums xs false (nodeList L v) 0).length = 1 + T ∧ (colourNums xs true (nodeList L v) 0).length = v.length := by
    intro xs hlen
    obtain ⟨hsp, hks, hxs⟩ := fill_spec L hS w xs hlen
    obtain ⟨n1, n2⟩ := stretch_nums L v _ hks
    rw [hxs] at n1 n2
    have c0 := (n1 false).length_eq
    have c1 := (n1 true).length_eq
    have cs := (n1 false).sum_nat
    have es := n2.sum_nat
    generalize hs : fill L w xs = s at hsp c0 c1 cs es
    cases s with
    | nil => simp [w, Spells] at hsp
    | cons a s =>
      obtain ⟨ha, hsp⟩ := hsp
      rw [h0] at ha
      have hbrs : a.brs = [] := by simpa [shape] using ha.eq_nil
      cases s with
      | nil => cases v <;> simp [Spells] at hsp
      | cons b s =>
        obtain ⟨i1, i2, i3, i4⟩ := parity_walk h0 v 0 (b :: s) hk (by omega) hv hsp
        have hc : oddCol 0 = true := rfl
        rw [hc] at i1 i2 i3
        simp only [Bool.not_true] at i2
        have hsum : sums (a :: b :: s) = (a.x + b.x) :: sums (b :: s) := by simp [sums, nsums, hbrs]
        have howns : owns false (a :: b :: s) = a.x :: owns true (b :: s) := by simp [owns, own, hbrs]
        have howns' : owns true (a :: b :: s) = owns false (b :: s) := by simp [owns, own, hbrs]
        have hbx : headX (b :: s) = b.x := rfl
        rw [hbx] at i1
        rw [es, cs, c0, c1, hsum, howns, howns', sum_cons, sum_cons]
        refine ⟨by omega, size true (b :: s), i3, by simpa using i4, by simp [size]; omega, i2⟩
  -- the colours and the degrees
  have total : ∀ c, ∀ xs : List Nat, (colourNums xs c (nodeList L v) 0).length
      = (Finset.univ.filter fun i : Fin (order L v) => colour L v i.1 = c).card := by
    intro c xs
    rw [colourNums_tree, length_map]
    exact (cls_eq L v c).symm
  obtain ⟨-, T, hT, hv3, l0, l1⟩ := walk (replicate (order L v) 0) length_replicate
  rw [total] at l0 l1
  have deg : ∀ i : Fin (order L v), ((tree L v).degree i % 2 = 1 ↔ colour L v i.1 = false) := by
    intro i
    let xs := List.ofFn fun j : Fin (order L v) => if j = i then 1 else 0
    have hx : ∀ j : Fin (order L v), xs.getD j.1 0 = if j = i then 1 else 0 := by
      intro j; simp [xs, getD_eq_getElem?_getD]
    have h := (walk xs (by simp [xs])).1
    rw [degree_as_sum L v i xs hx] at h
    have : (colourNums xs false (nodeList L v) 0).sum = if colour L v i.1 = false then 1 else 0 := by
      rw [colourNums_tree]
      have e : (((List.range (order L v)).filter fun j => colour L v j == false).map fun j => xs.getD j 0).sum
          = ∑ j ∈ Finset.range (order L v), if colour L v j = false then xs.getD j 0 else 0 := by
        have : ∀ n, (((List.range n).filter fun j => colour L v j == false).map fun j => xs.getD j 0).sum
            = ∑ j ∈ Finset.range n, if colour L v j = false then xs.getD j 0 else 0 := by
          intro n
          induction n with
          | zero => rfl
          | succ n ih =>
            rw [List.range_succ, filter_append, map_append, sum_append, ih, Finset.sum_range_succ]
            congr 1
            cases h : colour L v n <;> simp [h]
        exact this _
      rw [e, ← Fin.sum_univ_eq_sum_range (fun j => if colour L v j = false then xs.getD j 0 else 0)]
      simp only [hx]
      rw [Finset.sum_eq_single i]
      · simp
      · intro j _ hj; simp [hj]
      · simp
    rw [this] at h
    rw [h]
    cases colour L v i.1 <;> simp
  have odd : (Finset.univ.filter fun i => Odd ((tree L v).degree i))
      = Finset.univ.filter fun i : Fin (order L v) => colour L v i.1 = false :=
    Finset.filter_congr fun i _ => by rw [Nat.odd_iff]; exact deg i
  refine ⟨fun a b hab => ?_, ?_⟩
  · rw [Nat.odd_iff, Nat.even_iff, deg a]
    have h1 := adj_colour hab
    have h2 := deg b
    revert h1 h2
    cases colour L v a.1 <;> cases colour L v b.1 <;> simp <;> omega
  · rw [Fintype.card_fin, odd, l0]
    have n : order L v = (1 + T) + v.length := by
      have := GT.cls_add (fun i : Fin (order L v) => colour L v i.1)
      unfold GT.cls at this
      rw [l0, l1, Fintype.card_fin] at this
      omega
    have halfm : (order L v - 1).choose 2 = ((T + v.length) / 2) * (T + v.length - 1) := by
      rw [Nat.choose_two_right, show order L v - 1 = T + v.length by omega,
        show T + v.length = 2 * ((T + v.length) / 2) by omega, Nat.mul_assoc,
        Nat.mul_div_cancel_left _ (by omega : 0 < 2), Nat.mul_div_cancel_left _ (by omega : 0 < 2)]
    have halfl : (1 + T).choose 2 = ((1 + T) / 2) * T := by
      rw [Nat.choose_two_right, show 1 + T - 1 = T by omega,
        show 1 + T = 2 * ((1 + T) / 2) by omega, Nat.mul_assoc,
        Nat.mul_div_cancel_left _ (by omega : 0 < 2), Nat.mul_div_cancel_left _ (by omega : 0 < 2)]
    rw [halfm, halfl, Nat.odd_iff, Nat.add_mod, Nat.mul_mod,
      show (T + v.length - 1) % 2 = 1 by omega, Nat.mul_mod ((1 + T) / 2), hT]
    omega

/-! ## The exceptions, as trees -/

/-- The first word of each line of `exceptionTrees`: the 5 trees. -/
def exceptionReps : List (List Nat) := exceptionTrees.filterMap fun g => g.head?.map ofString

/-- `σ` carries the tree of `w` onto the tree of `r`. -/
def isoCheck (L : Letters) (w r : List Nat) (σ : List Nat) : Bool :=
  σ.length == order L w && order L w == order L r && decide σ.Nodup && σ.all (· < order L r) &&
  (List.range (order L w)).all fun i => match parent L w i with
    | none => true
    | some p => parent L r (σ.getD i 0) == some (σ.getD p 0) || parent L r (σ.getD p 0) == some (σ.getD i 0)

theorem isoCheck_sound {L w r σ} (h : isoCheck L w r σ = true) : Nonempty (tree L w ≃g tree L r) := by
  simp only [isoCheck, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, all_eq_true, mem_range] at h
  obtain ⟨⟨⟨⟨hl, ho⟩, hnd⟩, hlt⟩, hp⟩ := h
  have lt : ∀ i : Fin (order L w), σ.getD i.1 0 < order L r := by
    intro i
    have hi : i.1 < σ.length := by rw [hl]; exact i.2
    rw [getD_eq_getElem?_getD, getElem?_eq_getElem hi]
    exact hlt _ (getElem_mem hi)
  let f : Fin (order L w) → Fin (order L r) := fun i => ⟨σ.getD i.1 0, lt i⟩
  have inj : Function.Injective f := by
    intro i j h
    have hi : i.1 < σ.length := by rw [hl]; exact i.2
    have hj : j.1 < σ.length := by rw [hl]; exact j.2
    have : σ.getD i.1 0 = σ.getD j.1 0 := Fin.mk.inj_iff.1 h
    rw [getD_eq_getElem?_getD, getD_eq_getElem?_getD, getElem?_eq_getElem hi, getElem?_eq_getElem hj] at this
    exact Fin.ext ((hnd.getElem_inj_iff).1 this)
  have bij : Function.Bijective f := by
    rw [Fintype.bijective_iff_injective_and_card]
    exact ⟨inj, by simp [ho]⟩
  refine ⟨isoOfTrees (tree_isTree L w) (tree_isTree L r) (Equiv.ofBijective f bij) fun x y hxy => ?_⟩
  have key : ∀ x y : Fin (order L w), x ≠ y → parent L w x.1 = some y.1 → (tree L r).Adj (f x) (f y) := by
    intro x y ne h
    have := hp x.1 x.2
    rw [h] at this
    simp only [Bool.or_eq_true, beq_iff_eq] at this
    exact ⟨fun e => ne (inj e), this⟩
  rcases hxy.2 with h | h
  · exact key _ _ hxy.1 h
  · exact (key _ _ hxy.1.symm h).symm

/-- A map of the nodes of the tree of `w` into that of `r`, node by node, by backtracking (**not trusted**: the
answer is tested by `isoCheck`). -/
partial def findIso (L : Letters) (w r : List Nat) : List Nat → Option (List Nat)
  | σ => Id.run do
    let i := σ.length
    if i == order L w then return some σ
    for y in [0:order L r] do
      let fits := !σ.contains y && match parent L w i with
        | none => true
        | some p => parent L r y == some (σ.getD p 0) || parent L r (σ.getD p 0) == some y
      if fits then
        match findIso L w r (σ ++ [y]) with
        | some t => return some t
        | none => pure ()
    return none

/-- Every exception word is, as a tree, one of the listed ones. -/
def allIsosCheck : Bool :=
  exceptionWords.all fun v => exceptionReps.any fun r =>
    match findIso abj10 v r [] with
    | some σ => isoCheck abj10 v r σ
    | none => false

theorem allIsos_true : allIsosCheck = true := by native_decide

theorem exception_iso {v : List Nat} (h : v ∈ exceptionWords) : ∃ r ∈ exceptionReps, Nonempty (tree abj10 v ≃g tree abj10 r) := by
  have := all_eq_true.1 allIsos_true v h
  obtain ⟨r, hr, he⟩ := any_eq_true.1 this
  split at he
  · exact ⟨r, hr, isoCheck_sound he⟩
  · cases he

theorem reps_facts : (∀ r ∈ exceptionReps, r ∈ exceptionWords ∧ 8 ≤ order abj10 r ∧ order abj10 r ≤ 12) ∧
    exceptionReps.length = 5 := by native_decide

theorem words_not_parity : ∀ v ∈ exceptionWords, kind abj10 v ≠ 3 ∧ ∀ l ∈ v, l < 10 := by native_decide

/-! ## The 5 trees are different -/

/-- A number for each node, made from the numbers of its neighbours `k` times over. -/
def mark {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Nat → V → Nat
  | 0, _ => 1
  | k + 1, x => ∑ y ∈ G.neighborFinset x, (mark G k y * mark G k y * 1009 + 7919 * mark G k y + 13) % 1000003

def invariant {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Nat :=
  ∑ x, (mark G 7 x * mark G 7 x + 31 * mark G 7 x) % 1000000007

theorem invariant_iso {V W : Type} [Fintype V] [Fintype W] {G : SimpleGraph V} {H : SimpleGraph W}
    [DecidableRel G.Adj] [DecidableRel H.Adj] (e : H ≃g G) : invariant H = invariant G := by
  have m : ∀ k x, mark G k (e x) = mark H k x := by
    intro k
    induction k with
    | zero => intro x; rfl
    | succ k ih =>
      intro x
      symm
      refine Finset.sum_equiv e.toEquiv (fun y => ?_) (fun y _ => ?_)
      · simp only [mem_neighborFinset]; exact e.map_adj_iff.symm
      · rw [show e.toEquiv y = e y from rfl, ih]
  exact Fintype.sum_equiv e.toEquiv _ _ fun x => by rw [show e.toEquiv x = e x from rfl, m]

theorem reps_invariants : (exceptionReps.map fun r => invariant (tree abj10 r)).Nodup := by native_decide

/-- No two of the 5 are isomorphic. -/
theorem reps_different : exceptionReps.Pairwise fun r r' => IsEmpty (tree abj10 r ≃g tree abj10 r') := by
  have := pairwise_map.1 (nodup_iff_pairwise_ne.1 reps_invariants)
  exact this.imp fun h => ⟨fun e => h (invariant_iso e)⟩

/-! ## The theorem -/

section
variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

/-- **Any letter list.**  What a letter list has to supply: that a tree has a spine for it, the theorem over words,
and for every exception word an isomorphism onto one of the listed trees. -/
theorem class_theorem {L : Letters} (hb : L.head? = some []) (hS : Sorted L) (ex reps : List (List Nat))
    (words : ∀ v, (∀ l ∈ v, l < L.length) → (HasSum L v ↔ kind L v ≠ 3 ∧ v ∉ ex))
    (onto : ∀ v ∈ ex, ∃ r ∈ reps, Nonempty (tree L v ≃g tree L r))
    (mem : ∀ r ∈ reps, r ∈ ex ∧ ∀ l ∈ r, l < L.length)
    (hG : G.IsTree) (sp : ∃ (a b : V) (P : G.Walk a b), Spine L G P) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ reps, IsEmpty (G ≃g tree L r) := by
  have pos : 0 < L.length := by cases L <;> simp_all
  constructor
  · intro ha
    refine ⟨fun hp => no_alpha_of_parity hG hp ha, fun r hr => ⟨fun e => ?_⟩⟩
    have hr' := mem r hr
    exact ((words r hr'.2).1 ((alpha_iff_hasSum L pos hS r hr'.2).1 (isAlpha_iso e.symm ha))).2 hr'.1
  · rintro ⟨hp, hr⟩
    obtain ⟨a, b, P, hP⟩ := sp
    obtain ⟨v, hv, ⟨e⟩⟩ := exists_word hb hS hG hP
    have hk : kind L v ≠ 3 := fun hk => hp ((parity_iso e).2 (parity_of_kind hb hS v hv hk))
    have he : v ∉ ex := by
      intro he
      obtain ⟨r, hr', ⟨e'⟩⟩ := onto v he
      exact (hr r hr').false (e.symm.trans e')
    exact isAlpha_iso e.symm ((alpha_iff_hasSum L pos hS v hv).2 ((words v hv).2 ⟨hk, he⟩))

/-- **README §43.7.**  A tree with at most 3 edges per node that has a leaf-to-leaf path with every node within 3
steps of it and no full two-level fork on it has an α-labelling exactly when it does not have the parity property and
is not isomorphic to one of the 5 listed trees. -/
theorem theorem_43_7_trees (h : InClass G) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G ∧ ∀ r ∈ exceptionReps, IsEmpty (G ≃g tree abj10 r) :=
  class_theorem rfl sorted_abj10 exceptionWords exceptionReps theorem_43_7 (fun _ => exception_iso)
    (fun r hr => ⟨(reps_facts.1 r hr).1, (words_not_parity r (reps_facts.1 r hr).1).2⟩) h.tree h.spine10

/-- **Question 6.2, part 1, of Brinkmann et al. (maximum degree 3), for this class:** from 13 nodes on the parity
property is the only obstacle. -/
theorem question_6_2 (h : InClass G) (h13 : 13 ≤ Fintype.card V) :
    (∃ f, GT.IsAlpha G f) ↔ ¬ ParityProperty G := by
  rw [theorem_43_7_trees h, and_iff_left_iff_imp]
  intro _ r hr
  refine ⟨fun e => ?_⟩
  have := Fintype.card_congr e.toEquiv
  rw [Fintype.card_fin] at this
  have := (reps_facts.1 r hr).2.2
  omega

end

/-- For the trees of words, a parity word is exactly a tree with the parity property. -/
theorem kind_eq_three_iff (v : List Nat) (hv : ∀ l ∈ v, l < 10) :
    kind abj10 v = 3 ↔ ParityProperty (tree abj10 v) := by
  refine ⟨parity_of_kind rfl sorted_abj10 v hv, fun hp => ?_⟩
  by_contra hk
  by_cases he : v ∈ exceptionWords
  · have : ∀ v ∈ exceptionWords, ¬ ParityProperty (tree abj10 v) := by native_decide
    exact this v he hp
  · exact no_alpha_of_parity (tree_isTree abj10 v) hp ((theorem_43_7_graph v hv).2 ⟨hk, he⟩)

/-! ## The five really are exceptions: they are in the class -/

/-- A test for `InClass` from a list of nodes to serve as the spine. -/
def classCheck {n : Nat} (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] (S : List (Fin n)) : Bool :=
  decide (∀ x, G.degree x ≤ 3) && decide (S.IsChain G.Adj) && decide S.Nodup &&
  decide (S.head?.map (fun x => G.degree x) = some 1) && decide (S.getLast?.map (fun x => G.degree x) = some 1) &&
  decide (2 ≤ S.length) &&
  decide (∀ x, ∃ s ∈ S, s = x ∨ G.Adj s x ∨ (∃ m, G.Adj s m ∧ G.Adj m x) ∨ ∃ m m', G.Adj s m ∧ G.Adj m m' ∧ G.Adj m' x) &&
  decide (∀ s ∈ S, ¬ ∃ v w₁ w₂, G.Adj s v ∧ v ∉ S ∧ w₁ ≠ w₂ ∧ w₁ ≠ s ∧ w₂ ≠ s ∧ G.Adj v w₁ ∧ G.Adj v w₂ ∧
    G.degree w₁ = 3 ∧ G.degree w₂ = 3)

theorem inClass_of_check {n : Nat} {G : SimpleGraph (Fin n)} [DecidableRel G.Adj] (hG : G.IsTree)
    {S : List (Fin n)} (h : classCheck G S = true) : InClass G := by
  simp only [classCheck, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨deg, chain⟩, nd⟩, first⟩, last⟩, len⟩, near⟩, fork⟩ := h
  have ne : S ≠ [] := by rintro rfl; simp at len
  set P := Walk.ofSupport S ne chain with hP
  have sup : P.support = S := Walk.support_ofSupport ..
  refine ⟨hG, deg, S.head ne, S.getLast ne, P, ?_, ?_, ?_, ?_, fun x => ?_, fun s hs => ?_⟩
  · rw [Walk.isPath_def, sup]; exact nd
  · intro e
    rw [head_eq_getElem, getLast_eq_getElem] at e
    have := (nd.getElem_inj_iff).1 e
    omega
  · rw [head?_eq_some_head ne] at first; simpa using first
  · rw [getLast?_eq_some_getLast ne] at last; simpa using last
  · rw [sup]
    obtain ⟨s, hs, h⟩ := near x
    refine ⟨s, hs, ?_⟩
    rcases h with rfl | h | ⟨m, h1, h2⟩ | ⟨m, m', h1, h2, h3⟩
    · simp
    · exact Nat.le_trans (dist_le h.toWalk) (by simp)
    · exact Nat.le_trans (dist_le (h1.toWalk.append h2.toWalk)) (by simp)
    · exact Nat.le_trans (dist_le (h1.toWalk.append (h2.toWalk.append h3.toWalk))) (by simp)
  · rw [sup] at hs ⊢
    exact fork s hs

/-- The spine nodes of the tree of `v e`. -/
def spineOf (L : Letters) (v : List Nat) : List (Fin (order L v)) :=
  (finRange (order L v)).filter fun i => (kinds L v).getD i.1 1 == 0

theorem reps_check : (exceptionReps.all fun r => classCheck (tree abj10 r) (spineOf abj10 r)) = true := by
  native_decide

/-- **The list cannot be shortened.**  Each of the 5 trees is in the class, has no α-labelling and does not have the
parity property. -/
theorem reps_are_exceptions : ∀ r ∈ exceptionReps,
    InClass (tree abj10 r) ∧ (¬ ∃ f, GT.IsAlpha (tree abj10 r) f) ∧ ¬ ParityProperty (tree abj10 r) := by
  intro r hr
  have h1 := (reps_facts.1 r hr).1
  have h2 := words_not_parity r h1
  refine ⟨inClass_of_check (tree_isTree _ _) (all_eq_true.1 reps_check r hr), fun h => ?_,
    fun h => h2.1 ((kind_eq_three_iff r h2.2).2 h)⟩
  exact ((theorem_43_7_graph r h2.2).1 h).2 h1

end ThreeSteps

#print axioms ThreeSteps.exists_word
#print axioms ThreeSteps.InClass.spine10
#print axioms ThreeSteps.theorem_43_7_trees
#print axioms ThreeSteps.question_6_2
#print axioms ThreeSteps.kind_eq_three_iff
#print axioms ThreeSteps.reps_different
#print axioms ThreeSteps.reps_are_exceptions
