import Mathlib
import Nearly.Order

/-!
# A depth-first order with the largest branch last, and the theorem

Every cut of this order has at most `(D - 2)·log₂ n + D - 1` edges.  The order is: compare the paths from the root,
node by node, by (size of the branch, name).
-/

open SimpleGraph Finset

namespace Nearly

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- Lists: what is between a list and a one-step extension of it starts with that list. -/
theorem prefix_of_between {α : Type} [LinearOrder α] (l m : List α) (x : α) (h1 : l ≤ m) (h2 : m < l ++ [x]) :
    l <+: m := by
  induction l generalizing m with
  | nil => exact List.nil_prefix
  | cons a l ih =>
    cases m with
    | nil => exact absurd h1 (not_le.2 (List.nil_lt_cons a l))
    | cons b m =>
      rw [List.cons_append, List.cons_lt_cons_iff] at h2
      rcases h2 with h2 | ⟨rfl, h2⟩
      · exact absurd (List.cons_lt_cons_iff.2 (Or.inl h2)) (not_lt.2 h1)
      · have h1' : l ≤ m := not_lt.1 fun h => not_lt.2 h1 (List.cons_lt_cons_iff.2 (Or.inr ⟨rfl, h⟩))
        exact List.cons_prefix_cons.2 ⟨rfl, ih m h1' h2⟩

theorem le_of_start {α : Type} [LinearOrder α] {l m : List α} (h : l <+: m) : l ≤ m := by
  obtain ⟨t, rfl⟩ := h
  refine not_lt.1 ?_
  induction l with
  | nil => exact List.not_lt_nil _
  | cons a l ih =>
    rw [List.cons_append, List.cons_lt_cons_iff]
    rintro (h | ⟨-, h⟩)
    exacts [lt_irrefl _ h, ih h]

theorem lt_of_branch {α : Type} [LinearOrder α] (l rest : List α) (x y : α) (h : x < y) :
    l ++ [x] < l ++ y :: rest := by
  induction l with
  | nil => exact List.cons_lt_cons_iff.2 (Or.inl h)
  | cons a l ih => exact List.cons_lt_cons_iff.2 (Or.inr ⟨rfl, ih⟩)

/-- **The order.**  A tree with all degrees at most `D` has a growing order whose cuts have at most
`(D - 2)·log₂ n + D - 1` edges. -/
theorem good_order {n : ℕ} (hn : Fintype.card V = n) (n2 : 2 ≤ n) (hG : G.IsTree) (D : ℕ) (hD : 3 ≤ D)
    (deg : ∀ v, G.degree v ≤ D) :
    ∃ (e : Fin n ≃ V) (par : Fin n → Fin n), (∀ i : Fin n, 0 < i.val → par i < i ∧ G.Adj (e i) (e (par i))) ∧
      ∀ K, 1 ≤ K → K < n →
        (univ.filter fun i : Fin n => K ≤ i.val ∧ (par i).val < K).card ≤ (D - 2) * Nat.log 2 n + (D - 1) := by
  classical
  have : Nontrivial V := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  obtain ⟨r, r1⟩ := hG.exists_vert_degree_one_of_nontrivial
  set d : V → ℕ := fun v => G.dist r v with hd
  have dr : d r = 0 := by simp [hd]
  have d0 : ∀ v, d v = 0 → v = r := fun v h =>
    ((hG.connected.preconnected r v).dist_eq_zero_iff.1 h).symm
  -- the parent of a node: the next node towards the root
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
        change G.dist r v = _
        rw [dist_comm, ← hp, Walk.length_cons]
      omega
  choose par par_r par_v using up
  have parr : par r = r := par_r r rfl
  have dpar : ∀ v, d (par v) = d v - 1 := by
    intro v
    by_cases hv : v = r
    · rw [hv, parr, dr]
    · have := (par_v v hv).2; omega
  have diter : ∀ i v, d (par^[i] v) = d v - i := by
    intro i
    induction i with
    | zero => intro v; rfl
    | succ i ih =>
      intro v
      rw [Function.iterate_succ_apply', dpar, ih]; omega
  have dpos : ∀ v, v ≠ r → 0 < d v := fun v hv => by have := (par_v v hv).2; omega
  -- every edge joins a node to its parent
  have edges : (univ.erase r).image (fun v => s(v, par v)) = G.edgeFinset := by
    refine eq_of_subset_of_card_le (fun x hx => ?_) ?_
    · obtain ⟨v, hv, rfl⟩ := mem_image.1 hx
      rw [mem_edgeFinset, mem_edgeSet]
      exact (par_v v (mem_erase.1 hv).1).1
    · have inj : Set.InjOn (fun v => s(v, par v)) (univ.erase r : Finset V) := by
        intro u hu v hv h
        rw [coe_erase] at hu hv
        rcases Sym2.eq_iff.1 h with h | h
        · exact h.1
        · have a := (par_v u hu.2).2
          have b := (par_v v hv.2).2
          rw [h.2] at a
          rw [← h.1] at b
          omega
      rw [card_image_of_injOn inj, card_erase_of_mem (mem_univ _), card_univ]
      have := hG.card_edgeFinset
      omega
  have adj_par : ∀ a b, G.Adj a b → a ≠ r ∧ par a = b ∨ b ≠ r ∧ par b = a := by
    intro a b h
    have : s(a, b) ∈ G.edgeFinset := by simpa using h
    rw [← edges] at this
    obtain ⟨v, hv, e⟩ := mem_image.1 this
    have vr := (mem_erase.1 hv).1
    rcases Sym2.eq_iff.1 e with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact Or.inl ⟨h1 ▸ vr, h1 ▸ h2⟩
    · exact Or.inr ⟨h1 ▸ vr, h1 ▸ h2⟩
  -- branches and their sizes
  set sub : V → Finset V := fun v => univ.filter fun u => ∃ i, par^[i] u = v with hsub
  set size : V → ℕ := fun v => (sub v).card with hsize
  have size_pos : ∀ v, 1 ≤ size v := fun v =>
    card_pos.2 ⟨v, mem_filter.2 ⟨mem_univ _, 0, rfl⟩⟩
  have size_le : ∀ v, size v ≤ n := fun v => hn ▸ card_le_univ _
  have two_children : ∀ w y c, y ≠ r → c ≠ r → par y = w → par c = w → y ≠ c → 1 + size y + size c ≤ size w := by
    intro w y c yr cr py pc yc
    have into : ∀ x, par x = w → sub x ⊆ sub w := by
      intro x px u hu
      rw [hsub, mem_filter] at hu ⊢
      obtain ⟨i, hi⟩ := hu.2
      exact ⟨mem_univ _, i + 1, by rw [Function.iterate_succ_apply', hi, px]⟩
    have out : ∀ x, x ≠ r → par x = w → w ∉ sub x := by
      intro x xr px h
      rw [hsub, mem_filter] at h
      obtain ⟨i, hi⟩ := h.2
      have a := diter i w
      rw [hi] at a
      have b := (par_v x xr).2
      rw [px] at b
      omega
    have disj : Disjoint (sub y) (sub c) := by
      rw [Finset.disjoint_left]
      intro u hu hu'
      rw [hsub, mem_filter] at hu hu'
      obtain ⟨i, hi⟩ := hu.2
      obtain ⟨j, hj⟩ := hu'.2
      have a := diter i u
      have b := diter j u
      rw [hi] at a
      rw [hj] at b
      have e1 := (par_v y yr).2
      have e2 := (par_v c cr).2
      rw [py] at e1
      rw [pc] at e2
      have : i = j := by omega
      exact yc (by rw [← hi, ← hj, this])
    have h : insert w (sub y ∪ sub c) ⊆ sub w :=
      insert_subset (mem_filter.2 ⟨mem_univ _, 0, rfl⟩) (union_subset (into y py) (into c pc))
    have := card_le_card h
    rw [card_insert_of_notMem (by rw [mem_union]; exact not_or.2 ⟨out y yr py, out c cr pc⟩),
      card_union_of_disjoint disj] at this
    change size y + size c + 1 ≤ size w at this
    omega
  -- the key of a node: the names along the path from the root, a name being (size of the branch, number)
  set κ : V → ℕ ×ₗ ℕ := fun v => toLex (size v, (Fintype.equivFin V v).val) with hκ
  have κinj : Function.Injective κ := by
    intro u v h
    have := congrArg (fun p => (ofLex p).2) h
    simp only [hκ, ofLex_toLex] at this
    exact (Fintype.equivFin V).injective (Fin.ext this)
  have κsize : ∀ u v, κ u < κ v → size u ≤ size v := by
    intro u v h
    simp only [hκ, Prod.Lex.toLex_lt_toLex] at h
    omega
  set key : V → List (ℕ ×ₗ ℕ) := fun v => (List.range (d v)).map fun i => κ (par^[d v - 1 - i] v) with hkey
  have keylen : ∀ v, (key v).length = d v := fun v => by simp [hkey]
  have keystep : ∀ v, v ≠ r → key v = key (par v) ++ [κ v] := by
    intro v hv
    have e := (par_v v hv).2
    simp only [hkey]
    rw [← e, List.range_succ, List.map_append]
    congr 1
    · refine List.map_congr_left fun i hi => ?_
      rw [List.mem_range] at hi
      rw [show d (par v) + 1 - 1 - i = (d (par v) - 1 - i) + 1 by omega, Function.iterate_succ_apply]
    · rw [List.map_singleton, show d (par v) + 1 - 1 - d (par v) = 0 by omega]
      rfl
  have keyr : key r = [] := by simp [hkey, dr]
  have keyinj : Function.Injective key := by
    intro u v h
    have l := congrArg List.length h
    rw [keylen, keylen] at l
    by_cases hu : u = r
    · subst hu
      exact (d0 v (by omega)).symm
    have hv : v ≠ r := fun hv => by
      have := dpos u hu
      rw [hv, dr] at l; omega
    rw [keystep u hu, keystep v hv] at h
    have := (List.append_inj' h rfl).2
    exact κinj (List.singleton_injective this)
  letI : LinearOrder V := LinearOrder.lift' key keyinj
  have le_iff : ∀ u v : V, u ≤ v ↔ key u ≤ key v := fun _ _ => Iff.rfl
  have lt_iff : ∀ u v : V, u < v ↔ key u < key v := fun _ _ => Iff.rfl
  let e : Fin n ≃o V := Fintype.orderIsoFinOfCardEq V hn
  have par_lt : ∀ v, v ≠ r → par v < v := by
    intro v hv
    rw [lt_iff, keystep v hv]
    have h := lt_of_branch (α := ℕ ×ₗ ℕ) (key (par v)) [] (κ v)
    refine lt_of_le_of_ne ?_ ?_
    · exact not_lt.1 fun hlt => by
        have := le_of_start (List.prefix_append (key (par v)) [κ v])
        exact absurd (lt_of_lt_of_le hlt this) (lt_irrefl _)
    · intro h
      have := congrArg List.length h
      simp at this
  have e0 : ∀ i : Fin n, 0 < i.val → e i ≠ r := by
    intro i hi h
    have z : e ⟨0, by omega⟩ < e i := e.strictMono (show (⟨0, by omega⟩ : Fin n) < i from hi)
    rw [h, lt_iff, keyr] at z
    exact absurd z (not_lt.2 (le_of_start List.nil_prefix))
  refine ⟨e.toEquiv, fun i => e.symm (par (e i)), fun i hi => ?_, fun K K1 Kn => ?_⟩
  · have er := e0 i hi
    constructor
    · have := e.symm.strictMono (par_lt _ er)
      rwa [e.symm_apply_apply] at this
    · change G.Adj (e i) (e (e.symm (par (e i))))
      rw [e.apply_symm_apply]
      exact (par_v _ er).1
  -- the cut after the first `K` nodes; `z` is the last of them
  set z : V := e ⟨K - 1, by omega⟩ with hz
  set B : V → Finset V := fun z => univ.filter fun c =>
    c ≠ r ∧ ∃ i, 1 ≤ i ∧ i ≤ d z ∧ par c = par^[i] z ∧ κ (par^[i - 1] z) < κ c with hB
  set children : V → Finset V := fun z => univ.filter fun c => c ≠ r ∧ par c = z with hch
  have cut : (univ.filter fun i : Fin n => K ≤ i.val ∧ (e.symm (par (e i))).val < K).card
      ≤ (children z ∪ B z).card := by
    refine card_le_card_of_injOn e (fun i hi => ?_) (fun a _ b _ h => e.injective h)
    rw [mem_coe, mem_filter] at hi
    obtain ⟨-, iK, pK⟩ := hi
    set c := e i with hc
    have cr : c ≠ r := e0 i (by omega)
    have zc : z < c := e.strictMono (show (⟨K - 1, _⟩ : Fin n) < i from by
      change K - 1 < i.val; omega)
    have pz : par c ≤ z := by
      have h : e.symm (par c) ≤ (⟨K - 1, by omega⟩ : Fin n) := by
        change (e.symm (par c)).val ≤ K - 1; omega
      have := e.monotone h
      rwa [e.apply_symm_apply] at this
    set p := par c with hp
    have pre : key p <+: key z := by
      refine prefix_of_between _ _ (κ c) ((le_iff _ _).1 pz) ?_
      rw [← keystep c cr]
      exact (lt_iff _ _).1 zc
    have len_le : d p ≤ d z := by
      have := pre.length_le
      rwa [keylen, keylen] at this
    set i' := d z - d p with hi'
    have anc : p = par^[i'] z := by
      by_cases h0 : d p = 0
      · have : d (par^[i'] z) = 0 := by rw [diter]; omega
        rw [d0 p h0, d0 _ this]
      have h1 : d p - 1 < (key p).length := by rw [keylen]; omega
      have h2 := pre.getElem h1
      simp only [hkey, List.getElem_map, List.getElem_range] at h2
      rw [show d p - 1 - (d p - 1) = 0 by omega, show d z - 1 - (d p - 1) = i' by omega] at h2
      exact κinj h2
    rw [mem_coe, mem_union]
    by_cases h0 : i' = 0
    · left
      refine mem_filter.2 ⟨mem_univ _, cr, ?_⟩
      rw [anc, h0] at hp
      exact hp.symm
    right
    refine mem_filter.2 ⟨mem_univ _, cr, i', by omega, by omega, anc, ?_⟩
    set y := par^[i' - 1] z with hy
    have py : par y = p := by
      rw [hy, ← Function.iterate_succ_apply' par, anc]
      congr 2; omega
    have dy : d y = d z - (i' - 1) := diter _ _
    have yr : y ≠ r := fun h => by
      rw [h, dr] at dy; omega
    have prey : ∀ j, key (par^[j] z) <+: key z := by
      intro j
      induction j with
      | zero => exact List.prefix_refl _
      | succ j ih =>
        rw [Function.iterate_succ_apply']
        refine List.IsPrefix.trans ?_ ih
        by_cases h : par^[j] z = r
        · rw [h, parr]
        · rw [keystep _ h]; exact List.prefix_append _ _
    obtain ⟨rest, hrest⟩ := prey (i' - 1)
    rw [← hy, keystep y yr, py, List.append_assoc, List.singleton_append] at hrest
    rcases lt_trichotomy (κ y) (κ c) with h | h | h
    · exact h
    · have := prey (i' - 1)
      rw [← hy, κinj h] at this
      exact absurd (lt_of_lt_of_le ((lt_iff _ _).1 zc) (le_of_start this)) (lt_irrefl _)
    · have := lt_of_branch (key p) rest _ _ h
      rw [hrest, ← keystep c cr] at this
      exact absurd (lt_trans this ((lt_iff _ _).1 zc)) (lt_irrefl _)
  -- the children of a node
  have ch : ∀ v, (children v).card ≤ D - 1 := by
    intro v
    have sb : children v ⊆ G.neighborFinset v := by
      intro c hc
      rw [hch, mem_filter] at hc
      rw [mem_neighborFinset, ← hc.2.2]
      exact (par_v c hc.2.1).1.symm
    by_cases hv : v = r
    · have := card_le_card sb
      rw [card_neighborFinset_eq_degree, hv, r1] at this
      rw [hv]; omega
    have pn : par v ∈ G.neighborFinset v := by
      rw [mem_neighborFinset]; exact (par_v v hv).1
    have sb' : children v ⊆ (G.neighborFinset v).erase (par v) := by
      intro c hc
      refine mem_erase.2 ⟨fun h => ?_, sb hc⟩
      rw [hch, mem_filter] at hc
      have a := (par_v c hc.2.1).2
      rw [hc.2.2] at a
      have b := (par_v v hv).2
      rw [← h] at b
      omega
    have := card_le_card sb'
    rw [card_erase_of_mem pn, card_neighborFinset_eq_degree] at this
    have := deg v
    omega
  -- what is left over along the path: each time there is something, the branch has at least halved
  have halve : ∀ m z, d z = m → ∃ j, 2 ^ j * size z ≤ n ∧ (B z).card ≤ (D - 2) * j := by
    intro m
    induction m with
    | zero =>
      intro z hm
      refine ⟨0, by simpa using size_le z, ?_⟩
      have : B z = ∅ := filter_eq_empty_iff.2 fun c _ ⟨_, i, a, b, _⟩ => by omega
      rw [this]; simp
    | succ m ih =>
      intro z hm
      have zr : z ≠ r := fun h => by rw [h, dr] at hm; omega
      set w := par z with hw
      have dw : d w = m := by rw [hw, dpar]; omega
      obtain ⟨j, hj, hBw⟩ := ih w dw
      set T := (children w).filter fun c => κ z < κ c with hT
      have step : B z ⊆ B w ∪ T := by
        intro c hc
        rw [hB, mem_filter] at hc
        obtain ⟨-, cr, i, i1, iz, pc, lt⟩ := hc
        rw [mem_union]
        rcases Nat.lt_or_ge i 2 with h | h
        · have : i = 1 := by omega
          subst this
          exact Or.inr (mem_filter.2 ⟨mem_filter.2 ⟨mem_univ _, cr, by simpa [hw] using pc⟩, by simpa using lt⟩)
        · obtain ⟨i', rfl⟩ : ∃ i', i = i' + 2 := ⟨i - 2, by omega⟩
          refine Or.inl (mem_filter.2 ⟨mem_univ _, cr, i' + 1, by omega, by omega, ?_, ?_⟩)
          · rw [pc, Function.iterate_succ_apply par (i' + 1)]
          · have : par^[i' + 1 - 1] w = par^[i' + 2 - 1] z := by
              rw [show i' + 1 - 1 = i' by omega, show i' + 2 - 1 = i' + 1 by omega,
                Function.iterate_succ_apply par i']
            rw [this]; exact lt
      have card_step := (card_le_card step).trans (card_union_le _ _)
      have zsub : size z ≤ size w := by
        refine card_le_card fun u hu => ?_
        rw [hsub, mem_filter] at hu ⊢
        obtain ⟨i, hi⟩ := hu.2
        exact ⟨mem_univ _, i + 1, by rw [Function.iterate_succ_apply', hi]⟩
      rcases T.eq_empty_or_nonempty with hT0 | ⟨c, hc⟩
      · refine ⟨j, le_trans (Nat.mul_le_mul_left _ zsub) hj, ?_⟩
        rw [hT0, card_empty] at card_step
        omega
      rw [hT, mem_filter] at hc
      obtain ⟨hcw, zc⟩ := hc
      rw [hch, mem_filter] at hcw
      obtain ⟨-, cr, pc⟩ := hcw
      have zc' : z ≠ c := fun h => by rw [h] at zc; exact lt_irrefl _ zc
      have big : 2 * size z ≤ size w := by
        have := two_children w z c zr cr hw.symm pc zc'
        have := κsize _ _ zc
        omega
      have wr : w ≠ r := by
        intro h
        have a : z ∈ G.neighborFinset r := by
          rw [mem_neighborFinset, ← h]; exact (par_v z zr).1.symm
        have b : c ∈ G.neighborFinset r := by
          rw [mem_neighborFinset, ← h, ← pc]; exact (par_v c cr).1.symm
        have : 1 < (G.neighborFinset r).card := one_lt_card.2 ⟨z, a, c, b, zc'⟩
        rw [card_neighborFinset_eq_degree, r1] at this
        omega
      have Tc : T.card ≤ D - 2 := by
        have zch : z ∈ children w := mem_filter.2 ⟨mem_univ _, zr, hw.symm⟩
        have sb : T ⊆ (children w).erase z := by
          intro x hx
          rw [hT, mem_filter] at hx
          exact mem_erase.2 ⟨fun h => by rw [h] at hx; exact lt_irrefl _ hx.2, hx.1⟩
        have := card_le_card sb
        rw [card_erase_of_mem zch] at this
        have := ch w
        omega
      refine ⟨j + 1, ?_, ?_⟩
      · refine le_trans (le_of_eq ?_) (le_trans (Nat.mul_le_mul_left (2 ^ j) big) hj)
        ring
      · rw [Nat.mul_add, mul_one]; omega
  obtain ⟨j, hj, hBz⟩ := halve _ z rfl
  have jlog : j ≤ Nat.log 2 n :=
    Nat.le_log_of_pow_le (by omega) (le_trans (Nat.le_mul_of_pos_right _ (size_pos z)) hj)
  change (univ.filter fun i : Fin n => K ≤ i.val ∧ (e.symm (par (e i))).val < K).card ≤ _
  have h1 := cut.trans (card_union_le _ _)
  have h2 := ch z
  have h3 := Nat.mul_le_mul_left (D - 2) jlog
  omega

/-- **The `k`-th shortest edge has length `k + O(log n)`.**  A tree on `n` nodes with all degrees at most `D` can be
numbered `0, …, n - 1` so that, for every `k` from `1` to `n - 1`, at most `k - 1` edges have length at most `k - 1`,
and at least `k` edges have length at most `k - 1 + w`, where `w = (D - 2)·log₂ n + D - 1`. -/
theorem nearly_graceful (hG : G.IsTree) (D : ℕ) (hD : 3 ≤ D) (deg : ∀ v, G.degree v ≤ D) :
    ∃ f : V ≃ Fin (Fintype.card V), ∀ k, 1 ≤ k → k ≤ Fintype.card V - 1 →
      (G.edgeFinset.filter fun d => len f d ≤ k - 1).card ≤ k - 1 ∧
      min k (Fintype.card V - 1)
        ≤ (G.edgeFinset.filter fun d => len f d ≤ k - 1 + ((D - 2) * Nat.log 2 (Fintype.card V) + (D - 1))).card := by
  rcases Nat.lt_or_ge (Fintype.card V) 2 with h | h
  · exact ⟨Fintype.equivFin V, fun k k1 kn => by omega⟩
  obtain ⟨e, par, hpar, hw⟩ := good_order G rfl h hG D hD deg
  exact theoremA G rfl hG e par hpar _ hw

/-! ## Control: the path has error 0 -/

/-- On the path the recipe is exact: exactly `t` edges have length at most `t`, so the lengths are `1, …, n - 1`
(a graceful labelling). -/
theorem path_exact (n : ℕ) (n1 : 1 ≤ n) :
    ∃ f : Fin n ≃ Fin n, ∀ t ≤ n - 1, ((pathGraph n).edgeFinset.filter fun d => len f d ≤ t).card = t := by
  classical
  have hG : (pathGraph n).IsTree := isTree_pathGraph.2 (by omega)
  have ec : (pathGraph n).edgeFinset.card = n - 1 := by
    have := hG.card_edgeFinset
    rw [Fintype.card_fin] at this
    omega
  obtain ⟨f, hf⟩ := theoremA (pathGraph n) (Fintype.card_fin n) hG (Equiv.refl _)
    (fun i => ⟨i.val - 1, by omega⟩) (fun i hi => ⟨by change i.val - 1 < i.val; omega, by
      rw [pathGraph_adj]; exact Or.inr (by change i.val - 1 + 1 = i.val; omega)⟩) 1 (fun K K1 Kn => by
      refine card_le_one.2 fun a ha b hb => ?_
      rw [mem_filter] at ha hb
      have x : a.val - 1 < K := ha.2.2
      have y : b.val - 1 < K := hb.2.2
      exact Fin.ext (by omega))
  refine ⟨f, fun t ht => ?_⟩
  have low : ∀ t ≤ n - 1, ((pathGraph n).edgeFinset.filter fun d => len f d ≤ t).card ≤ t := by
    intro t ht
    rcases Nat.lt_or_ge t (n - 1) with h | h
    · have := (hf (t + 1) (by omega) (by omega)).1
      simpa using this
    · exact (card_filter_le _ _).trans (by omega)
  refine le_antisymm (low t ht) ?_
  rcases Nat.eq_zero_or_pos t with h | h
  · omega
  have := (hf t h ht).2
  rw [min_eq_left ht, show t - 1 + 1 = t by omega] at this
  exact this

end Nearly
