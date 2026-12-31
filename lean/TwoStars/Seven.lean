import TwoStars.Greedy
import Mathlib.Combinatorics.Hall.Basic

/-!
# Section 7: the finish goes through
-/

open Finset

namespace TwoStars

variable {M N : ℤ} {Z C : Finset ℤ}

/-- left-over numbers can be matched with left-over lengths, never `y + d = M` -/
theorem matching (M : ℤ) (Y0 D0 : Finset ℤ) (card : Y0.card = D0.card) (notone : Y0.card ≠ 1) :
    ∃ l : List (ℤ × ℤ), ((l.map Prod.fst : List ℤ) : Multiset ℤ) = Y0.val ∧
      ((l.map Prod.snd : List ℤ) : Multiset ℤ) = D0.val ∧ (∀ q ∈ l, q.1 + q.2 ≠ M) ∧
      l.Pairwise (fun p q => q.2 < p.2) := by
  have hall : ∀ s : Finset Y0, s.card ≤ (s.biUnion fun y => D0.erase (M - y.1)).card := by
    intro s
    rcases Nat.lt_trichotomy s.card 1 with c | c | c
    · omega
    · obtain ⟨y, rfl⟩ := card_eq_one.1 c
      rw [singleton_biUnion, card_singleton]
      have : 2 ≤ D0.card := by
        have : 0 < Y0.card := card_pos.2 ⟨y.1, y.2⟩
        omega
      have := pred_card_le_card_erase (s := D0) (a := M - y.1)
      omega
    · obtain ⟨a, ha, b, hb, ab⟩ := one_lt_card.1 c
      have : D0 ⊆ s.biUnion fun y => D0.erase (M - y.1) := by
        intro d hd
        rw [mem_biUnion]
        by_cases e : d = M - a.1
        · refine ⟨b, hb, mem_erase.2 ⟨fun f => ab (Subtype.ext ?_), hd⟩⟩
          omega
        · exact ⟨a, ha, mem_erase.2 ⟨e, hd⟩⟩
      refine le_trans ?_ (card_le_card this)
      rw [← card]
      exact (card_le_univ _).trans_eq (Fintype.card_coe _)
  obtain ⟨f, finj, fm⟩ := (all_card_le_biUnion_card_iff_exists_injective _).1 hall
  have fD : ∀ y, f y ∈ D0 := fun y => mem_of_mem_erase (fm y)
  have img : univ.image f = D0 := by
    refine eq_of_subset_of_card_le (fun d hd => ?_) ?_
    · obtain ⟨y, _, rfl⟩ := mem_image.1 hd; exact fD y
    · rw [card_image_of_injective _ finj, card_univ, Fintype.card_coe, card]
  have ex : ∀ d ∈ D0, ∃ y : Y0, f y = d := fun d hd => by
    rw [← img] at hd
    obtain ⟨y, _, e⟩ := mem_image.1 hd
    exact ⟨y, e⟩
  choose g hg using ex
  set ds := D0.sort (· ≥ ·) with hds
  set l : List (ℤ × ℤ) := ds.attach.map fun d => ((g d.1 ((mem_sort _).1 d.2)).1, d.1) with hl
  have lsnd : l.map Prod.snd = ds := by
    rw [hl, List.map_map]
    exact List.attach_map_subtype_val ds
  have dsv : (ds : Multiset ℤ) = D0.val := sort_eq _ _
  have lsndv : ((l.map Prod.snd : List ℤ) : Multiset ℤ) = D0.val := by rw [lsnd, dsv]
  have lne : ∀ q ∈ l, q.1 + q.2 ≠ M := by
    intro q hq
    obtain ⟨d, _, rfl⟩ := List.mem_map.1 hq
    have dD := (mem_sort _).1 d.2
    have h := (mem_erase.1 (fm (g d.1 dD))).1
    rw [hg d.1 dD] at h
    simp only
    omega
  have sorted : l.Pairwise (fun p q => q.2 < p.2) := by
    have : ds.Pairwise (fun a b => b < a) := by
      have h1 : ds.Pairwise (· ≥ ·) := pairwise_sort _ _
      have h2 : ds.Nodup := sort_nodup _ _
      exact (h1.and h2).imp fun h => lt_of_le_of_ne h.1 h.2.symm
    rw [← lsnd, List.pairwise_map] at this
    exact this
  refine ⟨l, ?_, lsndv, lne, sorted⟩
  have nd : (l.map Prod.fst).Nodup := by
    have lnd : l.Nodup := sorted.imp fun h e => by rw [e] at h; exact lt_irrefl _ h
    refine lnd.map_on fun a ha b hb e => ?_
    obtain ⟨d, _, rfl⟩ := List.mem_map.1 ha
    obtain ⟨d', _, rfl⟩ := List.mem_map.1 hb
    simp only at e
    have : d.1 = d'.1 := by
      have h := congrArg f (Subtype.ext e : g d.1 ((mem_sort _).1 d.2) = g d'.1 ((mem_sort _).1 d'.2))
      rwa [hg, hg] at h
    rw [Subtype.ext this]
  have : (l.map Prod.fst).toFinset = Y0 := by
    refine eq_of_subset_of_card_le (fun y hy => ?_) ?_
    · obtain ⟨q, hq, rfl⟩ := List.mem_map.1 (List.mem_toFinset.1 hy)
      obtain ⟨d, _, rfl⟩ := List.mem_map.1 hq
      exact (g _ _).2
    · rw [List.toFinset_card_of_nodup nd, List.length_map, card, hl, List.length_map, List.length_attach, hds,
        length_sort]
  rw [← this, List.toFinset_val, List.dedup_eq_self.2 nd]

/-- the number of odd pairs has the parity of the sum -/
theorem odd_count (l : List (ℤ × ℤ)) (h : 2 ∣ (l.map Prod.fst).sum + (l.map Prod.snd).sum) :
    Even (l.countP oddp) := by
  have : ∀ l : List (ℤ × ℤ), (2:ℤ) ∣ ((l.map Prod.fst).sum + (l.map Prod.snd).sum) - l.countP oddp := by
    intro l
    induction l with
    | nil => simp
    | cons q l ih =>
      rw [List.map_cons, List.map_cons, List.sum_cons, List.sum_cons, List.countP_cons]
      by_cases c : 2 ∣ (q.1 + q.2)
      · have : oddp q = false := by unfold oddp; simpa using c
        rw [this]; simp only [Bool.false_eq_true, if_false, add_zero]; omega
      · have : oddp q = true := by unfold oddp; simpa using c
        rw [this]; simp only [if_true]; push_cast; omega
  have := this l
  rw [even_iff_two_dvd]
  omega

/-- the other cherries -/
theorem cherries (Me : 2 ∣ M) (zone : Zone M Z) (Cr : ∀ c ∈ C, 0 < c ∧ c < M)
    (many : ∀ a ∈ C, 100 * C.card + 100 < (candCherry M Z a).card)
    {Y D : Multiset ℤ} : ∀ (S : Finset ℤ) {E H Cu P}, Built M Z C E Y D H Cu P → S ⊆ C → Disjoint Cu S →
      ∃ E' H' P', Built M Z C E' Y D H' (Cu ∪ S) P' := by
  intro S
  induction S using Finset.induction_on with
  | empty =>
    intro E H Cu P B _ _
    exact ⟨E, H, P, by rwa [union_empty]⟩
  | @insert a S aS ih =>
    intro E H Cu P B SC dj
    have aC : a ∈ C := SC (mem_insert_self _ _)
    have aCu : a ∉ Cu := fun c => disjoint_left.1 dj c (mem_insert_self _ _)
    obtain ⟨a0, aM⟩ := Cr a aC
    -- what is taken
    set Q := (H.map fun h => canon M h.1).toFinset ∪ Cu.image (canon M) with hQ
    have Qc : Q.card ≤ 3 * C.card := by
      have h1 : (H.map fun h => canon M h.1).toFinset.card ≤ 2 * Cu.card := by
        refine (Multiset.toFinset_card_le _).trans ?_
        rw [Multiset.card_map]
        have h := congrArg Multiset.card B.mv.nums
        simp only [nums, Multiset.card_map, Multiset.card_add] at h
        have h' := congrArg Multiset.card B.par
        simp only [Multiset.card_map, Multiset.card_add, Finset.card_val] at h'
        omega
      have h2 : (Cu.image (canon M)).card ≤ Cu.card := card_image_le
      have h3 := card_le_card B.CuC
      refine (card_union_le _ _).trans (by omega)
    set bad := Q.biUnion fun q => {q, M - q, mate M a q, mate M a (M - q)} with hbad
    have badc : bad.card ≤ 12 * C.card := by
      refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 4 fun q _ => card_le_four).trans ?_)
      rw [smul_eq_mul]; omega
    obtain ⟨y, yG, yb⟩ := exists_mem_notMem_of_card_lt_card
      (show bad.card < (candCherry M Z a).card by have := many a aC; omega)
    unfold candCherry at yG
    rw [mem_filter] at yG
    obtain ⟨yZ, mZ, yne⟩ := yG
    set y' := mate M a y with hy'
    have inv : mate M a y' = y := by
      rw [hy']; unfold mate; split <;> omega
    have sum : y + y' = a ∧ M ≤ 2 * a ∨ y + y' = M + a ∧ 2 * a < M := by
      rw [hy']; unfold mate
      split
      · next h => exact Or.inl ⟨by ring, h⟩
      · next h => exact Or.inr ⟨by ring, by omega⟩
    have fresh : canon M y ∉ Q ∧ canon M y' ∉ Q := by
      have key : ∀ x, canon M x ∈ Q → x ∈ bad ∧ mate M a x ∈ bad := by
        intro x hx
        have : x = canon M x ∨ x = M - canon M x := by
          unfold canon
          rcases min_choice x (M - x) with h | h <;> omega
        have m : ∀ z, (z = canon M x ∨ z = M - canon M x ∨ z = mate M a (canon M x)
            ∨ z = mate M a (M - canon M x)) → z ∈ bad := fun z h =>
          mem_biUnion.2 ⟨_, hx, by simpa only [mem_insert, mem_singleton] using h⟩
        rcases this with h | h
        · exact ⟨m x (Or.inl h), m _ (Or.inr (Or.inr (Or.inl (by rw [← h]))))⟩
        · exact ⟨m x (Or.inr (Or.inl h)), m _ (Or.inr (Or.inr (Or.inr (by rw [← h]))))⟩
      refine ⟨fun c => yb (key y c).1, fun c => yb ?_⟩
      have := (key y' c).2
      rwa [inv] at this
    have apart : canon M y ≠ canon M y' := by
      intro c
      rcases canon_eq.1 c with c | c
      · exact yne c
      · rcases sum with ⟨s, _⟩ | ⟨s, _⟩ <;> omega
    have r1 := zone.range y yZ
    have r2 := zone.range y' mZ
    set τ : Bool := decide (M ≤ 2 * a) with hτ
    have mv : Move M {(a, y), (a, y')} 0 0 {(y, τ), (y', τ)} := by
      rcases sum with ⟨s, c⟩ | ⟨s, c⟩
      · have e : y' = a - y := by omega
        rw [show τ = true by simpa [hτ] using c, e]
        exact cherry_hi (by omega) (by omega)
      · rw [show τ = false by simpa [hτ] using (by omega : ¬ M ≤ 2 * a)]
        exact cherry_lo s r1.2 r2.2
    set P' := Q ∪ {canon M y, canon M y', canon M a} with hP'
    have B0 : Built M Z C E Y D H Cu Q :=
      ⟨B.mv, B.par, B.CuC, B.HZ, B.nd,
        fun h hh => mem_union_left _ (Multiset.mem_toFinset.2 (Multiset.mem_map_of_mem (fun h => canon M h.1) hh)),
        fun c hc => mem_union_right _ (mem_image_of_mem _ hc), B.even⟩
    have B' := B0.add (Cn := {a}) (P' := P') mv (by
        simp [Multiset.insert_eq_cons, ← Multiset.cons_zero])
      (by simpa using aC) (by simpa using aCu)
      (by
        intro h hh
        simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hh
        rcases hh with rfl | rfl
        exacts [yZ, mZ])
      (by simpa [Multiset.insert_eq_cons] using apart)
      (by
        intro h hh h' hh'
        have old := B0.HP h hh
        simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hh'
        rcases hh' with rfl | rfl
        exacts [fun c => fresh.1 (c ▸ old), fun c => fresh.2 (c ▸ old)])
      (by
        intro h hh
        simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at hh
        rw [hP', mem_union]
        rcases hh with rfl | rfl <;> exact Or.inr (by simp))
      (by
        intro c hc
        rw [mem_singleton] at hc
        subst hc
        exact mem_union_right _ (by simp))
      (hP' ▸ subset_union_left) (by
        simp only [Multiset.insert_eq_cons, ← Multiset.cons_zero, Multiset.countP_cons, Multiset.countP_zero]
        cases τ <;> simp [Nat.even_iff])
    simp only [add_zero] at B'
    obtain ⟨E', H', P'', B''⟩ := ih B' (fun x hx => SC (mem_insert_of_mem hx)) (by
      rw [disjoint_union_left]
      exact ⟨disjoint_of_subset_right (subset_insert _ _) dj, by simpa using aS⟩)
    refine ⟨E', H', P'', ?_⟩
    rwa [show Cu ∪ insert a S = Cu ∪ {a} ∪ S by rw [insert_eq, union_assoc]]

/-- **Section 7**: with enough candidates the finish goes through. -/
theorem finish_of_ready {Y0 D0 : Finset ℤ} {α β : ℕ} (R : Ready M N Z C Y0 D0 α β) :
    ∃ F : Multiset (ℤ × ℤ), nums F = Y0.val + Z.val ∧ lens F = D0.val + Z.val ∧
      F.map Prod.fst = Multiset.replicate α 0 + Multiset.replicate β M + C.val + C.val := by
  obtain ⟨l, lf, ls, lne, sorted⟩ := matching M Y0 D0 R.card R.notone
  have inY : ∀ q ∈ l, q.1 ∈ Y0 := fun q hq => by
    rw [← Finset.mem_val, ← lf]; exact Multiset.mem_coe.2 (List.mem_map_of_mem hq)
  have inD : ∀ q ∈ l, q.2 ∈ D0 := fun q hq => by
    rw [← Finset.mem_val, ← ls]; exact Multiset.mem_coe.2 (List.mem_map_of_mem hq)
  have par : Even (l.countP oddp) := by
    refine odd_count l ?_
    have a : (l.map Prod.fst).sum = ∑ y ∈ Y0, y := by
      rw [← Multiset.sum_coe, lf, Finset.sum_eq_multiset_sum, Multiset.map_id']
    have b : (l.map Prod.snd).sum = ∑ d ∈ D0, d := by
      rw [← Multiset.sum_coe, ls, Finset.sum_eq_multiset_sum, Multiset.map_id']
    rw [a, b]; exact R.parity
  obtain ⟨E, H, Cu, P, B⟩ := repairs R l inY inD lne sorted par
  rw [lf, ls] at B
  obtain ⟨E', H', P', B'⟩ := cherries R.Meven R.zone R.Cr R.cherry (C \ Cu) B sdiff_subset disjoint_sdiff
  rw [union_sdiff_of_subset B.CuC] at B'
  have cardH : H'.card ≤ 2 * C.card := by
    have h := congrArg Multiset.card B'.mv.nums
    simp only [nums, Multiset.card_map, Multiset.card_add] at h
    have h' := congrArg Multiset.card B'.par
    simp only [Multiset.card_map, Multiset.card_add, Finset.card_val] at h'
    omega
  have hu : H'.countP (fun h => h.2 = true) ≤ α :=
    (Multiset.countP_le_card _ _).trans (cardH.trans R.αbig)
  refine fill R.zone B'.mv B'.par B'.HZ B'.nd α β R.count hu ?_ ((Multiset.countP_le_card _ _).trans
    (cardH.trans R.βbig))
  exact (Nat.even_sub hu).2 (iff_of_true R.αeven B'.even)

end TwoStars
