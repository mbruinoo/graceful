import Mathlib

/-!
# Erdős–Ginzburg–Ziv in every finite abelian group

Among any `2k − 1` elements of an abelian group with `k` elements, some `k` add to zero.  Mathlib has the cyclic
case (`ZMod.erdos_ginzburg_ziv`); the rest is the classical passage through a subgroup and its quotient.
This is one of the two tools that the proof of (S) uses (`notes/proofs/short_B_30dec.md`, section 2); it is not needed
for `Cordial/Main.lean`, and it does not prove (S).
-/

open Finset

namespace Cordial

/-- Take `j` disjoint pieces of size `a` with sum in `B` out of a long enough list. -/
theorem exists_pieces {ι A : Type} [DecidableEq ι] [AddCommGroup A] (B : AddSubgroup A) (x : ι → A) (a : ℕ)
    (ha : 1 ≤ a) (one : ∀ s : Finset ι, 2 * a - 1 ≤ s.card → ∃ t ⊆ s, t.card = a ∧ ∑ i ∈ t, x i ∈ B) (j : ℕ) :
    ∀ s : Finset ι, (j + 1) * a - 1 ≤ s.card → ∃ P : Finset (Finset ι), P.card = j ∧
      (P : Set (Finset ι)).PairwiseDisjoint id ∧ ∀ t ∈ P, t ⊆ s ∧ t.card = a ∧ ∑ i ∈ t, x i ∈ B := by
  induction j with
  | zero => intro s _; exact ⟨∅, by simp⟩
  | succ j ih =>
    intro s hs
    have e : (j + 1 + 1) * a = (j + 1) * a + a := by ring
    have le : a ≤ (j + 1) * a := Nat.le_mul_of_pos_left a (by omega)
    obtain ⟨t, hts, htc, htB⟩ := one s (by omega)
    obtain ⟨P, hPc, hPd, hP⟩ := ih (s \ t) (by rw [card_sdiff_of_subset hts]; omega)
    have disj : ∀ u ∈ P, Disjoint t u := fun u hu =>
      disjoint_of_subset_right (hP u hu).1 disjoint_sdiff
    have tP : t ∉ P := fun h => by
      have := disjoint_self.1 (disj t h)
      rw [Finset.bot_eq_empty] at this
      rw [this, card_empty] at htc
      omega
    refine ⟨insert t P, by rw [card_insert_of_notMem tP, hPc], ?_, ?_⟩
    · rw [coe_insert]
      exact hPd.insert fun u hu _ => disj u hu
    · intro u hu
      rcases mem_insert.1 hu with rfl | hu
      · exact ⟨hts, htc, htB⟩
      · exact ⟨(hP u hu).1.trans sdiff_subset, (hP u hu).2⟩

/-- **Erdős–Ginzburg–Ziv for finite abelian groups.** -/
theorem erdos_ginzburg_ziv_abelian (A : Type) [AddCommGroup A] [Fintype A] {ι : Type} [DecidableEq ι]
    (x : ι → A) (s : Finset ι) (hs : 2 * Fintype.card A - 1 ≤ s.card) :
    ∃ t ⊆ s, t.card = Fintype.card A ∧ ∑ i ∈ t, x i = 0 := by
  classical
  induction h : Fintype.card A using Nat.strong_induction_on generalizing A ι with
  | _ k ih =>
    subst h
    by_cases cyc : IsAddCyclic A
    · let e : ZMod (Fintype.card A) ≃+ A :=
        (zmodAddCyclicAddEquiv cyc).trans (AddEquiv.refl A) |> fun f =>
          (ZMod.ringEquivCongr (Nat.card_eq_fintype_card (α := A)).symm).toAddEquiv.trans f
      obtain ⟨t, hts, htc, ht⟩ := ZMod.erdos_ginzburg_ziv (fun i => e.symm (x i)) hs
      refine ⟨t, hts, htc, e.symm.injective ?_⟩
      rw [map_sum, map_zero]; exact ht
    · have : Nontrivial A := by
        by_contra h
        rw [not_nontrivial_iff_subsingleton] at h
        exact cyc inferInstance
      obtain ⟨g, hg⟩ := exists_ne (0 : A)
      set B := AddSubgroup.zmultiples g with hB
      have mul : Fintype.card A = Fintype.card (A ⧸ B) * Fintype.card B := by
        simp only [← Nat.card_eq_fintype_card]
        exact AddSubgroup.card_eq_card_quotient_mul_card_addSubgroup B
      have B1 : 1 < Fintype.card B :=
        Fintype.one_lt_card_iff.2 ⟨⟨g, AddSubgroup.mem_zmultiples g⟩, 0, fun h => hg (congrArg Subtype.val h)⟩
      have Q1 : 1 < Fintype.card (A ⧸ B) := by
        by_contra hcon
        have : Subsingleton (A ⧸ B) := Fintype.card_le_one_iff_subsingleton.1 (by omega)
        apply cyc
        refine ⟨g, fun y => ?_⟩
        have : (y : A ⧸ B) = ((0 : A) : A ⧸ B) := Subsingleton.elim _ _
        rw [QuotientAddGroup.eq] at this
        have := B.neg_mem this
        simpa [hB, AddSubgroup.mem_zmultiples_iff] using this
      set a := Fintype.card (A ⧸ B) with ha
      set b := Fintype.card B with hb
      have ltQ : a < Fintype.card A := by rw [mul]; exact lt_mul_of_one_lt_right (by omega) B1
      have ltB : b < Fintype.card A := by rw [mul]; exact lt_mul_of_one_lt_left (by omega) Q1
      have one : ∀ u : Finset ι, 2 * a - 1 ≤ u.card → ∃ t ⊆ u, t.card = a ∧ ∑ i ∈ t, x i ∈ B := by
        intro u hu
        obtain ⟨t, htu, htc, ht⟩ := ih a ltQ (A ⧸ B) (fun i => (x i : A ⧸ B)) u hu ha.symm
        refine ⟨t, htu, htc, (QuotientAddGroup.eq_zero_iff _).1 ?_⟩
        rw [← ht]
        exact map_sum (QuotientAddGroup.mk' B) x t
      obtain ⟨P, hPc, hPd, hP⟩ := exists_pieces B x a (by omega) one (2 * b - 1) s (by
        have e1 : 2 * b - 1 + 1 = 2 * b := by omega
        have e2 : 2 * b * a = 2 * (a * b) := by ring
        rw [e1, e2, ← mul]; exact hs)
      let y : Finset ι → B := fun t => if h : ∑ i ∈ t, x i ∈ B then ⟨_, h⟩ else 0
      obtain ⟨T, hTP, hTc, hT⟩ := ih b ltB B y P (by omega) hb.symm
      have hd : (T : Set (Finset ι)).PairwiseDisjoint id := hPd.subset (by exact_mod_cast hTP)
      refine ⟨T.biUnion id, biUnion_subset.2 fun t ht => (hP t (hTP ht)).1, ?_, ?_⟩
      · rw [card_biUnion hd]
        refine (sum_const_nat (m := a) fun t ht => (hP t (hTP ht)).2.1).trans ?_
        rw [hTc, mul, mul_comm]
      · rw [sum_biUnion hd]
        have := congrArg Subtype.val hT
        rw [AddSubgroup.val_finsetSum, ZeroMemClass.coe_zero] at this
        rw [← this]
        refine sum_congr rfl fun t ht => ?_
        simp only [y, dite_eq_left (hP t (hTP ht)).2.2, id]

end Cordial
