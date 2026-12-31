import Mathlib
import SmallPower.Arrange

/-!
# Every tree has an arrangement with fewer than `D` layers and sets of at most `2k+1` nodes, when `n ≤ k^D`

The end of section 2 of `small_power_B_31dec.md`.
-/

open SimpleGraph Finset

namespace SmallPower

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- A tree hung from a root, with the edges named by their lower nodes. -/
theorem exists_rooted (hG : G.IsTree) : ∃ R : Rooted V, (∀ v, v ≠ R.r → G.Adj v (R.par v)) ∧
    G.edgeFinset = (univ.filter fun v => v ≠ R.r).image (fun v => Sym2.mk v (R.par v)) ∧
    Set.InjOn (fun v => Sym2.mk v (R.par v)) {v | v ≠ R.r} := by
  classical
  obtain ⟨r⟩ := hG.connected.nonempty
  set d : V → ℕ := fun v => G.dist r v with hd
  have dr : d r = 0 := by simp [hd]
  have up : ∀ v, ∃ w, (v = r → w = r) ∧ (v ≠ r → G.Adj v w ∧ d w + 1 = d v) := by
    intro v
    by_cases hv : v = r
    · exact ⟨r, fun _ => rfl, fun h => absurd hv h⟩
    obtain ⟨p, hp⟩ := (hG.connected.preconnected v r).exists_walk_length_eq_dist
    cases p with
    | nil => exact absurd rfl hv
    | @cons _ w _ h q =>
      refine ⟨w, fun h' => absurd h' hv, fun _ => ⟨h, ?_⟩⟩
      have h1 : G.dist w r ≤ q.length := dist_le q
      have h2 : d v ≤ d w + 1 := by
        have t := hG.connected.dist_triangle (u := r) (v := w) (w := v)
        rwa [dist_eq_one_iff_adj.2 h.symm] at t
      have h3 : d w = G.dist w r := dist_comm
      have h4 : d v = q.length + 1 := by
        rw [hd]; simp only; rw [dist_comm, ← hp, Walk.length_cons]
      omega
  choose par parr dpar using up
  let R : Rooted V := ⟨r, par, d, parr r rfl, dr, fun v hv => (dpar v hv).2⟩
  have adj : ∀ v, v ≠ r → G.Adj v (par v) := fun v hv => (dpar v hv).1
  have inj : Set.InjOn (fun v => Sym2.mk v (par v)) {v | v ≠ r} := by
    intro a ha b hb e
    rcases Sym2.eq_iff.1 e with h | ⟨h1, h2⟩
    · exact h.1
    have x := (dpar a ha).2
    have y := (dpar b hb).2
    rw [h2] at x
    rw [← h1] at y
    omega
  refine ⟨R, adj, ?_, inj⟩
  change G.edgeFinset = (univ.filter fun v => v ≠ r).image (fun v => Sym2.mk v (par v))
  symm
  refine eq_of_subset_of_card_le (fun e he => ?_) ?_
  · obtain ⟨v, hv, rfl⟩ := mem_image.1 he
    rw [mem_edgeFinset]
    exact adj v (mem_filter.1 hv).2
  · have ci : (image (fun v => Sym2.mk v (par v)) (univ.filter fun v => v ≠ r)).card =
        (univ.filter fun v => v ≠ r).card :=
      card_image_of_injOn (fun a ha b hb e => inj (mem_filter.1 ha).2 (mem_filter.1 hb).2 e)
    rw [ci, filter_ne' univ r, card_erase_of_mem (mem_univ r), card_univ]
    have := hG.card_edgeFinset
    omega

/-- **The arrangement of a tree.** -/
theorem exists_arrangement (hG : G.IsTree) (D k : ℕ) (k2 : 2 ≤ k) (hk : Fintype.card V ≤ k ^ D) :
    ∃ (ι : Type) (_ : Fintype ι) (_ : DecidableEq ι) (A : Arrangement V ι),
      A.edges = G.edgeFinset ∧ A.kept = G.edgeFinset.filter (fun d => d.map A.set ≠ Sym2.mk A.top A.top) ∧
      A.Good ∧ (∀ w, w ≠ A.top → A.ht w < D) ∧ (∀ w, A.s w ≤ 2 * k + 1) := by
  classical
  obtain ⟨R, adj, edges, inj⟩ := exists_rooted G hG
  have all : R.IsPart univ R.r :=
    ⟨mem_univ _, fun u _ ne => ⟨ne, mem_univ _⟩, fun h => absurd rfl h⟩
  have small : (univ : Finset V).card < k ^ (D + 1) := by
    rw [card_univ]
    exact lt_of_le_of_lt hk (Nat.pow_lt_pow_right (by omega) (by omega))
  obtain ⟨S, σ, π, ht, dec⟩ := R.decompose k k2 (D + 1) univ R.r all small ∅ (empty_subset _) (by simp)
  set I : Finset (Finset V) := univ.image σ with hI
  have σI : ∀ v, σ v ∈ I := fun v => mem_image_of_mem _ (mem_univ v)
  have mem_σ : ∀ (w : I) (u : V), σ u = w.1 ↔ u ∈ w.1 := by
    intro w u
    obtain ⟨v, -, e⟩ := mem_image.1 w.2
    constructor
    · intro h
      exact h ▸ (dec.self u (mem_univ u)).1
    · intro h
      rw [← e] at h ⊢
      exact dec.same v (mem_univ v) u h
  have SI : S ∈ I := by
    obtain ⟨s, hs⟩ := dec.S_ne
    exact dec.S_set s hs ▸ σI s
  set top : I := ⟨S, SI⟩ with htop
  have rep : ∀ w : I, ∃ u, σ u = w.1 := fun w => by
    obtain ⟨u, -, e⟩ := mem_image.1 w.2; exact ⟨u, e⟩
  have neS : ∀ w : I, w ≠ top → w.1 ≠ S := fun w h e => h (Subtype.ext e)
  have πI : ∀ w : I, w ≠ top → π w.1 ∈ I := by
    intro w hw
    obtain ⟨u, e⟩ := rep w
    obtain ⟨⟨v, -, ev⟩, -⟩ := dec.par u (mem_univ u) (e ▸ neS w hw)
    rw [← e, ev]; exact σI v
  set par : I → I := fun w => if h : w = top then top else ⟨π w.1, πI w h⟩ with hpar
  have parv : ∀ w : I, w ≠ top → (par w).1 = π w.1 := fun w h => by simp only [hpar, dif_neg h]
  have htlt : ∀ w : I, w ≠ top → ht w.1 < ht (par w).1 := by
    intro w hw
    obtain ⟨u, e⟩ := rep w
    have := (dec.par u (mem_univ u) (e ▸ neS w hw)).2
    rwa [e, ← parv w hw] at this
  have htD : ∀ w : I, w ≠ top → ht w.1 < D := by
    intro w hw
    by_contra big
    obtain ⟨x, hx, mx⟩ := exists_max_image (univ.filter fun x : I => x ≠ top) (fun x => ht x.1)
      ⟨w, mem_filter.2 ⟨mem_univ _, hw⟩⟩
    have xt := (mem_filter.1 hx).2
    have h1 := mx w (mem_filter.2 ⟨mem_univ _, hw⟩)
    have h2 := htlt x xt
    have hS := dec.htS
    by_cases c : par x = top
    · rw [c] at h2
      change ht x.1 < ht S at h2
      omega
    · have := mx (par x) (mem_filter.2 ⟨mem_univ _, c⟩)
      omega
  obtain ⟨col⟩ := hG.isAcyclic.colorable_two
  set colb : V → Bool := fun v => decide (col v = 1) with hcolb
  have proper : ∀ x y, s(x, y) ∈ G.edgeFinset → colb x ≠ colb y := by
    intro x y h
    have ne := col.valid (mem_edgeFinset.1 h)
    have two : ∀ a b : Fin 2, a ≠ b → decide (a = 1) ≠ decide (b = 1) := by decide
    exact two _ _ ne
  set set_ : V → I := fun v => ⟨σ v, σI v⟩ with hset
  set kept := G.edgeFinset.filter (fun d => d.map set_ ≠ Sym2.mk top top) with hkept
  have near : ∀ d ∈ kept, ∃ w, w ≠ top ∧ (d.map set_ = s(w, w) ∨ d.map set_ = s(w, par w)) := by
    intro d hd
    rw [hkept, mem_filter, edges, mem_image] at hd
    obtain ⟨⟨u, hu, rfl⟩, nt⟩ := hd
    have ur := (mem_filter.1 hu).2
    rw [Sym2.map_mk] at nt ⊢
    rcases dec.near u (mem_univ u) ur with x | ⟨x1, x2⟩ | ⟨x1, x2⟩
    · have e : set_ (R.par u) = set_ u := Subtype.ext x.symm
      rw [e] at nt ⊢
      exact ⟨set_ u, fun h => nt (by rw [h]), Or.inl rfl⟩
    · have ne : set_ u ≠ top := fun h => x1 (congrArg Subtype.val h)
      have e : par (set_ u) = set_ (R.par u) := Subtype.ext ((parv _ ne).trans x2)
      exact ⟨set_ u, ne, Or.inr (by rw [e])⟩
    · have ne : set_ (R.par u) ≠ top := fun h => x1 (congrArg Subtype.val h)
      have e : par (set_ (R.par u)) = set_ u := Subtype.ext ((parv _ ne).trans x2)
      exact ⟨set_ (R.par u), ne, Or.inr (by rw [e, Sym2.eq_swap])⟩
  let A : Arrangement V I :=
    { set := set_
      top := top
      par := par
      ht := fun w => ht w.1
      col := colb
      edges := G.edgeFinset
      kept := kept
      nonempty := fun w => by
        obtain ⟨u, e⟩ := rep w
        exact ⟨u, Subtype.ext e⟩
      card_edges := hG.card_edgeFinset
      proper := proper
      kept_sub := filter_subset _ _
      ht_lt := htlt
      near := near }
  have set_eq : ∀ (w : I) u, set_ u = w ↔ u ∈ w.1 := fun w u => by
    rw [← mem_σ]; exact Subtype.ext_iff
  -- counting edges by their lower nodes
  have count : ∀ z : Sym2 I, z ≠ Sym2.mk top top → (kept.filter fun d => d.map set_ = z).card =
      (univ.filter fun u => u ≠ R.r ∧ s(set_ u, set_ (R.par u)) = z).card := by
    intro z hz
    have : (kept.filter fun d => d.map set_ = z) =
        (univ.filter fun u => u ≠ R.r ∧ s(set_ u, set_ (R.par u)) = z).image fun u => Sym2.mk u (R.par u) := by
      ext d
      rw [mem_filter, hkept, mem_filter, edges, mem_image, mem_image]
      constructor
      · rintro ⟨⟨⟨u, hu, rfl⟩, -⟩, e⟩
        exact ⟨u, mem_filter.2 ⟨mem_univ _, (mem_filter.1 hu).2, e⟩, rfl⟩
      · rintro ⟨u, hu, rfl⟩
        obtain ⟨-, ur, e⟩ := mem_filter.1 hu
        refine ⟨⟨⟨u, mem_filter.2 ⟨mem_univ _, ur⟩, rfl⟩, ?_⟩, e⟩
        rw [Sym2.map_mk, e]; exact hz
    rw [this, card_image_of_injOn]
    intro a ha b hb e
    exact inj (mem_filter.1 ha).2.1 (mem_filter.1 hb).2.1 e
  have eA : ∀ w : I, w ≠ top → A.e w = (R.within univ R.r w.1).card := by
    intro w hw
    have hz : s(w, w) ≠ s(top, top) := fun h => by
      rcases Sym2.eq_iff.1 h with h | h <;> exact hw h.1
    refine (count _ hz).trans (congrArg card ?_)
    ext u
    simp only [Rooted.within, mem_filter, mem_univ, true_and]
    refine and_congr_right fun _ => ?_
    rw [← set_eq w u, ← set_eq w (R.par u), Sym2.eq_iff]
    tauto
  have cA : ∀ w : I, w ≠ top → A.c w = (R.between univ R.r w.1 (π w.1)).card := by
    intro w hw
    have pne : par w ≠ w := fun h => by
      have := htlt w hw
      rw [h] at this
      omega
    have hz : s(w, par w) ≠ s(top, top) := fun h => by
      rcases Sym2.eq_iff.1 h with h | h <;> exact hw h.1
    refine (count _ hz).trans (congrArg card ?_)
    ext u
    simp only [Rooted.between, mem_filter, mem_univ, true_and]
    refine and_congr_right fun _ => ?_
    rw [← parv w hw, ← set_eq w u, ← set_eq w (R.par u), ← set_eq (par w) u, ← set_eq (par w) (R.par u),
      Sym2.eq_iff]
  have kids : ∀ v : I, ∑ w ∈ A.children v, (A.c w - 1) =
      ∑ w ∈ (univ.image σ).filter (fun w => w ≠ S ∧ π w = v.1), ((R.between univ R.r w (π w)).card - 1) := by
    intro v
    refine sum_bij (fun w _ => w.1) (fun w hw => ?_) (fun a _ b _ e => Subtype.ext e) (fun w hw => ?_)
      (fun w hw => ?_)
    · obtain ⟨-, wt, pw⟩ := mem_filter.1 hw
      change w ≠ top at wt
      change par w = v at pw
      exact mem_filter.2 ⟨w.2, neS w wt, (parv w wt).symm.trans (congrArg Subtype.val pw)⟩
    · obtain ⟨wI, wS, pw⟩ := mem_filter.1 hw
      have wt : (⟨w, wI⟩ : I) ≠ top := fun h => wS (congrArg Subtype.val h)
      exact ⟨⟨w, wI⟩, mem_filter.2 ⟨mem_univ _, wt, Subtype.ext ((parv _ wt).trans pw)⟩, rfl⟩
    · obtain ⟨-, wt, -⟩ := mem_filter.1 hw
      change w ≠ top at wt
      rw [cA w wt]
  have sA : ∀ w : I, A.s w = w.1.card := by
    intro w
    refine congrArg card ?_
    ext u
    rw [mem_filter]
    exact (and_iff_right (mem_univ u)).trans (set_eq w u)
  have good : A.Good := by
    refine ⟨fun w hw => ?_, fun v hv => ?_, ?_⟩
    · change w ≠ top at hw
      obtain ⟨u, e⟩ := rep w
      have := dec.c12 u (mem_univ u) (e ▸ neS w hw)
      rw [e, ← cA w hw] at this
      omega
    · change v ≠ top at hv
      obtain ⟨u, e⟩ := rep v
      have := dec.ident u (mem_univ u) (e ▸ neS v hv)
      rw [e] at this
      rw [kids v, eA v hv, sA v]
      exact this
    · change ∑ w ∈ A.children top, (A.c w - 1) ≤ A.s top
      rw [kids top, sA top]
      have := dec.topid
      change _ ≤ S.card
      change ∑ w ∈ (univ.image σ).filter (fun w => w ≠ S ∧ π w = S), ((R.between univ R.r w (π w)).card - 1)
        ≤ S.card
      omega
  refine ⟨I, inferInstance, inferInstance, A, rfl, rfl, good, htD, fun w => ?_⟩
  rw [sA]
  obtain ⟨u, e⟩ := rep w
  exact e ▸ (dec.self u (mem_univ u)).2.2

end SmallPower
