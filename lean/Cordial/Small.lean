import Mathlib
import Cordial.Final

/-!
# All large trees are `A`-cordial
-/

open SimpleGraph Finset

namespace Cordial

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

theorem two_leaves (hG : G.IsTree) (h3 : 3 ≤ Fintype.card V) {a b : V} (ab : G.Adj a b) (ha : G.degree a = 1)
    (hb : G.degree b = 1) : False := by
  have only : ∀ (a b : V), G.degree a = 1 → G.Adj a b → ∀ w, G.Adj a w → w = b := by
    intro a b ha hab w haw
    obtain ⟨z, _, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 ha
    rw [huniq w haw, huniq b hab]
  have closed : ∀ (x y : V) (p : G.Walk x y), x = a ∨ x = b → y = a ∨ y = b := by
    intro x y p
    induction p with
    | nil => exact id
    | @cons x z y hxz p ih =>
      intro hx
      apply ih
      rcases hx with rfl | rfl
      · exact Or.inr (only _ _ ha ab _ hxz)
      · exact Or.inl (only _ _ hb ab.symm _ hxz)
  have : (univ : Finset V) ⊆ {a, b} := fun w _ => by
    obtain ⟨p⟩ := hG.connected.preconnected a w
    simpa using closed _ _ p (Or.inl rfl)
  have := (card_le_card this).trans card_le_two
  rw [card_univ] at this
  omega

section
variable {g : ℕ} (d : Fin g → ℕ) [∀ i, NeZero (d i)]

/-- The size from which the construction works. -/
def size : ℕ := 8 * (10000 * (g + 1)) ^ 2 * Fintype.card (Π j, ZMod (d j)) ^ 5 * (g + 3)
  + 1000000 * (g + 1) * Fintype.card (Π j, ZMod (d j)) * (room d + 1) + 1

theorem size_facts (n : ℕ) (hn : size d ≤ n) :
    let k := Fintype.card (Π j, ZMod (d j))
    let t := n / (10000 * (g + 1))
    (k + k + (g + 1) * k) * k ^ 3 * (2 * k * n) < t ^ 2 ∧ 10000 * (g + 1) * t ≤ n ∧
      1000000 * (g + 1) * k * (room d + 1) ≤ n ∧ 3 ≤ n := by
  intro k t
  have hk : 0 < k := Fintype.card_pos
  set M := 10000 * (g + 1) with hM
  set P := 8 * M ^ 2 * k ^ 5 * (g + 3) with hP
  have e : size d = P + 1000000 * (g + 1) * k * (room d + 1) + 1 := rfl
  have big : 1000000 * (g + 1) * k * (room d + 1) ≤ n := by omega
  have M3 : 1000000 * (g + 1) ≤ 1000000 * (g + 1) * k * (room d + 1) := by
    rw [mul_assoc]; exact Nat.le_mul_of_pos_right _ (Nat.mul_pos hk (Nat.succ_pos _))
  have Mn : 2 * M ≤ n := by
    refine le_trans ?_ (M3.trans big)
    rw [hM, ← mul_assoc]
    exact Nat.mul_le_mul_right _ (by norm_num)
  have q := quot n M (by omega)
  refine ⟨?_, q.1, big, by omega⟩
  have h2 : n ≤ 2 * (M * t) := by
    have h3 : n < M * t + M := q.2
    omega
  have h4 : P * n < n * n := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  have h5 : n * n ≤ 4 * M ^ 2 * t ^ 2 := by
    have := Nat.mul_le_mul h2 h2
    refine this.trans (le_of_eq ?_)
    ring
  have h6 : 4 * M ^ 2 * ((k + k + (g + 1) * k) * k ^ 3 * (2 * k * n)) = P * n := by
    rw [hP]; ring
  exact Nat.lt_of_mul_lt_mul_left (h6 ▸ h4.trans_le h5)

/-- **Many leaves**: every leaf is a free node. -/
theorem many_leaves (hG : G.IsTree) (few : ∀ v, leavesAt G v < 2 * Fintype.card (Π j, ZMod (d j)))
    (large : size d ≤ Fintype.card V) (many : Fintype.card V ≤ 40 * (leaves G).card) :
    IsCordial (Π j, ZMod (d j)) G := by
  set k := Fintype.card (Π j, ZMod (d j)) with hk
  have hk0 : 0 < k := Fintype.card_pos
  set n := Fintype.card V with hn
  obtain ⟨sz, tM, big, n3⟩ := size_facts d n large
  rw [← hk] at sz big
  set t := n / (10000 * (g + 1)) with ht
  set I := leaves G with hI
  set q := I.card with hq
  have leaf : ∀ u ∈ I, G.degree u = 1 := fun u hu => (mem_filter.1 hu).2
  have nbr : ∀ u, ∃ v, u ∈ I → ∀ w, G.Adj u w ↔ w = v := by
    intro u
    by_cases hu : u ∈ I
    · obtain ⟨v, hv, huniq⟩ := degree_eq_one_iff_existsUnique_adj.1 (leaf u hu)
      exact ⟨v, fun _ w => ⟨fun h => huniq w h, fun h => h ▸ hv⟩⟩
    · exact ⟨u, fun h => absurd h hu⟩
  choose par hpar using nbr
  have adj : ∀ u ∈ I, G.Adj u (par u) := fun u hu => (hpar u hu _).2 rfl
  have parI : ∀ u ∈ I, par u ∉ I := fun u hu h => two_leaves G hG n3 (adj u hu) (leaf u hu) (leaf _ h)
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
    - ∑ v ∈ univ \ I, Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) v
  have base0 : ∀ x : V → Π j, ZMod (d j), base id 0 x = x := fun x => by
    funext v; simp [base]
  have φval : ∀ x, φ x = (∑ u ∈ I, x (par u)) + (∑ e ∈ away G I, edgeSum x e) - ∑ v ∈ univ \ I, x v := by
    intro x
    have h : ∀ e : Sym2 V, (Sym2.lift ⟨fun a b => Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) a
        + Pi.evalAddMonoidHom (fun _ : V => Π j, ZMod (d j)) b, fun _ _ => add_comm _ _⟩ e) x = edgeSum x e := by
      intro e
      induction e using Sym2.ind with
      | _ a b => rfl
    simp only [φ, AddMonoidHom.sub_apply, AddMonoidHom.add_apply, AddMonoidHom.finsetSum_apply,
      Pi.evalAddMonoidHom_apply, h]
  obtain ⟨x, hx, nodes, vals, pats⟩ := good_numbering (A := Π j, ZMod (d j)) (γ := Option (Fin g)) G I id 0
    (fun _ => none) par (univ.filter fun x => φ x = 0) t (2 * k * n) (card_ker φ)
    (fun a b h _ _ => h.ne) (fun a b a' b' _ _ _ _ _ _ h1 h2 => by simp only [id] at h1 h2; rw [h1, h2])
    small_dep dep4 dep5 (by rw [Fintype.card_option, Fintype.card_fin, ← hk]; exact sz)
  rw [mem_filter] at hx
  simp only [base0, ← hk] at nodes vals pats
  obtain ⟨Ns, near, near', pos, total, kNs⟩ := exists_target (A := Π j, ZMod (d j)) (V := V) n hn.symm (by omega)
  rw [← hk] at kNs
  set out : (Π j, ZMod (d j)) → ℕ := fun a => ((univ \ I).filter fun v => x v = a).card with hout
  set e0 : (Π j, ZMod (d j)) → ℕ := fun a => ((away G I).filter fun e => edgeSum x e = a).card with he0
  have outc : (univ \ I).card = n - q := by
    rw [card_sdiff_of_subset (subset_univ _), card_univ]
  -- sizes
  have tq : 250 * ((g + 1) * t) ≤ q := by
    have h1 : 10000 * (g + 1) * t = 10000 * ((g + 1) * t) := mul_assoc _ _ _
    omega
  have tq' : 250 * t ≤ q := le_trans (Nat.mul_le_mul_left _ (Nat.le_mul_of_pos_left t (Nat.succ_pos g))) tq
  have kq : 25000 * k ≤ q := by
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
    rw [← outc, card_eq_sum_card_fiberwise (f := x) (t := univ) (by simp)]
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
  have wN : ∑ a, N a • a + ∑ v ∈ univ \ I, x v = ∑ a, Ns a • a := by
    rw [← sum_count (univ \ I) x, ← sum_add_distrib]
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
  refine cordial_of_counts (h := 1) G I (fun _ => par) (fun u hu _ => adj u hu)
    (fun u hu w h => ⟨0, ((hpar u hu w).1 h).symm⟩) (fun u _ a b _ => Subsingleton.elim a b)
    (fun u hu _ => parI u hu) x y Ns near near' pos (fun a => ?_) (fun a => ?_)
  · rw [y1 a]; exact Ns_out a
  · simp only [univ_unique, sum_const, card_singleton, one_smul]
    rw [y2 a]; exact Ns_e a

/-- **Few leaves**: the free nodes are deep nodes of degree 2, far apart. -/
theorem few_leaves (hG : G.IsTree) (large : size d ≤ Fintype.card V)
    (few : 40 * (leaves G).card < Fintype.card V) : IsCordial (Π j, ZMod (d j)) G := by
  classical
  set k := Fintype.card (Π j, ZMod (d j)) with hk
  have hk0 : 0 < k := Fintype.card_pos
  set n := Fintype.card V with hn
  obtain ⟨sz, tM, big, n3⟩ := size_facts d n large
  rw [← hk] at sz big
  set t := n / (10000 * (g + 1)) with ht
  obtain ⟨I, deep, spread, cover⟩ := exists_spread G
  set q := I.card with hq
  have qn : q ≤ n := card_le_univ I
  have q30 : n ≤ 30 * q := by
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
  set c : V → Π j, ZMod (d j) := fun w => if h : ∃ u ∈ I, v2 u = w then shift d (cls h.choose) else 0 with hc
  have own2 : ∀ u ∈ I, ∀ h : ∃ u' ∈ I, v2 u' = v2 u, h.choose = u := by
    intro u hu h
    have s := h.choose_spec
    have a := adj2 _ s.1
    rw [s.2] at a
    exact owner _ s.1 u hu _ a (adj2 u hu)
  have π2 : ∀ u ∈ I, π (v2 u) = v1 u ∧ c (v2 u) = shift d (cls u) := by
    intro u hu
    have h : ∃ u' ∈ I, v2 u' = v2 u := ⟨u, hu, rfl⟩
    simp only [hπ, hc, dif_pos h, own2 u hu h, and_self]
  have πo : ∀ w, (¬ ∃ u ∈ I, v2 u = w) → π w = w ∧ c w = 0 := fun w h => by
    simp only [hπ, hc, dif_neg h, and_self]
  have not2 : ∀ u ∈ I, ¬ ∃ u' ∈ I, v2 u' = v1 u := by
    rintro u hu ⟨u', hu', e⟩
    have : u' = u := owner u' hu' u hu _ (e ▸ adj2 u' hu') (adj1 u hu)
    subst this
    exact v12 _ hu' e.symm
  have π1 : ∀ u ∈ I, π (v1 u) = v1 u ∧ c (v1 u) = 0 := fun u hu => πo _ (not2 u hu)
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
  -- the sum condition is one affine equation, moved by one leaf
  obtain ⟨Ns, near, near', pos, total, kNs⟩ := exists_target (A := Π j, ZMod (d j)) (V := V) n hn.symm (by omega)
  rw [← hk] at kNs
  set S : Π j, ZMod (d j) := ∑ a, Ns a • a with hS
  set Sh : Π j, ZMod (d j) := ∑ u ∈ I, shift d (cls u) with hSh
  set Φ : (V → Π j, ZMod (d j)) → Π j, ZMod (d j) := fun x =>
    2 • ∑ u ∈ I, x (v1 u) + ∑ e ∈ away G I, edgeSum (base π c x) e - 2 • ∑ v ∈ univ \ I, base π c x v + Sh + S with hΦ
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
  have shiftΦ : ∀ x y, Φ (x + Pi.single r0 y) = Φ x - y := by
    intro x y
    have bs : ∀ w, base π c (x + Pi.single r0 y) w = base π c x w + if w = r0 then y else 0 := by
      intro w
      simp only [base, Pi.add_apply, Pi.single_apply, πr]
      abel
    have s1 : ∑ u ∈ I, (x + Pi.single r0 y : V → Π j, ZMod (d j)) (v1 u) = ∑ u ∈ I, x (v1 u) :=
      sum_congr rfl fun u hu => by rw [Pi.add_apply, Pi.single_eq_of_ne (r0n u hu _ (adj1 u hu)), add_zero]
    have s2 : ∑ v ∈ univ \ I, base π c (x + Pi.single r0 y) v = ∑ v ∈ univ \ I, base π c x v + y := by
      simp only [bs, sum_add_distrib, sum_ite_eq']
      rw [if_pos (mem_sdiff.2 ⟨mem_univ _, r0I⟩)]
    have mem : s(r0, z0) ∈ away G I := by
      refine mem_filter.2 ⟨by simpa using rz, fun v hv => ?_⟩
      rcases Sym2.mem_iff.1 hv with rfl | rfl
      exacts [r0I, z0I]
    have each : ∀ e ∈ away G I, edgeSum (base π c (x + Pi.single r0 y)) e
        = edgeSum (base π c x) e + if e = s(r0, z0) then y else 0 := by
      intro e he
      have ed : e ∈ G.edgeFinset := (mem_filter.1 he).1
      induction e using Sym2.ind with
      | _ a b =>
        have ab : G.Adj a b := by simpa using ed
        have key : s(a, b) = s(r0, z0) ↔ a = r0 ∨ b = r0 := by
          rw [Sym2.eq_iff]
          constructor
          · rintro (h | h)
            exacts [Or.inl h.1, Or.inr h.2]
          · rintro (h | h)
            · exact Or.inl ⟨h, zu b (h ▸ ab)⟩
            · exact Or.inr ⟨zu a (h ▸ ab.symm), h⟩
        rw [edgeSum_mk, edgeSum_mk, bs, bs, if_congr key rfl rfl]
        by_cases ha : a = r0
        · have hb : b ≠ r0 := fun h => ab.ne (ha.trans h.symm)
          rw [if_pos ha, if_neg hb, if_pos (Or.inl ha)]; abel
        · by_cases hb : b = r0
          · rw [if_neg ha, if_pos hb, if_pos (Or.inr hb)]; abel
          · rw [if_neg ha, if_neg hb, if_neg (not_or.2 ⟨ha, hb⟩)]; abel
    have s3 : ∑ e ∈ away G I, edgeSum (base π c (x + Pi.single r0 y)) e
        = ∑ e ∈ away G I, edgeSum (base π c x) e + y := by
      rw [sum_congr rfl each, sum_add_distrib, sum_ite_eq', if_pos mem]
    simp only [hΦ]
    rw [s1, s2, s3, smul_add, two_smul _ y]
    abel
  have hgood : Fintype.card (V → Π j, ZMod (d j)) ≤ k * (univ.filter fun x => Φ x = 0).card := by
    rw [mul_comm, hk, ← card_univ (α := Π j, ZMod (d j)), ← card_product,
      ← card_univ (α := V → Π j, ZMod (d j))]
    refine card_le_card_of_injOn (fun x => (x + Pi.single r0 (Φ x), Φ x)) (fun x _ => ?_) (fun a _ b _ h => ?_)
    · rw [mem_coe, mem_product, mem_filter]
      exact ⟨⟨mem_univ _, by rw [shiftΦ, sub_self]⟩, mem_univ _⟩
    · simp only [Prod.mk.injEq] at h
      rw [h.2] at h
      exact add_right_cancel h.1
  obtain ⟨x, hx, nodes, vals, pats⟩ := good_numbering (A := Π j, ZMod (d j)) (γ := Option (Fin g)) G I π c
    cls v1 (univ.filter fun x => Φ x = 0) t (2 * k * n) hgood h1 h2 dep3 dep4 dep5
    (by rw [Fintype.card_option, Fintype.card_fin, ← hk]; exact sz)
  rw [mem_filter] at hx
  simp only [← hk] at nodes vals pats
  set b := base π c x with hb
  set out : (Π j, ZMod (d j)) → ℕ := fun a => ((univ \ I).filter fun v => b v = a).card with hout
  set e0 : (Π j, ZMod (d j)) → ℕ := fun a => ((away G I).filter fun e => edgeSum b e = a).card with he0
  have outc : (univ \ I).card = n - q := by
    rw [card_sdiff_of_subset (subset_univ _), card_univ]
  -- sizes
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
    rw [← outc, card_eq_sum_card_fiberwise (f := b) (t := univ) (by simp)]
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
  have wN : ∑ a, N a • a + ∑ v ∈ univ \ I, b v = S := by
    rw [hS, ← sum_count (univ \ I) b, ← sum_add_distrib]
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
    have h0 : 2 • ∑ u ∈ I, x (v1 u) + ∑ e ∈ away G I, edgeSum b e - 2 • ∑ v ∈ univ \ I, b v + Sh + S = 0 := hx.2
    rw [hz, hsh, eq_sub_of_add_eq wN, eq_sub_of_add_eq wM, ← sub_eq_zero, ← h0, smul_sub, two_smul _ S]
    abel) s E hN1 hM1 pat pat0
  have bv1 : ∀ u : I, b (nb 0 u) = x (v1 u) := fun u => by
    have : nb 0 u = v1 u := by simp [hnb]
    rw [this, hb]; simp only [base, (π1 _ u.2).1, (π1 _ u.2).2, add_zero]
  have bv2 : ∀ u : I, b (nb 1 u) = x (v1 u) + shift d (f u) := fun u => by
    have : nb 1 u = v2 u := by simp [hnb]
    rw [this, hb]; simp only [base, (π2 _ u.2).1, (π2 _ u.2).2, cls_val]
  refine cordial_of_counts (h := 2) G I nb nbadj nball nbinj nbind b y Ns near near' pos (fun a => ?_) (fun a => ?_)
  · rw [y1 a]; exact Ns_out a
  · have e : ∑ j, (univ.filter fun u : I => y u + b (nb j u) = a).card = M a := by
      rw [Fin.sum_univ_two, ← y2 a]
      congr 1
      · exact congrArg card (filter_congr fun u _ => by rw [bv1])
      · exact congrArg card (filter_congr fun u _ => by rw [bv2, add_assoc])
    rw [e]; exact Ns_e a

/-- Every large tree with fewer than `2|A|` leaves at every node is `A`-cordial, for `A` a product of cycles. -/
theorem small_pi : SSmall (Π j, ZMod (d j)) (size d) := by
  intro V _ _ G _ hG few large
  by_cases h : Fintype.card V ≤ 40 * (leaves G).card
  · exact many_leaves G d hG few large h
  · exact few_leaves G d hG large (by omega)

end

/-! ## Any finite abelian group -/

theorem cordial_of_equiv {A B : Type} [AddCommGroup A] [Fintype A] [DecidableEq A] [AddCommGroup B] [Fintype B]
    [DecidableEq B] (e : A ≃+ B) {V : Type} [Fintype V] (G : SimpleGraph V) [Fintype G.edgeSet]
    (h : IsCordial A G) : IsCordial B G := by
  obtain ⟨f, hf⟩ := h
  refine ⟨fun v => e (f v), fun x y => ?_⟩
  have nodes : ∀ z, (univ.filter fun v => e (f v) = z) = univ.filter fun v => f v = e.symm z := fun z =>
    filter_congr fun v _ => ⟨fun h => by rw [← h, e.symm_apply_apply], fun h => by rw [h, e.apply_symm_apply]⟩
  have sums : ∀ s : Sym2 V, edgeSum (fun v => e (f v)) s = e (edgeSum f s) := by
    intro s
    induction s using Sym2.ind with
    | _ a b => rw [edgeSum_mk, edgeSum_mk, map_add]
  have edges : ∀ z, (G.edgeFinset.filter fun s => edgeSum (fun v => e (f v)) s = z)
      = G.edgeFinset.filter fun s => edgeSum f s = e.symm z := fun z =>
    filter_congr fun s _ => by
      rw [sums]; exact ⟨fun h => by rw [← h, e.symm_apply_apply], fun h => by rw [h, e.apply_symm_apply]⟩
  rw [nodes, nodes, edges, edges]
  exact hf _ _

/-- **(S), in Lean**: every large tree with fewer than `2|A|` leaves at every node is `A`-cordial. -/
theorem small_trees (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] : ∃ K, SSmall A K := by
  classical
  obtain ⟨ι, _, n, hn, ⟨e⟩⟩ := AddCommGroup.equiv_directSum_zmod_of_finite' A
  have : ∀ i, NeZero (n i) := fun i => ⟨by have := hn i; omega⟩
  set g := Fintype.card ι
  set r := Fintype.equivFin ι
  set d : Fin g → ℕ := fun j => n (r.symm j) with hd
  have : ∀ j, NeZero (d j) := fun j => this (r.symm j)
  let e' : A ≃+ Π j : Fin g, ZMod (d j) :=
    (e.trans (DirectSum.addEquivProd fun i => ZMod (n i))).trans
      { Equiv.piCongrLeft' (fun i => ZMod (n i)) r with map_add' := fun _ _ => rfl }
  refine ⟨size d, fun V _ _ G _ hG few large => ?_⟩
  have card : Fintype.card A = Fintype.card (Π j, ZMod (d j)) := Fintype.card_congr e'.toEquiv
  exact cordial_of_equiv e'.symm G (small_pi d V G hG (card ▸ few) large)

/-- **Conjecture 6.3 of Erickson and others** (arXiv 2211.10044): for every finite abelian group `A`, every tree with
enough nodes is `A`-cordial.  No hypothesis is left. -/
theorem all_large_trees_cordial (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] :
    ∃ N, ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      N ≤ Fintype.card V → IsCordial A G := by
  obtain ⟨K, S⟩ := small_trees A
  exact ⟨2 * Fintype.card A * (K + 1) + 3, fun V _ _ G _ hG large => large_of_small K S G hG large⟩

/-- The same, counted as the conjecture is stated: all but finitely many trees. -/
theorem conjecture_6_3 (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] :
    ∃ N, ∀ n ≥ N, ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.IsTree → IsCordial A G := by
  obtain ⟨N, h⟩ := all_large_trees_cordial A
  exact ⟨N, fun n hn G _ hG => h (Fin n) G hG (by simpa using hn)⟩

end Cordial
