import Mathlib
import Cordial.Small

/-!
# All large trees are `k`-gracious

The sums of `Cordial/Small.lean` again, with `h v = f v` on the top nodes and `h v = -f v` on the bottom ones: the
difference of an edge is then the sum of `h` over its two ends.
-/

open SimpleGraph Finset

set_option linter.unusedSimpArgs false

namespace Cordial

section
variable {A : Type} [AddCommGroup A] {V : Type}

/-- The sign of a node: the number on a bottom node counts negatively. -/
def tw (col : V → Bool) (v : V) : A ≃+ A := if col v then AddEquiv.refl A else AddEquiv.neg A
end

/-- The labelling in terms of `h`: the number on `v` is `tw col v (h v)`, the value of an edge the sum of `h`. -/
def Graced {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A] {V : Type} [Fintype V] (Ns : A → ℕ)
    (G : SimpleGraph V) [Fintype G.edgeSet] : Prop :=
  ∃ (col : V → Bool) (h : V → A), (∀ a b, G.Adj a b → col a ≠ col b) ∧
    (∀ a, (univ.filter fun v => tw col v (h v) = a).card = Ns a) ∧
    (∀ a, (G.edgeFinset.filter fun e => edgeSum h e = a).card + (if a = 0 then 1 else 0) = Ns a)

section
variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
variable {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A]

/-- Colour the tree so that at least half of the set `T` is top. -/
theorem exists_top (hG : G.IsTree) (T : Finset V) : ∃ col : V → Bool, (∀ a b, G.Adj a b → col a ≠ col b) ∧
    ∃ I ⊆ T, (∀ u ∈ I, col u = true) ∧ T.card ≤ 2 * I.card := by
  obtain ⟨c⟩ := hG.isAcyclic.colorable_two
  have key : ∀ i : Fin 2, ∀ a b, G.Adj a b → decide (c a = i) ≠ decide (c b = i) := by
    intro i a b h e
    have ne := c.valid h
    have two : ∀ x y z : Fin 2, x ≠ y → (x = z ↔ y = z) → False := by decide
    exact two _ _ i ne (by simpa using e)
  have half : T.card ≤ 2 * (T.filter fun v => c v = 0).card ∨ T.card ≤ 2 * (T.filter fun v => c v = 1).card := by
    have h1 := card_filter_add_card_filter_not (s := T) (fun v => c v = 0)
    have h2 : (T.filter fun v => ¬ c v = 0) = T.filter fun v => c v = 1 :=
      filter_congr fun v _ => by
        have two : ∀ x : Fin 2, ¬ x = 0 ↔ x = 1 := by decide
        exact two _
    rw [h2] at h1
    omega
  obtain h | h := half
  · exact ⟨_, key 0, _, filter_subset _ _, fun u hu => by simpa using (mem_filter.1 hu).2, h⟩
  · exact ⟨_, key 1, _, filter_subset _ _, fun u hu => by simpa using (mem_filter.1 hu).2, h⟩

/-- Many of the nodes of `S`, far apart. -/
theorem exists_spread_in (S : Finset V) (hS : ∀ u ∈ S, Deep G u) :
    ∃ I ⊆ S, (∀ u ∈ I, ∀ v ∈ I, v ∈ ball G u → u = v) ∧ S.card ≤ 15 * I.card := by
  classical
  set C : Finset (Finset V) := S.powerset.filter fun I => ∀ u ∈ I, ∀ v ∈ I, v ∈ ball G u → u = v with hC
  obtain ⟨I, hI, hmax⟩ := exists_max_image C card ⟨∅, by simp [hC]⟩
  rw [mem_filter, mem_powerset] at hI
  refine ⟨I, hI.1, hI.2, ?_⟩
  have cover : S ⊆ I.biUnion (ball G) := by
    intro w hw
    by_contra hcon
    have far : ∀ u ∈ I, w ∉ ball G u := fun u hu h => hcon (mem_biUnion.2 ⟨u, hu, h⟩)
    have wI : w ∉ I := fun h => far w h (mem_union_left _ (mem_union_left _ (mem_union_left _ (mem_singleton_self _))))
    have : insert w I ∈ C := by
      refine mem_filter.2 ⟨mem_powerset.2 (insert_subset hw hI.1), fun u hu v hv h => ?_⟩
      rcases mem_insert.1 hu with e1 | hu <;> rcases mem_insert.1 hv with e2 | hv
      · rw [e1, e2]
      · rw [e1] at h
        exact absurd (ball_symm G h) (far v hv)
      · rw [e2] at h
        exact absurd h (far u hu)
      · exact hI.2 u hu v hv h
    have := hmax _ this
    rw [card_insert_of_notMem wI] at this
    omega
  refine (card_le_card cover).trans (card_biUnion_le.trans ?_)
  refine (sum_le_card_nsmul _ _ 15 fun u hu => card_ball G u (hS u (hI.1 hu))).trans ?_
  rw [smul_eq_mul, mul_comm]

/-- Gluing: `b` outside `I`, `y` on `I`; `I` is top. -/
theorem graced_of_counts {h : ℕ} (col : V → Bool) (proper : ∀ a b, G.Adj a b → col a ≠ col b) (I : Finset V)
    (htop : ∀ u ∈ I, col u = true) (nb : Fin h → V → V) (adj : ∀ u ∈ I, ∀ j, G.Adj u (nb j u))
    (all : ∀ u ∈ I, ∀ w, G.Adj u w → ∃ j, nb j u = w) (inj : ∀ u ∈ I, Function.Injective fun j => nb j u)
    (ind : ∀ u ∈ I, ∀ j, nb j u ∉ I) (b : V → A) (y : I → A) (Ns : A → ℕ)
    (nodes : ∀ a, (univ.filter fun u => y u = a).card + ((univ \ I).filter fun v => tw col v (b v) = a).card = Ns a)
    (edges : ∀ a, ∑ j, (univ.filter fun u : I => y u + b (nb j u) = a).card
      + ((away G I).filter fun e => edgeSum b e = a).card + (if a = 0 then 1 else 0) = Ns a) :
    Graced Ns G := by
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
  refine ⟨col, f, proper, fun a => ?_, fun a => ?_⟩
  · have split : univ.filter (fun v => tw col v (f v) = a)
        = (I.filter fun v => tw col v (f v) = a) ∪ ((univ \ I).filter fun v => tw col v (f v) = a) := by
      rw [← filter_union, union_sdiff_of_subset (subset_univ _)]
    rw [split, card_union_of_disjoint (disjoint_filter_filter disjoint_sdiff), onI, ← nodes a]
    congr 1
    · refine congrArg card (filter_congr fun u _ => ?_)
      have : tw col (u : V) (f u) = y u := by simp [tw, htop u u.2, fI u]
      rw [this]
    · exact congrArg card (filter_congr fun v hv => by rw [fO v (mem_sdiff.1 hv).2])
  · rw [edges_split G I nb adj all inj ind, ← edges a, add_comm ((away G I).filter fun e => edgeSum f e = a).card]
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
end

section
variable {V : Type} [Fintype V] [DecidableEq V]
variable (G : SimpleGraph V) [DecidableRel G.Adj]
section
variable {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A]

/-- **A good numbering exists**: `Φ` holds, and the numbers, the values and the patterns are all near their means. -/
theorem good_numbering_tw {γ : Type} [Fintype γ] [DecidableEq γ] (I : Finset V) (π : V → V) (c : V → A)
    (τ : V → A ≃ A)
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
      (∀ a, |(Fintype.card A : ℤ) * ((univ \ I).filter fun v => τ v (base π c x v) = a).card - (univ \ I).card| < t) ∧
      (∀ a, |(Fintype.card A : ℤ) * ((away G I).filter fun e => edgeSum (base π c x) e = a).card
          - (away G I).card| < t) ∧
      (∀ cl a, |(Fintype.card A : ℤ) * ((I.filter fun u => cls u = cl).filter fun u => base π c x (par u) = a).card
          - (I.filter fun u => cls u = cl).card| < t) := by
  set k := Fintype.card A with hk
  have hk0 : 0 < k := Fintype.card_pos
  have ev : ∀ (x : V → A) (v : V) (a : A), base π c x v = a ↔ x (π v) = a - c v := fun x v a => by
    rw [base, eq_sub_iff_add_eq]
  have ev' : ∀ (x : V → A) (v : V) (a : A), τ v (base π c x v) = a ↔ x (π v) = (τ v).symm a - c v := fun x v a => by
    rw [← (τ v).eq_symm_apply, ev]
  let nodeBad (a : A) : Finset (V → A) := univ.filter fun x =>
    (t : ℤ) ≤ |(k : ℤ) * ((univ \ I).filter fun v => τ v (base π c x v) = a).card - (univ \ I).card|
  let edgeBad (a : A) : Finset (V → A) := univ.filter fun x =>
    (t : ℤ) ≤ |(k : ℤ) * ((away G I).filter fun e => edgeSum (base π c x) e = a).card - (away G I).card|
  let patBad (p : γ × A) : Finset (V → A) := univ.filter fun x =>
    (t : ℤ) ≤ |(k : ℤ) * ((I.filter fun u => cls u = p.1).filter fun u => base π c x (par u) = p.2).card
      - (I.filter fun u => cls u = p.1).card|
  have nodeH : ∀ a, (nodeBad a).card * t ^ 2 ≤ Fintype.card (V → A) * (k ^ 2 * B) := by
    intro a
    refine chebyshev (univ \ I) (fun v x => τ v (base π c x v) = a) k B t (fun v _ => ?_)
      (((univ \ I) ×ˢ (univ \ I)).filter fun p => π p.1 = π p.2) (fun v hv w hw hne => ?_) h4
    · rw [filter_congr fun x _ => ev' x v a]
      exact coord_one _ _
    · have : π v ≠ π w := fun h => hne (mem_filter.2 ⟨mem_product.2 ⟨hv, hw⟩, h⟩)
      rw [filter_congr fun x _ => and_congr (ev' x v a) (ev' x w a)]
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

end
end

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

section
variable {g : ℕ} (d : Fin g → ℕ) [∀ i, NeZero (d i)]

/-- **Many leaves**: the leaves of the commoner colour are the free nodes. -/
theorem g_many (hG : G.IsTree) (few : ∀ v, leavesAt G v < 2 * Fintype.card (Π j, ZMod (d j)))
    (large : size d ≤ Fintype.card V) (many : Fintype.card V ≤ 40 * (leaves G).card)
    (hg : g = 1) (Ns : (Π j, ZMod (d j)) → ℕ) (total : ∑ a, Ns a = Fintype.card V)
    (kNs : ∀ a, |(Fintype.card (Π j, ZMod (d j)) : ℤ) * Ns a - Fintype.card V| ≤ Fintype.card (Π j, ZMod (d j))) :
    Graced Ns G := by
  set k := Fintype.card (Π j, ZMod (d j)) with hk
  have hk0 : 0 < k := Fintype.card_pos
  set n := Fintype.card V with hn
  obtain ⟨sz, tM, big, n3⟩ := size_facts d n large
  rw [← hk] at sz big
  set t := n / (10000 * (g + 1)) with ht
  obtain ⟨col, proper, I, hsub, htop, hhalf⟩ := exists_top G hG (leaves G)
  set q := I.card with hq
  have leaf : ∀ u ∈ I, G.degree u = 1 := fun u hu => (mem_filter.1 (hsub hu)).2
  have nbr : ∀ u, ∃ v, u ∈ I → ∀ w, G.Adj u w ↔ w = v := by
    intro u
    by_cases hu : u ∈ I
    · obtain ⟨v, hv, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 (leaf u hu)
      exact ⟨v, fun _ w => ⟨fun h => huniq w h, fun h => h ▸ hv⟩⟩
    · exact ⟨u, fun h => absurd h hu⟩
  choose par hpar using nbr
  have adj : ∀ u ∈ I, G.Adj u (par u) := fun u hu => (hpar u hu _).2 rfl
  have parI : ∀ u ∈ I, par u ∉ I := fun u hu h => proper _ _ (adj u hu) (by rw [htop u hu, htop _ h])
  have qn : q ≤ n := card_le_univ I
  have small_dep : ((I ×ˢ I).filter fun p => id (par p.1) = id (par p.2)).card ≤ 2 * k * n := by
    have h1 : ((I ×ˢ I).filter fun p => id (par p.1) = id (par p.2)).card ≤ (2 * k) * I.card := by
      refine card_le_mul_card_image_of_maps_to (f := Prod.fst) (fun p hp => (mem_product.1 (mem_filter.1 hp).1).1)
        _ fun u hu => ?_
      refine le_trans (card_le_card_of_injOn (t := (G.neighborFinset (par u)).filter fun w => G.degree w = 1) Prod.snd
        (fun p hp => ?_) (fun a ha b hb hab => ?_)) (few (par u)).le
      · rw [mem_coe, mem_filter, mem_filter, mem_product] at hp
        have e : par u = par p.2 := by rw [← hp.2]; exact hp.1.2
        rw [mem_coe, mem_filter, mem_neighborFinset, e]
        exact ⟨(adj _ hp.1.1.2).symm, leaf _ hp.1.1.2⟩
      · rw [mem_coe, mem_filter] at ha hb
        exact Prod.ext (ha.2.trans hb.2.symm) hab
    exact h1.trans (Nat.mul_le_mul_left _ qn)
  have nB : n ≤ 2 * k * n := Nat.le_mul_of_pos_left n (by omega)
  have dep4 : (((univ \ I) ×ˢ (univ \ I)).filter fun p => id p.1 = id p.2).card ≤ 2 * k * n := by
    refine le_trans (card_le_card_of_injOn (t := (univ : Finset V)) Prod.fst (fun _ _ => mem_univ _)
      (fun a ha b hb hab => ?_)) (by rw [card_univ]; exact nB)
    rw [mem_coe, mem_filter] at ha hb
    exact Prod.ext hab (ha.2.symm.trans (hab.trans hb.2))
  have awayI : (away G I).card + q + 1 = n := by
    have h := edges_split (h := 1) G I (fun _ => par) (fun u hu _ => adj u hu)
      (fun u hu w h => ⟨0, ((hpar u hu w).1 h).symm⟩) (fun u _ a b _ => Subsingleton.elim a b)
      (fun u hu _ => parI u hu) (fun _ => True)
    simp only [filter_true, univ_unique, sum_const, card_singleton, one_smul] at h
    have := hG.card_edgeFinset
    omega
  have dep5 : (away G I).card ≤ 2 * k * n := le_trans (by omega) nB
  -- the sum condition
  let φ : (V → Π j, ZMod (d j)) →+ Π j, ZMod (d j) :=
    (∑ u ∈ I, Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) (par u))
    + (∑ e ∈ away G I, Sym2.lift ⟨fun a b => Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) a
        + Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) b, fun _ _ => add_comm _ _⟩ e)
    - ∑ v ∈ univ \ I, ((tw col v : (Π j, ZMod (d j)) ≃+ Π j, ZMod (d j)).toAddMonoidHom).comp
        (Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) v)
  have base0 : ∀ x : V → Π j, ZMod (d j), base id 0 x = x := fun x => by
    funext v; simp [base]
  have φval : ∀ x, φ x = (∑ u ∈ I, x (par u)) + (∑ e ∈ away G I, edgeSum x e) - ∑ v ∈ univ \ I, tw col v (x v) := by
    intro x
    have h : ∀ e : Sym2 V, (Sym2.lift ⟨fun a b => Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) a
        + Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) b, fun _ _ => add_comm _ _⟩ e) x = edgeSum x e := by
      intro e
      induction e using Sym2.ind with
      | _ a b => rfl
    simp only [φ, AddMonoidHom.sub_apply, AddMonoidHom.add_apply, AddMonoidHom.finsetSum_apply,
      AddMonoidHom.comp_apply, Pi.evalAddMonoidHom_apply, AddEquiv.toAddMonoidHom_eq_coe, AddMonoidHom.coe_coe, h]
  obtain ⟨x, hx, nodes, vals, pats⟩ := good_numbering_tw (A := Π j, ZMod (d j)) (γ := Option (Fin g)) G I id 0
    (fun v => (tw col v).toEquiv) (fun _ => none) par (univ.filter fun x => φ x = 0) t (2 * k * n) (card_ker φ)
    (fun a b h _ _ => h.ne) (fun a b a' b' _ _ _ _ _ _ h1 h2 => by simp only [id] at h1 h2; rw [h1, h2])
    small_dep dep4 dep5 (by rw [Fintype.card_option, Fintype.card_fin, ← hk]; exact sz)
  rw [mem_filter] at hx
  simp only [base0, ← hk] at nodes vals pats
  change ∑ a, Ns a = n at total
  change ∀ a, |(k : ℤ) * Ns a - n| ≤ k at kNs
  simp only [AddEquiv.toEquiv_eq_coe, AddEquiv.coe_toEquiv] at nodes
  set out : (Π j, ZMod (d j)) → ℕ := fun a => ((univ \ I).filter fun v => tw col v (x v) = a).card with hout
  set e0 : (Π j, ZMod (d j)) → ℕ := fun a => ((away G I).filter fun e => edgeSum x e = a).card with he0
  have outc : (univ \ I).card = n - q := by
    rw [card_sdiff_of_subset (subset_univ _), card_univ]
  -- sizes
  have q80 : n ≤ 80 * q := by omega
  have tq' : 250 * t ≤ q := by
    have h1 : 10000 * (g + 1) * t = 20000 * t := by rw [hg]
    omega
  have kq : 12500 * k ≤ q := by
    have h1 : 1000000 * k ≤ 1000000 * (g + 1) * k * (room d + 1) := by
      refine le_trans ?_ (Nat.le_mul_of_pos_right _ (Nat.succ_pos _))
      exact Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_right _ (Nat.succ_pos _))
    omega
  set T := t + 3 * k with hT
  have nb : ∀ a, out a ≤ Ns a ∧ q ≤ k * (Ns a - out a) + T ∧ k * (Ns a - out a) ≤ q + T := by
    intro a
    have h1 := near_bounds (nodes a)
    rw [outc] at h1
    change n - q < k * out a + t ∧ k * out a < n - q + t at h1
    have h2 := abs_le.1 (kNs a)
    have h3 : n ≤ k * Ns a + k ∧ k * Ns a ≤ n + k := by
      have c : ((k * Ns a : ℕ) : ℤ) = (k : ℤ) * Ns a := by push_cast; rfl
      omega
    have le : out a ≤ Ns a := by
      refine Nat.le_of_mul_le_mul_left ?_ hk0
      omega
    refine ⟨le, ?_⟩
    rw [Nat.mul_sub]
    have := Nat.mul_le_mul_left k le
    omega
  have eb : ∀ a, e0 a + (if a = 0 then 1 else 0) ≤ Ns a ∧ q ≤ k * (Ns a - (if a = 0 then 1 else 0) - e0 a) + T
      ∧ k * (Ns a - (if a = 0 then 1 else 0) - e0 a) ≤ q + T := by
    intro a
    have h1 := near_bounds (vals a)
    change (away G I).card < k * e0 a + t ∧ k * e0 a < (away G I).card + t at h1
    have h2 := abs_le.1 (kNs a)
    have h3 : n ≤ k * Ns a + k ∧ k * Ns a ≤ n + k := by
      have c : ((k * Ns a : ℕ) : ℤ) = (k : ℤ) * Ns a := by push_cast; rfl
      omega
    have δ : (if a = 0 then 1 else 0 : ℕ) ≤ 1 := by split <;> omega
    have kδ : k * (if a = 0 then 1 else 0 : ℕ) ≤ k := by
      have := Nat.mul_le_mul_left k δ; rwa [mul_one] at this
    have le : e0 a + (if a = 0 then 1 else 0) ≤ Ns a := by
      refine Nat.le_of_mul_le_mul_left ?_ hk0
      rw [Nat.mul_add]; omega
    refine ⟨le, ?_⟩
    rw [Nat.sub_sub, Nat.mul_sub, Nat.mul_add]
    have := Nat.mul_le_mul_left k le
    rw [Nat.mul_add] at this
    omega
  set N : (Π j, ZMod (d j)) → ℕ := fun a => Ns a - out a with hN
  set M : (Π j, ZMod (d j)) → ℕ := fun a => Ns a - (if a = 0 then 1 else 0) - e0 a with hM
  have Ns_out : ∀ a, N a + out a = Ns a := fun a => Nat.sub_add_cancel (nb a).1
  have Ns_e : ∀ a, M a + e0 a + (if a = 0 then 1 else 0) = Ns a := fun a => by
    have := (eb a).1
    simp only [hM]; omega
  have sum_out : ∑ a, out a = n - q := by
    rw [← outc, card_eq_sum_card_fiberwise (f := fun v => tw col v (x v)) (t := univ) (by simp)]
  have sum_e : ∑ a, e0 a = (away G I).card := by
    rw [card_eq_sum_card_fiberwise (f := edgeSum x) (s := away G I) (t := univ) (by simp)]
  have sN : ∑ a, N a = Fintype.card I := by
    have h : ∑ a, N a + ∑ a, out a = n := by
      rw [← sum_add_distrib, sum_congr rfl fun a _ => Ns_out a, total]
    rw [Fintype.card_coe]; omega
  have sδ : ∑ a : Π j, ZMod (d j), (if a = 0 then 1 else 0 : ℕ) = 1 := by simp
  have sM : ∑ a, M a = Fintype.card I := by
    have h : ∑ a, M a + ∑ a, e0 a + 1 = n := by
      rw [← sδ, ← sum_add_distrib, ← sum_add_distrib, sum_congr rfl fun a _ => Ns_e a, total]
    rw [Fintype.card_coe]; omega
  have wN : ∑ a, N a • a + ∑ v ∈ univ \ I, tw col v (x v) = ∑ a, Ns a • a := by
    rw [← sum_count (univ \ I) (fun v => tw col v (x v)), ← sum_add_distrib]
    exact sum_congr rfl fun a _ => by rw [← add_smul]; congr 1; exact Ns_out a
  have wM : ∑ a, M a • a + ∑ e ∈ away G I, edgeSum x e = ∑ a, Ns a • a := by
    have z : ∑ a : Π j, ZMod (d j), (if a = 0 then 1 else 0 : ℕ) • a = 0 :=
      sum_eq_zero fun a _ => by split <;> simp [*]
    have h : ∑ a, Ns a • a = ∑ a, M a • a + ∑ a, e0 a • a + ∑ a : Π j, ZMod (d j), (if a = 0 then 1 else 0 : ℕ) • a := by
      rw [← sum_add_distrib, ← sum_add_distrib]
      refine sum_congr rfl fun a _ => ?_
      rw [← add_smul, ← add_smul, Ns_e]
    rw [h, z, add_zero, sum_count]
  set s := (q - T) / k with hs
  set E := 2 * T / k + 2 with hE
  have q1 := quot (q - T) k hk0
  have q2 := quot (2 * T) k hk0
  rw [← hs] at q1
  have kE : k * (s + E) = k * s + k * (2 * T / k) + 2 * k := by rw [hE]; ring
  have bound : ∀ X, q ≤ k * X + T → k * X ≤ q + T → s ≤ X ∧ X ≤ s + E := by
    intro X h1 h2
    refine ⟨down hk0 le_rfl (by omega), Nat.le_of_mul_le_mul_left ?_ hk0⟩
    rw [kE]; omega
  have pat : ∀ c, 2 * E + 2 ≤ (univ.filter fun u : I => x (par u.1) = c).card := by
    intro c
    have h1 := near_bounds (pats none c)
    have e1 : (I.filter fun _ => (none : Option (Fin g)) = none) = I := filter_true_of_mem fun _ _ => rfl
    rw [e1] at h1
    have e2 : (univ.filter fun u : I => x (par u.1) = c).card = (I.filter fun u => x (par u) = c).card := by
      refine card_bij (fun u _ => u.1) (fun u hu => ?_) (fun _ _ _ _ h => Subtype.ext h) (fun v hv => ?_)
      · rw [mem_filter] at hu ⊢; exact ⟨u.2, hu.2⟩
      · rw [mem_filter] at hv
        exact ⟨⟨v, hv.1⟩, mem_filter.2 ⟨mem_univ _, hv.2⟩, rfl⟩
    rw [e2]
    refine down hk0 (lo := q - t) ?_ (by omega)
    rw [Nat.le_div_iff_mul_le hk0]
    have e3 : (2 * E + 2) * k = 2 * (k * (2 * T / k)) + 6 * k := by rw [hE]; ring
    omega
  obtain ⟨y, y1, y2⟩ := fill_one (A := Π j, ZMod (d j)) (I := I) (fun u => x (par u.1)) N M sN sM (by
    have hz : ∑ u : I, x (par u.1) = ∑ u ∈ I, x (par u) := sum_coe_sort I (fun u => x (par u))
    have h0 := hx.2
    rw [φval] at h0
    have a := eq_sub_of_add_eq wM
    have b := eq_sub_of_add_eq wN
    rw [hz, a, b, ← sub_eq_zero, ← h0]
    abel) s E (fun a => bound _ (nb a).2.1 (nb a).2.2) (fun a => bound _ (eb a).2.1 (eb a).2.2) pat
  refine graced_of_counts (h := 1) G col proper I htop (fun _ => par) (fun u hu _ => adj u hu)
    (fun u hu w h => ⟨0, ((hpar u hu w).1 h).symm⟩) (fun u _ a b _ => Subsingleton.elim a b)
    (fun u hu _ => parI u hu) x y Ns (fun a => ?_) (fun a => ?_)
  · rw [y1 a]; exact Ns_out a
  · simp only [univ_unique, sum_const, card_singleton, one_smul]
    rw [y2 a]; exact Ns_e a

/-- **Few leaves**: the free nodes are deep nodes of one colour, far apart. -/
theorem g_few (hG : G.IsTree) (large : size d ≤ Fintype.card V)
    (few : 40 * (leaves G).card < Fintype.card V)
    (hg : g = 1) (Ns : (Π j, ZMod (d j)) → ℕ) (total : ∑ a, Ns a = Fintype.card V)
    (kNs : ∀ a, |(Fintype.card (Π j, ZMod (d j)) : ℤ) * Ns a - Fintype.card V| ≤ Fintype.card (Π j, ZMod (d j))) :
    Graced Ns G := by
  classical
  set k := Fintype.card (Π j, ZMod (d j)) with hk
  have hk0 : 0 < k := Fintype.card_pos
  set n := Fintype.card V with hn
  obtain ⟨sz, tM, big, n3⟩ := size_facts d n large
  rw [← hk] at sz big
  set t := n / (10000 * (g + 1)) with ht
  obtain ⟨col, proper, S0, hsub, htop0, hhalf⟩ := exists_top G hG (univ.filter (Deep G))
  obtain ⟨I, IS, spread, cover⟩ := exists_spread_in G S0 (fun u hu => (mem_filter.1 (hsub hu)).2)
  have deep : ∀ u ∈ I, Deep G u := fun u hu => (mem_filter.1 (hsub (IS hu))).2
  have htop : ∀ u ∈ I, col u = true := fun u hu => htop0 u (IS hu)
  set q := I.card with hq
  have qn : q ≤ n := card_le_univ I
  have q60 : n ≤ 60 * q := by
    have h1 := many_deep G hG (by omega)
    omega
  -- the two neighbours of a free node
  have two : ∀ u, ∃ p : V × V, u ∈ I → p.1 ≠ p.2 ∧ ∀ w, G.Adj u w ↔ w = p.1 ∨ w = p.2 := by
    intro u
    by_cases hu : u ∈ I
    · have h2 : (G.neighborFinset u).card = 2 := by
        rw [card_neighborFinset_eq_degree]; exact (deep u hu).1
      obtain ⟨a, b, ab, e⟩ := card_eq_two.1 h2
      refine ⟨(a, b), fun _ => ⟨ab, fun w => ?_⟩⟩
      rw [← mem_neighborFinset, e, mem_insert, mem_singleton]
    · exact ⟨(u, u), fun h => absurd h hu⟩
  choose nbs hnbs using two
  set v1 : V → V := fun u => (nbs u).1 with hv1
  set v2 : V → V := fun u => (nbs u).2 with hv2
  have adj1 : ∀ u ∈ I, G.Adj u (v1 u) := fun u hu => ((hnbs u hu).2 _).2 (Or.inl rfl)
  have adj2 : ∀ u ∈ I, G.Adj u (v2 u) := fun u hu => ((hnbs u hu).2 _).2 (Or.inr rfl)
  have v12 : ∀ u ∈ I, v1 u ≠ v2 u := fun u hu => (hnbs u hu).1
  have deg : ∀ u ∈ I, ∀ w, G.Adj u w → G.degree w = 2 := fun u hu w h => ((deep u hu).2 w h).1
  have indep : ∀ u ∈ I, ∀ w, G.Adj u w → w ∉ I := by
    intro u hu w h hw
    have := spread u hu w hw (mem_ball1 G h)
    exact h.ne this
  have owner : ∀ u ∈ I, ∀ u' ∈ I, ∀ w, G.Adj u w → G.Adj u' w → u = u' := fun u hu u' hu' w h h' =>
    spread u hu u' hu' (mem_ball2 G h h'.symm)
  -- the classes
  set m := q / (2 * g + 2) with hm
  have m1 := quot q (2 * g + 2) (by omega)
  rw [← hm] at m1
  have gm : 2 * (g * m) + 2 * m ≤ q := by
    have : (2 * g + 2) * m = 2 * (g * m) + 2 * m := by ring
    omega
  obtain ⟨f, hf⟩ := exists_fibres (A := Option (Fin g)) (P := I) (fun o => o.elim (q - g * m) fun _ => m) (by
    rw [Fintype.card_coe, Fintype.sum_option]
    simp only [Option.elim_none, Option.elim_some, sum_const, card_univ, Fintype.card_fin, smul_eq_mul]
    omega)
  set cls : V → Option (Fin g) := fun v => if h : v ∈ I then f ⟨v, h⟩ else none with hcls
  have cls_val : ∀ u : I, cls u = f u := fun u => by simp [hcls, u.2]
  have cls_card : ∀ o, (I.filter fun u => cls u = o).card = o.elim (q - g * m) fun _ => m := by
    intro o
    rw [← hf o]
    symm
    refine card_bij (fun u _ => u.1) (fun u hu => ?_) (fun _ _ _ _ h => Subtype.ext h) (fun v hv => ?_)
    · rw [mem_filter] at hu ⊢
      exact ⟨u.2, (cls_val u).trans hu.2⟩
    · rw [mem_filter] at hv
      exact ⟨⟨v, hv.1⟩, mem_filter.2 ⟨mem_univ _, (cls_val ⟨v, hv.1⟩).symm.trans hv.2⟩, rfl⟩
  -- the second neighbour of a free node follows the first
  set π : V → V := fun w => if h : ∃ u ∈ I, v2 u = w then v1 h.choose else w with hπ
  set off : V → Π j, ZMod (d j) := fun w => if h : ∃ u ∈ I, v2 u = w then shift d (cls h.choose) else 0 with hoff
  have own2 : ∀ u ∈ I, ∀ h : ∃ u' ∈ I, v2 u' = v2 u, h.choose = u := by
    intro u hu h
    have s := h.choose_spec
    have a := adj2 _ s.1
    rw [s.2] at a
    exact owner _ s.1 u hu _ a (adj2 u hu)
  have π2 : ∀ u ∈ I, π (v2 u) = v1 u ∧ off (v2 u) = shift d (cls u) := by
    intro u hu
    have h : ∃ u' ∈ I, v2 u' = v2 u := ⟨u, hu, rfl⟩
    simp only [hπ, hoff, dif_pos h, own2 u hu h, and_self]
  have πo : ∀ w, (¬ ∃ u ∈ I, v2 u = w) → π w = w ∧ off w = 0 := fun w h => by
    simp only [hπ, hoff, dif_neg h, and_self]
  have not2 : ∀ u ∈ I, ¬ ∃ u' ∈ I, v2 u' = v1 u := by
    rintro u hu ⟨u', hu', e⟩
    have : u' = u := owner u' hu' u hu _ (e ▸ adj2 u' hu') (adj1 u hu)
    subst this
    exact v12 _ hu' e.symm
  have π1 : ∀ u ∈ I, π (v1 u) = v1 u ∧ off (v1 u) = 0 := fun u hu => πo _ (not2 u hu)
  have fib : ∀ x y, π x = π y → x ≠ y → ∃ u ∈ I, (x = v1 u ∧ y = v2 u) ∨ (x = v2 u ∧ y = v1 u) := by
    intro x y e ne
    have one : ∀ x y, π x = π y → x ≠ y → (∃ u ∈ I, v2 u = x) → ∃ u ∈ I, x = v2 u ∧ y = v1 u := by
      rintro x y e ne ⟨u, hu, rfl⟩
      rw [(π2 u hu).1] at e
      by_cases hy : ∃ u' ∈ I, v2 u' = y
      · obtain ⟨u', hu', rfl⟩ := hy
        rw [(π2 u' hu').1] at e
        have : u = u' := owner u hu u' hu' _ (adj1 u hu) (e ▸ adj1 u' hu')
        exact absurd (by rw [this]) ne
      · rw [(πo y hy).1] at e
        exact ⟨u, hu, rfl, e.symm⟩
    by_cases hx : ∃ u ∈ I, v2 u = x
    · obtain ⟨u, hu, h⟩ := one x y e ne hx
      exact ⟨u, hu, Or.inr h⟩
    by_cases hy : ∃ u ∈ I, v2 u = y
    · obtain ⟨u, hu, h⟩ := one y x e.symm ne.symm hy
      exact ⟨u, hu, Or.inl ⟨h.2, h.1⟩⟩
    rw [(πo x hx).1, (πo y hy).1] at e
    exact absurd e ne
  have pair : ∀ x y, π x = π y → x ≠ y → ∃ u ∈ I, G.Adj u x ∧ G.Adj u y := by
    intro x y e ne
    obtain ⟨u, hu, h | h⟩ := fib x y e ne
    · exact ⟨u, hu, h.1 ▸ adj1 u hu, h.2 ▸ adj2 u hu⟩
    · exact ⟨u, hu, h.1 ▸ adj2 u hu, h.2 ▸ adj1 u hu⟩
  have h1 : ∀ a b, G.Adj a b → a ∉ I → b ∉ I → π a ≠ π b := by
    intro a b ab _ _ e
    obtain ⟨u, _, ua, ub⟩ := pair a b e ab.ne
    exact no_triangle G hG ua ub ab
  have h2 : ∀ a b a' b', G.Adj a b → a ∉ I → b ∉ I → G.Adj a' b' → a' ∉ I → b' ∉ I → π a = π a' → π b = π b' →
      s(a, b) = s(a', b') := by
    intro a b a' b' ab aI bI ab' _ _ ea eb
    by_cases haa : a = a'
    · subst haa
      by_cases hbb : b = b'
      · rw [hbb]
      obtain ⟨u, hu, ub, ub'⟩ := pair b b' eb hbb
      exact absurd (no_square G hG ab ab' ub ub' hbb ▸ hu) aI
    by_cases hbb : b = b'
    · subst hbb
      obtain ⟨u, hu, ua, ua'⟩ := pair a a' ea haa
      exact absurd (no_square G hG ab.symm ab'.symm ua ua' haa ▸ hu) bI
    obtain ⟨u, hu, ua, _⟩ := pair a a' ea haa
    obtain ⟨u', hu', ub, _⟩ := pair b b' eb hbb
    have : u = u' := spread u hu u' hu' (mem_ball3 G ua ab ub.symm)
    subst this
    exact absurd ab (no_triangle G hG ua ub)
  have dep3 : ((I ×ˢ I).filter fun p => π (v1 p.1) = π (v1 p.2)).card ≤ 2 * k * n := by
    have : ((I ×ˢ I).filter fun p => π (v1 p.1) = π (v1 p.2)).card ≤ (univ : Finset V).card := by
      refine card_le_card_of_injOn Prod.fst (fun _ _ => mem_univ _) fun a ha b hb hab => ?_
      have diag : ∀ p ∈ (I ×ˢ I).filter fun p => π (v1 p.1) = π (v1 p.2), p.1 = p.2 := by
        intro p hp
        rw [mem_filter, mem_product] at hp
        have e := hp.2
        rw [(π1 _ hp.1.1).1, (π1 _ hp.1.2).1] at e
        exact owner _ hp.1.1 _ hp.1.2 _ (adj1 _ hp.1.1) (e ▸ adj1 _ hp.1.2)
      exact Prod.ext hab ((diag a ha).symm.trans (hab.trans (diag b hb)))
    rw [card_univ] at this
    exact this.trans (Nat.le_mul_of_pos_left n (by omega))
  have dep4 : (((univ \ I) ×ˢ (univ \ I)).filter fun p => π p.1 = π p.2).card ≤ 2 * k * n := by
    have : (((univ \ I) ×ˢ (univ \ I)).filter fun p => π p.1 = π p.2).card ≤ 2 * (univ : Finset V).card := by
      refine card_le_mul_card_image_of_maps_to (f := Prod.fst) (fun _ _ => mem_univ _) _ fun v _ => ?_
      refine le_trans (card_le_card_of_injOn (t := (univ : Finset Bool))
        (fun p => decide (∃ u ∈ I, v2 u = p.2)) (fun _ _ => mem_univ _) fun a ha b hb hab => ?_) (by simp)
      rw [mem_coe, mem_filter, mem_filter] at ha hb
      have e : π a.2 = π b.2 := by rw [← ha.1.2, ← hb.1.2, ha.2, hb.2]
      refine Prod.ext (ha.2.trans hb.2.symm) ?_
      by_contra ne
      obtain ⟨u, hu, h | h⟩ := fib _ _ e ne
      · have x : ¬ ∃ u ∈ I, v2 u = a.2 := h.1 ▸ not2 u hu
        have y : ∃ u ∈ I, v2 u = b.2 := ⟨u, hu, h.2.symm⟩
        simp [x, y] at hab
      · have x : ∃ u ∈ I, v2 u = a.2 := ⟨u, hu, h.1.symm⟩
        have y : ¬ ∃ u ∈ I, v2 u = b.2 := h.2 ▸ not2 u hu
        simp [x, y] at hab
    rw [card_univ] at this
    exact this.trans (Nat.mul_le_mul_right _ (by omega))
  -- the edges
  set nb : Fin 2 → V → V := fun j u => if j = 0 then v1 u else v2 u with hnb
  have nbadj : ∀ u ∈ I, ∀ j, G.Adj u (nb j u) := by
    intro u hu j
    simp only [hnb]; split
    exacts [adj1 u hu, adj2 u hu]
  have nball : ∀ u ∈ I, ∀ w, G.Adj u w → ∃ j, nb j u = w := by
    intro u hu w h
    rcases ((hnbs u hu).2 w).1 h with h | h
    · exact ⟨0, h.symm⟩
    · exact ⟨1, h.symm⟩
  have nbinj : ∀ u ∈ I, Function.Injective fun j => nb j u := by
    intro u hu a b h
    have ne := v12 u hu
    have e0 : nb 0 u = v1 u := by simp [hnb]
    have e1 : nb 1 u = v2 u := by simp [hnb]
    simp only at h
    obtain ha | ha : a = 0 ∨ a = 1 := by omega
    all_goals obtain hb | hb : b = 0 ∨ b = 1 := by omega
    all_goals subst ha hb
    · rfl
    · exact absurd (e0.symm.trans (h.trans e1)) ne
    · exact absurd (e0.symm.trans (h.symm.trans e1)) ne
    · rfl
  have nbind : ∀ u ∈ I, ∀ j, nb j u ∉ I := fun u hu j => indep u hu _ (nbadj u hu j)
  have awayI : (away G I).card + 2 * q + 1 = n := by
    have h := edges_split G I nb nbadj nball nbinj nbind (fun _ => True)
    simp only [filter_true, sum_const, card_univ, Fintype.card_fin, smul_eq_mul] at h
    have := hG.card_edgeFinset
    omega
  have dep5 : (away G I).card ≤ 2 * k * n :=
    le_trans (by omega : (away G I).card ≤ n) (Nat.le_mul_of_pos_left n (by omega))
  -- the sum condition is one affine equation, met by moving one leaf and one merged node
  change ∑ a, Ns a = n at total
  change ∀ a, |(k : ℤ) * Ns a - n| ≤ k at kNs
  set S : Π j, ZMod (d j) := ∑ a, Ns a • a with hS
  set Sh : Π j, ZMod (d j) := ∑ u ∈ I, shift d (cls u) with hSh
  set Φ : (V → Π j, ZMod (d j)) → Π j, ZMod (d j) := fun x =>
    2 • ∑ u ∈ I, x (v1 u) + ∑ e ∈ away G I, edgeSum (base π off x) e
      - 2 • ∑ v ∈ univ \ I, tw col v (base π off x v) + Sh + S with hΦ
  set ψ : (V → Π j, ZMod (d j)) → Π j, ZMod (d j) := fun δ =>
    2 • ∑ u ∈ I, δ (v1 u) + ∑ e ∈ away G I, edgeSum (fun w => δ (π w)) e
      - 2 • ∑ v ∈ univ \ I, tw col v (δ (π v)) with hψ
  have Φadd : ∀ x δ, Φ (x + δ) = Φ x + ψ δ := by
    intro x δ
    have bs : ∀ w, base π off (x + δ) w = base π off x w + δ (π w) := fun w => by
      simp only [base, Pi.add_apply]; abel
    have es : ∀ e : Sym2 V, edgeSum (base π off (x + δ)) e
        = edgeSum (base π off x) e + edgeSum (fun w => δ (π w)) e := by
      intro e
      induction e using Sym2.ind with
      | _ a b => simp only [edgeSum_mk, bs]; abel
    simp only [hΦ, hψ, es, bs, map_add, sum_add_distrib, Pi.add_apply, smul_add]
    abel
  have ψadd : ∀ δ ε, ψ (δ + ε) = ψ δ + ψ ε := by
    intro δ ε
    have es : ∀ e : Sym2 V, edgeSum (fun w => (δ + ε) (π w)) e
        = edgeSum (fun w => δ (π w)) e + edgeSum (fun w => ε (π w)) e := by
      intro e
      induction e using Sym2.ind with
      | _ a b => simp only [edgeSum_mk, Pi.add_apply]; abel
    simp only [hψ, es]
    simp only [Pi.add_apply, map_add, sum_add_distrib, smul_add]
    abel
  -- the one edge away from `I` at a node with one neighbour outside `I`
  have single : ∀ s p : V, s ∉ I → p ∉ I → G.Adj s p → (∀ w, G.Adj s w → w ∉ I → w = p) →
      ∀ y : Π j, ZMod (d j), ∑ e ∈ away G I, edgeSum (Pi.single s y : V → Π j, ZMod (d j)) e = y := by
    intro s p sI pI sp only y
    have mem : s(s, p) ∈ away G I := by
      refine mem_filter.2 ⟨by simpa using sp, fun v hv => ?_⟩
      rcases Sym2.mem_iff.1 hv with rfl | rfl
      exacts [sI, pI]
    have each : ∀ e ∈ away G I, edgeSum (Pi.single s y : V → Π j, ZMod (d j)) e = if e = s(s, p) then y else 0 := by
      intro e he
      obtain ⟨ed, out⟩ := mem_filter.1 he
      induction e using Sym2.ind with
      | _ a b =>
        have ab : G.Adj a b := by simpa using ed
        have aI := out a (Sym2.mem_mk_left _ _)
        have bI := out b (Sym2.mem_mk_right _ _)
        rw [edgeSum_mk, Pi.single_apply, Pi.single_apply]
        by_cases ha : a = s
        · have hb : b = p := only b (ha ▸ ab) bI
          have hbs : b ≠ s := fun h => ab.ne (ha.trans h.symm)
          rw [if_pos ha, if_neg hbs, add_zero, if_pos (by rw [ha, hb])]
        · by_cases hb : b = s
          · have hap : a = p := only a (hb ▸ ab.symm) aI
            rw [if_neg ha, if_pos hb, zero_add, if_pos (by rw [hap, hb, Sym2.eq_swap])]
          · rw [if_neg ha, if_neg hb, add_zero, if_neg]
            intro h
            rcases Sym2.eq_iff.1 h with h | h
            exacts [ha h.1, hb h.2]
    rw [sum_congr rfl each, sum_ite_eq', if_pos mem]
  have : Nontrivial V := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  obtain ⟨r0, r1⟩ := hG.exists_vert_degree_one_of_nontrivial
  obtain ⟨z0, rz, zu⟩ := degree_eq_one_iff_existsUnique_adj.1 r1
  have r0I : r0 ∉ I := fun h => by rw [(deep r0 h).1] at r1; omega
  have r0n : ∀ u ∈ I, ∀ w, G.Adj u w → w ≠ r0 := by
    intro u hu w h e
    rw [← e, deg u hu w h] at r1; omega
  have z0I : z0 ∉ I := fun h => r0n z0 h r0 rz.symm rfl
  have π0 : π r0 = r0 := (πo r0 fun ⟨u, hu, e⟩ => r0n u hu _ (adj2 u hu) e).1
  have πr : ∀ w, π w = r0 ↔ w = r0 := by
    intro w
    refine ⟨fun h => ?_, fun h => h ▸ π0⟩
    by_cases hw : ∃ u ∈ I, v2 u = w
    · obtain ⟨u, hu, rfl⟩ := hw
      rw [(π2 u hu).1] at h
      exact absurd h (r0n u hu _ (adj1 u hu))
    · rwa [(πo w hw).1] at h
  have ψr : ∀ y, ψ (Pi.single r0 y) = y - 2 • tw col r0 y := by
    intro y
    have comp : (fun w => (Pi.single r0 y : V → Π j, ZMod (d j)) (π w)) = Pi.single r0 y := by
      funext w
      simp only [Pi.single_apply, πr]
    have s1 : ∑ u ∈ I, (Pi.single r0 y : V → Π j, ZMod (d j)) (v1 u) = 0 :=
      sum_eq_zero fun u hu => Pi.single_eq_of_ne (r0n u hu _ (adj1 u hu)) _
    have s3 : ∑ v ∈ univ \ I, tw col v ((Pi.single r0 y : V → Π j, ZMod (d j)) (π v)) = tw col r0 y := by
      have : ∀ v, tw col v ((Pi.single r0 y : V → Π j, ZMod (d j)) (π v)) = if v = r0 then tw col r0 y else 0 := by
        intro v
        rw [congrFun comp v, Pi.single_apply]
        split
        · next h => rw [h]
        · rw [map_zero]
      simp only [this, sum_ite_eq']
      rw [if_pos (mem_sdiff.2 ⟨mem_univ _, r0I⟩)]
    simp only [hψ]
    rw [s1, comp, single r0 z0 r0I z0I rz (fun w h _ => zu w h), s3, smul_zero, zero_add]
  -- the merged node
  have qpos : 0 < I.card := by omega
  obtain ⟨u0, hu0⟩ := card_pos.1 qpos
  set w0 := v1 u0 with hw0
  have other : ∀ s, G.Adj u0 s → ∃ p, p ∉ I ∧ G.Adj s p ∧ ∀ w, G.Adj s w → w ∉ I → w = p := by
    intro s us
    have h2 : (G.neighborFinset s).card = 2 := by
      rw [card_neighborFinset_eq_degree]; exact deg u0 hu0 s us
    have um : u0 ∈ G.neighborFinset s := by simpa using us.symm
    obtain ⟨p, hp⟩ := card_eq_one.1 (show ((G.neighborFinset s).erase u0).card = 1 by
      rw [card_erase_of_mem um, h2])
    have pm : p ∈ (G.neighborFinset s).erase u0 := by rw [hp]; exact mem_singleton_self _
    rw [mem_erase, mem_neighborFinset] at pm
    refine ⟨p, fun h => pm.1 (owner p h u0 hu0 s pm.2.symm us), pm.2, fun w sw wI => ?_⟩
    have : w ∈ (G.neighborFinset s).erase u0 :=
      mem_erase.2 ⟨fun h => wI (h ▸ hu0), by simpa using sw⟩
    rwa [hp, mem_singleton] at this
  have s1I : v1 u0 ∉ I := indep u0 hu0 _ (adj1 u0 hu0)
  have s2I : v2 u0 ∉ I := indep u0 hu0 _ (adj2 u0 hu0)
  have bot : ∀ s, G.Adj u0 s → ∀ z : Π j, ZMod (d j), tw col s z = -z := by
    intro s us z
    have : col s = false := by
      have := proper _ _ us
      rw [htop u0 hu0] at this
      revert this; cases col s <;> simp
    simp [tw, this]
  have πw : ∀ w, π w = w0 ↔ w = v1 u0 ∨ w = v2 u0 := by
    intro w
    constructor
    · intro h
      by_cases hw : ∃ u ∈ I, v2 u = w
      · obtain ⟨u, hu, rfl⟩ := hw
        rw [(π2 u hu).1] at h
        have e : v1 u = v1 u0 := h
        have : u = u0 := owner u hu u0 hu0 _ (adj1 u hu) (e ▸ adj1 u0 hu0)
        exact Or.inr (by rw [this])
      · rw [(πo w hw).1] at h
        exact Or.inl h
    · rintro (h | h) <;> rw [h]
      exacts [(π1 u0 hu0).1, (π2 u0 hu0).1]
  have ψw : ∀ z, ψ (Pi.single w0 z) = 8 • z := by
    intro z
    have comp : ∀ w, (Pi.single w0 z : V → Π j, ZMod (d j)) (π w)
        = (Pi.single (v1 u0) z : V → Π j, ZMod (d j)) w + (Pi.single (v2 u0) z : V → Π j, ZMod (d j)) w := by
      intro w
      simp only [Pi.single_apply, πw]
      by_cases e1 : w = v1 u0
      · have e2 : w ≠ v2 u0 := e1 ▸ v12 u0 hu0
        rw [if_pos (Or.inl e1), if_pos e1, if_neg e2, add_zero]
      · by_cases e2 : w = v2 u0
        · rw [if_pos (Or.inr e2), if_neg e1, if_pos e2, zero_add]
        · rw [if_neg (not_or.2 ⟨e1, e2⟩), if_neg e1, if_neg e2, add_zero]
    have s1 : ∑ u ∈ I, (Pi.single w0 z : V → Π j, ZMod (d j)) (v1 u) = z := by
      rw [sum_eq_single_of_mem u0 hu0 fun u hu ne => Pi.single_eq_of_ne
        (fun h => ne (owner u hu u0 hu0 _ (adj1 u hu) ((show v1 u = v1 u0 from h) ▸ adj1 u0 hu0))) _]
      exact Pi.single_eq_same _ _
    have s2 : ∑ e ∈ away G I, edgeSum (fun w => (Pi.single w0 z : V → Π j, ZMod (d j)) (π w)) e = z + z := by
      have es : ∀ e : Sym2 V, edgeSum (fun w => (Pi.single w0 z : V → Π j, ZMod (d j)) (π w)) e
          = edgeSum (Pi.single (v1 u0) z : V → Π j, ZMod (d j)) e
            + edgeSum (Pi.single (v2 u0) z : V → Π j, ZMod (d j)) e := by
        intro e
        induction e using Sym2.ind with
        | _ a b => simp only [edgeSum_mk, comp]; abel
      obtain ⟨p1, p1I, sp1, o1⟩ := other _ (adj1 u0 hu0)
      obtain ⟨p2, p2I, sp2, o2⟩ := other _ (adj2 u0 hu0)
      rw [sum_congr rfl fun e _ => es e, sum_add_distrib, single _ p1 s1I p1I sp1 o1, single _ p2 s2I p2I sp2 o2]
    have s3 : ∑ v ∈ univ \ I, tw col v ((Pi.single w0 z : V → Π j, ZMod (d j)) (π v)) = -z + -z := by
      have one : ∀ s, G.Adj u0 s → s ∉ I → ∑ v ∈ univ \ I, tw col v ((Pi.single s z : V → Π j, ZMod (d j)) v) = -z := by
        intro s us sI
        rw [sum_eq_single_of_mem s (mem_sdiff.2 ⟨mem_univ _, sI⟩) fun v _ ne => by
          rw [Pi.single_eq_of_ne ne, map_zero], Pi.single_eq_same, bot s us]
      simp only [comp, map_add, sum_add_distrib]
      rw [one _ (adj1 u0 hu0) s1I, one _ (adj2 u0 hu0) s2I]
    simp only [hψ]
    rw [s1, s2, s3]
    abel
  -- the correction
  set corr : (Π j, ZMod (d j)) → (V → Π j, ZMod (d j)) := fun y =>
    if col r0 = true then Pi.single r0 y else Pi.single r0 (3 • (-y)) + Pi.single w0 y with hcorr
  have ψc : ∀ y, ψ (corr y) = -y := by
    intro y
    simp only [hcorr]
    split
    · next h =>
      rw [ψr]
      have : tw col r0 y = y := by simp [tw, h]
      rw [this]; abel
    · next h =>
      have : col r0 = false := by simpa using h
      rw [ψadd, ψr, ψw]
      have e : tw col r0 (3 • (-y)) = -(3 • (-y)) := by simp [tw, this]
      rw [e]; abel
  have hgood : Fintype.card (V → Π j, ZMod (d j)) ≤ k * (univ.filter fun x => Φ x = 0).card := by
    rw [mul_comm, hk, ← card_univ (α := Π j, ZMod (d j)), ← card_product,
      ← card_univ (α := V → Π j, ZMod (d j))]
    refine card_le_card_of_injOn (fun x => (x + corr (Φ x), Φ x)) (fun x _ => ?_) (fun a _ b _ h => ?_)
    · rw [mem_coe, mem_product, mem_filter]
      exact ⟨⟨mem_univ _, by rw [Φadd, ψc, add_neg_cancel]⟩, mem_univ _⟩
    · simp only [Prod.mk.injEq] at h
      rw [h.2] at h
      exact add_right_cancel h.1
  obtain ⟨x, hx, nodes, vals, pats⟩ := good_numbering_tw (A := Π j, ZMod (d j)) (γ := Option (Fin g)) G I π off
    (fun v => (tw col v).toEquiv) cls v1 (univ.filter fun x => Φ x = 0) t (2 * k * n) hgood h1 h2 dep3 dep4 dep5
    (by rw [Fintype.card_option, Fintype.card_fin, ← hk]; exact sz)
  rw [mem_filter] at hx
  simp only [AddEquiv.toEquiv_eq_coe, AddEquiv.coe_toEquiv] at nodes
  simp only [← hk] at nodes vals pats
  set b := base π off x with hb
  set out : (Π j, ZMod (d j)) → ℕ := fun a => ((univ \ I).filter fun v => tw col v (b v) = a).card with hout
  set e0 : (Π j, ZMod (d j)) → ℕ := fun a => ((away G I).filter fun e => edgeSum b e = a).card with he0
  have outc : (univ \ I).card = n - q := by
    rw [card_sdiff_of_subset (subset_univ _), card_univ]
  -- sizes
  have tq' : 250 * t ≤ n := by
    have h1 : 10000 * (g + 1) * t = 20000 * t := by rw [hg]
    omega
  have big1 : 1000000 * ((g + 1) * (k * room d)) + 1000000 * ((g + 1) * k) ≤ n := by
    refine le_trans (le_of_eq ?_) big
    ring
  have l1 : (g + 1) * k ≤ n / 1000000 ∧ (g + 1) * (k * room d) ≤ n / 1000000 := by omega
  have l2 : 10000 * ((g + 1) * t) ≤ n := by rwa [mul_assoc] at tM
  have gk : k ≤ (g + 1) * k := Nat.le_mul_of_pos_left k (Nat.succ_pos g)
  have gkr : k * room d ≤ (g + 1) * (k * room d) := Nat.le_mul_of_pos_left _ (Nat.succ_pos g)
  have gt : t ≤ (g + 1) * t := Nat.le_mul_of_pos_left t (Nat.succ_pos g)
  have g1 : g + 1 ≤ (g + 1) * k := Nat.le_mul_of_pos_right _ hk0
  set T := t + 3 * k with hT
  have nb' : ∀ a, out a ≤ Ns a ∧ q ≤ k * (Ns a - out a) + T ∧ k * (Ns a - out a) ≤ q + T := by
    intro a
    have h1 := near_bounds (nodes a)
    rw [outc] at h1
    change n - q < k * out a + t ∧ k * out a < n - q + t at h1
    have h2 := abs_le.1 (kNs a)
    have h3 : n ≤ k * Ns a + k ∧ k * Ns a ≤ n + k := by
      have c : ((k * Ns a : ℕ) : ℤ) = (k : ℤ) * Ns a := by push_cast; rfl
      omega
    have le : out a ≤ Ns a := by
      refine Nat.le_of_mul_le_mul_left ?_ hk0
      omega
    refine ⟨le, ?_⟩
    rw [Nat.mul_sub]
    have := Nat.mul_le_mul_left k le
    omega
  have eb : ∀ a, e0 a + (if a = 0 then 1 else 0) ≤ Ns a ∧ 2 * q ≤ k * (Ns a - (if a = 0 then 1 else 0) - e0 a) + T
      ∧ k * (Ns a - (if a = 0 then 1 else 0) - e0 a) ≤ 2 * q + T := by
    intro a
    have h1 := near_bounds (vals a)
    change (away G I).card < k * e0 a + t ∧ k * e0 a < (away G I).card + t at h1
    have h2 := abs_le.1 (kNs a)
    have h3 : n ≤ k * Ns a + k ∧ k * Ns a ≤ n + k := by
      have c : ((k * Ns a : ℕ) : ℤ) = (k : ℤ) * Ns a := by push_cast; rfl
      omega
    have δ : (if a = 0 then 1 else 0 : ℕ) ≤ 1 := by split <;> omega
    have kδ : k * (if a = 0 then 1 else 0 : ℕ) ≤ k := by
      have := Nat.mul_le_mul_left k δ; rwa [mul_one] at this
    have le : e0 a + (if a = 0 then 1 else 0) ≤ Ns a := by
      refine Nat.le_of_mul_le_mul_left ?_ hk0
      rw [Nat.mul_add]; omega
    refine ⟨le, ?_⟩
    rw [Nat.sub_sub, Nat.mul_sub, Nat.mul_add]
    have := Nat.mul_le_mul_left k le
    rw [Nat.mul_add] at this
    omega
  set N : (Π j, ZMod (d j)) → ℕ := fun a => Ns a - out a with hN
  set M : (Π j, ZMod (d j)) → ℕ := fun a => Ns a - (if a = 0 then 1 else 0) - e0 a with hM
  have Ns_out : ∀ a, N a + out a = Ns a := fun a => Nat.sub_add_cancel (nb' a).1
  have Ns_e : ∀ a, M a + e0 a + (if a = 0 then 1 else 0) = Ns a := fun a => by
    have := (eb a).1
    simp only [hM]; omega
  have sum_out : ∑ a, out a = n - q := by
    rw [← outc, card_eq_sum_card_fiberwise (f := fun v => tw col v (b v)) (t := univ) (by simp)]
  have sum_e : ∑ a, e0 a = (away G I).card := by
    rw [card_eq_sum_card_fiberwise (f := edgeSum b) (s := away G I) (t := univ) (by simp)]
  have sN : ∑ a, N a = Fintype.card I := by
    have h : ∑ a, N a + ∑ a, out a = n := by
      rw [← sum_add_distrib, sum_congr rfl fun a _ => Ns_out a, total]
    rw [Fintype.card_coe]; omega
  have sδ : ∑ a : Π j, ZMod (d j), (if a = 0 then 1 else 0 : ℕ) = 1 := by simp
  have sM : ∑ a, M a = 2 * Fintype.card I := by
    have h : ∑ a, M a + ∑ a, e0 a + 1 = n := by
      rw [← sδ, ← sum_add_distrib, ← sum_add_distrib, sum_congr rfl fun a _ => Ns_e a, total]
    rw [Fintype.card_coe]; omega
  have wN : ∑ a, N a • a + ∑ v ∈ univ \ I, tw col v (b v) = S := by
    rw [hS, ← sum_count (univ \ I) (fun v => tw col v (b v)), ← sum_add_distrib]
    exact sum_congr rfl fun a _ => by rw [← add_smul]; congr 1; exact Ns_out a
  have wM : ∑ a, M a • a + ∑ e ∈ away G I, edgeSum b e = S := by
    have z : ∑ a : Π j, ZMod (d j), (if a = 0 then 1 else 0 : ℕ) • a = 0 :=
      sum_eq_zero fun a _ => by split <;> simp [*]
    have h : ∑ a, Ns a • a = ∑ a, M a • a + ∑ a, e0 a • a + ∑ a : Π j, ZMod (d j), (if a = 0 then 1 else 0 : ℕ) • a := by
      rw [← sum_add_distrib, ← sum_add_distrib]
      refine sum_congr rfl fun a _ => ?_
      rw [← add_smul, ← add_smul, Ns_e]
    rw [hS, h, z, add_zero, sum_count]
  have q1 := quot (q - T) k hk0
  have q2 := quot (3 * T) k hk0
  set s0 := (q - T) / k with hs0
  set w := 3 * T / k with hw
  have kroom : k * room d + T ≤ q := by omega
  have s0room : room d ≤ s0 := by
    rw [hs0, Nat.le_div_iff_mul_le hk0, mul_comm]; omega
  set s := s0 - room d with hs
  set E := w + 4 + 2 * room d with hE
  have s_add : s + room d = s0 := Nat.sub_add_cancel s0room
  have kw : k * (s0 + w + 4) = k * s0 + k * w + 4 * k := by ring
  have hN1 : ∀ a, s + room d ≤ N a ∧ N a ≤ s + E := by
    intro a
    obtain ⟨_, lo, hi⟩ := nb' a
    change q ≤ k * N a + T at lo
    change k * N a ≤ q + T at hi
    have e : s + E = s0 + w + 4 + room d := by omega
    refine ⟨s_add ▸ down hk0 le_rfl (by omega), e ▸ ?_⟩
    have : N a ≤ s0 + w + 4 := Nat.le_of_mul_le_mul_left (by rw [kw]; omega) hk0
    omega
  have hM1 : ∀ a, 2 * s + 2 * room d ≤ M a ∧ M a ≤ 2 * s + E := by
    intro a
    obtain ⟨_, lo, hi⟩ := eb a
    change 2 * q ≤ k * M a + T at lo
    change k * M a ≤ 2 * q + T at hi
    have e : 2 * s + E = 2 * s0 + w + 4 := by omega
    refine ⟨?_, e ▸ ?_⟩
    · have : 2 * s0 ≤ M a := by
        refine Nat.le_of_mul_le_mul_left ?_ hk0
        have : k * (2 * s0) = 2 * (k * s0) := by ring
        omega
      omega
    · refine Nat.le_of_mul_le_mul_left ?_ hk0
      have : k * (2 * s0 + w + 4) = 2 * (k * s0) + k * w + 4 * k := by ring
      omega
  -- the patterns
  have pcount : ∀ o c0, (univ.filter fun u : I => f u = o ∧ x (v1 u) = c0).card
      = ((I.filter fun u => cls u = o).filter fun u => b (v1 u) = c0).card := by
    intro o c0
    have bv : ∀ u ∈ I, b (v1 u) = x (v1 u) := fun u hu => by
      rw [hb]; simp only [base, (π1 u hu).1, (π1 u hu).2, add_zero]
    refine card_bij (fun u _ => u.1) (fun u hu => ?_) (fun _ _ _ _ h => Subtype.ext h) (fun v hv => ?_)
    · rw [mem_filter] at hu
      rw [mem_filter, mem_filter]
      exact ⟨⟨u.2, (cls_val u).trans hu.2.1⟩, (bv _ u.2).trans hu.2.2⟩
    · rw [mem_filter, mem_filter] at hv
      refine ⟨⟨v, hv.1.1⟩, mem_filter.2 ⟨mem_univ _, ?_, ?_⟩, rfl⟩
      · exact (cls_val ⟨v, hv.1.1⟩).symm.trans hv.1.2
      · exact (bv v hv.1.1).symm.trans hv.2
  have msize : k * room d + t ≤ m := by
    have h : (2 * g + 2) * (k * room d + t + 1) = 2 * ((g + 1) * (k * room d)) + 2 * ((g + 1) * t) + 2 * (g + 1) := by
      ring
    have : k * room d + t + 1 ≤ m := by
      rw [hm, Nat.le_div_iff_mul_le (by omega), mul_comm, h]
      omega
    omega
  have pat : ∀ i c0, room d ≤ (univ.filter fun u : I => f u = some i ∧ x (v1 u) = c0).card := by
    intro i c0
    have h1 := near_bounds (pats (some i) c0)
    rw [cls_card] at h1
    simp only [Option.elim_some] at h1
    rw [pcount]
    refine Nat.le_of_mul_le_mul_left ?_ hk0
    omega
  have pat0 : ∀ c0, 2 * E + 2 ≤ (univ.filter fun u : I => f u = none ∧ x (v1 u) = c0).card := by
    intro c0
    have h1 := near_bounds (pats none c0)
    rw [cls_card] at h1
    simp only [Option.elim_none] at h1
    rw [pcount]
    refine Nat.le_of_mul_le_mul_left ?_ hk0
    have e : k * (2 * E + 2) = 2 * (k * w) + 10 * k + 4 * (k * room d) := by rw [hE]; ring
    omega
  obtain ⟨y, y1, y2⟩ := fill_two (d := d) (I := I) f (fun u => x (v1 u.1)) N M sN sM (by
    have hz : ∑ u : I, x (v1 u.1) = ∑ u ∈ I, x (v1 u) := sum_coe_sort I (fun u => x (v1 u))
    have hsh : ∑ u : I, shift d (f u) = Sh := by
      rw [hSh, ← sum_coe_sort I (fun u => shift d (cls u))]
      exact sum_congr rfl fun u _ => by rw [cls_val]
    have h0 : 2 • ∑ u ∈ I, x (v1 u) + ∑ e ∈ away G I, edgeSum b e - 2 • ∑ v ∈ univ \ I, tw col v (b v) + Sh + S = 0 := hx.2
    rw [hz, hsh, eq_sub_of_add_eq wN, eq_sub_of_add_eq wM, ← sub_eq_zero, ← h0, smul_sub, two_smul _ S]
    abel) s E hN1 hM1 pat pat0
  have bv1 : ∀ u : I, b (nb 0 u) = x (v1 u) := fun u => by
    have : nb 0 u = v1 u := by simp [hnb]
    rw [this, hb]; simp only [base, (π1 _ u.2).1, (π1 _ u.2).2, add_zero]
  have bv2 : ∀ u : I, b (nb 1 u) = x (v1 u) + shift d (f u) := fun u => by
    have : nb 1 u = v2 u := by simp [hnb]
    rw [this, hb]; simp only [base, (π2 _ u.2).1, (π2 _ u.2).2, cls_val]
  refine graced_of_counts (h := 2) G col proper I htop nb nbadj nball nbinj nbind b y Ns (fun a => ?_) (fun a => ?_)
  · rw [y1 a]; exact Ns_out a
  · have e : ∑ j, (univ.filter fun u : I => y u + b (nb j u) = a).card = M a := by
      rw [Fin.sum_univ_two, ← y2 a]
      congr 1
      · exact congrArg card (filter_congr fun u _ => by rw [bv1])
      · exact congrArg card (filter_congr fun u _ => by rw [bv2, add_assoc])
    rw [e]; exact Ns_e a

end

/-! ## The counts of `0, …, n - 1` mod `k` -/

section
variable (k : ℕ) [NeZero k]

/-- How often the remainder `a` is taken by `0, …, n - 1`. -/
def target (n : ℕ) (a : ZMod k) : ℕ := ((range n).filter fun i : ℕ => (i : ZMod k) = a).card

theorem target_le_one {r : ℕ} (hr : r ≤ k) (a : ZMod k) : target k r a ≤ 1 := by
  refine card_le_one.2 fun x hx y hy => ?_
  rw [mem_filter, mem_range] at hx hy
  have := congrArg ZMod.val (hx.2.trans hy.2.symm)
  rwa [ZMod.val_natCast_of_lt (by omega), ZMod.val_natCast_of_lt (by omega)] at this

theorem target_self (n : ℕ) (a : ZMod k) : ((range k).filter fun i : ℕ => ((n + i : ℕ) : ZMod k) = a).card = 1 := by
  have : (range k).filter (fun i : ℕ => ((n + i : ℕ) : ZMod k) = a) = {(a - n).val} := by
    ext i
    rw [mem_filter, mem_range, mem_singleton, Nat.cast_add]
    constructor
    · rintro ⟨hi, h⟩
      rw [← h, add_sub_cancel_left, ZMod.val_natCast_of_lt hi]
    · rintro rfl
      exact ⟨ZMod.val_lt _, by rw [ZMod.natCast_zmod_val]; abel⟩
  rw [this, card_singleton]

theorem target_add (n : ℕ) (a : ZMod k) : target k (n + k) a = target k n a + 1 := by
  unfold target
  rw [card_filter, sum_range_add, ← card_filter, ← card_filter, target_self]

theorem target_add_mul (n t : ℕ) (a : ZMod k) : target k (n + k * t) a = target k n a + t := by
  induction t with
  | zero => simp
  | succ t ih => rw [Nat.mul_succ, ← add_assoc, target_add, ih, add_assoc]

theorem target_bounds (n : ℕ) (a : ZMod k) : n / k ≤ target k n a ∧ target k n a ≤ n / k + 1 := by
  have h := target_add_mul k (n % k) (n / k) a
  rw [Nat.mod_add_div] at h
  have := target_le_one k (Nat.mod_lt n (Nat.pos_of_ne_zero (NeZero.ne k))).le a
  omega

theorem target_sum (n : ℕ) : ∑ a, target k n a = n := by
  unfold target
  rw [← card_eq_sum_card_fiberwise (by simp), card_range]

theorem target_near (n : ℕ) (a : ZMod k) : |(k : ℤ) * target k n a - n| ≤ k := by
  have hk : 0 < k := Nat.pos_of_ne_zero (NeZero.ne k)
  obtain ⟨h1, h2⟩ := target_bounds k n a
  have q := quot n k hk
  have a1 := Nat.mul_le_mul_left k h1
  have a2 := Nat.mul_le_mul_left k h2
  rw [Nat.mul_add, mul_one] at a2
  have c : ((k * target k n a : ℕ) : ℤ) = (k : ℤ) * target k n a := by push_cast; rfl
  rw [abs_le]
  omega

end

/-! ## Transport, and the large trees with few leaves -/

theorem graced_of_equiv {A B : Type} [AddCommGroup A] [Fintype A] [DecidableEq A] [AddCommGroup B] [Fintype B]
    [DecidableEq B] (e : A ≃+ B) {V : Type} [Fintype V] (G : SimpleGraph V) [Fintype G.edgeSet] (Ns : B → ℕ)
    (h : Graced (fun a => Ns (e a)) G) : Graced Ns G := by
  obtain ⟨col, f, proper, nodes, edges⟩ := h
  refine ⟨col, fun v => e (f v), proper, fun b => ?_, fun b => ?_⟩
  · have tw_e : ∀ v, tw col v (e (f v)) = e (tw col v (f v)) := fun v => by
      unfold tw; split
      · rfl
      · simp
    have : (univ.filter fun v => tw col v (e (f v)) = b) = univ.filter fun v => tw col v (f v) = e.symm b :=
      filter_congr fun v _ => by
        rw [tw_e]; exact ⟨fun h => by rw [← h, e.symm_apply_apply], fun h => by rw [h, e.apply_symm_apply]⟩
    rw [this, nodes]; exact congrArg Ns (e.apply_symm_apply b)
  · have sums : ∀ s : Sym2 V, edgeSum (fun v => e (f v)) s = e (edgeSum f s) := by
      intro s
      induction s using Sym2.ind with
      | _ a b => rw [edgeSum_mk, edgeSum_mk, map_add]
    have : (G.edgeFinset.filter fun s => edgeSum (fun v => e (f v)) s = b)
        = G.edgeFinset.filter fun s => edgeSum f s = e.symm b :=
      filter_congr fun s _ => by
        rw [sums]; exact ⟨fun h => by rw [← h, e.symm_apply_apply], fun h => by rw [h, e.apply_symm_apply]⟩
    have z : (b = 0) = (e.symm b = 0) := propext
      ⟨fun h => by rw [h, map_zero], fun h => by rw [← e.apply_symm_apply b, h, map_zero]⟩
    have := edges (e.symm b)
    simp only [e.apply_symm_apply] at this
    simpa only [‹(G.edgeFinset.filter fun s => edgeSum (fun v => e (f v)) s = b) = _›, z] using this

/-- **(S) for differences**: every large tree with fewer than `2k` leaves at every node. -/
theorem graced_small (k : ℕ) [NeZero k] : ∃ K, ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj], G.IsTree → (∀ v, leavesAt G v < 2 * k) → K ≤ Fintype.card V →
    Graced (target k (Fintype.card V)) G := by
  set d : Fin 1 → ℕ := fun _ => k with hd
  have : ∀ j, NeZero (d j) := fun _ => ‹NeZero k›
  let e : (Π j : Fin 1, ZMod (d j)) ≃+ ZMod k := AddEquiv.piUnique fun _ : Fin 1 => ZMod k
  have card : Fintype.card (Π j : Fin 1, ZMod (d j)) = k := by
    rw [Fintype.card_congr e.toEquiv, ZMod.card]
  refine ⟨size d, fun V _ _ G _ hG few large => ?_⟩
  set n := Fintype.card V with hn
  set Ns : (Π j : Fin 1, ZMod (d j)) → ℕ := fun a => target k n (e a) with hNs
  have total : ∑ a, Ns a = n := by
    rw [← target_sum k n]; exact Equiv.sum_comp e.toEquiv (target k n)
  have kNs : ∀ a, |(Fintype.card (Π j : Fin 1, ZMod (d j)) : ℤ) * Ns a - n| ≤
      Fintype.card (Π j : Fin 1, ZMod (d j)) := fun a => by
    rw [card]; exact target_near k n (e a)
  refine graced_of_equiv e G _ ?_
  by_cases h : n ≤ 40 * (leaves G).card
  · exact g_many G d hG (fun v => by rw [card]; exact few v) large h rfl Ns total kNs
  · exact g_few G d hG large (by omega) rfl Ns total kNs

/-! ## Putting back `k·t` leaves -/

theorem graced_add_leaves (k : ℕ) [NeZero k] {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (R : Finset V) (v : V) (hv : v ∉ R) (t : ℕ) (hcard : R.card = k * t)
    (hR : ∀ r ∈ R, G.degree r = 1 ∧ G.Adj v r) [DecidableRel (G.induce {x | x ∉ R}).Adj]
    (h : Graced (target k (Fintype.card {x | x ∉ R})) (G.induce {x | x ∉ R})) :
    Graced (target k (Fintype.card V)) G := by
  classical
  have size : Fintype.card V = Fintype.card {x | x ∉ R} + k * t := by
    have h1 : Fintype.card {x | x ∉ R} = Fintype.card {x // ¬ x ∈ R} := Fintype.card_congr (Equiv.refl _)
    have h2 := Fintype.card_subtype_le (fun x : V => x ∈ R)
    rw [h1, Fintype.card_subtype_compl, Fintype.card_coe, ← hcard]
    have := card_le_univ R
    omega
  obtain ⟨col', h', proper', nodes', edges'⟩ := h
  obtain ⟨g, hg⟩ := exists_even_map (A := ZMod k) (R := R) t (by rw [ZMod.card]; simpa using hcard)
  set col : V → Bool := fun x => if hx : x ∈ R then !(col' ⟨v, hv⟩) else col' ⟨x, hx⟩ with hcol
  set f : V → ZMod k := fun x =>
    if hx : x ∈ R then (tw (fun _ : V => !(col' ⟨v, hv⟩)) v).symm (g ⟨x, hx⟩) else h' ⟨x, hx⟩ with hf
  have fS : ∀ s : {x | x ∉ R}, f s.1 = h' s ∧ col s.1 = col' s := fun s => by
    have : s.1 ∉ R := s.2
    simp [hf, hcol, this]
  have colR : ∀ r ∈ R, col r = !(col v) := fun r hr => by
    have := (fS ⟨v, hv⟩).2
    simp only at this
    rw [this]; simp [hcol, hr]
  have countR : ∀ (σ : ZMod k ≃ ZMod k) (y : ZMod k), (∀ r : R, f r.1 = σ (g r)) →
      (R.filter fun r => f r = y).card = t := by
    intro σ y hσ
    rw [← hg (σ.symm y)]
    refine Finset.card_bij (fun r hr => ⟨r, (mem_filter.1 hr).1⟩) ?_ (fun a _ b _ hab => by simpa using hab) ?_
    · intro r hr
      rw [mem_filter] at hr
      simp only [mem_filter, mem_univ, true_and]
      exact σ.eq_symm_apply.2 ((hσ ⟨r, hr.1⟩).symm.trans hr.2)
    · rintro ⟨r, hr⟩ h
      simp only [mem_filter, mem_univ, true_and] at h
      exact ⟨r, mem_filter.2 ⟨hr, by rw [hσ ⟨r, hr⟩, h, σ.apply_symm_apply]⟩, rfl⟩
  have fR : ∀ r : R, f r.1 = (tw (fun _ : V => !(col' ⟨v, hv⟩)) v).toEquiv.symm (g r) := fun r => by
    simp [hf, r.2]
  refine ⟨col, f, ?_, fun a => ?_, fun a => ?_⟩
  · intro a b ab
    by_cases ha : a ∈ R
    · have only : b = v := by
        obtain ⟨z, _, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 (hR a ha).1
        rw [huniq b ab, huniq v (hR a ha).2.symm]
      rw [only, colR a ha]; simp
    by_cases hb : b ∈ R
    · have only : a = v := by
        obtain ⟨z, _, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 (hR b hb).1
        rw [huniq a ab.symm, huniq v (hR b hb).2.symm]
      rw [only, colR b hb]; simp
    rw [(fS ⟨a, ha⟩).2, (fS ⟨b, hb⟩).2]
    exact proper' ⟨a, ha⟩ ⟨b, hb⟩ ab
  · have nodes : (univ.filter fun u => tw col u (f u) = a).card
        = (univ.filter fun s : {x | x ∉ R} => tw col' s (h' s) = a).card + t := by
      have vals : ∀ r : R, tw col r.1 (f r.1) = g r := fun r => by
        have e1 : tw col r.1 (f r.1) = tw (fun _ : V => !(col' ⟨v, hv⟩)) v (f r.1) := by
          have : col r.1 = !(col' ⟨v, hv⟩) := by simp [hcol, r.2]
          unfold tw; rw [this]
        rw [e1, fR r]
        exact (tw (fun _ : V => !(col' ⟨v, hv⟩)) v).apply_symm_apply _
      have inR : (R.filter fun r => tw col r (f r) = a).card = t := by
        rw [← hg a]
        refine Finset.card_bij (fun r hr => ⟨r, (mem_filter.1 hr).1⟩) ?_ (fun a _ b _ hab => by simpa using hab) ?_
        · intro r hr
          rw [mem_filter] at hr
          simp only [mem_filter, mem_univ, true_and]
          exact (vals ⟨r, hr.1⟩).symm.trans hr.2
        · rintro ⟨r, hr⟩ h
          simp only [mem_filter, mem_univ, true_and] at h
          exact ⟨r, mem_filter.2 ⟨hr, by rw [vals ⟨r, hr⟩, h]⟩, rfl⟩
      have same : ∀ s : {x | x ∉ R}, tw col s.1 (f s.1) = tw col' s (h' s) := fun s => by
        unfold tw; rw [(fS s).1, (fS s).2]
      rw [← inR, ← card_filter_add_card_filter_not (s := univ.filter fun u => tw col u (f u) = a) (fun u => u ∉ R)]
      congr 1
      · symm
        refine Finset.card_bij (fun s _ => s.1) ?_ (fun a _ b _ hab => Subtype.ext hab) ?_
        · intro s hs
          simp only [mem_filter, mem_univ, true_and] at hs ⊢
          exact ⟨by rw [same]; exact hs, s.2⟩
        · intro u hu
          simp only [mem_filter, mem_univ, true_and] at hu
          exact ⟨⟨u, hu.2⟩, by simp only [mem_filter, mem_univ, true_and]; rw [← same]; exact hu.1, rfl⟩
      · congr 1
        ext u
        simp [and_comm]
    rw [nodes, nodes', size, target_add_mul]
  · have edges : (G.edgeFinset.filter fun e => edgeSum f e = a).card
        = ((G.induce {x | x ∉ R}).edgeFinset.filter fun e => edgeSum h' e = a).card + t := by
      rw [← countR _ (a - f v) fR, ← card_filter_add_card_filter_not
        (s := G.edgeFinset.filter fun e => edgeSum f e = a) (fun e => ∀ u ∈ e, u ∉ R)]
      congr 1
      · symm
        refine Finset.card_bij (fun e _ => e.map Subtype.val) ?_
          (fun a _ b _ hab => Sym2.map.injective Subtype.val_injective hab) ?_
        · intro e he
          induction e using Sym2.ind; rename_i x y
          simp only [mem_filter, mem_edgeFinset, mem_edgeSet, induce_adj, edgeSum_mk] at he
          simp only [Sym2.map_mk, mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk, Sym2.mem_iff]
          refine ⟨⟨he.1, by rw [(fS _).1, (fS _).1]; exact he.2⟩, ?_⟩
          rintro u (rfl | rfl)
          exacts [x.2, y.2]
        · intro e he
          induction e using Sym2.ind; rename_i x y
          simp only [mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk, Sym2.mem_iff] at he
          have ha : x ∉ R := he.2 x (Or.inl rfl)
          have hb : y ∉ R := he.2 y (Or.inr rfl)
          refine ⟨s((⟨x, ha⟩ : {x | x ∉ R}), ⟨y, hb⟩), ?_, rfl⟩
          simp only [mem_filter, mem_edgeFinset, mem_edgeSet, induce_adj, edgeSum_mk]
          refine ⟨he.1.1, ?_⟩
          rw [← (fS _).1, ← (fS _).1]; exact he.1.2
      · symm
        refine Finset.card_bij (fun r _ => s(v, r)) ?_ ?_ ?_
        · intro r hr
          rw [mem_filter] at hr
          simp only [mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk, Sym2.mem_iff]
          refine ⟨⟨(hR r hr.1).2, by rw [hr.2]; abel⟩, fun h => h r (Or.inr rfl) hr.1⟩
        · intro x _ y hy hab
          rcases Sym2.eq_iff.1 hab with h | h
          · exact h.2
          · exact absurd (h.1 ▸ (mem_filter.1 hy).1) hv
        · intro e he
          rw [mem_filter, mem_filter] at he
          obtain ⟨⟨hadj, hsum⟩, hnot⟩ := he
          push Not at hnot
          obtain ⟨r, hre, hrR⟩ := hnot
          obtain ⟨w, rfl⟩ := Sym2.mem_iff_exists.1 hre
          rw [mem_edgeFinset, mem_edgeSet] at hadj
          have hwv : w = v := by
            obtain ⟨z, _, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 (hR r hrR).1
            rw [huniq w hadj, huniq v (hR r hrR).2.symm]
          subst hwv
          refine ⟨r, mem_filter.2 ⟨hrR, ?_⟩, Sym2.eq_swap⟩
          rw [edgeSum_mk] at hsum
          rw [← hsum]; abel
    have := edges' a
    rw [edges, size, target_add_mul]
    omega

/-! ## Few nodes that are not leaves -/

theorem inner_le_of_leaves {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (R : Finset V) (v : V) (hR : ∀ x ∈ R, G.degree x = 1 ∧ G.Adj v x) [DecidableRel (G.induce {x | x ∉ R}).Adj] :
    (inner G).card ≤ (inner (G.induce {x | x ∉ R})).card + 1 := by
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


/-- `b` numbers mod `k`, as many `-a` as `a`, and no number often. -/
theorem symmetric_fill (k : ℕ) [NeZero k] (hk : 2 ≤ k) (b : ℕ) : ∃ β : ZMod k → ℕ,
    (∀ a, β (-a) = β a) ∧ ∑ a, β a = b ∧ β 0 ≤ 1 ∧
      ∀ a, a ≠ 0 → (k - 1) * β a ≤ 2 * (b / 2) + 2 * (k - 2) := by
  set c : ℕ → ZMod k := fun j => ((j % (k - 1) + 1 : ℕ) : ZMod k) with hc
  set m := b / 2 with hm
  set N : ZMod k → ℕ := fun a => ((range m).filter fun j => c j = a).card with hN
  have c0 : ∀ j, c j ≠ 0 := by
    intro j h
    have := Nat.mod_lt j (show 0 < k - 1 by omega)
    have h1 := congrArg ZMod.val h
    simp only [hc] at h1
    rw [ZMod.val_natCast_of_lt (by omega), ZMod.val_zero] at h1
    omega
  have N0 : N 0 = 0 := card_eq_zero.2 (filter_eq_empty_iff.2 fun j _ => c0 j)
  have Ns : ∑ a, N a = m := by
    rw [hN, ← card_eq_sum_card_fiberwise (by simp), card_range]
  have Nneg : ∑ a, N (-a) = m := by rw [← Ns]; exact Equiv.sum_comp (Equiv.neg (ZMod k)) N
  have bound : ∀ a, (k - 1) * N a ≤ m + (k - 2) := by
    intro a
    have sub : (range m).filter (fun j => c j = a)
        ⊆ (range ((m + (k - 2)) / (k - 1))).image fun q => (k - 1) * q + (a.val - 1) := by
      intro j hj
      rw [mem_filter, mem_range] at hj
      have r := Nat.mod_lt j (show 0 < k - 1 by omega)
      have h1 := congrArg ZMod.val hj.2
      simp only [hc] at h1
      rw [ZMod.val_natCast_of_lt (by omega)] at h1
      rw [mem_image]
      refine ⟨j / (k - 1), ?_, ?_⟩
      · rw [mem_range]
        have q1 := quot (m + (k - 2)) (k - 1) (by omega)
        have dm := Nat.div_add_mod j (k - 1)
        refine Nat.lt_of_mul_lt_mul_left (a := k - 1) ?_
        omega
      · have dm := Nat.div_add_mod j (k - 1)
        omega
    have := (card_le_card sub).trans card_image_le
    rw [card_range] at this
    exact (Nat.mul_le_mul_left _ this).trans (Nat.mul_div_le _ _)
  refine ⟨fun a => N a + N (-a) + if a = 0 then b % 2 else 0, fun a => ?_, ?_, ?_, fun a ha => ?_⟩
  · simp only [neg_neg, neg_eq_zero, add_comm (N (-a))]
  · rw [sum_add_distrib, sum_add_distrib, Ns, Nneg, sum_ite_eq', if_pos (mem_univ _)]
    omega
  · simp only [neg_zero, N0, if_pos]
    omega
  · simp only [if_neg ha, add_zero]
    have h1 := bound a
    have h2 := bound (-a)
    rw [Nat.mul_add]; omega

/-- **Few nodes that are not leaves.** -/
theorem graced_few_inner (k : ℕ) [NeZero k] (hk : 2 ≤ k) {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hG : G.IsTree) (large : 12 * k ≤ Fintype.card V)
    (hi : k * ((inner G).card + 1) ≤ Fintype.card V) : Graced (target k (Fintype.card V)) G := by
  classical
  set n := Fintype.card V with hn
  set i := (inner G).card with hii
  have n3 : 3 ≤ n := by omega
  obtain ⟨col, proper, T, TL, Ttop, half⟩ := exists_top G hG (leaves G)
  -- all top leaves, not only half of them
  set I := leaves G with hI
  set Bot := I.filter fun u => col u = false with hBot
  set Top := I.filter fun u => col u = true with hTop
  have deg : ∀ v, v ∈ I ∨ v ∈ inner G := fun v => by
    have := degree_pos_tree G hG (by omega) v
    simp only [hI, leaves, inner, mem_filter, mem_univ, true_and]
    omega
  have disj : ∀ v, v ∈ I → v ∉ inner G := fun v h h' => by
    have h1 := (mem_filter.1 h).2
    have h2 := (mem_filter.1 h').2
    omega
  have Ic : I.card + i = n := by
    have : I = univ \ inner G := by
      ext v
      rw [mem_sdiff]
      exact ⟨fun h => ⟨mem_univ _, disj v h⟩, fun h => (deg v).resolve_right h.2⟩
    rw [this, card_sdiff_of_subset (subset_univ _), card_univ]
    have := card_le_univ (inner G)
    omega
  have TB : Top.card + Bot.card = I.card := by
    have := card_filter_add_card_filter_not (s := I) (fun u => col u = true)
    have e : (I.filter fun u => ¬ col u = true) = Bot := filter_congr fun u _ => by simp
    rwa [e] at this
  have Tsub : T ⊆ Top := fun u hu => mem_filter.2 ⟨TL hu, Ttop u hu⟩
  have Bhalf : 2 * Bot.card ≤ I.card := by
    have := card_le_card Tsub
    omega
  set b := Bot.card with hb
  obtain ⟨β, βneg, βsum, β0, βbound⟩ := symmetric_fill k hk b
  set Ns : ZMod k → ℕ := target k n with hNs
  have floor : ∀ a, n < k * Ns a + k := fun a => by
    have h1 := (target_bounds k n a).1
    have q := quot n k (by omega)
    have := Nat.mul_le_mul_left k h1
    change k * (n / k) ≤ k * Ns a at this
    omega
  have room : ∀ a, β a + (if a = 0 then i else 0) ≤ Ns a := by
    intro a
    by_cases ha : a = 0
    · rw [if_pos ha]
      have : i + 1 ≤ Ns a := by
        have h1 := floor a
        have : k * (i + 1) < k * (Ns a + 1) := by rw [Nat.mul_add k (Ns a), mul_one]; omega
        have := Nat.lt_of_mul_lt_mul_left this
        omega
      rw [ha] at this ⊢
      omega
    · rw [if_neg ha, add_zero]
      have h1 := βbound a ha
      rcases Nat.lt_or_ge k 3 with k2 | k3
      · have k2' : k = 2 := by omega
        have h2 : b ≤ n / k := by
          rw [Nat.le_div_iff_mul_le (by omega)]
          have : b * k = 2 * b := by rw [k2']; ring
          omega
        have h3 := (target_bounds k n a).1
        have e1 : (k - 1) * β a = β a := by rw [k2']; simp
        have e2 : 2 * (k - 2) = 0 := by omega
        change n / k ≤ Ns a at h3
        omega
      · by_contra hcon
        obtain ⟨c, rfl⟩ : ∃ c, k = c + 3 := ⟨k - 3, by omega⟩
        have e1 : c + 3 - 1 = c + 2 := by omega
        have e2 : c + 3 - 2 = c + 1 := by omega
        rw [e1, e2] at h1
        have h2 : (c + 2) * (Ns a + 1) ≤ 2 * (b / 2) + 2 * (c + 1) :=
          (Nat.mul_le_mul_left _ (by omega)).trans h1
        have h3 : n + 1 ≤ (c + 3) * (Ns a + 1) := by rw [Nat.mul_add (c + 3) (Ns a), mul_one]; exact floor a
        have h4 := Nat.mul_le_mul_left (c + 3) h2
        have h5 := Nat.mul_le_mul_left (c + 2) h3
        have h6 : (c + 3) * ((c + 2) * (Ns a + 1)) = (c + 2) * ((c + 3) * (Ns a + 1)) := by ring
        have h7 : 4 * (2 * (b / 2)) ≤ 2 * n := by omega
        have h8 : (c + 2) * (n + 1) ≤ (c + 3) * (2 * (b / 2) + 2 * (c + 1)) := by omega
        have h9 := Nat.mul_le_mul_left 4 h8
        have h10 : 4 * ((c + 3) * (2 * (b / 2) + 2 * (c + 1)))
            = (c + 3) * (4 * (2 * (b / 2))) + 8 * ((c + 3) * (c + 1)) := by ring
        have h11 := Nat.mul_le_mul_left (c + 3) h7
        have h12 := Nat.mul_le_mul_left (2 * c + 2) large
        have h13 : 4 * ((c + 2) * (n + 1)) = (2 * c + 2) * n + (c + 3) * (2 * n) + 4 * (c + 2) := by ring
        have h14 : 8 * ((c + 3) * (c + 1)) ≤ (2 * c + 2) * (12 * (c + 3)) := by
          have : (2 * c + 2) * (12 * (c + 3)) = 8 * ((c + 3) * (c + 1)) + 16 * ((c + 3) * (c + 1)) := by ring
          omega
        omega
  set γ : ZMod k → ℕ := fun a => Ns a - β a - (if a = 0 then i else 0) with hγ
  have γeq : ∀ a, γ a + β a + (if a = 0 then i else 0) = Ns a := fun a => by
    have := room a
    simp only [hγ]; omega
  have γsum : ∑ a, γ a = Top.card := by
    have h : ∑ a, γ a + ∑ a, β a + ∑ a : ZMod k, (if a = 0 then i else 0) = n := by
      rw [← sum_add_distrib, ← sum_add_distrib, sum_congr rfl fun a _ => γeq a]
      exact target_sum k n
    rw [βsum, sum_ite_eq', if_pos (mem_univ _)] at h
    omega
  obtain ⟨fB, hfB⟩ := exists_fibres (A := ZMod k) (P := Bot) β (by rw [Fintype.card_coe, βsum])
  obtain ⟨fT, hfT⟩ := exists_fibres (A := ZMod k) (P := Top) γ (by rw [Fintype.card_coe, γsum])
  -- the numbers, written as `h`
  set f : V → ZMod k := fun v => if ht : v ∈ Top then fT ⟨v, ht⟩ else
    if hb' : v ∈ Bot then -(fB ⟨v, hb'⟩) else 0 with hf
  have notboth : ∀ v ∈ Bot, v ∉ Top := fun v h h' => by
    have h1 := (mem_filter.1 h).2
    rw [(mem_filter.1 h').2] at h1
    exact Bool.noConfusion h1
  have fTop : ∀ u : Top, f u = fT u := fun u => by simp [hf, u.2]
  have fBot : ∀ u : Bot, f u = -(fB u) := fun u => by simp [hf, u.2, notboth _ u.2]
  have fin : ∀ v ∈ inner G, f v = 0 := fun v hv => by
    have h1 : v ∉ Top := fun h => disj v (mem_filter.1 h).1 hv
    have h2 : v ∉ Bot := fun h => disj v (mem_filter.1 h).1 hv
    simp [hf, h1, h2]
  have cT : ∀ a, (Top.filter fun v => f v = a).card = γ a := fun a => by
    rw [← hfT a]
    symm
    refine card_bij (fun u _ => u.1) (fun u hu => ?_) (fun _ _ _ _ h => Subtype.ext h) (fun v hv => ?_)
    · rw [mem_filter] at hu ⊢
      exact ⟨u.2, (fTop u).trans hu.2⟩
    · rw [mem_filter] at hv
      exact ⟨⟨v, hv.1⟩, mem_filter.2 ⟨mem_univ _, (fTop ⟨v, hv.1⟩).symm.trans hv.2⟩, rfl⟩
  have cB : ∀ a, (Bot.filter fun v => f v = a).card = β a := fun a => by
    rw [← βneg a, ← hfB (-a)]
    symm
    refine card_bij (fun u _ => u.1) (fun u hu => ?_) (fun _ _ _ _ h => Subtype.ext h) (fun v hv => ?_)
    · rw [mem_filter] at hu ⊢
      exact ⟨u.2, by rw [fBot u, hu.2, neg_neg]⟩
    · rw [mem_filter] at hv
      refine ⟨⟨v, hv.1⟩, mem_filter.2 ⟨mem_univ _, ?_⟩, rfl⟩
      exact (neg_neg _).symm.trans (congrArg Neg.neg ((fBot ⟨v, hv.1⟩).symm.trans hv.2))
  have splitI : ∀ (p : V → Prop) [DecidablePred p], (I.filter p).card = (Top.filter p).card + (Bot.filter p).card := by
    intro p _
    have := card_filter_add_card_filter_not (s := I.filter p) (fun u => col u = true)
    have e1 : ((I.filter p).filter fun u => col u = true) = Top.filter p := by
      rw [filter_comm]
    have e2 : ((I.filter p).filter fun u => ¬ col u = true) = Bot.filter p := by
      rw [hBot, filter_comm]
      exact filter_congr fun u _ => by simp
    rw [← this, e1, e2]
  refine ⟨col, f, proper, fun a => ?_, fun a => ?_⟩
  · have nT : (Top.filter fun v => tw col v (f v) = a).card = γ a := by
      rw [← cT a]
      refine congrArg card (filter_congr fun v hv => ?_)
      have : tw col v (f v) = f v := by simp [tw, (mem_filter.1 hv).2]
      rw [this]
    have nB : (Bot.filter fun v => tw col v (f v) = a).card = β a := by
      rw [← βneg a, ← cB (-a)]
      refine congrArg card (filter_congr fun v hv => ?_)
      have : tw col v (f v) = -(f v) := by simp [tw, (mem_filter.1 hv).2]
      rw [this, neg_eq_iff_eq_neg]
    have nI : ((inner G).filter fun v => tw col v (f v) = a).card = if a = 0 then i else 0 := by
      have : ∀ v ∈ inner G, tw col v (f v) = 0 := fun v hv => by rw [fin v hv, map_zero]
      split
      · next h =>
        rw [filter_true_of_mem fun v hv => (this v hv).trans h.symm]
      · next h =>
        rw [filter_false_of_mem fun v hv e => h (e.symm.trans (this v hv)), card_empty]
    have un : univ = I ∪ inner G := by
      ext v
      simp only [mem_univ, mem_union, true_iff]
      exact deg v
    rw [un, filter_union, card_union_of_disjoint (disjoint_filter_filter (Finset.disjoint_left.2 fun v h => disj v h)),
      splitI, nT, nB, nI]
    exact γeq a
  · have nbr : ∀ u, ∃ v, u ∈ I → ∀ w, G.Adj u w ↔ w = v := by
      intro u
      by_cases hu : u ∈ I
      · obtain ⟨v, hv, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 (mem_filter.1 hu).2
        exact ⟨v, fun _ w => ⟨fun h => huniq w h, fun h => h ▸ hv⟩⟩
      · exact ⟨u, fun h => absurd h hu⟩
    choose par hpar using nbr
    have adj : ∀ u ∈ I, G.Adj u (par u) := fun u hu => (hpar u hu _).2 rfl
    have parI : ∀ u ∈ I, par u ∉ I := fun u hu h =>
      two_leaves G hG n3 (adj u hu) (mem_filter.1 hu).2 (mem_filter.1 h).2
    have spl : ∀ (p : Sym2 V → Prop) [DecidablePred p], (G.edgeFinset.filter p).card
        = ((away G I).filter p).card + (I.filter fun u => p s(u, par u)).card := by
      intro p _
      have h := edges_split (h := 1) G I (fun _ => par) (fun u hu _ => adj u hu)
        (fun u hu w h => ⟨0, ((hpar u hu w).1 h).symm⟩) (fun u _ a b _ => Subsingleton.elim a b)
        (fun u hu _ => parI u hu) p
      simpa only [univ_unique, sum_const, card_singleton, one_smul] using h
    have away0 : ∀ e ∈ away G I, edgeSum f e = 0 := by
      intro e he
      induction e using Sym2.ind with
      | _ x y =>
        rw [away, mem_filter] at he
        rw [edgeSum_mk, fin x ((deg x).resolve_left (he.2 x (Sym2.mem_mk_left _ _))),
          fin y ((deg y).resolve_left (he.2 y (Sym2.mem_mk_right _ _))), add_zero]
    have awayc : (away G I).card + I.card + 1 = n := by
      have h := spl (fun _ => True)
      simp only [filter_true] at h
      have := hG.card_edgeFinset
      omega
    have leafv : (I.filter fun u => edgeSum f s(u, par u) = a) = I.filter fun u => f u = a :=
      filter_congr fun u hu => by
        rw [edgeSum_mk, fin _ ((deg _).resolve_left (parI u hu)), add_zero]
    have innerc : ((away G I).filter fun e => edgeSum f e = a).card = if a = 0 then (away G I).card else 0 := by
      split
      · next h => rw [filter_true_of_mem fun e he => (away0 e he).trans h.symm]
      · next h => rw [filter_false_of_mem fun e he x => h (x.symm.trans (away0 e he)), card_empty]
    rw [spl, leafv, innerc, splitI, cT, cB]
    have := γeq a
    split
    · next h => rw [if_pos h] at this; omega
    · next h => rw [if_neg h] at this; omega

/-! ## All large trees -/

theorem graced_few_inner_of_small (k : ℕ) [NeZero k] (K : ℕ)
    (S : ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      (∀ v, leavesAt G v < 2 * k) → K ≤ Fintype.card V → Graced (target k (Fintype.card V)) G) (m : ℕ) :
    ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      Fintype.card V - 1 = m → ¬ Graced (target k (Fintype.card V)) G →
      2 * k * (inner G).card ≤ 2 * k * (K + 1) + m := by
  have hk0 : 0 < k := Nat.pos_of_ne_zero (NeZero.ne k)
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro V _ _ G _ hG hm bad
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
      have bad' : ¬ Graced (target k (Fintype.card {x | x ∉ R})) (G.induce {x | x ∉ R}) :=
        fun h => bad (graced_add_leaves k G R v hvR 2 hRc hR h)
      have rm : k * 2 ≤ m := by
        have h1 : leavesAt G v ≤ G.degree v := by
          rw [← card_neighborFinset_eq_degree]; exact card_filter_le _ _
        have := G.degree_lt_card_verts v
        omega
      have step := ih (m - k * 2) (by omega) _ (G.induce {x | x ∉ R}) tree' (by omega) bad'
      have inner_le := inner_le_of_leaves G R v hR
      have e : 2 * k * (inner G).card ≤ 2 * k * (inner (G.induce {x | x ∉ R})).card + 2 * k := by
        refine (Nat.mul_le_mul_left _ inner_le).trans (le_of_eq ?_)
        rw [Nat.mul_add, mul_one]
      omega

/-- **Every large tree is `k`-graced.** -/
theorem all_large_trees_graced (k : ℕ) [NeZero k] :
    ∃ N, ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      N ≤ Fintype.card V → Graced (target k (Fintype.card V)) G := by
  rcases Nat.lt_or_ge k 2 with k1 | k2
  · have k1' : k = 1 := by have := NeZero.ne k; omega
    subst k1'
    refine ⟨1, fun V _ _ G _ hG large => ?_⟩
    obtain ⟨col, proper, -⟩ := exists_top G hG ∅
    have all : ∀ a b : ZMod 1, a = b := fun a b => Subsingleton.elim (α := Fin 1) a b
    have tg : target 1 (Fintype.card V) 0 = Fintype.card V := by
      unfold target
      rw [filter_true_of_mem fun i _ => all _ _, card_range]
    refine ⟨col, 0, proper, fun a => ?_, fun a => ?_⟩
    · rw [all a 0, filter_true_of_mem fun v _ => all _ _, tg, card_univ]
    · rw [all a 0, filter_true_of_mem fun v _ => all _ _, tg, if_pos rfl, hG.card_edgeFinset]
  · obtain ⟨K, S⟩ := graced_small k
    refine ⟨2 * k * (K + 2) + 12 * k, fun V _ _ G _ hG large => ?_⟩
    by_contra bad
    have h := graced_few_inner_of_small k K S _ V G hG rfl bad
    apply bad
    refine graced_few_inner k k2 G hG (by omega) ?_
    set i := (inner G).card
    set n := Fintype.card V
    have e1 : 2 * k * (K + 2) = 2 * k * (K + 1) + 2 * k := by ring
    have e2 : 2 * (k * (i + 1)) = 2 * k * i + 2 * k := by ring
    omega

/-! ## In the words of the statement page -/

theorem range_succ_count (k : ℕ) [NeZero k] (n : ℕ) (hn : 0 < n) (a : ZMod k) :
    ((range (n - 1)).filter fun i : ℕ => ((i + 1 : ℕ) : ZMod k) = a).card + (if a = 0 then 1 else 0)
      = target k n a := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [Nat.add_sub_cancel]
  unfold target
  rw [card_filter, card_filter, sum_range_succ', Nat.cast_zero]
  congr 1
  exact if_congr eq_comm rfl rfl

/-- `k`-gracious, word for word the definition of `Statements.lean`. -/
def IsGracious (k : ℕ) {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  ∃ (c : V → Bool) (f : V → ZMod k), (∀ a b, G.Adj a b → c a ≠ c b) ∧
    univ.val.map f = (Multiset.range (Fintype.card V)).map (fun i : ℕ => (i : ZMod k)) ∧
    ((univ ×ˢ univ).filter fun p : V × V => G.Adj p.1 p.2 ∧ c p.1 = true).val.map (fun p => f p.1 - f p.2)
      = (Multiset.range (Fintype.card V - 1)).map (fun i : ℕ => ((i + 1 : ℕ) : ZMod k))

theorem count_range_map {B : Type} [DecidableEq B] (n : ℕ) (g : ℕ → B) (b : B) :
    ((Multiset.range n).map g).count b = ((range n).filter fun i => g i = b).card := by
  rw [Multiset.count_map, card_def, filter_val, range_val]
  exact congrArg _ (Multiset.filter_congr fun _ _ => eq_comm)

theorem isGracious_of_graced (k : ℕ) [NeZero k] {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hn : 0 < Fintype.card V) (h : Graced (target k (Fintype.card V)) G) : IsGracious k G := by
  obtain ⟨col, h, proper, nodes, edges⟩ := h
  set f : V → ZMod k := fun v => tw col v (h v) with hf
  refine ⟨col, f, proper, ?_, ?_⟩
  · refine Multiset.ext' fun a => ?_
    rw [count_range_map, Multiset.count_map]
    change _ = target k (Fintype.card V) a
    rw [← nodes a, card_def, filter_val]
    exact congrArg _ (Multiset.filter_congr fun _ _ => eq_comm)
  · refine Multiset.ext' fun a => ?_
    rw [count_range_map, Multiset.count_map]
    refine Nat.add_right_cancel (m := if a = 0 then 1 else 0) ?_
    rw [range_succ_count k _ hn a, ← edges a, ← filter_val, ← card_def, filter_filter]
    congr 1
    have val : ∀ u v : V, G.Adj u v → col u = true → f u - f v = h u + h v := by
      intro u v uv cu
      have cv : col v = false := by
        have := proper u v uv
        rw [cu] at this
        revert this; cases col v <;> simp
      simp [hf, tw, cu, cv]
    refine card_bij (fun p _ => s(p.1, p.2)) (fun p hp => ?_) (fun p hp q hq e => ?_) (fun e he => ?_)
    · obtain ⟨-, ⟨adj, cu⟩, hv⟩ := mem_filter.1 hp
      rw [mem_filter, mem_edgeFinset, mem_edgeSet, edgeSum_mk, ← val _ _ adj cu]
      exact ⟨adj, hv.symm⟩
    · obtain ⟨-, ⟨adj, cu⟩, -⟩ := mem_filter.1 hp
      obtain ⟨-, ⟨adj', cu'⟩, -⟩ := mem_filter.1 hq
      rcases Sym2.eq_iff.1 e with ⟨e1, e2⟩ | ⟨e1, e2⟩
      · exact Prod.ext e1 e2
      · have := proper _ _ adj
        rw [cu, e2, cu'] at this
        exact absurd rfl this
    · rw [mem_filter, mem_edgeFinset] at he
      induction e using Sym2.ind with
      | _ x y =>
        rw [mem_edgeSet, edgeSum_mk] at he
        obtain ⟨xy, hs⟩ := he
        by_cases cx : col x = true
        · refine ⟨(x, y), mem_filter.2 ⟨mem_product.2 ⟨mem_univ _, mem_univ _⟩, ⟨xy, cx⟩, ?_⟩, rfl⟩
          change a = f x - f y
          rw [val x y xy cx, hs]
        · have cy : col y = true := by
            have := proper x y xy
            revert this cx; cases col x <;> cases col y <;> simp
          refine ⟨(y, x), mem_filter.2 ⟨mem_product.2 ⟨mem_univ _, mem_univ _⟩, ⟨xy.symm, cy⟩, ?_⟩, Sym2.eq_swap⟩
          change a = f y - f x
          rw [val y x xy.symm cy, add_comm, hs]

/-- **For every `k`, every large tree is `k`-gracious** (Grannell, Griggs and Holroyd's question). -/
theorem all_large_trees_gracious (k : ℕ) (hk : 1 ≤ k) :
    ∃ N, ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      N ≤ Fintype.card V → IsGracious k G := by
  have : NeZero k := ⟨by omega⟩
  obtain ⟨N, h⟩ := all_large_trees_graced k
  refine ⟨N + 1, fun V _ _ G _ hG large => ?_⟩
  exact isGracious_of_graced k G (by omega) (h V G hG (by omega))

end Cordial
