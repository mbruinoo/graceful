import Mathlib

/-!
# Every tree: cutting into small pieces, and the order of the pieces

`notes/proofs/every_tree_B_31dec.md`, section 1.
-/

open SimpleGraph Finset

namespace Nearly

/-- **The order of the pieces.**  Sizes between `1` and `h` that add up to `M`: they can be listed so that every
beginning of the list has about its share of the total. -/
theorem good_list {α : Type} [DecidableEq α] (X : Finset α) (s : α → ℕ) (h M k : ℕ) (hk : X.card = k)
    (hM : ∑ x ∈ X, s x = M) (hs : ∀ x ∈ X, 1 ≤ s x ∧ s x ≤ h) :
    ∃ l : List α, l.Nodup ∧ l.toFinset = X ∧
      ∀ i ≤ k, i * M + k ≤ k * ((l.take i).map s).sum + M ∧ k * ((l.take i).map s).sum + M ≤ i * M + h * k := by
  have kM : k ≤ M := by
    have := card_nsmul_le_sum X s 1 (fun x hx => (hs x hx).1)
    simpa [hk, hM] using this
  have Mk : M ≤ h * k := by
    have := sum_le_card_nsmul X s h (fun x hx => (hs x hx).2)
    rw [hM, hk, smul_eq_mul, Nat.mul_comm] at this
    exact this
  have build : ∀ i ≤ k, ∃ l : List α, l.length = i ∧ l.Nodup ∧ l.toFinset ⊆ X ∧
      ∀ j ≤ i, j * M + k ≤ k * ((l.take j).map s).sum + M ∧ k * ((l.take j).map s).sum + M ≤ j * M + h * k := by
    intro i
    induction i with
    | zero =>
      intro _
      refine ⟨[], rfl, List.nodup_nil, by simp, fun j hj => ?_⟩
      obtain rfl : j = 0 := by omega
      simp only [List.take_nil, List.map_nil, List.sum_nil]
      omega
    | succ i ih =>
      intro hi
      obtain ⟨l, len, nd, sub, inv⟩ := ih (by omega)
      set P := (l.map s).sum with hP
      have Ps : ∑ x ∈ l.toFinset, s x = P := by rw [List.sum_toFinset s nd]
      have cardl : l.toFinset.card = i := by rw [List.toFinset_card_of_nodup nd, len]
      have rest : ∑ x ∈ X \ l.toFinset, s x + P = M := by rw [← Ps, ← hM]; exact sum_sdiff sub
      have restcard : (X \ l.toFinset).card = k - i := by rw [card_sdiff_of_subset sub, hk, cardl]
      have ne : (X \ l.toFinset).Nonempty := card_pos.1 (by omega)
      have now := inv i le_rfl
      rw [List.take_of_length_le len.le, ← hP] at now
      have pick : ∃ x ∈ X \ l.toFinset,
          (i + 1) * M + k ≤ k * (P + s x) + M ∧ k * (P + s x) + M ≤ (i + 1) * M + h * k := by
        by_cases c : k * P ≤ i * M
        · have : ∃ x ∈ X \ l.toFinset, M ≤ k * s x := by
            by_contra no
            push Not at no
            have h1 : ∑ x ∈ X \ l.toFinset, k * s x < ∑ x ∈ X \ l.toFinset, M :=
              sum_lt_sum_of_nonempty ne no
            rw [← mul_sum, sum_const, restcard, smul_eq_mul] at h1
            have h2 : k * (∑ x ∈ X \ l.toFinset, s x) + k * P = k * M := by rw [← mul_add, rest]
            have h3 : (k - i) * M + i * M = k * M := by rw [← add_mul]; congr 1; omega
            omega
          obtain ⟨x, hx, big⟩ := this
          have a := (hs x (mem_sdiff.1 hx).1).2
          have b : k * s x ≤ h * k := by rw [Nat.mul_comm h]; exact Nat.mul_le_mul_left _ a
          refine ⟨x, hx, ?_, ?_⟩
          · rw [mul_add, add_one_mul]; omega
          · rw [mul_add, add_one_mul]; omega
        · have : ∃ x ∈ X \ l.toFinset, k * s x < M := by
            by_contra no
            push Not at no
            have h1 : ∑ x ∈ X \ l.toFinset, M ≤ ∑ x ∈ X \ l.toFinset, k * s x := sum_le_sum no
            rw [← mul_sum, sum_const, restcard, smul_eq_mul] at h1
            have h2 : k * (∑ x ∈ X \ l.toFinset, s x) + k * P = k * M := by rw [← mul_add, rest]
            have h3 : (k - i) * M + i * M = k * M := by rw [← add_mul]; congr 1; omega
            omega
          obtain ⟨x, hx, small⟩ := this
          have a := (hs x (mem_sdiff.1 hx).1).1
          have b : k ≤ k * s x := by simpa using Nat.mul_le_mul_left k a
          refine ⟨x, hx, ?_, ?_⟩
          · rw [mul_add, add_one_mul]; omega
          · rw [mul_add, add_one_mul]; omega
      obtain ⟨x, hx, px⟩ := pick
      rw [mem_sdiff, List.mem_toFinset] at hx
      refine ⟨l ++ [x], by simp [len], ?_, ?_, fun j hj => ?_⟩
      · exact nd.append (List.nodup_singleton x) (by simpa using hx.2)
      · intro y hy
        rw [List.toFinset_append, mem_union] at hy
        rcases hy with hy | hy
        · exact sub hy
        · simp at hy; exact hy ▸ hx.1
      · rcases Nat.lt_or_ge j (i + 1) with c | c
        · rw [List.take_append_of_le_length (by omega)]
          exact inv j (by omega)
        · obtain rfl : j = i + 1 := by omega
          rw [List.take_of_length_le (by simp [len]), List.map_append, List.sum_append, List.map_singleton,
            List.sum_singleton, ← hP]
          exact px
  obtain ⟨l, len, nd, sub, inv⟩ := build k le_rfl
  exact ⟨l, nd, eq_of_subset_of_card_le sub (by rw [List.toFinset_card_of_nodup nd, len, hk]), inv⟩

/-- **The cut.**  In a rooted tree (`par` towards the root `r`, `d` the depth) there is a set `C` of at most
`n/(h+1)` nodes, and a map `T` sending each other node to the top of its piece, such that the pieces have at most
`h` nodes and an edge between two nodes outside `C` stays in one piece. -/
theorem cut {V : Type} [Fintype V] [DecidableEq V] (r : V) (par : V → V) (d : V → ℕ) (parr : par r = r)
    (dr : d r = 0) (dpar : ∀ v, v ≠ r → d (par v) + 1 = d v) (h n : ℕ) (hn : Fintype.card V = n) (hh : h < n) :
    ∃ (C : Finset V) (T : V → V), C.Nonempty ∧ C.card * (h + 1) ≤ n ∧
      (∀ v ∉ C, T v ∉ C ∧ T (T v) = T v ∧ (T v ≠ r → par (T v) ∈ C)) ∧
      (∀ x, (univ.filter fun u => u ∉ C ∧ T u = x).card ≤ h) ∧
      (∀ v ∉ C, v ≠ r → par v ∉ C → T v = T (par v)) ∧
      (r ∉ C → ∃ c ∈ C, c ≠ r ∧ par c ∉ C ∧ T (par c) = r) ∧
      (∀ v, v = r ∨ par v ∈ C → T v = v) := by
  have d0 : ∀ v, d v = 0 → v = r := by
    intro v hv
    by_contra ne
    have := dpar v ne
    omega
  have diter : ∀ i v, d (par^[i] v) = d v - i := by
    intro i
    induction i with
    | zero => intro v; rfl
    | succ i ih =>
      intro v
      have one : ∀ u, d (par u) = d u - 1 := by
        intro u
        by_cases hu : u = r
        · rw [hu, parr, dr]
        · have := dpar u hu; omega
      rw [Function.iterate_succ_apply', one, ih]; omega
  have toroot : ∀ u, par^[d u] u = r := fun u => d0 _ (by rw [diter]; omega)
  set ch : V → Finset V := fun v => univ.filter fun c => c ≠ r ∧ par c = v with hch
  set top := univ.sup d with htop
  have child : ∀ v, ∀ c ∈ ch v, d c = d v + 1 := by
    intro v c hc
    rw [hch, mem_filter] at hc
    have := dpar c hc.2.1
    rw [hc.2.2] at this
    omega
  -- what is left of the branch at `v` after cutting below it
  have dec : ∀ v, ∀ c ∈ ch v, top + 1 - d c < top + 1 - d v := by
    intro v c hc
    have a := child v c hc
    have b : d c ≤ top := le_sup (mem_univ c)
    omega
  have wf : WellFounded fun a b : V => top + 1 - d a < top + 1 - d b := (measure fun v => top + 1 - d v).wf
  set res : V → ℕ := wf.fix fun v rec => 1 + ∑ c ∈ (ch v).attach,
      if rec c.1 (dec v c.1 c.2) ≤ h then rec c.1 (dec v c.1 c.2) else 0 with hres
  have res_eq : ∀ v, res v = 1 + ∑ c ∈ ch v, if res c ≤ h then res c else 0 := by
    intro v
    rw [← sum_attach (ch v) (fun c => if res c ≤ h then res c else 0)]
    exact wf.fix_eq _ v
  set C : Finset V := univ.filter fun v => h < res v with hC
  have memC : ∀ v, v ∈ C ↔ h < res v := fun v => by simp [hC]
  set P : V → V → Prop := fun v u => ∃ i, par^[i] u = v ∧ ∀ j < i, par^[j] u ∉ C with hP
  classical
  set A : V → Finset V := fun v => univ.filter (P v) with hA
  have memA : ∀ v u, u ∈ A v ↔ ∃ i, par^[i] u = v ∧ ∀ j < i, par^[j] u ∉ C := fun v u => by simp [hA, hP]
  have Aeq : ∀ v, A v = insert v (((ch v).filter fun c => c ∉ C).biUnion A) := by
    intro v
    ext u
    rw [mem_insert, mem_biUnion, memA]
    constructor
    · intro ex
      obtain ⟨hi, av⟩ := Nat.find_spec ex
      have least := fun j (hj : j < Nat.find ex) => Nat.find_min ex hj
      rcases Nat.eq_zero_or_pos (Nat.find ex) with h0 | h0
      · rw [h0] at hi; exact Or.inl hi
      right
      set i := Nat.find ex with hidef
      set c := par^[i - 1] u with hc
      have pc : par c = v := by
        rw [hc, ← Function.iterate_succ_apply' par, show (i - 1).succ = i by omega]; exact hi
      have cr : c ≠ r := by
        intro e
        refine least (i - 1) (by omega) ⟨?_, fun j hj => av j (by omega)⟩
        rw [← hc, ← pc, e, parr]
      refine ⟨c, mem_filter.2 ⟨mem_filter.2 ⟨mem_univ _, cr, pc⟩, av _ (by omega)⟩, (memA _ _).2 ?_⟩
      exact ⟨i - 1, rfl, fun j hj => av j (by omega)⟩
    · rintro (rfl | ⟨c, hc, hu⟩)
      · exact ⟨0, rfl, fun j hj => absurd hj (Nat.not_lt_zero _)⟩
      rw [mem_filter] at hc
      obtain ⟨i, hi, av⟩ := (memA _ _).1 hu
      have pc := (mem_filter.1 hc.1).2.2
      refine ⟨i + 1, by rw [Function.iterate_succ_apply', hi, pc], fun j hj => ?_⟩
      rcases Nat.lt_or_ge j i with l | l
      · exact av j l
      · obtain rfl : j = i := by omega
        rw [hi]; exact hc.2
  have Acard : ∀ v, (A v).card = res v := by
    intro v
    induction v using wf.induction with
    | _ v ih =>
      have notin : v ∉ ((ch v).filter fun c => c ∉ C).biUnion A := by
        rw [mem_biUnion]
        rintro ⟨c, hc, hu⟩
        obtain ⟨i, hi, -⟩ := (memA _ _).1 hu
        have a := child v c (mem_filter.1 hc).1
        rw [← hi, diter] at a
        omega
      have disj : (((ch v).filter fun c => c ∉ C) : Set V).PairwiseDisjoint A := by
        intro a ha b hb ne
        change Disjoint (A a) (A b)
        rw [Finset.disjoint_left]
        intro u ua ub
        obtain ⟨i, hi, -⟩ := (memA _ _).1 ua
        obtain ⟨j, hj, -⟩ := (memA _ _).1 ub
        have x := child v a (mem_filter.1 ha).1
        have y := child v b (mem_filter.1 hb).1
        rw [← hi, diter] at x
        rw [← hj, diter] at y
        have : i = j := by omega
        exact ne (by rw [← hi, ← hj, this])
      rw [Aeq, card_insert_of_notMem notin, card_biUnion disj, res_eq, sum_filter, Nat.add_comm]
      congr 1
      refine sum_congr rfl fun c hc => ?_
      rw [ih c (dec v c hc)]
      by_cases e : res c ≤ h
      · rw [if_pos e, if_pos (by rw [memC]; omega)]
      · rw [if_neg e, if_neg (by rw [memC]; omega)]
  have Cne : C.Nonempty := by
    rw [nonempty_iff_ne_empty]
    intro e
    have all : A r = univ := by
      refine eq_univ_of_forall fun u => (memA _ _).2 ⟨d u, toroot u, fun j _ => by rw [e]; simp⟩
    have := Acard r
    rw [all, card_univ, hn] at this
    have : r ∈ C := (memC r).2 (by omega)
    rw [e] at this
    simp at this
  have Cbig : C.card * (h + 1) ≤ n := by
    have disj : (C : Set V).PairwiseDisjoint A := by
      intro a ha b hb ne
      change Disjoint (A a) (A b)
      rw [Finset.disjoint_left]
      intro u ua ub
      obtain ⟨i, hi, x⟩ := (memA _ _).1 ua
      obtain ⟨j, hj, y⟩ := (memA _ _).1 ub
      rcases lt_trichotomy i j with l | l | l
      · exact y i l (hi ▸ ha)
      · exact ne (by rw [← hi, ← hj, l])
      · exact x j l (hj ▸ hb)
    have := card_le_univ (C.biUnion A)
    rw [card_biUnion disj, hn] at this
    refine le_trans ?_ this
    have := card_nsmul_le_sum C (fun c => (A c).card) (h + 1) (fun c hc => by
      have := (memC c).1 hc
      rw [Acard]; omega)
    simpa using this
  -- the top of the piece of `v`
  have ex : ∀ v, ∃ i, par^[i] v = r ∨ par^[i + 1] v ∈ C := fun v => ⟨d v, Or.inl (toroot v)⟩
  set T : V → V := fun v => par^[Nat.find (ex v)] v with hT
  have below : ∀ v ∉ C, ∀ j ≤ Nat.find (ex v), par^[j] v ∉ C := by
    intro v hv j hj
    cases j with
    | zero => exact hv
    | succ j =>
      intro c
      exact Nat.find_min (ex v) (show j < Nat.find (ex v) by omega) (Or.inr c)
  have Ttop : ∀ v, T v = r ∨ par (T v) ∈ C := by
    intro v
    rcases Nat.find_spec (ex v) with a | a
    · exact Or.inl a
    · rw [Function.iterate_succ_apply'] at a
      exact Or.inr a
  have Tfix : ∀ x, (x = r ∨ par x ∈ C) → T x = x := by
    intro x hx
    have : Nat.find (ex x) = 0 := (Nat.find_eq_zero (ex x)).2 (by simpa using hx)
    change par^[Nat.find (ex x)] x = x
    rw [this]; rfl
  refine ⟨C, T, Cne, Cbig, fun v hv => ⟨below v hv _ le_rfl, Tfix _ (Ttop v),
    fun ne => (Ttop v).resolve_left ne⟩, fun x => ?_, fun v hv vr pv => ?_, fun rC => ?_, Tfix⟩
  · rcases (univ.filter fun u => u ∉ C ∧ T u = x).eq_empty_or_nonempty with e | ⟨w, hw⟩
    · rw [e]; simp
    rw [mem_filter] at hw
    have xC : x ∉ C := hw.2.2 ▸ below w hw.2.1 _ le_rfl
    have : (univ.filter fun u => u ∉ C ∧ T u = x) ⊆ A x := by
      intro u hu
      rw [mem_filter] at hu
      exact (memA _ _).2 ⟨_, hu.2.2, fun j hj => below u hu.2.1 j hj.le⟩
    have := card_le_card this
    rw [Acard] at this
    rw [memC] at xC
    omega
  · have step : Nat.find (ex v) = Nat.find (ex (par v)) + 1 := by
      have n0 : ¬ (par^[0] v = r ∨ par^[0 + 1] v ∈ C) := by
        rintro (a | a)
        · exact vr a
        · exact pv a
      refine (Nat.find_eq_iff _).2 ⟨?_, fun j hj => ?_⟩
      · exact Nat.find_spec (ex (par v))
      cases j with
      | zero => exact n0
      | succ j => exact Nat.find_min (ex (par v)) (show j < Nat.find (ex (par v)) by omega)
    change par^[Nat.find (ex v)] v = par^[Nat.find (ex (par v))] (par v)
    rw [step, Function.iterate_succ_apply]
  · obtain ⟨c, hc, least⟩ := exists_min_image C d Cne
    have cr : c ≠ r := fun e => rC (e ▸ hc)
    have dc := dpar c cr
    have never : ∀ j, par^[j] (par c) ∉ C := by
      intro j a
      have := least _ a
      rw [diter] at this
      omega
    have pC : par c ∉ C := never 0
    refine ⟨c, hc, cr, pC, ?_⟩
    rcases Ttop (par c) with a | a
    · exact a
    · refine absurd a ?_
      change par (par^[Nat.find (ex (par c))] (par c)) ∉ C
      rw [← Function.iterate_succ_apply' par]
      exact never _

end Nearly
