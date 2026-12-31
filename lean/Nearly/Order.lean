import Mathlib

/-!
# Theorem A: numbering a tree along a growing order

One colour is counted up from `0`, the other down from `n - 1`.  If at most `w` edges ever join "already met" to "not
yet met", then the `k`-th shortest edge has length between `k` and `k + w - 1`.
(`notes/proofs/exact_blocks_B_31dec.md`, section 1.)
-/

open SimpleGraph Finset

namespace Nearly

/-- The length of an edge when the nodes are numbered by `f`: the distance between the numbers at its two ends. -/
def len {V : Type} {n : ℕ} (f : V → Fin n) : Sym2 V → ℕ :=
  Sym2.lift ⟨fun u v => Nat.dist (f u) (f v), fun _ _ => Nat.dist_comm _ _⟩

@[simp] theorem len_mk {V : Type} {n : ℕ} (f : V → Fin n) (u v : V) : len f s(u, v) = Nat.dist (f u) (f v) := rfl

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

theorem theoremA {n : ℕ} (hn : Fintype.card V = n) (hG : G.IsTree) (e : Fin n ≃ V) (par : Fin n → Fin n)
    (hpar : ∀ i : Fin n, 0 < i.val → par i < i ∧ G.Adj (e i) (e (par i))) (w : ℕ)
    (hw : ∀ K, 1 ≤ K → K < n → (univ.filter fun i : Fin n => K ≤ i.val ∧ (par i).val < K).card ≤ w) :
    ∃ f : V ≃ Fin n, ∀ k, 1 ≤ k → k ≤ n - 1 →
      (G.edgeFinset.filter fun d => len f d ≤ k - 1).card ≤ k - 1 ∧
      min k (n - 1) ≤ (G.edgeFinset.filter fun d => len f d ≤ k - 1 + w).card := by
  obtain ⟨c⟩ := hG.isAcyclic.colorable_two
  set col : Fin n → Bool := fun i => decide (c (e i) = 1) with hcol
  have colne : ∀ i : Fin n, 0 < i.val → col i ≠ col (par i) := by
    intro i hi
    have ne := c.valid (hpar i hi).2
    have two : ∀ x y : Fin 2, x ≠ y → ¬ (x = 1 ↔ y = 1) := by decide
    simpa [hcol] using two _ _ ne
  -- how many of the first `K` nodes have colour `b`
  set N : Bool → ℕ → ℕ := fun b K => (univ.filter fun j : Fin n => j.val < K ∧ col j = b).card with hN
  have Nsum : ∀ K, K ≤ n → N false K + N true K = K := by
    intro K hK
    have h := card_filter_add_card_filter_not (s := univ.filter fun j : Fin n => j.val < K) (fun j => col j = false)
    rw [filter_filter, filter_filter] at h
    have e2 : (univ.filter fun j : Fin n => j.val < K ∧ ¬ col j = false)
        = univ.filter fun j : Fin n => j.val < K ∧ col j = true := filter_congr fun j _ => by simp
    rw [e2, Fin.card_filter_val_lt, min_eq_right hK] at h
    exact h
  have Nmono : ∀ b K L, K ≤ L → N b K ≤ N b L := fun b K L h =>
    card_le_card fun j hj => by
      rw [mem_filter] at hj ⊢
      exact ⟨hj.1, lt_of_lt_of_le hj.2.1 h, hj.2.2⟩
  have Nstrict : ∀ (j : Fin n) K, j.val < K → N (col j) j.val < N (col j) K := by
    intro j K h
    refine card_lt_card ⟨fun x hx => ?_, fun hs => ?_⟩
    · rw [mem_filter] at hx ⊢
      exact ⟨hx.1, by omega, hx.2.2⟩
    · have := hs (mem_filter.2 ⟨mem_univ j, h, rfl⟩)
      rw [mem_filter] at this
      exact lt_irrefl _ this.2.1
  -- the numbering
  set val : Fin n → ℕ := fun i => if col i = true then n - 1 - N true i.val else N false i.val with hval
  have low : ∀ i : Fin n, col i = false → val i < N false n := fun i h => by
    have := Nstrict i n i.isLt
    rw [h] at this
    simpa [hval, h] using this
  have high : ∀ i : Fin n, col i = true → N false n ≤ val i ∧ val i + N true i.val = n - 1 := fun i h => by
    have h1 := Nstrict i n i.isLt
    rw [h] at h1
    have h2 := Nsum n le_rfl
    simp only [hval, h, if_pos]
    omega
  have valn : ∀ i, val i < n := fun i => by
    have := i.isLt
    cases h : col i
    · have := low i h
      have := Nsum n le_rfl
      omega
    · have := (high i h).2
      omega
  have valinj : Function.Injective fun i => (⟨val i, valn i⟩ : Fin n) := by
    intro i j h
    have h : val i = val j := Fin.val_eq_of_eq h
    have same : col i = col j := by
      cases hi : col i <;> cases hj : col j
      · rfl
      · have := low i hi; have := (high j hj).1; omega
      · have := low j hj; have := (high i hi).1; omega
      · rfl
    have eqN : N (col i) i.val = N (col i) j.val := by
      cases hi : col i
      · simpa [hval, hi, ← same] using h
      · have h1 := (high i hi).2
        have h2 := (high j (same ▸ hi)).2
        omega
    rcases lt_trichotomy i.val j.val with l | l | l
    · have := Nstrict i j.val l
      omega
    · exact Fin.ext l
    · have := Nstrict j i.val l
      rw [← same] at this
      omega
  let g : Fin n ≃ Fin n := Equiv.ofBijective _ (Finite.injective_iff_bijective.1 valinj)
  set f : V ≃ Fin n := e.symm.trans g with hf
  have fval : ∀ i, (f (e i)).val = val i := fun i => by simp [hf, g]
  refine ⟨f, ?_⟩
  -- the edges are those from the later nodes to their parents
  set S : Finset (Fin n) := univ.filter fun i => 0 < i.val with hS
  set edge : Fin n → Sym2 V := fun i => s(e i, e (par i)) with hedge
  have inj : Set.InjOn edge S := by
    intro i hi j hj h
    rw [hS, coe_filter] at hi hj
    rcases Sym2.eq_iff.1 h with h | h
    · exact e.injective h.1
    · have a := (hpar i hi.2).1
      have b := (hpar j hj.2).1
      have x : i = par j := e.injective h.1
      have y : par i = j := e.injective h.2
      rw [y] at a
      rw [← x] at b
      exact absurd (lt_trans a b) (lt_irrefl _)
  intro k k1 kn
  have Sc : S.card = n - 1 := by
    have h := card_filter_add_card_filter_not (s := (univ : Finset (Fin n))) (fun i => i.val < 1)
    have e1 : (univ.filter fun i : Fin n => ¬ i.val < 1) = S := filter_congr fun i _ => by omega
    rw [e1, Fin.card_filter_val_lt, card_univ, Fintype.card_fin] at h
    omega
  have edges : G.edgeFinset = S.image edge := by
    symm
    refine eq_of_subset_of_card_le (fun d hd => ?_) ?_
    · obtain ⟨i, hi, rfl⟩ := mem_image.1 hd
      rw [mem_filter] at hi
      rw [mem_edgeFinset, hedge, mem_edgeSet]
      exact (hpar i hi.2).2
    · rw [card_image_of_injOn inj, Sc]
      have := hG.card_edgeFinset
      omega
  have count : ∀ t, (G.edgeFinset.filter fun d => len f d ≤ t).card = (S.filter fun i => len f (edge i) ≤ t).card := by
    intro t
    rw [edges, filter_image, card_image_of_injOn (inj.mono (coe_subset.2 (filter_subset _ _)))]
  have split : ∀ t, (S.filter fun i => len f (edge i) ≤ t).card + (S.filter fun i => t < len f (edge i)).card = n - 1 := by
    intro t
    have h := card_filter_add_card_filter_not (s := S) (fun i => len f (edge i) ≤ t)
    have e1 : (S.filter fun i => ¬ len f (edge i) ≤ t) = S.filter fun i => t < len f (edge i) :=
      filter_congr fun i _ => not_le
    rwa [e1, Sc] at h
  -- the length of an edge, from its low end `a` and its high end `b`
  have length : ∀ i : Fin n, 0 < i.val → ∃ a b : Fin n, (a = i ∧ b = par i ∨ a = par i ∧ b = i) ∧
      col a = false ∧ col b = true ∧ len f (edge i) + N false a.val + N true b.val = n - 1 := by
    intro i hi
    have key : ∀ a b : Fin n, col a = false → col b = true →
        Nat.dist (val a) (val b) + N false a.val + N true b.val = n - 1 := by
      intro a b ha hb
      have h1 := low a ha
      have h2 := high b hb
      have e1 : val a = N false a.val := by simp [hval, ha]
      rw [Nat.dist_eq_sub_of_le (by omega)]
      omega
    have len_i : len f (edge i) = Nat.dist (val i) (val (par i)) := by
      rw [hedge, len_mk, fval, fval]
    have ne := colne i hi
    cases h : col i
    · have hp : col (par i) = true := by
        rw [h] at ne; revert ne; cases col (par i) <;> simp
      exact ⟨i, par i, Or.inl ⟨rfl, rfl⟩, h, hp, by rw [len_i]; exact key _ _ h hp⟩
    · have hp : col (par i) = false := by
        rw [h] at ne; revert ne; cases col (par i) <;> simp
      exact ⟨par i, i, Or.inr ⟨rfl, rfl⟩, hp, h, by rw [len_i, Nat.dist_comm]; exact key _ _ hp h⟩
  constructor
  · -- at least `K = n - k` edges are longer than `k - 1`
    rw [count]
    have sp := split (k - 1)
    have sub : (univ.filter fun i : Fin n => 0 < i.val ∧ i.val < n - k + 1)
        ⊆ S.filter fun i => k - 1 < len f (edge i) := by
      intro i hi
      rw [mem_filter] at hi
      obtain ⟨-, i0, iK⟩ := hi
      refine mem_filter.2 ⟨mem_filter.2 ⟨mem_univ _, i0⟩, ?_⟩
      obtain ⟨a, b, ab, ha, hb, l⟩ := length i i0
      have pl : (par i).val < i.val := (hpar i i0).1
      set K := n - k with hK
      have sK := Nsum K (by omega)
      have : N false a.val + N true b.val < K := by
        rcases Nat.lt_or_ge i.val K with h | h
        · have h1 := Nstrict a K (by rcases ab with ⟨x, _⟩ | ⟨x, _⟩ <;> rw [x] <;> omega)
          have h2 := Nstrict b K (by rcases ab with ⟨_, x⟩ | ⟨_, x⟩ <;> rw [x] <;> omega)
          rw [ha] at h1
          rw [hb] at h2
          omega
        · have iK' : i.val = K := by omega
          rcases ab with ⟨x, y⟩ | ⟨x, y⟩
          · have h2 := Nstrict b i.val (by rw [y]; exact pl)
            rw [hb] at h2
            rw [x]; rw [iK'] at h2 ⊢; omega
          · have h1 := Nstrict a i.val (by rw [x]; exact pl)
            rw [ha] at h1
            rw [y]; rw [iK'] at h1 ⊢; omega
      omega
    have size : (univ.filter fun i : Fin n => 0 < i.val ∧ i.val < n - k + 1).card = n - k := by
      have h := card_filter_add_card_filter_not (s := univ.filter fun i : Fin n => i.val < n - k + 1)
        (fun i => i.val < 1)
      rw [filter_filter, filter_filter] at h
      have e1 : (univ.filter fun i : Fin n => i.val < n - k + 1 ∧ i.val < 1) = univ.filter fun i : Fin n => i.val < 1 :=
        filter_congr fun i _ => by omega
      have e2 : (univ.filter fun i : Fin n => i.val < n - k + 1 ∧ ¬ i.val < 1)
          = univ.filter fun i : Fin n => 0 < i.val ∧ i.val < n - k + 1 := filter_congr fun i _ => by omega
      rw [e1, e2, Fin.card_filter_val_lt, Fin.card_filter_val_lt] at h
      omega
    have := card_le_card sub
    omega
  · rw [min_eq_left kn, count]
    have sp := split (k - 1 + w)
    rcases Nat.lt_or_ge (k - 1 + w) (n - 1) with t | t
    swap
    · have : (S.filter fun i => k - 1 + w < len f (edge i)) = ∅ := by
        refine filter_eq_empty_iff.2 fun i hi => ?_
        rw [mem_filter] at hi
        obtain ⟨a, b, -, -, -, l⟩ := length i hi.2
        omega
      rw [this, card_empty] at sp
      omega
    set K := n - 1 - (k - 1 + w) with hK
    have K1 : 1 ≤ K := by omega
    have sK := Nsum K (by omega)
    have sub : (S.filter fun i => k - 1 + w < len f (edge i))
        ⊆ (univ.filter fun i : Fin n => 0 < i.val ∧ i.val < K)
          ∪ univ.filter fun i : Fin n => K ≤ i.val ∧ (par i).val < K := by
      intro i hi
      rw [mem_filter] at hi
      obtain ⟨hiS, long⟩ := hi
      rw [mem_filter] at hiS
      rw [mem_union, mem_filter, mem_filter]
      rcases Nat.lt_or_ge i.val K with h | h
      · exact Or.inl ⟨mem_univ _, hiS.2, h⟩
      refine Or.inr ⟨mem_univ _, h, ?_⟩
      by_contra hp
      push Not at hp
      obtain ⟨a, b, ab, ha, hb, l⟩ := length i hiS.2
      have h1 := Nmono false K a.val (by rcases ab with ⟨x, _⟩ | ⟨x, _⟩ <;> rw [x] <;> omega)
      have h2 := Nmono true K b.val (by rcases ab with ⟨_, x⟩ | ⟨_, x⟩ <;> rw [x] <;> omega)
      omega
    have size : (univ.filter fun i : Fin n => 0 < i.val ∧ i.val < K).card = K - 1 := by
      have h := card_filter_add_card_filter_not (s := univ.filter fun i : Fin n => i.val < K) (fun i => i.val < 1)
      rw [filter_filter, filter_filter] at h
      have e1 : (univ.filter fun i : Fin n => i.val < K ∧ i.val < 1) = univ.filter fun i : Fin n => i.val < 1 :=
        filter_congr fun i _ => by omega
      have e2 : (univ.filter fun i : Fin n => i.val < K ∧ ¬ i.val < 1)
          = univ.filter fun i : Fin n => 0 < i.val ∧ i.val < K := filter_congr fun i _ => by omega
      rw [e1, e2, Fin.card_filter_val_lt, Fin.card_filter_val_lt] at h
      omega
    have h1 := (card_le_card sub).trans (card_union_le _ _)
    have h2 := hw K K1 (by omega)
    omega

end Nearly
