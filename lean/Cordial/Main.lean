import Mathlib

/-!
# All large trees are `A`-cordial — **from (S), an explicit hypothesis**

This is **not** a formal proof of the whole theorem.  `(S)` (README 46, sums: trees with few leaves at every node are
`A`-cordial once large) is assumed, as `Cordial.SHyp`; it is proved on paper only
(`notes/proofs/short_B_30dec.md`).  What is checked here are sections 1 to 3 of
`notes/proofs/alltrees_B_30dec.md`: (S) implies that for every finite abelian group `A` the trees that are not
`A`-cordial have boundedly many nodes (Conjecture 6.3 of Erickson and others, arXiv 2211.10044).

Section 3 is shorter here than on paper: no logarithm is needed.  Taking all but fewer than `k` leaves off one node
adds at most one node that is not a leaf, so by induction `2k·(inner nodes) ≤ 2k(K+1) + (edges)` for a tree that is
not `A`-cordial.
-/

open SimpleGraph Finset

namespace Cordial

/-- The sum of the two labels of an edge. -/
def edgeSum {V A : Type} [AddCommMonoid A] (f : V → A) : Sym2 V → A :=
  Sym2.lift ⟨fun a b => f a + f b, fun _ _ => add_comm _ _⟩

@[simp] theorem edgeSum_mk {V A : Type} [AddCommMonoid A] (f : V → A) (a b : V) :
    edgeSum f s(a, b) = f a + f b := rfl

/-- Definition 2.2 of Erickson and others: a labelling of the nodes by `A` in which any two elements of `A` are used
equally often, within 1, on the nodes, and also as the sums on the edges.  (Word for word the definition of
`Statements.lean`.) -/
def IsCordial (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] {V : Type} [Fintype V] (G : SimpleGraph V)
    [Fintype G.edgeSet] : Prop :=
  ∃ f : V → A, ∀ x y : A,
    (univ.filter fun v => f v = x).card ≤ (univ.filter fun v => f v = y).card + 1 ∧
    (G.edgeFinset.filter fun e => edgeSum f e = x).card ≤ (G.edgeFinset.filter fun e => edgeSum f e = y).card + 1

/-- The number of leaves next to `v`. -/
def leavesAt {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (v : V) : ℕ :=
  ((G.neighborFinset v).filter fun w => G.degree w = 1).card

/-- The nodes that are not leaves. -/
def inner {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Finset V :=
  univ.filter fun v => 2 ≤ G.degree v

/-- **(S), the hypothesis**, in a weak form: there are two constants `K`, `C` (depending on `A`) such that a tree with
`m` edges and at most `c` leaves at every node is `A`-cordial when `m ≥ K` and `m ≥ C·c`. -/
def SHyp (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] (K C : ℕ) : Prop :=
  ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (c : ℕ), G.IsTree →
    (∀ v, leavesAt G v ≤ c) → K ≤ Fintype.card V - 1 → C * c ≤ Fintype.card V - 1 → IsCordial A G

variable {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A]

/-! ## Counting -/

omit [AddCommGroup A] in
/-- A map from a finite type onto `A` that takes every value exactly `t` times. -/
theorem exists_even_map {R : Type} [Fintype R] (t : ℕ) (hR : Fintype.card R = Fintype.card A * t) :
    ∃ g : R → A, ∀ x, (univ.filter fun r => g r = x).card = t := by
  have e : R ≃ A × Fin t := Fintype.equivOfCardEq (by simp [hR])
  refine ⟨fun r => (e r).1, fun x => ?_⟩
  have : (univ.filter fun r => (e r).1 = x) = (univ : Finset (Fin t)).map
      ⟨fun i => e.symm (x, i), fun _ _ h => (Prod.ext_iff.1 (e.symm.injective h)).2⟩ := by
    ext r
    simp only [mem_filter, mem_univ, true_and, mem_map]
    constructor
    · intro h
      exact ⟨(e r).2, by rw [← h]; exact e.symm_apply_apply r⟩
    · rintro ⟨i, rfl⟩
      exact congrArg Prod.fst (e.apply_symm_apply (x, i))
  rw [this]; simp

/-! ## Section 1: putting leaves back -/

section Leaves

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

omit [DecidableEq V] in
/-- Taking leaves off a tree leaves a tree: a path between two nodes outside a set of leaves stays outside it. -/
theorem induce_leaves_isTree (hG : G.IsTree) (R : Finset V) (v : V) (hv : v ∉ R)
    (hR : ∀ r ∈ R, G.degree r = 1) : (G.induce {x | x ∉ R}).IsTree := by
  refine ⟨?_, hG.isAcyclic.induce _⟩
  rw [connected_iff]
  refine ⟨fun a b => ?_, ⟨⟨v, hv⟩⟩⟩
  obtain ⟨p, hp⟩ := (hG.connected.preconnected a.1 b.1).exists_isPath
  have key : ∀ x ∈ p.support, x ∈ {x | x ∉ R} := by
    intro x hx hxR
    have hxa : x ≠ a.1 := fun h => a.2 (h ▸ hxR)
    have hxb : x ≠ b.1 := fun h => b.2 (h ▸ hxR)
    obtain ⟨n, hn, hle⟩ := Walk.mem_support_iff_exists_getVert.1 hx
    have h0 : n ≠ 0 := by
      intro h; subst h; simp at hn; exact hxa hn.symm
    have h1 : n ≠ p.length := by
      intro h; subst h; simp at hn; exact hxb hn.symm
    have hlt : n < p.length := lt_of_le_of_ne hle h1
    have a1 : G.Adj x (p.getVert (n - 1)) := by
      have := p.adj_getVert_succ (i := n - 1) (by omega)
      rw [show n - 1 + 1 = n by omega, hn] at this
      exact this.symm
    have a2 : G.Adj x (p.getVert (n + 1)) := hn ▸ p.adj_getVert_succ hlt
    have hne : p.getVert (n - 1) ≠ p.getVert (n + 1) := by
      intro h
      have := hp.getVert_injOn (by simp; omega) (by simp; omega) h
      omega
    have : 1 < G.degree x := by
      rw [← card_neighborFinset_eq_degree]
      exact Finset.one_lt_card.2 ⟨_, by simpa using a1, _, by simpa using a2, hne⟩
    rw [hR x hxR] at this
    exact lt_irrefl _ this
  exact ⟨p.induce _ key⟩

/-- **Section 1.**  Take `k·t` leaves off the node `v`.  If what is left is `A`-cordial, so is the tree. -/
theorem cordial_add_leaves (R : Finset V) (v : V) (hv : v ∉ R) (t : ℕ) (hcard : R.card = Fintype.card A * t)
    (hR : ∀ r ∈ R, G.degree r = 1 ∧ G.Adj v r)
    [DecidableRel (G.induce {x | x ∉ R}).Adj] (h : IsCordial A (G.induce {x | x ∉ R})) : IsCordial A G := by
  classical
  obtain ⟨f', hf'⟩ := h
  obtain ⟨g, hg⟩ := exists_even_map (A := A) (R := R) t (by simpa using hcard)
  let f : V → A := fun x => if h : x ∈ R then g ⟨x, h⟩ else f' ⟨x, h⟩
  have fR : ∀ r : R, f r.1 = g r := fun r => by simp [f, r.2]
  have fS : ∀ s : {x | x ∉ R}, f s.1 = f' s := fun s => by
    have : s.1 ∉ R := s.2
    simp [f, this]
  have countR : ∀ y : A, (R.filter fun r => f r = y).card = t := by
    intro y
    rw [← hg y]
    refine Finset.card_bij (fun r hr => ⟨r, (mem_filter.1 hr).1⟩) ?_ ?_ ?_
    · intro r hr
      simp only [mem_filter, mem_univ, true_and]
      rw [← fR]; exact (mem_filter.1 hr).2
    · intro a _ b _ hab; simpa using hab
    · rintro ⟨r, hr⟩ h
      exact ⟨r, mem_filter.2 ⟨hr, by rw [fR ⟨r, hr⟩]; simpa using h⟩, rfl⟩
  have nodes : ∀ x : A, (univ.filter fun u => f u = x).card
      = (univ.filter fun s : {x | x ∉ R} => f' s = x).card + t := by
    intro x
    rw [← countR x, ← card_filter_add_card_filter_not (s := univ.filter fun u => f u = x) (fun u => u ∉ R)]
    congr 1
    · symm
      refine Finset.card_bij (fun s _ => s.1) ?_ (fun a _ b _ hab => Subtype.ext hab) ?_
      · intro s hs
        simp only [mem_filter, mem_univ, true_and] at hs ⊢
        exact ⟨by rw [fS]; exact hs, s.2⟩
      · intro u hu
        simp only [mem_filter, mem_univ, true_and] at hu
        exact ⟨⟨u, hu.2⟩, by simp only [mem_filter, mem_univ, true_and]; rw [← fS]; exact hu.1, rfl⟩
    · congr 1
      ext u
      simp [and_comm]
  have edges : ∀ x : A, (G.edgeFinset.filter fun e => edgeSum f e = x).card
      = ((G.induce {x | x ∉ R}).edgeFinset.filter fun e => edgeSum f' e = x).card + t := by
    intro x
    rw [← countR (x - f v), ← card_filter_add_card_filter_not
      (s := G.edgeFinset.filter fun e => edgeSum f e = x) (fun e => ∀ u ∈ e, u ∉ R)]
    congr 1
    · symm
      refine Finset.card_bij (fun e _ => e.map Subtype.val) ?_
        (fun a _ b _ hab => Sym2.map.injective Subtype.val_injective hab) ?_
      · intro e he
        induction e using Sym2.ind; rename_i a b
        simp only [mem_filter, mem_edgeFinset, mem_edgeSet, induce_adj, edgeSum_mk] at he
        simp only [Sym2.map_mk, mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk, Sym2.mem_iff]
        refine ⟨⟨he.1, by rw [fS, fS]; exact he.2⟩, ?_⟩
        rintro u (rfl | rfl)
        exacts [a.2, b.2]
      · intro e he
        induction e using Sym2.ind; rename_i a b
        simp only [mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk, Sym2.mem_iff] at he
        have ha : a ∉ R := he.2 a (Or.inl rfl)
        have hb : b ∉ R := he.2 b (Or.inr rfl)
        refine ⟨s((⟨a, ha⟩ : {x | x ∉ R}), ⟨b, hb⟩), ?_, rfl⟩
        simp only [mem_filter, mem_edgeFinset, mem_edgeSet, induce_adj, edgeSum_mk]
        refine ⟨he.1.1, ?_⟩
        rw [← fS, ← fS]; exact he.1.2
    · symm
      refine Finset.card_bij (fun r _ => s(v, r)) ?_ ?_ ?_
      · intro r hr
        rw [mem_filter] at hr
        simp only [mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk, Sym2.mem_iff]
        refine ⟨⟨(hR r hr.1).2, by rw [hr.2]; abel⟩, fun h => h r (Or.inr rfl) hr.1⟩
      · intro a _ b hb hab
        rcases Sym2.eq_iff.1 hab with h | h
        · exact h.2
        · exact absurd (h.1 ▸ (mem_filter.1 hb).1) hv
      · intro e he
        rw [mem_filter, mem_filter] at he
        obtain ⟨⟨hadj, hsum⟩, hnot⟩ := he
        push Not at hnot
        obtain ⟨r, hre, hrR⟩ := hnot
        obtain ⟨w, rfl⟩ := Sym2.mem_iff_exists.1 hre
        rw [mem_edgeFinset, mem_edgeSet] at hadj
        have hwv : w = v := by
          obtain ⟨z, hz⟩ := Finset.card_eq_one.1 (by rw [card_neighborFinset_eq_degree]; exact (hR r hrR).1 :
            (G.neighborFinset r).card = 1)
          have h1 : w ∈ G.neighborFinset r := by simpa using hadj
          have h2 : v ∈ G.neighborFinset r := by simpa using (hR r hrR).2.symm
          rw [hz, mem_singleton] at h1 h2
          rw [h1, h2]
        subst hwv
        refine ⟨r, mem_filter.2 ⟨hrR, ?_⟩, Sym2.eq_swap⟩
        rw [edgeSum_mk] at hsum
        rw [← hsum]; abel
  refine ⟨f, fun x y => ?_⟩
  have := hf' x y
  rw [nodes x, nodes y, edges x, edges y]
  omega

end Leaves

/-! ## Section 2: few inner nodes -/

/-- A balanced labelling in which a given small set of nodes all get `0`, and `0` is used most. -/
theorem exists_balanced {V : Type} [Fintype V] [DecidableEq V] (I : Finset V)
    (hI : (I.card - 1) * Fintype.card A < Fintype.card V) :
    ∃ f : V → A, (∀ v ∈ I, f v = 0) ∧ (∀ x, (univ.filter fun v => f v = x).card ≤
        (univ.filter fun v => f v = 0).card) ∧
      ∀ x, (univ.filter fun v => f v = 0).card ≤ (univ.filter fun v => f v = x).card + 1 := by
  set n := Fintype.card V with hn
  set k := Fintype.card A with hk
  have hk0 : 0 < k := Fintype.card_pos
  have : NeZero k := ⟨hk0.ne'⟩
  -- the elements of `A` in an order that starts with 0
  obtain ⟨e, he⟩ : ∃ e : Fin k ≃ A, e 0 = 0 := by
    let e₀ : Fin k ≃ A := (Fintype.equivFin A).symm
    exact ⟨e₀.trans (Equiv.swap (e₀ 0) 0), by simp⟩
  let ν : V ≃ Fin n := Fintype.equivFin V
  let h : V → A := fun v => e (Fin.ofNat k (ν v).val)
  have count : ∀ j : Fin k, (univ.filter fun v => h v = e j).card
      = n / k + if j.val < n % k then 1 else 0 := by
    intro j
    have hc : (univ.filter fun v => h v = e j).card = Nat.count (fun i => i ≡ j.val [MOD k]) n := by
      rw [Nat.count_eq_card_filter_range]
      refine Finset.card_bij (fun v _ => (ν v).val) ?_ ?_ ?_
      · intro v hv
        simp only [mem_filter, mem_univ, true_and, h, e.apply_eq_iff_eq] at hv
        simp only [mem_filter, mem_range]
        refine ⟨(ν v).isLt, ?_⟩
        have := congrArg Fin.val hv
        simp [Fin.ofNat] at this
        rw [Nat.ModEq, this, Nat.mod_eq_of_lt j.isLt]
      · intro a _ b _ hab
        exact ν.injective (Fin.ext hab)
      · intro i hi
        simp only [mem_filter, mem_range] at hi
        refine ⟨ν.symm ⟨i, hi.1⟩, ?_, by simp⟩
        simp only [mem_filter, mem_univ, true_and, h, e.apply_eq_iff_eq, Equiv.apply_symm_apply]
        apply Fin.ext
        have := hi.2
        rw [Nat.ModEq, Nat.mod_eq_of_lt j.isLt] at this
        simpa [Fin.ofNat] using this
    rw [hc, Nat.count_modEq_card n hk0, Nat.mod_eq_of_lt j.isLt]
  have h0 : (univ.filter fun v => h v = 0).card = n / k + if 0 < n % k then 1 else 0 := by
    have := count 0
    rw [he, Fin.val_zero] at this
    convert this
  have hIle : I.card ≤ (univ.filter fun v => h v = 0).card := by
    rw [h0]
    have hd := Nat.div_add_mod n k
    have hm := Nat.mod_lt n hk0
    by_contra hcon
    have h1 : n / k + (if 0 < n % k then 1 else 0) ≤ I.card - 1 := by omega
    have h2 := Nat.mul_le_mul_right k h1
    have h3 : n ≤ (n / k + (if 0 < n % k then 1 else 0)) * k := by
      split
      · rw [Nat.add_mul, one_mul, Nat.mul_comm]; omega
      · rw [add_zero, Nat.mul_comm]; omega
    omega
  -- move `I` into the nodes that `h` sends to 0
  obtain ⟨J, hJ, hJc⟩ := Finset.exists_subset_card_eq hIle
  have eIJ : {v // v ∈ I} ≃ {v // v ∈ J} := Finset.equivOfCardEq hJc.symm
  let π : Equiv.Perm V := eIJ.extendSubtype
  have hπ : ∀ x, (univ.filter fun v => h (π v) = x).card = (univ.filter fun v => h v = x).card := by
    intro x
    refine Finset.card_bij (fun v _ => π v) (by simp) (fun a _ b _ hab => π.injective hab) ?_
    intro w hw
    exact ⟨π.symm w, by simpa using hw, by simp⟩
  refine ⟨fun v => h (π v), fun v hv => ?_, fun x => ?_, fun x => ?_⟩
  · have : π v ∈ J := eIJ.extendSubtype_mem v hv
    exact (mem_filter.1 (hJ this)).2
  all_goals
    obtain ⟨j, rfl⟩ := e.surjective x
    rw [hπ, hπ, h0, count j]
    have := j.isLt
    split <;> split <;> omega

/-- **Section 2.**  A tree with at least 3 nodes and `i` inner nodes, `(i-1)·k < n`, is `A`-cordial. -/
theorem cordial_of_few_inner {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : G.IsTree) (h3 : 3 ≤ Fintype.card V)
    (hI : ((inner G).card - 1) * Fintype.card A < Fintype.card V) : IsCordial A G := by
  classical
  obtain ⟨f, fI, fmax, fmin⟩ := exists_balanced (A := A) (inner G) hI
  have : Nontrivial V := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  have deg : ∀ v, v ∉ inner G → G.degree v = 1 := by
    intro v hv
    have := hG.connected.preconnected.degree_pos_of_nontrivial v
    simp [inner] at hv
    omega
  have only : ∀ a b, G.degree a = 1 → G.Adj a b → ∀ w, G.Adj a w → w = b := by
    intro a b ha hab w haw
    obtain ⟨z, _, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 ha
    rw [huniq w haw, huniq b hab]
  -- no edge joins two leaves
  have notboth : ∀ a b, G.Adj a b → a ∉ inner G → b ∉ inner G → False := by
    intro a b hab ha hb
    have closed : ∀ (x y : V) (p : G.Walk x y), x = a ∨ x = b → y = a ∨ y = b := by
      intro x y p
      induction p with
      | nil => exact id
      | @cons x z y hxz p ih =>
        intro hx
        apply ih
        rcases hx with rfl | rfl
        · exact Or.inr (only _ _ (deg _ ha) hab _ hxz)
        · exact Or.inl (only _ _ (deg _ hb) hab.symm _ hxz)
    have : ∀ w, w = a ∨ w = b := fun w => by
      obtain ⟨p⟩ := hG.connected.preconnected a w
      exact closed _ _ p (Or.inl rfl)
    have : (univ : Finset V) ⊆ {a, b} := fun w _ => by simpa using this w
    have := (card_le_card this).trans card_le_two
    rw [card_univ] at this
    omega
  have nz : ∀ x : A, x ≠ 0 → (G.edgeFinset.filter fun e => edgeSum f e = x).card
      = (univ.filter fun v => f v = x).card := by
    intro x hx
    have leaf : ∀ v, f v = x → v ∉ inner G := fun v hv hI => hx (by rw [← hv, fI v hI])
    have nb : ∀ v, f v = x → ∃ w, G.Adj v w ∧ w ∈ inner G := by
      intro v hv
      obtain ⟨w, hw, -⟩ := degree_eq_one_iff_existsUnique_adj.1 (deg v (leaf v hv))
      exact ⟨w, hw, by_contra fun h => notboth v w hw (leaf v hv) h⟩
    symm
    refine Finset.card_bij (fun v hv => s(v, (nb v (mem_filter.1 hv).2).choose)) ?_ ?_ ?_
    · intro v hv
      have hs := (nb v (mem_filter.1 hv).2).choose_spec
      simp only [mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk]
      exact ⟨hs.1, by rw [fI _ hs.2, add_zero]; exact (mem_filter.1 hv).2⟩
    · intro a ha b hb hab
      rcases Sym2.eq_iff.1 hab with h | h
      · exact h.1
      · have hs := (nb b (mem_filter.1 hb).2).choose_spec
        rw [← h.1] at hs
        exact absurd hs.2 (leaf a (mem_filter.1 ha).2)
    · intro e he
      induction e using Sym2.ind; rename_i a b
      simp only [mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk] at he
      obtain ⟨hab, hs⟩ := he
      -- one end is a leaf, the other inner
      have main : ∀ a b, G.Adj a b → f a + f b = x → a ∉ inner G →
          ∃ v, ∃ hv : v ∈ univ.filter (fun v => f v = x),
            s(v, (nb v (mem_filter.1 hv).2).choose) = s(a, b) := by
        intro a b hab hs ha
        have hbI : b ∈ inner G := by_contra fun h => notboth a b hab ha h
        have hfa : f a = x := by rw [fI b hbI, add_zero] at hs; exact hs
        refine ⟨a, mem_filter.2 ⟨mem_univ _, hfa⟩, ?_⟩
        have hs' := (nb a hfa).choose_spec
        rw [only a b (deg a ha) hab _ hs'.1]
      by_cases ha : a ∈ inner G
      · by_cases hb : b ∈ inner G
        · rw [fI a ha, fI b hb, add_zero] at hs
          exact absurd hs.symm hx
        · obtain ⟨v, hv, h⟩ := main b a hab.symm (by rw [add_comm]; exact hs) hb
          exact ⟨v, hv, h.trans Sym2.eq_swap⟩
      · exact main a b hab hs ha
  have zero : (G.edgeFinset.filter fun e => edgeSum f e = 0).card + 1 = (univ.filter fun v => f v = 0).card := by
    have e1 := card_eq_sum_card_fiberwise (s := G.edgeFinset) (t := univ) (f := edgeSum f) (by simp)
    have v1 := card_eq_sum_card_fiberwise (s := (univ : Finset V)) (t := univ) (f := f) (by simp)
    rw [← add_sum_erase _ _ (mem_univ (0 : A))] at e1 v1
    rw [sum_congr rfl (fun x hx => nz x (ne_of_mem_erase hx))] at e1
    have := hG.card_edgeFinset
    rw [card_univ] at v1
    omega
  refine ⟨f, fun x y => ⟨?_, ?_⟩⟩
  · exact (fmax x).trans (fmin y)
  · have hx := fmax x
    have hy := fmin y
    have hx' := fmin x
    have hy' := fmax y
    by_cases x0 : x = 0 <;> by_cases y0 : y = 0
    · subst x0; subst y0; omega
    · subst x0; rw [nz y y0]; omega
    · subst y0; rw [nz x x0]; omega
    · rw [nz x x0, nz y y0]; exact hx.trans hy

/-! ## Section 3: the induction -/

/-- A tree that is not `A`-cordial has few inner nodes. -/
theorem few_inner (K C : ℕ) (S : SHyp A K C) (hC : 1 ≤ C) (hK : 4 * Fintype.card A * C ≤ K) (m : ℕ) :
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
    · -- some node has more than `m / C` leaves
      have wide : ∃ v, m / C < leavesAt G v := by
        by_contra h
        push Not at h
        exact bad (S V G (m / C) hG h (by omega) (by rw [hm]; exact Nat.mul_div_le m C))
      obtain ⟨v, hv⟩ := wide
      have mC : 4 * k ≤ m / C := by
        rw [Nat.le_div_iff_mul_le hC]; omega
      set L := leavesAt G v with hL
      set r := k * (L / k) with hr
      have rle : r ≤ L := Nat.mul_div_le L k
      have rge : L < r + k := by
        have := Nat.div_add_mod L k
        have := Nat.mod_lt L hk0
        omega
      obtain ⟨R, hRsub, hRc⟩ := Finset.exists_subset_card_eq
        (show r ≤ ((G.neighborFinset v).filter fun w => G.degree w = 1).card from rle)
      have hR : ∀ x ∈ R, G.degree x = 1 ∧ G.Adj v x := by
        intro x hx
        have := mem_filter.1 (hRsub hx)
        exact ⟨this.2, by simpa using this.1⟩
      have hvR : v ∉ R := fun h => (hR v h).2.ne rfl
      have tree' := induce_leaves_isTree G hG R v hvR (fun x hx => (hR x hx).1)
      have card' : Fintype.card {x | x ∉ R} = Fintype.card V - r := by
        have : Fintype.card {x | x ∉ R} = Fintype.card {x // ¬ x ∈ R} := Fintype.card_congr (Equiv.refl _)
        rw [this, Fintype.card_subtype_compl, Fintype.card_coe, hRc]
      have bad' : ¬ IsCordial A (G.induce {x | x ∉ R}) := fun h =>
        bad (cordial_add_leaves G R v hvR (L / k) hRc hR h)
      -- the removed part is large
      have big : m ≤ 2 * C * r := by
        have h1 : m < C * (m / C + 1) := Nat.lt_mul_div_succ m hC
        have h2 : m / C + 1 ≤ r + k := by omega
        have h3 : k ≤ r := by omega
        have h4 : m / C + 1 ≤ 2 * r := by omega
        have h5 := Nat.mul_le_mul_left C h4
        have : C * (2 * r) = 2 * C * r := by ring
        omega
      have big2 : 2 * k ≤ r := by omega
      have rm : r ≤ m := by
        have : L ≤ G.degree v := by
          rw [← card_neighborFinset_eq_degree]; exact card_filter_le _ _
        have := G.degree_lt_card_verts v
        omega
      have step := ih (m - r) (by omega) _ (G.induce {x | x ∉ R}) tree' (by omega) bad'
      -- at most one node stops being inner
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

/-- **The theorem, from (S)**: with explicit size. -/
theorem large_cordial_of_S (K C : ℕ) (S : SHyp A K C) {V : Type} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hG : G.IsTree)
    (large : 2 * Fintype.card A * (max K (4 * Fintype.card A * max C 1) + 1) + 3 ≤ Fintype.card V) :
    IsCordial A G := by
  classical
  set k := Fintype.card A with hk
  have hk0 : 0 < k := Fintype.card_pos
  set C' := max C 1 with hC'
  set K' := max K (4 * k * C') with hK'
  have S' : SHyp A K' C' := by
    intro W _ H _ c hH hc h1 h2
    exact S W H c hH hc (le_trans (le_max_left _ _) h1)
      (le_trans (Nat.mul_le_mul_right c (le_max_left _ _)) h2)
  by_contra bad
  have h := few_inner K' C' S' (le_max_right _ _) (le_max_right _ _) _ V G hG rfl bad
  rw [← hk] at h
  apply bad
  refine cordial_of_few_inner G hG (by omega) ?_
  set i := (inner G).card
  set n := Fintype.card V
  have h2 : 2 * (k * i) ≤ 2 * (n - 1) := by
    rw [mul_assoc, mul_assoc] at h; rw [mul_assoc] at large; omega
  have h3 : (i - 1) * k ≤ i * k := Nat.mul_le_mul_right k (Nat.sub_le i 1)
  rw [Nat.mul_comm i k] at h3
  rw [← hk]
  omega

/-- **For every finite abelian group `A`, the trees that are not `A`-cordial have boundedly many nodes —
assuming (S).** -/
theorem conjecture_6_3_of_S (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A]
    (S : ∃ K C : ℕ, SHyp A K C) :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.IsTree → IsCordial A G := by
  obtain ⟨K, C, S⟩ := S
  refine ⟨2 * Fintype.card A * (max K (4 * Fintype.card A * max C 1) + 1) + 3, fun n hn G _ hG => ?_⟩
  exact large_cordial_of_S K C S G hG (by simpa using hn)

/-- (S) with the numbers of `short_B_30dec.md`: `m ≥ max(5·10⁴·k·ln(32k²), 576·g·k·ln(16gk²), 144·c·k·ln(8k²))`.
The number `g ≥ 1` of cyclic factors is replaced by `k`, which only asks more of the tree. -/
def SPaper (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] : Prop :=
  ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (c : ℕ), G.IsTree →
    (∀ v, leavesAt G v ≤ c) →
    let k : ℝ := Fintype.card A
    let m : ℝ := (Fintype.card V - 1 : ℕ)
    5 * 10 ^ 4 * k * Real.log (32 * k ^ 2) ≤ m → 576 * k * k * Real.log (16 * k * k ^ 2) ≤ m →
    144 * c * k * Real.log (8 * k ^ 2) ≤ m → IsCordial A G

theorem SHyp_of_SPaper (h : SPaper A) : ∃ K C : ℕ, SHyp A K C := by
  refine ⟨max ⌈5 * 10 ^ 4 * (Fintype.card A : ℝ) * Real.log (32 * (Fintype.card A : ℝ) ^ 2)⌉₊ ⌈576 * (Fintype.card A : ℝ) * (Fintype.card A : ℝ) * Real.log (16 * (Fintype.card A : ℝ) * (Fintype.card A : ℝ) ^ 2)⌉₊,
    ⌈144 * (Fintype.card A : ℝ) * Real.log (8 * (Fintype.card A : ℝ) ^ 2)⌉₊, ?_⟩
  intro V _ G _ c hG hc h1 h2
  refine h V G c hG hc ?_ ?_ ?_
  · exact (Nat.le_ceil _).trans (by exact_mod_cast le_trans (le_max_left _ _) h1)
  · exact (Nat.le_ceil _).trans (by exact_mod_cast le_trans (le_max_right _ _) h1)
  · have h3 : (144 * (Fintype.card A : ℝ) * Real.log (8 * (Fintype.card A : ℝ) ^ 2)) * c ≤ (⌈144 * (Fintype.card A : ℝ) * Real.log (8 * (Fintype.card A : ℝ) ^ 2)⌉₊ : ℝ) * c :=
      mul_le_mul_of_nonneg_right (Nat.le_ceil _) (Nat.cast_nonneg _)
    have h4 : (⌈144 * (Fintype.card A : ℝ) * Real.log (8 * (Fintype.card A : ℝ) ^ 2)⌉₊ : ℝ) * c ≤ ((Fintype.card V - 1 : ℕ) : ℝ) := by
      exact_mod_cast h2
    change 144 * (c : ℝ) * (Fintype.card A : ℝ) * Real.log (8 * (Fintype.card A : ℝ) ^ 2) ≤ _
    linarith

/-- **Conjecture 6.3 of Erickson and others, from (S) with the numbers of the paper.** -/
theorem conjecture_6_3_of_SPaper (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] (S : SPaper A) :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.IsTree → IsCordial A G :=
  conjecture_6_3_of_S A (SHyp_of_SPaper S)

end Cordial
