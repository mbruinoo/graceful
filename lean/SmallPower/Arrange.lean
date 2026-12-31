import Mathlib
import SmallPower.Cut

/-!
# Every tree has an arrangement (section 2 of `small_power_B_31dec.md`)

The *arrangement* is all that sections 4 to 7 see of the tree.  Here it is built by cutting, and identity (1) and the
number of layers are proved.

Inside the induction an edge is named by its lower node `u` (the edge from `u` to `par u`).
-/

open SimpleGraph Finset

namespace SmallPower

variable {V : Type} [Fintype V] [DecidableEq V]

/-- Sets of nodes, a top set, a parent set for every other one, and the identity (1). -/
structure Arrangement (V ι : Type) [Fintype V] [DecidableEq V] [Fintype ι] [DecidableEq ι] where
  /-- which set a node is in -/
  set : V → ι
  /-- the top set `U` -/
  top : ι
  /-- the parent set -/
  par : ι → ι
  /-- a number that goes up from a set to its parent -/
  ht : ι → ℕ
  /-- the two colours -/
  col : V → Bool
  /-- all edges of the tree -/
  edges : Finset (Sym2 V)
  /-- the edges that are counted -/
  kept : Finset (Sym2 V)
  nonempty : Function.Surjective set
  card_edges : edges.card + 1 = Fintype.card V
  proper : ∀ x y, s(x, y) ∈ edges → col x ≠ col y
  kept_sub : kept ⊆ edges
  ht_lt : ∀ w, w ≠ top → ht w < ht (par w)
  near : ∀ d ∈ kept, ∃ w, w ≠ top ∧ (d.map set = s(w, w) ∨ d.map set = s(w, par w))

namespace Arrangement

variable {ι : Type} [Fintype ι] [DecidableEq ι] (A : Arrangement V ι)

/-- number of nodes of a set -/
def s (w : ι) : ℕ := (univ.filter fun v => A.set v = w).card
/-- number of kept edges inside a set -/
def e (w : ι) : ℕ := (A.kept.filter fun d => d.map A.set = Sym2.mk w w).card
/-- number of kept edges from a set to its parent set -/
def c (w : ι) : ℕ := (A.kept.filter fun d => d.map A.set = Sym2.mk w (A.par w)).card
/-- the child sets -/
def children (v : ι) : Finset ι := univ.filter fun w => w ≠ A.top ∧ A.par w = v

/-- Conditions 1 to 3 of the page. -/
structure Good : Prop where
  c12 : ∀ w, w ≠ A.top → A.c w = 1 ∨ A.c w = 2
  ident : ∀ v, v ≠ A.top → ∑ w ∈ A.children v, (A.c w - 1) + A.e v + 1 = A.s v
  topsum : ∑ w ∈ A.children A.top, (A.c w - 1) ≤ A.s A.top

end Arrangement

/-! ## The induction -/

namespace Rooted

variable (R : Rooted V)

/-- The edges (lower nodes) from `u ∈ w` or `v ∈ w'` inside the part `C` with highest node `h`. -/
def between (C : Finset V) (h : V) (a b : Finset V) : Finset V :=
  C.filter fun u => u ≠ h ∧ ((u ∈ a ∧ R.par u ∈ b) ∨ (u ∈ b ∧ R.par u ∈ a))

/-- The edges (lower nodes) inside the set `w`, within the part with highest node `h`. -/
def within (C : Finset V) (h : V) (w : Finset V) : Finset V := C.filter fun u => u ≠ h ∧ u ∈ w ∧ R.par u ∈ w

/-- What the cutting of a part `C` gives: the set of every node, the parent of every set, the number of layers. -/
structure Dec (C : Finset V) (h : V) (k m : ℕ) (Q S : Finset V) (σ : V → Finset V) (π : Finset V → Finset V)
    (ht : Finset V → ℕ) : Prop where
  S_sub : S ⊆ C
  S_ne : S.Nonempty
  Q_sub : Q ⊆ S
  S_set : ∀ u ∈ S, σ u = S
  self : ∀ u ∈ C, u ∈ σ u ∧ σ u ⊆ C ∧ (σ u).card ≤ 2 * k + 1
  same : ∀ u ∈ C, ∀ v ∈ σ u, σ v = σ u
  htS : ht S + 1 = m
  par : ∀ u ∈ C, σ u ≠ S → (∃ v ∈ C, π (σ u) = σ v) ∧ ht (σ u) < ht (π (σ u))
  c12 : ∀ u ∈ C, σ u ≠ S → 1 ≤ (R.between C h (σ u) (π (σ u))).card ∧ (R.between C h (σ u) (π (σ u))).card ≤ 2
  ident : ∀ u ∈ C, σ u ≠ S →
    ∑ w ∈ (C.image σ).filter (fun w => w ≠ S ∧ π w = σ u), ((R.between C h w (π w)).card - 1)
      + (R.within C h (σ u)).card + 1 = (σ u).card
  topid : ∑ w ∈ (C.image σ).filter (fun w => w ≠ S ∧ π w = S), ((R.between C h w (π w)).card - 1)
      + (R.within C h S).card + 1 = S.card
  near : ∀ u ∈ C, u ≠ h → σ u = σ (R.par u) ∨ (σ u ≠ S ∧ π (σ u) = σ (R.par u)) ∨
    (σ (R.par u) ≠ S ∧ π (σ (R.par u)) = σ u)

theorem decompose (k : ℕ) (k2 : 2 ≤ k) : ∀ (m : ℕ) (C : Finset V) (h : V), R.IsPart C h → C.card < k ^ m →
    ∀ Q ⊆ C, Q.card ≤ 2 → ∃ S σ π ht, R.Dec C h k m Q S σ π ht := by
  classical
  intro m
  induction m with
  | zero =>
    intro C h P small
    have : 0 < C.card := card_pos.2 ⟨h, P.mem⟩
    rw [pow_zero] at small
    omega
  | succ m ih =>
  intro C h P small Q QC Q2
  obtain ⟨S, top, QS, SC, Sne, Scard, tops, step, parts⟩ := R.cut1 P Q QC Q2 k k2
  set Pt : V → Finset V := fun t => (C \ S).filter fun u => top u = t with hPt
  set T : Finset V := (C \ S).filter fun t => top t = t with hT
  have memPt : ∀ t u, u ∈ Pt t ↔ u ∈ C \ S ∧ top u = t := fun t u => mem_filter
  have memT : ∀ t, t ∈ T ↔ t ∈ C \ S ∧ top t = t := fun t => mem_filter
  have topT : ∀ u ∈ C \ S, top u ∈ T ∧ u ∈ Pt (top u) := fun u hu =>
    ⟨(memT _).2 (tops u hu), (memPt _ _).2 ⟨hu, rfl⟩⟩
  have PtC : ∀ t, Pt t ⊆ C := fun t u hu => (mem_sdiff.1 ((memPt t u).1 hu).1).1
  have PtS : ∀ t, ∀ u ∈ Pt t, u ∉ S := fun t u hu => (mem_sdiff.1 ((memPt t u).1 hu).1).2
  -- the nodes of each part that are joined to `S`
  set Qt : V → Finset V := fun t => (Pt t).filter fun u => (u ≠ h ∧ R.par u ∈ S) ∨ ∃ s ∈ S, s ≠ h ∧ R.par s = u
    with hQt
  have Qt2 : ∀ t ∈ T, (Qt t).card ≤ 2 := by
    intro t ht
    obtain ⟨tC, tt⟩ := (memT t).1 ht
    have E2 := (parts t tC tt).2.2.2
    have sub : Qt t ⊆ (C.filter fun u => u ≠ h ∧ ((u ∈ Pt t ∧ R.par u ∈ S) ∨ (u ∈ S ∧ R.par u ∈ Pt t))).image
        fun u => if u ∈ S then R.par u else u := by
      intro u hu
      rw [hQt, mem_filter] at hu
      obtain ⟨uP, a | ⟨x, xS, xh, rfl⟩⟩ := hu
      · exact mem_image.2 ⟨u, mem_filter.2 ⟨PtC t uP, a.1, Or.inl ⟨uP, a.2⟩⟩, if_neg (PtS t u uP)⟩
      · exact mem_image.2 ⟨x, mem_filter.2 ⟨SC xS, xh, Or.inr ⟨xS, uP⟩⟩, if_pos xS⟩
    exact (card_le_card sub).trans (card_image_le.trans E2)
  have small' : ∀ t ∈ T, (Pt t).card < k ^ m := by
    intro t ht
    obtain ⟨tC, tt⟩ := (memT t).1 ht
    have size := (parts t tC tt).2.1
    have : (Pt t).card * k < k ^ m * k := by
      rw [← pow_succ]; exact lt_of_le_of_lt size small
    exact Nat.lt_of_mul_lt_mul_right this
  have rec_ : ∀ t ∈ T, ∃ S' σ π ht, R.Dec (Pt t) t k m (Qt t) S' σ π ht := by
    intro t ht
    obtain ⟨tC, tt⟩ := (memT t).1 ht
    exact ih (Pt t) t (parts t tC tt).1 (small' t ht) (Qt t) (filter_subset _ _) (Qt2 t ht)
  choose! St σt πt htt D using rec_
  -- glue
  set σ : V → Finset V := fun u => if u ∈ S then S else σt (top u) u with hσ
  have σS : ∀ u ∈ S, σ u = S := fun u hu => if_pos hu
  have σP : ∀ t ∈ T, ∀ u ∈ Pt t, σ u = σt t u := by
    intro t _ u hu
    simp only [hσ, if_neg (PtS t u hu), ((memPt t u).1 hu).2]
  have sub : ∀ t ∈ T, ∀ u ∈ Pt t, u ∈ σt t u ∧ σt t u ⊆ Pt t ∧ (σt t u).card ≤ 2 * k + 1 :=
    fun t ht u hu => (D t ht).self u hu
  have notS : ∀ t ∈ T, ∀ u ∈ Pt t, σt t u ≠ S := by
    intro t ht u hu e
    have a := (sub t ht u hu).1
    exact PtS t u hu (e ▸ a)
  have same_part : ∀ t ∈ T, ∀ t' ∈ T, ∀ u ∈ Pt t, ∀ v ∈ Pt t', σt t u = σt t' v → t = t' := by
    intro t ht t' ht' u hu v hv e
    have a : u ∈ Pt t' := (sub t' ht' v hv).2.1 (e ▸ (sub t ht u hu).1)
    rw [← ((memPt t u).1 hu).2, ((memPt t' u).1 a).2]
  have inT : ∀ t ∈ T, ∀ w ∈ (Pt t).image (σt t), ∃ u ∈ Pt t, σt t u = w := fun t _ w hw => mem_image.1 hw
  have StPt : ∀ t ∈ T, ∀ u ∈ St t, u ∈ Pt t := fun t ht u hu => (D t ht).S_sub hu
  have St_set : ∀ t ∈ T, ∃ u ∈ Pt t, σt t u = St t := by
    intro t ht
    obtain ⟨u, hu⟩ := (D t ht).S_ne
    exact ⟨u, StPt t ht u hu, (D t ht).S_set u hu⟩
  -- which part a set belongs to
  have owner : ∀ w : Finset V, ∃ t, (∃ t ∈ T, ∃ u ∈ Pt t, σt t u = w) → t ∈ T ∧ ∃ u ∈ Pt t, σt t u = w := by
    intro w
    by_cases c : ∃ t ∈ T, ∃ u ∈ Pt t, σt t u = w
    · obtain ⟨t, a, b⟩ := c
      exact ⟨t, fun _ => ⟨a, b⟩⟩
    · exact ⟨h, fun c' => absurd c' c⟩
  choose own hown using owner
  have own_eq : ∀ t ∈ T, ∀ u ∈ Pt t, own (σt t u) = t := by
    intro t ht u hu
    obtain ⟨a, v, hv, e⟩ := hown (σt t u) ⟨t, ht, u, hu, rfl⟩
    exact same_part _ a t ht v hv u hu e
  set π : Finset V → Finset V := fun w => if w = St (own w) then S else πt (own w) w with hπ
  set ht' : Finset V → ℕ := fun w => if w = S then m else htt (own w) w with hht
  have πSt : ∀ t ∈ T, π (St t) = S := by
    intro t ht
    obtain ⟨u, hu, e⟩ := St_set t ht
    have : own (St t) = t := e ▸ own_eq t ht u hu
    simp only [hπ, this, if_pos]
  have πin : ∀ t ∈ T, ∀ u ∈ Pt t, σt t u ≠ St t → π (σt t u) = πt t (σt t u) := by
    intro t ht u hu ne
    simp only [hπ, own_eq t ht u hu, if_neg ne]
  have htin : ∀ t ∈ T, ∀ u ∈ Pt t, ht' (σt t u) = htt t (σt t u) := by
    intro t ht u hu
    simp only [hht, if_neg (notS t ht u hu), own_eq t ht u hu]
  have htS : ht' S = m := by simp [hht]
  -- the parent of a set of the part `t` which is not its top set stays in the part
  have πmem : ∀ t ∈ T, ∀ u ∈ Pt t, σt t u ≠ St t → ∃ v ∈ Pt t, π (σt t u) = σt t v := by
    intro t ht u hu ne
    obtain ⟨⟨v, hv, e⟩, -⟩ := (D t ht).par u hu ne
    exact ⟨v, hv, (πin t ht u hu ne).trans e⟩
  -- edges of a part are the same seen from `C`
  have inpart : ∀ t ∈ T, ∀ u : V, ∀ a ⊆ Pt t, ∀ b ⊆ Pt t,
      (u ∈ C ∧ u ≠ h ∧ ((u ∈ a ∧ R.par u ∈ b) ∨ (u ∈ b ∧ R.par u ∈ a))) ↔
      (u ∈ Pt t ∧ u ≠ t ∧ ((u ∈ a ∧ R.par u ∈ b) ∨ (u ∈ b ∧ R.par u ∈ a))) := by
    intro t ht u a ha b hb
    obtain ⟨tC, tt⟩ := (memT t).1 ht
    have part := (parts t tC tt).1
    constructor
    · rintro ⟨-, uh, x⟩
      have uP : u ∈ Pt t ∧ R.par u ∈ Pt t := by
        rcases x with x | x
        · exact ⟨ha x.1, hb x.2⟩
        · exact ⟨hb x.1, ha x.2⟩
      refine ⟨uP.1, fun e => ?_, x⟩
      subst e
      have ur := (P.up u (PtC _ uP.1) uh).1
      exact part.top ur uP.2
    · rintro ⟨uP, ut, x⟩
      refine ⟨PtC t uP, fun e => ?_, x⟩
      have h1 := R.part_d part uP
      have h2 := R.part_d P (PtC t (part.mem))
      have ur := (part.up u uP ut).1
      have h3 := R.part_d P (PtC t (part.up u uP ut).2)
      have := R.dpar u ur
      rw [e] at this h3
      omega
  have btw : ∀ t ∈ T, ∀ a ⊆ Pt t, ∀ b ⊆ Pt t, R.between C h a b = R.between (Pt t) t a b := by
    intro t ht a ha b hb
    ext u
    simp only [between, mem_filter]
    exact inpart t ht u a ha b hb
  have wth : ∀ t ∈ T, ∀ a ⊆ Pt t, R.within C h a = R.within (Pt t) t a := by
    intro t ht a ha
    ext u
    have := inpart t ht u a ha a ha
    simp only [or_self] at this
    simp only [within, mem_filter]
    exact this
  -- the edges between a part and `S` are the edges between its top set and `S`
  have cross : ∀ t ∈ T, R.between C h (St t) S =
      C.filter fun u => u ≠ h ∧ ((u ∈ Pt t ∧ R.par u ∈ S) ∨ (u ∈ S ∧ R.par u ∈ Pt t)) := by
    intro t ht
    ext u
    simp only [between, mem_filter]
    refine and_congr_right fun uC => and_congr_right fun uh => or_congr ?_ ?_
    · refine and_congr_left fun pu => ⟨fun a => StPt t ht u a, fun a => (D t ht).Q_sub ?_⟩
      exact mem_filter.2 ⟨a, Or.inl ⟨uh, pu⟩⟩
    · refine and_congr_right fun uS => ⟨fun a => StPt t ht _ a, fun a => (D t ht).Q_sub ?_⟩
      exact mem_filter.2 ⟨a, Or.inr ⟨u, uS, uh, rfl⟩⟩
  have c_top : ∀ t ∈ T, 1 ≤ (R.between C h (St t) S).card ∧ (R.between C h (St t) S).card ≤ 2 := by
    intro t ht
    obtain ⟨tC, tt⟩ := (memT t).1 ht
    rw [cross t ht]
    exact (parts t tC tt).2.2
  -- the children of a set
  have imC : ∀ w ∈ C.image σ, w ≠ S → ∃ t ∈ T, w ∈ (Pt t).image (σt t) := by
    intro w hw ne
    obtain ⟨u, uC, rfl⟩ := mem_image.1 hw
    have uS : u ∉ S := fun a => ne (σS u a)
    obtain ⟨a, b⟩ := topT u (mem_sdiff.2 ⟨uC, uS⟩)
    exact ⟨_, a, mem_image.2 ⟨u, b, (σP _ a u b).symm⟩⟩
  have imP : ∀ t ∈ T, ∀ u ∈ Pt t, σt t u ∈ C.image σ :=
    fun t ht u hu => mem_image.2 ⟨u, PtC t hu, σP t ht u hu⟩
  have kids : ∀ t ∈ T, ∀ u ∈ Pt t,
      (C.image σ).filter (fun w => w ≠ S ∧ π w = σt t u) =
        ((Pt t).image (σt t)).filter (fun w => w ≠ St t ∧ πt t w = σt t u) := by
    intro t ht u hu
    ext w
    simp only [mem_filter]
    constructor
    · rintro ⟨wim, wS, pw⟩
      obtain ⟨t', ht2, wim'⟩ := imC w wim wS
      obtain ⟨v, hv, rfl⟩ := inT t' ht2 w wim'
      have ne : σt t' v ≠ St t' := by
        intro e
        rw [e, πSt t' ht2] at pw
        exact notS t ht u hu pw.symm
      obtain ⟨x, hx, ex⟩ := πmem t' ht2 v hv ne
      have := same_part t' ht2 t ht x hx u hu (ex.symm.trans pw)
      subst this
      exact ⟨wim', ne, (πin _ ht2 v hv ne).symm.trans pw⟩
    · rintro ⟨wim, ne, pw⟩
      obtain ⟨v, hv, rfl⟩ := inT t ht w wim
      exact ⟨imP t ht v hv, notS t ht v hv, (πin t ht v hv ne).trans pw⟩
  -- the number of edges of each child is as in the part
  have cin : ∀ t ∈ T, ∀ u ∈ Pt t, σt t u ≠ St t →
      R.between C h (σt t u) (π (σt t u)) = R.between (Pt t) t (σt t u) (πt t (σt t u)) := by
    intro t ht u hu ne
    obtain ⟨⟨v, hv, e⟩, -⟩ := (D t ht).par u hu ne
    rw [πin t ht u hu ne]
    exact btw t ht _ (sub t ht u hu).2.1 _ (e ▸ (sub t ht v hv).2.1)
  -- the children of `S`
  have topkids : (C.image σ).filter (fun w => w ≠ S ∧ π w = S) = T.image St := by
    ext w
    rw [mem_filter, mem_image (f := St)]
    constructor
    · rintro ⟨wim, wS, pw⟩
      obtain ⟨t, ht, wim'⟩ := imC w wim wS
      obtain ⟨u, hu, rfl⟩ := inT t ht w wim'
      refine ⟨t, ht, ?_⟩
      by_contra ne
      obtain ⟨v, hv, e⟩ := πmem t ht u hu (Ne.symm ne)
      exact notS t ht v hv (e.symm.trans pw)
    · rintro ⟨t, ht, rfl⟩
      obtain ⟨u, hu, e⟩ := St_set t ht
      exact ⟨e ▸ imP t ht u hu, e ▸ notS t ht u hu, πSt t ht⟩
  have Stinj : Set.InjOn St T := by
    intro a ha b hb e
    obtain ⟨u, hu, eu⟩ := St_set a ha
    obtain ⟨v, hv, ev⟩ := St_set b hb
    exact same_part a ha b hb u hu v hv (by rw [eu, ev, e])
  -- the edges of `C`
  have ne_h : (C.filter fun u => u ≠ h).card + 1 = C.card := by
    have : C.filter (fun u => u ≠ h) = C.erase h := by
      ext u; simp [and_comm]
    rw [this, card_erase_add_one P.mem]
  have edges_sum : (R.within C h S).card + ∑ t ∈ T, ((R.between C h (St t) S).card + ((Pt t).card - 1))
      + 1 = C.card := by
    set F : V → Finset V := fun t => R.between C h (St t) S ∪ (Pt t).erase t with hF
    have Fsub : ∀ t ∈ T, ∀ u ∈ F t, u ∈ C ∧ u ≠ h ∧ (u ∈ Pt t ∨ R.par u ∈ Pt t) ∧ ¬ (u ∈ S ∧ R.par u ∈ S) := by
      intro t ht u hu
      obtain ⟨tC, tt⟩ := (memT t).1 ht
      have part := (parts t tC tt).1
      rcases mem_union.1 hu with hu | hu
      · rw [cross t ht, mem_filter] at hu
        refine ⟨hu.1, hu.2.1, ?_, fun a => ?_⟩
        · rcases hu.2.2 with x | x
          · exact Or.inl x.1
          · exact Or.inr x.2
        · rcases hu.2.2 with x | x
          · exact PtS t u x.1 a.1
          · exact PtS t _ x.2 a.2
      · obtain ⟨ut, uP⟩ := mem_erase.1 hu
        have := (inpart t ht u (Pt t) (Subset.refl _) (Pt t) (Subset.refl _)).2
          ⟨uP, ut, Or.inl ⟨uP, (part.up u uP ut).2⟩⟩
        exact ⟨this.1, this.2.1, Or.inl uP, fun a => PtS t u uP a.1⟩
    have disjF : (T : Set V).PairwiseDisjoint F := by
      intro a ha b hb ne
      change Disjoint (F a) (F b)
      rw [Finset.disjoint_left]
      intro u ua ub
      have x := Fsub a ha u ua
      have y := Fsub b hb u ub
      -- a node or its parent in two parts
      have two : ∀ z, z ∈ Pt a → z ∈ Pt b → False := fun z za zb =>
        ne (by rw [← ((memPt a z).1 za).2, ((memPt b z).1 zb).2])
      have mix : ∀ t ∈ T, ∀ t' ∈ T, u ∈ Pt t → R.par u ∈ Pt t' → t = t' := by
        intro t ht t' ht2 uP puP
        obtain ⟨tC, tt⟩ := (memT t).1 ht
        have part := (parts t tC tt).1
        by_cases ut : u = t
        · have pu : R.par u ∉ S := PtS t' _ puP
          have uC := (memPt t u).1 uP
          have s := step u uC.1 x.2.1 pu
          rw [((memPt t' _).1 puP).2, uC.2] at s
          exact s.symm
        · have := (part.up u uP ut).2
          rw [← ((memPt t _).1 this).2, ((memPt t' _).1 puP).2]
      rcases x.2.2.1 with p | p <;> rcases y.2.2.1 with q | q
      · exact two u p q
      · exact ne (mix a ha b hb p q)
      · exact ne (mix b hb a ha q p).symm
      · exact two _ p q
    have cover : C.filter (fun u => u ≠ h) = R.within C h S ∪ T.biUnion F := by
      ext u
      rw [mem_union, mem_biUnion, mem_filter]
      constructor
      · rintro ⟨uC, uh⟩
        have pC := (P.up u uC uh).2
        by_cases uS : u ∈ S
        · by_cases pS : R.par u ∈ S
          · exact Or.inl (mem_filter.2 ⟨uC, uh, uS, pS⟩)
          · obtain ⟨a, b⟩ := topT _ (mem_sdiff.2 ⟨pC, pS⟩)
            refine Or.inr ⟨_, a, mem_union_left _ ?_⟩
            rw [cross _ a, mem_filter]
            exact ⟨uC, uh, Or.inr ⟨uS, b⟩⟩
        · obtain ⟨a, b⟩ := topT u (mem_sdiff.2 ⟨uC, uS⟩)
          refine Or.inr ⟨_, a, ?_⟩
          by_cases ut : u = top u
          · have pS : R.par u ∈ S := by
              by_contra pS
              obtain ⟨tC, tt⟩ := (memT _).1 a
              have part := (parts _ tC tt).1
              have s := step u (mem_sdiff.2 ⟨uC, uS⟩) uh pS
              have pP : R.par u ∈ Pt (top u) := (memPt _ _).2 ⟨mem_sdiff.2 ⟨pC, pS⟩, s⟩
              have ur := (P.up u uC uh).1
              exact part.top (ut ▸ ur) (ut ▸ pP)
            refine mem_union_left _ ?_
            rw [cross _ a, mem_filter]
            exact ⟨uC, uh, Or.inl ⟨b, pS⟩⟩
          · exact mem_union_right _ (mem_erase.2 ⟨ut, b⟩)
      · rintro (hu | ⟨t, ht, hu⟩)
        · rw [within, mem_filter] at hu
          exact ⟨hu.1, hu.2.1⟩
        · exact ⟨(Fsub t ht u hu).1, (Fsub t ht u hu).2.1⟩
    have disj : Disjoint (R.within C h S) (T.biUnion F) := by
      rw [Finset.disjoint_left]
      intro u a b
      obtain ⟨t, ht, b⟩ := mem_biUnion.1 b
      rw [within, mem_filter] at a
      exact (Fsub t ht u b).2.2.2 a.2.2
    have cardF : ∀ t ∈ T, (F t).card = (R.between C h (St t) S).card + ((Pt t).card - 1) := by
      intro t ht
      obtain ⟨tC, tt⟩ := (memT t).1 ht
      have part := (parts t tC tt).1
      rw [hF]
      simp only
      rw [card_union_of_disjoint, card_erase_of_mem part.mem]
      rw [Finset.disjoint_left]
      intro u a b
      obtain ⟨ut, uP⟩ := mem_erase.1 b
      rw [cross t ht, mem_filter] at a
      rcases a.2.2 with x | x
      · exact PtS t _ (part.up u uP ut).2 x.2
      · exact PtS t u uP x.1
    rw [← ne_h, cover, card_union_of_disjoint disj, card_biUnion disjF, sum_congr rfl cardF]
  have nodes : S.card + ∑ t ∈ T, (Pt t).card = C.card := by
    have : ∑ t ∈ T, (Pt t).card = (C \ S).card :=
      (card_eq_sum_card_fiberwise (f := top) (s := C \ S) (t := T) fun u hu => (topT u hu).1).symm
    rw [this, Nat.add_comm, card_sdiff_add_card_eq_card SC]
  have topid : ∑ w ∈ (C.image σ).filter (fun w => w ≠ S ∧ π w = S), ((R.between C h w (π w)).card - 1)
      + (R.within C h S).card + 1 = S.card := by
    rw [topkids, sum_image Stinj]
    have rw1 : ∀ t ∈ T, (R.between C h (St t) (π (St t))).card - 1 = (R.between C h (St t) S).card - 1 :=
      fun t ht => by rw [πSt t ht]
    rw [sum_congr rfl rw1]
    have key : ∀ t ∈ T, (R.between C h (St t) S).card + ((Pt t).card - 1) =
        ((R.between C h (St t) S).card - 1) + (Pt t).card := by
      intro t ht
      have := (c_top t ht).1
      have : 0 < (Pt t).card := card_pos.2 ⟨t, (memPt _ _).2 ((memT t).1 ht)⟩
      omega
    rw [sum_congr rfl key, sum_add_distrib] at edges_sum
    omega
  refine ⟨S, σ, π, ht', SC, Sne, QS, σS, ?_, ?_, by rw [htS], ?_, ?_, ?_, topid, ?_⟩
  · -- self
    intro u uC
    by_cases uS : u ∈ S
    · rw [σS u uS]; exact ⟨uS, SC, Scard⟩
    obtain ⟨a, b⟩ := topT u (mem_sdiff.2 ⟨uC, uS⟩)
    rw [σP _ a u b]
    exact ⟨(sub _ a u b).1, (sub _ a u b).2.1.trans (PtC _), (sub _ a u b).2.2⟩
  · -- same
    intro u uC v hv
    by_cases uS : u ∈ S
    · rw [σS u uS] at hv ⊢; exact σS v hv
    obtain ⟨a, b⟩ := topT u (mem_sdiff.2 ⟨uC, uS⟩)
    rw [σP _ a u b] at hv ⊢
    have vP := (sub _ a u b).2.1 hv
    rw [σP _ a v vP]
    exact (D _ a).same u b v hv
  · -- par
    intro u uC ne
    have uS : u ∉ S := fun a => ne (σS u a)
    obtain ⟨a, b⟩ := topT u (mem_sdiff.2 ⟨uC, uS⟩)
    rw [σP _ a u b]
    by_cases c : σt (top u) u = St (top u)
    · rw [htin _ a u b, c, πSt _ a, htS]
      refine ⟨?_, ?_⟩
      · obtain ⟨s, hs⟩ := Sne
        exact ⟨s, SC hs, (σS s hs).symm⟩
      · have := (D _ a).htS
        omega
    · obtain ⟨⟨v, hv, e⟩, lt⟩ := (D _ a).par u b c
      rw [πin _ a u b c]
      refine ⟨⟨v, PtC _ hv, e.trans (σP _ a v hv).symm⟩, ?_⟩
      rw [htin _ a u b, e, htin _ a v hv, ← e]
      exact lt
  · -- c12
    intro u uC ne
    have uS : u ∉ S := fun a => ne (σS u a)
    obtain ⟨a, b⟩ := topT u (mem_sdiff.2 ⟨uC, uS⟩)
    rw [σP _ a u b]
    by_cases c : σt (top u) u = St (top u)
    · rw [c, πSt _ a]; exact c_top _ a
    · rw [cin _ a u b c]; exact (D _ a).c12 u b c
  · -- ident
    intro u uC ne
    have uS : u ∉ S := fun a => ne (σS u a)
    obtain ⟨a, b⟩ := topT u (mem_sdiff.2 ⟨uC, uS⟩)
    rw [σP _ a u b, kids _ a u b, wth _ a _ (sub _ a u b).2.1]
    have eqsum : ∑ w ∈ ((Pt (top u)).image (σt (top u))).filter
          (fun w => w ≠ St (top u) ∧ πt (top u) w = σt (top u) u), ((R.between C h w (π w)).card - 1)
        = ∑ w ∈ ((Pt (top u)).image (σt (top u))).filter
          (fun w => w ≠ St (top u) ∧ πt (top u) w = σt (top u) u),
          ((R.between (Pt (top u)) (top u) w (πt (top u) w)).card - 1) := by
      refine sum_congr rfl fun w hw => ?_
      obtain ⟨wim, wne, -⟩ := mem_filter.1 hw
      obtain ⟨v, hv, rfl⟩ := mem_image.1 wim
      rw [cin _ a v hv wne]
    rw [eqsum]
    by_cases c : σt (top u) u = St (top u)
    · rw [c]; exact (D _ a).topid
    · exact (D _ a).ident u b c
  · -- near
    intro u uC uh
    have pC := (P.up u uC uh).2
    by_cases uS : u ∈ S
    · by_cases pS : R.par u ∈ S
      · exact Or.inl (by rw [σS u uS, σS _ pS])
      obtain ⟨a, b⟩ := topT _ (mem_sdiff.2 ⟨pC, pS⟩)
      have inSt : R.par u ∈ St (top (R.par u)) := (D _ a).Q_sub (mem_filter.2 ⟨b, Or.inr ⟨u, uS, uh, rfl⟩⟩)
      have e : σ (R.par u) = St (top (R.par u)) := by
        rw [σP _ a _ b]; exact (D _ a).S_set _ inSt
      refine Or.inr (Or.inr ⟨?_, ?_⟩)
      · rw [σP _ a _ b]; exact notS _ a _ b
      · rw [e, πSt _ a, σS u uS]
    · obtain ⟨a, b⟩ := topT u (mem_sdiff.2 ⟨uC, uS⟩)
      by_cases pS : R.par u ∈ S
      · have inSt : u ∈ St (top u) := (D _ a).Q_sub (mem_filter.2 ⟨b, Or.inl ⟨uh, pS⟩⟩)
        have e : σ u = St (top u) := by rw [σP _ a _ b]; exact (D _ a).S_set _ inSt
        refine Or.inr (Or.inl ⟨?_, ?_⟩)
        · rw [σP _ a _ b]; exact notS _ a _ b
        · rw [e, πSt _ a, σS _ pS]
      have s := step u (mem_sdiff.2 ⟨uC, uS⟩) uh pS
      have pP : R.par u ∈ Pt (top u) := (memPt _ _).2 ⟨mem_sdiff.2 ⟨pC, pS⟩, s⟩
      have ut : u ≠ top u := by
        intro e
        obtain ⟨tC, tt⟩ := (memT _).1 a
        have part := (parts _ tC tt).1
        have ur := (P.up u uC uh).1
        exact part.top (e ▸ ur) (e ▸ pP)
      rcases (D _ a).near u b ut with x | x | x
      · exact Or.inl (by rw [σP _ a u b, σP _ a _ pP]; exact x)
      · refine Or.inr (Or.inl ?_)
        rw [σP _ a u b, σP _ a _ pP]
        refine ⟨notS _ a u b, ?_⟩
        by_cases c : σt (top u) u = St (top u)
        · exact absurd c x.1
        · rw [πin _ a u b c]; exact x.2
      · refine Or.inr (Or.inr ?_)
        rw [σP _ a u b, σP _ a _ pP]
        refine ⟨notS _ a _ pP, ?_⟩
        rw [πin _ a _ pP x.1]; exact x.2

end Rooted

end SmallPower
