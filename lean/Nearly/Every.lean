import Mathlib
import Nearly.EveryCut
import Nearly.EveryFill

/-!
# Every tree: the `k`-th shortest edge has length within `4√n` of `k`

`notes/proofs/every_tree_B_31dec.md`.
-/

open SimpleGraph Finset

namespace Nearly

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- The arithmetic of the constant: with `h` the least number with `2n ≤ 5h²` and `σ (h+1) ≤ n`. -/
theorem constant (n h σ : ℕ) (n18 : 18 ≤ n) (h1 : 1 ≤ h) (up : 2 * n ≤ 5 * (h * h))
    (low : 5 * ((h - 1) * (h - 1)) < 2 * n) (hσ : σ * (h + 1) ≤ n) :
    (5 * h + 1 + 2 * σ) / 2 * ((5 * h + 1 + 2 * σ) / 2) ≤ 16 * n := by
  set s := Real.sqrt n with hs
  set c := Real.sqrt (2 / 5) with hc
  have s0 : 0 ≤ s := Real.sqrt_nonneg _
  have c0 : 0 < c := Real.sqrt_pos.2 (by norm_num)
  have ss : s * s = n := Real.mul_self_sqrt (Nat.cast_nonneg _)
  have cc : c * c = 2 / 5 := Real.mul_self_sqrt (by norm_num)
  have nR : (18 : ℝ) ≤ n := by exact_mod_cast n18
  have s4 : 4 ≤ s := by nlinarith
  have c1 : c ≤ 0.633 := by nlinarith
  set x := c * s with hx
  have x0 : 0 < x := by positivity
  have xx : 5 * (x * x) = 2 * n := by
    have : x * x = (c * c) * (s * s) := by rw [hx]; ring
    rw [this, cc, ss]; ring
  have upR : (2 : ℝ) * n ≤ 5 * ((h : ℝ) * h) := by exact_mod_cast up
  have lowR : (5 : ℝ) * (((h : ℝ) - 1) * ((h : ℝ) - 1)) < 2 * n := by
    have : ((5 * ((h - 1) * (h - 1)) : ℕ) : ℝ) < ((2 * n : ℕ) : ℝ) := by exact_mod_cast low
    push_cast [Nat.cast_sub h1] at this
    exact this
  have h1R : (1 : ℝ) ≤ h := by exact_mod_cast h1
  have xh : x ≤ h := by nlinarith
  have hx1 : (h : ℝ) - 1 ≤ x := by nlinarith
  have σ0 : (0 : ℝ) ≤ σ := Nat.cast_nonneg _
  have σR : (σ : ℝ) * (h + 1) ≤ n := by exact_mod_cast hσ
  have σx : (σ : ℝ) ≤ 5 / 2 * x := by
    have a : (σ : ℝ) * x ≤ σ * (h + 1) := mul_le_mul_of_nonneg_left (by linarith) σ0
    have : (σ : ℝ) * x ≤ (5 / 2 * x) * x := by nlinarith
    exact le_of_mul_le_mul_right this x0
  have W : (5 * (h : ℝ) + 1 + 2 * σ) ≤ 8 * s := by
    have : x ≤ 0.633 * s := mul_le_mul_of_nonneg_right c1 s0
    linarith
  set E := (5 * h + 1 + 2 * σ) / 2 with hE
  have E2 : (E : ℝ) ≤ 4 * s := by
    have : ((2 * E : ℕ) : ℝ) ≤ ((5 * h + 1 + 2 * σ : ℕ) : ℝ) := by
      exact_mod_cast (show 2 * E ≤ 5 * h + 1 + 2 * σ by omega)
    push_cast at this
    linarith
  have : (E : ℝ) * E ≤ (4 * s) * (4 * s) := mul_le_mul E2 E2 (Nat.cast_nonneg _) (by linarith)
  have : (E : ℝ) * E ≤ 16 * n := by rw [← ss]; linarith
  exact_mod_cast this

/-- A tree with `n ≥ 18` nodes, `L t` edges of length at most `t`: there is a numbering with `|L t - t| ≤ E`. -/
theorem big {n : ℕ} (hn : Fintype.card V = n) (hG : G.IsTree) (n18 : 18 ≤ n) :
    ∃ (E : ℕ) (f : V ≃ Fin n), E * E ≤ 16 * n ∧ ∀ t ≤ n - 1,
      t ≤ (G.edgeFinset.filter fun d => len f d ≤ t).card + E ∧
      (G.edgeFinset.filter fun d => len f d ≤ t).card ≤ t + E := by
  classical
  have : Nontrivial V := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  obtain ⟨r⟩ : Nonempty V := inferInstance
  have hE : G.edgeFinset.card = n - 1 := by
    have := hG.card_edgeFinset
    omega
  -- the tree hung from `r`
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
        change G.dist r v = _
        rw [dist_comm, ← hp, Walk.length_cons]
      omega
  choose par par_r par_v using up
  -- the size of the pieces
  have exh : ∃ h, 2 * n ≤ 5 * (h * h) := ⟨n, by nlinarith⟩
  set h := Nat.find exh with hh
  have hup : 2 * n ≤ 5 * (h * h) := Nat.find_spec exh
  have h1 : 1 ≤ h := by
    refine Nat.pos_of_ne_zero fun e => ?_
    rw [e] at hup; omega
  have hlow : 5 * ((h - 1) * (h - 1)) < 2 * n :=
    not_le.1 (Nat.find_min exh (show h - 1 < h by omega))
  have hn' : h < n := by
    have : h ≤ n - 1 := by
      refine Nat.find_min' exh ?_
      have : 17 * (n - 1) ≤ (n - 1) * (n - 1) := Nat.mul_le_mul_right _ (by omega)
      omega
    omega
  obtain ⟨C, T, Cne, Cbig, Ttop, Tsize, Tadj, Troot, Tfix⟩ :=
    cut r par d (par_r r rfl) dr (fun v hv => (par_v v hv).2) h n hn hn'
  have C1 : 1 ≤ C.card := Cne.card_pos
  have C2 : C.card * 2 ≤ n := le_trans (Nat.mul_le_mul_left _ (by omega)) Cbig
  set M := n - C.card with hM
  set X := (univ \ C).image T with hX
  have memX : ∀ x ∈ X, x ∉ C ∧ T x = x ∧ (x ≠ r → par x ∈ C) := by
    intro x hx
    obtain ⟨v, hv, rfl⟩ := mem_image.1 hx
    exact Ttop v (mem_sdiff.1 hv).2
  have TX : ∀ v ∉ C, T v ∈ X := fun v hv => mem_image_of_mem _ (mem_sdiff.2 ⟨mem_univ _, hv⟩)
  set s : V → ℕ := fun x => (univ.filter fun u => u ∉ C ∧ T u = x).card with hs
  set k := X.card with hk
  have sM : ∑ x ∈ X, s x = M := by
    have h := card_eq_sum_card_image T (univ \ C)
    rw [card_sdiff_of_subset (subset_univ _), card_univ, hn] at h
    rw [hM, h, ← hX]
    refine sum_congr rfl fun x _ => congrArg card ?_
    ext u
    simp [and_comm]
  have sb : ∀ x ∈ X, 1 ≤ s x ∧ s x ≤ h := fun x hx =>
    ⟨card_pos.2 ⟨x, mem_filter.2 ⟨mem_univ _, (memX x hx).1, (memX x hx).2.1⟩⟩, Tsize x⟩
  have k1 : 1 ≤ k := by
    have : (univ \ C).Nonempty := card_pos.1 (by
      rw [card_sdiff_of_subset (subset_univ _), card_univ, hn]; omega)
    exact (this.image T).card_pos
  obtain ⟨l, nd, lX, order⟩ := good_list X s h M k rfl sM sb
  have llen : l.length = k := by rw [← List.toFinset_card_of_nodup nd, lX]
  set piece : V → ℕ := fun v => l.idxOf (T v) with hpiece
  set x : ℕ → V := fun i => l.getD i r with hx
  have xget : ∀ i (hi : i < k), x i = l[i]'(by omega) := fun i hi => by
    simp only [hx]; exact List.getD_eq_getElem _ _ _
  have xX : ∀ i < k, x i ∈ X := fun i hi => by
    rw [← lX, List.mem_toFinset, xget i hi]; exact List.getElem_mem _
  have xidx : ∀ i < k, l.idxOf (x i) = i := fun i hi => by
    rw [xget i hi]; exact nd.idxOf_getElem _ _
  have inl : ∀ v ∉ C, T v ∈ l := fun v hv => by
    rw [← List.mem_toFinset, lX]; exact TX v hv
  have piece_lt : ∀ v ∉ C, piece v < k := fun v hv => llen ▸ List.idxOf_lt_length_of_mem (inl v hv)
  -- the pieces listed so far
  have before : ∀ i, ∀ y ∈ l, (l.idxOf y < i ↔ y ∈ (l.take i).toFinset) := by
    intro i y hy
    rw [List.mem_toFinset, List.mem_take_iff_idxOf_lt hy]
  have takeX : ∀ i, (l.take i).toFinset ⊆ X := fun i y hy => by
    rw [← lX, List.mem_toFinset]
    exact List.mem_of_mem_take (List.mem_toFinset.1 hy)
  set A : ℕ → ℕ := fun i => (univ.filter fun u => u ∉ C ∧ piece u < i).card with hA
  have Asum : ∀ i, A i = ((l.take i).map s).sum := by
    intro i
    rw [← List.sum_toFinset s (nd.sublist (List.take_sublist _ _))]
    have h := card_eq_sum_card_fiberwise (s := univ.filter fun u => u ∉ C ∧ piece u < i) (f := T)
      (t := (l.take i).toFinset) (fun u hu => by
        rw [coe_filter] at hu
        exact (before i _ (inl u hu.2.1)).1 hu.2.2)
    change A i = _ at h
    rw [h]
    refine sum_congr rfl fun y hy => congrArg card ?_
    rw [filter_filter]
    refine filter_congr fun u _ => ⟨fun a => ⟨a.1.1, a.2⟩, fun a => ⟨⟨a.1, ?_⟩, a.2⟩⟩
    have yl : y ∈ l := by rw [← List.mem_toFinset, lX]; exact takeX i hy
    change l.idxOf (T u) < i
    rw [a.2]; exact (before i y yl).2 hy
  have Astep : ∀ i (hi : i < k), A (i + 1) = A i + s (x i) := by
    intro i hi
    rw [Asum, Asum, List.take_succ_eq_append_getElem (by omega), List.map_append, List.sum_append, xget i hi]
    simp
  have size : ∀ i < k, A i < A (i + 1) ∧ A (i + 1) ≤ A i + h := by
    intro i hi
    have := sb _ (xX i hi)
    have := Astep i hi
    omega
  have size' : ∀ i, k ≤ i → A (i + 1) = A i := by
    intro i hi
    rw [Asum, Asum, List.take_of_length_le (by omega), List.take_of_length_le (by omega)]
  -- the edges inside the pieces
  obtain ⟨c2⟩ := hG.isAcyclic.colorable_two
  set col : V → Bool := fun v => decide (c2 v = 1) with hcol
  have colne : ∀ a b, G.Adj a b → col a ≠ col b := by
    intro a b ab
    have two : ∀ x y : Fin 2, x ≠ y → ¬ (x = 1 ↔ y = 1) := by decide
    simpa [hcol] using two _ _ (c2.valid ab)
  set I : Finset V := univ.filter fun v => v ∉ C ∧ v ≠ r ∧ par v ∉ C with hI
  have hI' : ∀ v ∈ I, G.Adj v (par v) ∧ v ∉ C ∧ par v ∉ C ∧ piece (par v) = piece v ∧ col v ≠ col (par v) := by
    intro v hv
    obtain ⟨-, vC, vr, pC⟩ := mem_filter.1 hv
    have a := (par_v v vr).1
    refine ⟨a, vC, pC, ?_, colne _ _ a⟩
    change l.idxOf (T (par v)) = l.idxOf (T v)
    rw [Tadj v vC vr pC]
  have Iinj : Set.InjOn (fun v => s(v, par v)) I := by
    intro u hu v hv e
    rw [hI, coe_filter] at hu hv
    rcases Sym2.eq_iff.1 e with e | e
    · exact e.1
    · have a := (par_v u hu.2.2.1).2
      have b := (par_v v hv.2.2.1).2
      rw [e.2] at a
      rw [← e.1] at b
      omega
  have Icard : ∀ i ≤ k, (I.filter fun v => piece v < i).card + i = A i := by
    intro i hi
    have h := card_filter_add_card_filter_not (s := univ.filter fun u => u ∉ C ∧ piece u < i)
      (fun u => T u = u)
    rw [filter_filter, filter_filter] at h
    have e1 : (univ.filter fun u => (u ∉ C ∧ piece u < i) ∧ ¬ T u = u) = I.filter fun v => piece v < i := by
      rw [hI, filter_filter]
      refine filter_congr fun u _ => ?_
      constructor
      · rintro ⟨⟨uC, p⟩, ne⟩
        exact ⟨⟨uC, fun e => ne (Tfix u (Or.inl e)), fun pC => ne (Tfix u (Or.inr pC))⟩, p⟩
      · rintro ⟨⟨uC, ur, pC⟩, p⟩
        refine ⟨⟨uC, p⟩, fun e => ?_⟩
        have := (Ttop u uC).2.2 (by rw [e]; exact ur)
        rw [e] at this
        exact pC this
    have e2 : (univ.filter fun u => (u ∉ C ∧ piece u < i) ∧ T u = u) = (l.take i).toFinset := by
      ext u
      rw [mem_filter]
      constructor
      · rintro ⟨-, ⟨uC, p⟩, e⟩
        have := (before i _ (inl u uC)).1 p
        rwa [e] at this
      · intro hu
        have uX := takeX i hu
        obtain ⟨uC, e, -⟩ := memX u uX
        have ul : u ∈ l := by rw [← List.mem_toFinset, lX]; exact uX
        refine ⟨mem_univ _, ⟨uC, ?_⟩, e⟩
        change l.idxOf (T u) < i
        rw [e]; exact (before i u ul).2 hu
    rw [e1, e2, List.toFinset_card_of_nodup (nd.sublist (List.take_sublist _ _)), List.length_take, llen,
      min_eq_left hi] at h
    change _ = A i at h
    omega
  -- one chosen edge from each piece to a cut node
  have contact : ∀ y ∈ X, ∃ q c : V, G.Adj q c ∧ q ∉ C ∧ c ∈ C ∧ T q = y := by
    intro y hy
    obtain ⟨yC, Ty, yp⟩ := memX y hy
    by_cases yr : y = r
    · obtain ⟨c, cC, cr, pC, Tc⟩ := Troot (yr ▸ yC)
      exact ⟨par c, c, (par_v c cr).1.symm, pC, cC, yr ▸ Tc⟩
    · exact ⟨y, par y, (par_v y yr).1, yC, yp yr, Ty⟩
  have contact' : ∀ i, ∃ q c : V, i < k → G.Adj q c ∧ q ∉ C ∧ c ∈ C ∧ T q = x i := by
    intro i
    by_cases hi : i < k
    · obtain ⟨q, c, a⟩ := contact _ (xX i hi)
      exact ⟨q, c, fun _ => a⟩
    · exact ⟨r, r, fun h => absurd h hi⟩
  choose q c hqc using contact'
  have hq : ∀ i < k, G.Adj (q i) (c i) ∧ q i ∉ C ∧ c i ∈ C ∧ piece (q i) = i := by
    intro i hi
    obtain ⟨a, b, c', e⟩ := hqc i hi
    refine ⟨a, b, c', ?_⟩
    change l.idxOf (T (q i)) = i
    rw [e]; exact xidx i hi
  obtain ⟨f, hf⟩ := fill G hn hE C h k M (by omega) C1 h1 k1 piece piece_lt A (fun _ => rfl) size size'
    (fun i hi => by rw [Asum]; exact order i hi) col par I hI' Iinj Icard q c hq
  refine ⟨(5 * h + 1 + 2 * C.card) / 2, f, constant n h C.card n18 h1 hup hlow Cbig, fun t ht => ?_⟩
  have := hf t ht
  omega

/-- **Every tree is nearly graceful.**  Every tree on `n` nodes can be numbered `0, …, n - 1` so that, for every `k`
from `1` to `n - 1`, the `k`-th shortest edge has length within `E` of `k`, where `E² ≤ 16 n`: at most `k - 1` edges
are shorter than `k - E`, and at least `k` edges have length at most `k + E`. -/
theorem every_tree (hG : G.IsTree) :
    ∃ (E : ℕ) (f : V ≃ Fin (Fintype.card V)), E * E ≤ 16 * Fintype.card V ∧
      ∀ k, 1 ≤ k → k ≤ Fintype.card V - 1 →
        (G.edgeFinset.filter fun d => len f d + E < k).card ≤ k - 1 ∧
        min k (Fintype.card V - 1) ≤ (G.edgeFinset.filter fun d => len f d ≤ k + E).card := by
  set n := Fintype.card V with hn
  have short : ∀ (f : V ≃ Fin n) d, len f d ≤ n - 1 := by
    intro f d
    induction d using Sym2.ind with
    | _ u v =>
      have a := (f u).isLt
      have b := (f v).isLt
      rw [len_mk]
      simp only [Nat.dist]
      omega
  have all : G.edgeFinset.card = n - 1 := by
    have := hG.card_edgeFinset
    omega
  have every : ∀ (f : V ≃ Fin n) t, n - 1 ≤ t → (G.edgeFinset.filter fun d => len f d ≤ t).card = n - 1 :=
    fun f t ht => by rw [filter_true_of_mem fun d _ => (short f d).trans ht, all]
  rcases Nat.lt_or_ge n 18 with small | large
  · refine ⟨n - 1, Fintype.equivFin V, ?_, fun k k1 kn => ⟨?_, ?_⟩⟩
    · have : (n - 1) * (n - 1) ≤ 16 * (n - 1) := Nat.mul_le_mul_right _ (by omega)
      omega
    · rw [card_eq_zero.2 (filter_eq_empty_iff.2 fun d _ => by omega)]
      omega
    · rw [every _ _ (by omega)]
      omega
  obtain ⟨E, f, EE, hf⟩ := big G hn.symm hG large
  refine ⟨E, f, EE, fun k k1 kn => ⟨?_, ?_⟩⟩
  · rcases Nat.lt_or_ge E k with h | h
    swap
    · rw [card_eq_zero.2 (filter_eq_empty_iff.2 fun d _ => by omega)]
      omega
    have e : (G.edgeFinset.filter fun d => len f d + E < k)
        = G.edgeFinset.filter fun d => len f d ≤ k - E - 1 := filter_congr fun d _ => by omega
    have := (hf (k - E - 1) (by omega)).2
    rw [e]; omega
  · rcases Nat.lt_or_ge (k + E) n with h | h
    · have := (hf (k + E) (by omega)).1
      omega
    · rw [every _ _ (by omega)]
      omega

end Nearly
