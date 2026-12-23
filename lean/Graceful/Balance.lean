import Graceful.Classical.Kotzig
import Graceful.Classical.NoAlpha
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# The balance identity (note, §3, Proposition 2) and what follows from it

In an α-labelling let `x v` be the distance of `v` from the middle of its class.  Then `∑ (deg v - 1) * x v = 0`
(`balance`; there `2 * x v` is used, to stay in the integers).

The proof here is shorter than the note's: count `∑ deg v * position` for the labelling and for its reversal.  Both
counts give `0 + 1 + … + (n-2)`; subtract.
-/

open SimpleGraph Finset

namespace GT

variable {V : Type} [Fintype V]

/-! ## Counting over edges -/

open _root_.Classical in
/-- The edges, each written once, with its `true` end first. -/
noncomputable def arcs (H : SimpleGraph V) (c : V → Bool) : Finset (V × V) :=
  univ.filter fun x => H.Adj x.1 x.2 ∧ c x.1 = true

theorem mem_arcs {H : SimpleGraph V} {c : V → Bool} {x : V × V} : x ∈ arcs H c ↔ H.Adj x.1 x.2 ∧ c x.1 = true := by
  classical
  simp [arcs]

/-- `∑ deg v * q v`, over the nodes, is `∑ (q a + q b)`, over the edges `ab`. -/
theorem sum_deg_mul {H : SimpleGraph V} {c : V → Bool} (hc : Proper H c) (q : V → ℕ) :
    ∑ v, deg H v * q v = ∑ x ∈ arcs H c, (q x.1 + q x.2) := by
  classical
  have h1 : ∀ v, deg H v * q v = ∑ w, if H.Adj v w then q v else 0 := by
    intro v
    rw [← sum_filter, sum_const, smul_eq_mul]
    congr 1
    rw [deg, Set.ncard_eq_toFinset_card']
    congr 1; ext w; simp
  simp only [h1, arcs]
  rw [sum_filter, Fintype.sum_prod_type]
  have h2 : ∀ v w, (if H.Adj v w ∧ c v = true then q v + q w else 0) =
      (if H.Adj v w ∧ c v = true then q v else 0) + (if H.Adj w v ∧ c w = false then q w else 0) := by
    intro v w
    by_cases h : H.Adj v w
    · have := hc v w h
      cases hv : c v <;> cases hw : c w <;> simp_all [H.adj_comm]
    · simp [h, H.adj_comm w v]
  simp only [h2, sum_add_distrib]
  rw [sum_comm (f := fun v w => if H.Adj w v ∧ c w = false then q w else 0), ← sum_add_distrib]
  refine sum_congr rfl fun v _ => ?_
  rw [← sum_add_distrib]
  refine sum_congr rfl fun w _ => ?_
  cases c v <;> simp

/-- If the edge sums are `0, …, s-1`, once each, then any sum over the edges is a sum over `0, …, s-1`. -/
theorem sum_arcs {H : SimpleGraph V} {c : V → Bool} (hc : Proper H c) {q : V → ℕ} {s : ℕ}
    (hinj : ∀ a b a' b', H.Adj a b → H.Adj a' b' → q a + q b = q a' + q b' → s(a, b) = s(a', b'))
    (hlt : ∀ a b, H.Adj a b → q a + q b < s) (hsurj : ∀ t < s, ∃ a b, H.Adj a b ∧ q a + q b = t) (g : ℕ → ℕ) :
    ∑ x ∈ arcs H c, g (q x.1 + q x.2) = ∑ t ∈ range s, g t := by
  refine sum_nbij (fun x => q x.1 + q x.2) ?_ ?_ ?_ fun _ _ => rfl
  · intro x hx; exact mem_range.2 (hlt _ _ (mem_arcs.1 hx).1)
  · rintro ⟨a, b⟩ hx ⟨a', b'⟩ hy h
    have hx := mem_arcs.1 hx
    have hy := mem_arcs.1 hy
    rcases Sym2.eq_iff.1 (hinj _ _ _ _ hx.1 hy.1 h) with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact Prod.ext h1 h2
    · refine absurd ?_ (hc _ _ hx.1)
      dsimp only at h1 h2 hx hy ⊢
      rw [hx.2, h2, hy.2]
  · intro t ht
    obtain ⟨a, b, hab, h⟩ := hsurj t (mem_range.1 ht)
    cases ha : c a
    · have : c b = true := by have := hc a b hab; cases hb : c b <;> simp_all
      exact ⟨(b, a), mem_arcs.2 ⟨hab.symm, this⟩, by dsimp only; omega⟩
    · exact ⟨(a, b), mem_arcs.2 ⟨hab, ha⟩, h⟩

/-- In an α-labelling of a connected graph every sum `0, …, n-2` occurs. -/
theorem PosAlpha.sum_surj {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected)
    {t : ℕ} (ht : t + 1 < Fintype.card V) : ∃ a b, G.Adj a b ∧ p a + p b = t := by
  classical
  let S : Sym2 V → ℕ := Sym2.lift ⟨fun a b => p a + p b, fun a b => Nat.add_comm _ _⟩
  have hsub : S '' G.edgeSet ⊆ (range (Fintype.card V - 1) : Set ℕ) := by
    rintro _ ⟨e, he, rfl⟩
    induction e with | _ a b
    have := h.sum_lt (a := a) (b := b) he
    simp only [S, Sym2.lift_mk, coe_range, Set.mem_Iio]; omega
  have hinj : Set.InjOn S G.edgeSet := by
    intro e he e' he' hs
    induction e with | _ a b
    induction e' with | _ a' b'
    exact h.sums a b a' b' he he' hs
  have h1 := hG.card_vert_le_card_edgeSet_add_one
  rw [Nat.card_eq_fintype_card, Nat.card_coe_set_eq, ← hinj.ncard_image] at h1
  have h2 : S '' G.edgeSet = (range (Fintype.card V - 1) : Set ℕ) := by
    refine Set.eq_of_subset_of_ncard_le hsub ?_ (Set.toFinite _)
    rw [Set.ncard_coe_finset, card_range]; omega
  have h3 : t ∈ S '' G.edgeSet := by rw [h2]; simp only [coe_range, Set.mem_Iio]; omega
  obtain ⟨e, he, h4⟩ := h3
  induction e with | _ a b
  exact ⟨a, b, he, h4⟩

/-- `∑ deg v * p v = 0 + 1 + … + (n-2)`. -/
theorem PosAlpha.sum_deg {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected) :
    ∑ v, deg G v * p v = ∑ t ∈ range (Fintype.card V - 1), t := by
  rw [sum_deg_mul h.proper]
  exact sum_arcs h.proper h.sums (fun a b hab => by have := h.sum_lt hab; omega)
    (fun t ht => h.sum_surj hG (by omega)) id

/-- The degrees in one class add up to `n - 1`. -/
theorem PosAlpha.sum_deg_cls {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected)
    (β : Bool) : ∑ v, deg G v * (if c v = β then 1 else 0) = Fintype.card V - 1 := by
  rw [sum_deg_mul h.proper]
  have h1 := sum_arcs (s := Fintype.card V - 1) h.proper h.sums (fun a b hab => by have := h.sum_lt hab; omega)
    (fun t ht => h.sum_surj hG (show t + 1 < Fintype.card V by omega)) (fun _ => 1)
  rw [sum_const, sum_const, card_range, smul_eq_mul, mul_one, smul_eq_mul, mul_one] at h1
  rw [← h1, card_eq_sum_ones]
  refine sum_congr rfl fun x hx => ?_
  have := h.proper _ _ (mem_arcs.1 hx).1
  revert this
  cases c x.1 <;> cases c x.2 <;> cases β <;> simp

/-- The positions in one class add up to `0 + 1 + … + (size - 1)`. -/
theorem PosAlpha.sum_cls {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (β : Bool) :
    ∑ v ∈ univ.filter (fun v => c v = β), p v = ∑ t ∈ range (cls c β), t := by
  classical
  have hinj : Set.InjOn p (univ.filter fun v => c v = β : Finset V) := by
    intro x hx y hy hxy
    simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hx hy
    exact h.inj x y (hx.trans hy.symm) hxy
  have himg : (univ.filter fun v => c v = β).image p = range (cls c β) := by
    refine eq_of_subset_of_card_le ?_ ?_
    · intro t ht
      obtain ⟨v, hv, rfl⟩ := mem_image.1 ht
      have := h.lt v
      rw [(mem_filter.1 hv).2] at this
      exact mem_range.2 this
    · rw [card_image_of_injOn hinj, card_range]; rfl
  rw [← himg, sum_image hinj]

theorem PosAlpha.sum_all {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) :
    ∑ v, p v = ∑ t ∈ range (cls c true), t + ∑ t ∈ range (cls c false), t := by
  rw [← h.sum_cls, ← h.sum_cls, ← sum_filter_add_sum_filter_not univ (fun v => c v = true)]
  simp

/-- **Balance identity** (note, Proposition 2).  `2 * p v - (size of the class - 1)` is twice the distance of `v` from
the middle of its class. -/
theorem balance {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected) :
    ∑ v, ((deg G v : ℤ) - 1) * (2 * p v - (cls c (c v) - 1)) = 0 := by
  have hx : ∀ v, (2 * p v - (cls c (c v) - 1) : ℤ) = p v - flip c p v := by
    intro v; have := h.lt v; simp only [flip]; omega
  have h1 := h.sum_deg hG
  rw [← h.flip.sum_deg hG] at h1
  have h2 := h.sum_all
  rw [← h.flip.sum_all] at h2
  have h1 : (∑ v, (deg G v : ℤ) * p v) = ∑ v, (deg G v : ℤ) * flip c p v := by exact_mod_cast h1
  have h2 : (∑ v, (p v : ℤ)) = ∑ v, (flip c p v : ℤ) := by exact_mod_cast h2
  simp only [hx, sub_mul, mul_sub, one_mul, sum_sub_distrib]
  rw [h1, h2]; exact sub_self _

/-! ## Consequences -/

/-- Shiue–Lu 2012, equation (3). -/
theorem shiueLu3 : Classical.ShiueLu2012_equation3 := by
  intro V _ T c p s hT h hs
  have hf := h.flip
  -- the label of an edge is 1 + the two depths
  have key : ∀ a b, T.Adj a b → flip c p a + flip c p b + 1 = Fintype.card V - 1 - (p a + p b) := by
    intro a b hab
    have := h.lt a; have := h.lt b
    have h3 := cls_add' c (c a)
    have h4 : c b = !c a := by have := h.proper a b hab; cases ha : c a <;> cases hb : c b <;> simp_all
    rw [← h4] at h3
    simp only [flip]; omega
  have hp : Proper (Classical.shortest T p s) c := fun a b hab => h.proper a b hab.1
  change ∑ v, deg (Classical.shortest T p s) v * flip c p v = _
  rw [sum_deg_mul hp, ← Finset.sum_range_id]
  refine sum_arcs hp (fun a b a' b' x y => hf.sums a b a' b' x.1 y.1) (fun a b hab => ?_) (fun t ht => ?_) id
  · have := key a b hab.1; have := hab.2; omega
  · obtain ⟨a, b, hab, e⟩ := hf.sum_surj hT.1 (show t + 1 < _ by omega)
    exact ⟨a, b, ⟨hab, by have := key a b hab; omega⟩, e⟩

/-- The colouring of a connected graph is unique up to a swap, so any proper colouring may be used. -/
theorem PosAlpha.recolor {G : SimpleGraph V} {c c' : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) (hG : G.Connected)
    (hc' : Proper G c') : PosAlpha G c' p := by
  have e : ∀ v w, c' v = c' w ↔ c v = c w := fun v w =>
    (hc'.iff_even hG w v).trans (h.proper.iff_even hG w v).symm
  refine ⟨hc', fun v => ?_, fun v w hvw => h.inj v w ((e v w).1 hvw), h.sums⟩
  have := h.lt v
  have h2 : cls c' (c' v) = cls c (c v) := by simp only [cls, e]
  omega

/-- Brinkmann et al. 2012, Theorem 1.1, for trees. -/
theorem brinkmann11 : Classical.Brinkmann2012_Theorem11 := by
  rintro V _ T hT ⟨c, hc, hodd, hpar⟩ ⟨f, hf, g, hg⟩
  obtain ⟨p, h⟩ : ∃ p, PosAlpha T c p := ⟨_, (IsAlpha.posAlpha hf hg).recolor hT.1 hc⟩
  have h1 := h.sum_deg hT.1
  -- modulo 2 only the odd class counts, each node of it once
  have h2 : (∑ v, deg T v * p v) % 2 = (∑ v ∈ univ.filter (fun v => c v = true), p v) % 2 := by
    rw [sum_filter, sum_nat_mod, sum_nat_mod (f := fun v => if c v = true then p v else 0)]
    congr 1
    refine sum_congr rfl fun v _ => ?_
    split_ifs with hv
    · rw [Nat.mul_mod, Nat.odd_iff.1 ((hodd v).1 hv), one_mul, Nat.mod_mod]
    · rw [Nat.mul_mod, Nat.even_iff.1 (Nat.not_odd_iff_even.1 fun o => hv ((hodd v).2 o))]; simp
  have h3 : (Fintype.card V - 1) % 2 = 0 := by
    rw [← h.sum_deg_cls hT.1 false]
    refine Nat.even_iff.1 (even_sum _ fun v _ => ?_)
    split_ifs with hv
    · rw [mul_one]
      exact Nat.not_odd_iff_even.1 fun o => by rw [(hodd v).2 o] at hv; exact absurd hv (by decide)
    · simp
  rw [h.sum_cls, h1, Finset.sum_range_id, Finset.sum_range_id] at h2
  have hn : 0 < Fintype.card V := Fintype.card_pos_iff.2 hT.1.nonempty
  refine hpar (h2.symm.trans ?_)
  obtain ⟨k, hk⟩ := Nat.dvd_of_mod_eq_zero h3
  obtain hn : Fintype.card V = 2 * k + 1 := by omega
  rw [hn]
  rcases k with _ | k
  · rfl
  · have e1 : (2 * (k + 1) + 1 - 1) * (2 * (k + 1) + 1 - 1 - 1) = 2 * ((k + 1) * (2 * k + 1)) := by
      rw [show 2 * (k + 1) + 1 - 1 - 1 = 2 * k + 1 by omega, show 2 * (k + 1) + 1 - 1 = 2 * (k + 1) by omega]; ring
    have e2 : (2 * (k + 1) + 1) * (2 * (k + 1) + 1 - 1) = 2 * ((k + 1) * (2 * k + 1) + 2 * (k + 1)) := by
      rw [show 2 * (k + 1) + 1 - 1 = 2 * (k + 1) by omega]; ring
    rw [e1, e2, Nat.mul_div_cancel_left _ (by decide), Nat.mul_div_cancel_left _ (by decide)]
    omega

theorem deg_path (n : ℕ) (v : Fin (n + 1)) :
    deg (pathGraph (n + 1)) v + (if v = 0 then 1 else 0) + (if v = Fin.last n then 1 else 0) = 2 := by
  classical
  have h1 : (pathGraph (n + 1)).neighborSet v =
      ((univ.filter fun w : Fin (n + 1) => w.1 + 1 = v.1) ∪ (univ.filter fun w : Fin (n + 1) => w.1 = v.1 + 1) :
        Finset (Fin (n + 1))) := by
    ext w; simp only [mem_neighborSet, pathGraph_adj, coe_union, coe_filter, mem_univ, true_and, Set.mem_union,
      Set.mem_ofPred_eq]; omega
  have hv := v.2
  have h2 : (univ.filter fun w : Fin (n + 1) => w.1 + 1 = v.1).card + (if v = 0 then 1 else 0) = 1 := by
    split_ifs with h
    · subst h; simp
    · have h0 : v.1 ≠ 0 := fun e => h (Fin.ext e)
      rw [card_eq_one.2 ⟨⟨v.1 - 1, by omega⟩, ?_⟩]
      ext w; simp only [mem_filter, mem_univ, true_and, mem_singleton, Fin.ext_iff]; omega
  have h3 : (univ.filter fun w : Fin (n + 1) => w.1 = v.1 + 1).card + (if v = Fin.last n then 1 else 0) = 1 := by
    split_ifs with h
    · subst h
      rw [card_eq_zero.2 (filter_eq_empty_iff.2 fun w _ => by have := w.2; simp only [Fin.val_last]; omega)]
    · have h0 : v.1 ≠ n := fun e => h (Fin.ext e)
      rw [card_eq_one.2 ⟨⟨v.1 + 1, by omega⟩, ?_⟩]
      ext w; simp only [mem_filter, mem_univ, true_and, mem_singleton, Fin.ext_iff]
  rw [deg, h1, Set.ncard_coe_finset, card_union_of_disjoint]
  · omega
  · rw [Finset.disjoint_left]; intro w; simp only [mem_filter, mem_univ, true_and]; omega

/-- Kotzig 1973 via Cattell 2007, Lemma 1. -/
theorem kotzig_pathEnds : Classical.Kotzig1973_pathEnds := by
  intro n c p h
  have hG := connected_pathGraph_add_one n
  -- the two ends have classes of equal size
  have hsz : cls c (c 0) = cls c (c (Fin.last n)) := by
    by_cases e : c 0 = c (Fin.last n)
    · rw [e]
    have cnt : ∀ β, n + (if c 0 = β then 1 else 0) + (if c (Fin.last n) = β then 1 else 0) = 2 * cls c β := by
      intro β
      have h1 := h.sum_deg_cls hG β
      rw [Fintype.card_fin, Nat.add_sub_cancel] at h1
      have h2 : ∑ v, (deg (pathGraph (n + 1)) v + (if v = 0 then 1 else 0) + (if v = Fin.last n then 1 else 0)) *
          (if c v = β then 1 else 0) = 2 * cls c β := by
        simp only [deg_path, ← mul_sum, cls, card_filter]
      simp only [add_mul, sum_add_distrib, h1, ite_mul, one_mul, zero_mul, sum_ite_eq', mem_univ, ite_true] at h2
      exact h2
    have a := cnt (c 0)
    have b := cnt (c (Fin.last n))
    simp only [e, Ne.symm e, ite_true, ite_false] at a b
    omega
  have hb := balance h hG
  have h2 : ∀ v : Fin (n + 1), ((deg (pathGraph (n + 1)) v : ℤ) - 1) =
      1 - (if v = 0 then 1 else 0) - (if v = Fin.last n then 1 else 0) := by
    intro v; have := deg_path n v; split_ifs at this ⊢ <;> omega
  have hx : ∀ v, (2 * p v - (cls c (c v) - 1) : ℤ) = p v - flip c p v := by
    intro v; have := h.lt v; simp only [flip]; omega
  have h3 := h.sum_all
  rw [← h.flip.sum_all] at h3
  have h3 : (∑ v, (p v : ℤ)) = ∑ v, (flip c p v : ℤ) := by exact_mod_cast h3
  simp only [h2, hx, sub_mul, one_mul, ite_mul, zero_mul, sum_sub_distrib, sum_ite_eq', mem_univ, ite_true, h3] at hb
  have l0 := h.lt 0
  have l1 := h.lt (Fin.last n)
  simp only [posDepth, negDepth, flip] at hb ⊢
  omega

end GT

#print axioms GT.balance
#print axioms GT.shiueLu3
#print axioms GT.brinkmann11
#print axioms GT.kotzig_pathEnds
