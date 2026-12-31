import TwoStars.Tree

/-!
# The nodes of a piece in an order with parents first
-/

open Finset

namespace TwoStars

namespace Rooted

variable {N : Type} [Fintype N] [DecidableEq N] (R : Rooted N)

theorem mem_piece_top {S : Finset N} {t : N} (tS : t ∉ S) : t ∈ R.piece S t := by
  refine mem_filter.2 ⟨mem_univ _, R.le_refl t, fun y ys a b => ?_⟩
  have : y = t := R.le_eq b a.1
  exact tS (this ▸ ys)

/-- a node of a piece other than its top has its parent in the piece, one step higher -/
theorem piece_par {S : Finset N} {t z : N} (tS : t ∉ S) (h : z ∈ R.piece S t) (ne : z ≠ t) :
    R.par z ∈ R.piece S t ∧ R.d (R.par z) + 1 = R.d z ∧ R.d t < R.d z := by
  obtain ⟨_, zt, clean⟩ := mem_filter.1 h
  have dl : R.d t < R.d z := lt_of_le_of_ne zt.1 fun q => ne (R.le_eq zt q.ge)
  have zr : z ≠ R.root := fun q => by rw [q, R.d_root] at dl; omega
  have dp := R.d_par z zr
  have pt : R.le (R.par z) t := R.le_linear (R.le_par z zr) zt (by omega)
  refine ⟨mem_filter.2 ⟨mem_univ _, pt, fun y ys a b => ?_⟩, dp, dl⟩
  exact clean y ys (R.le_trans (R.le_par z zr) a) b

/-- an order of a piece: the top first, every other node after its parent -/
structure Order (S : Finset N) (t : N) where
  k : ℕ
  node : Fin k → N
  inj : Function.Injective node
  mem : ∀ z, z ∈ R.piece S t ↔ ∃ j, node j = z
  k0 : 0 < k
  top : node ⟨0, k0⟩ = t
  up : ℕ → ℕ
  lt : ∀ j, up (j+1) < j+1
  spec : ∀ j (h : j + 1 < k), node ⟨up (j+1), (lt j).trans h⟩ = R.par (node ⟨j+1, h⟩)

theorem exists_order {S : Finset N} {t : N} (tS : t ∉ S) : Nonempty (R.Order S t) := by
  classical
  set P := R.piece S t with hP
  set le : N → N → Bool := fun a b => decide (R.d a ≤ R.d b) with hle
  set l := P.toList.mergeSort le with hl
  have perm : l.Perm P.toList := List.mergeSort_perm _ _
  have nd : l.Nodup := perm.nodup_iff.2 P.nodup_toList
  have mem : ∀ z, z ∈ l ↔ z ∈ P := fun z => perm.mem_iff.trans mem_toList
  have sorted : l.Pairwise (fun a b => R.d a ≤ R.d b) := by
    have := List.pairwise_mergeSort (le := le)
      (fun a b c h1 h2 => by simp only [hle, decide_eq_true_eq] at *; omega)
      (fun a b => by simp only [hle, Bool.or_eq_true, decide_eq_true_eq]; omega) P.toList
    exact this.imp fun h => by simpa [hle] using h
  have tl : t ∈ l := (mem t).2 (R.mem_piece_top tS)
  have k0 : 0 < l.length := List.length_pos_of_mem tl
  have mono : ∀ (i j : Fin l.length), i ≤ j → R.d l[i.1] ≤ R.d l[j.1] := by
    intro i j ij
    rcases Nat.eq_or_lt_of_le (show i.1 ≤ j.1 from ij) with e | lt
    · simp only [e]; exact le_rfl
    · exact List.pairwise_iff_getElem.1 sorted i.1 j.1 i.2 j.2 lt
  have top : l[0] = t := by
    by_contra ne
    have h0 : l[0] ∈ P := (mem _).1 (List.getElem_mem k0)
    have a1 := (R.piece_par tS h0 ne).2.2
    obtain ⟨i, hi, e⟩ := List.getElem_of_mem tl
    have a2 := mono ⟨0, k0⟩ ⟨i, hi⟩ (Nat.zero_le _)
    simp only at a2
    rw [e] at a2
    omega
  have pex : ∀ j (h : j + 1 < l.length), ∃ i, i < j + 1 ∧ ∃ hi : i < l.length, l[i] = R.par l[j+1] := by
    intro j h
    have hz : l[j+1] ∈ P := (mem _).1 (List.getElem_mem h)
    have ne : l[j+1] ≠ t := fun e => by
      have := (List.Nodup.getElem_inj_iff nd (hi := h) (hj := k0)).1 (e.trans top.symm)
      omega
    obtain ⟨pP, dp, _⟩ := R.piece_par tS hz ne
    obtain ⟨i, hi, e⟩ := List.getElem_of_mem ((mem _).2 pP)
    refine ⟨i, ?_, hi, e⟩
    by_contra c
    have := mono ⟨j+1, h⟩ ⟨i, hi⟩ (show j+1 ≤ i by omega)
    simp only at this
    rw [e] at this
    omega
  set pf : ℕ → ℕ := fun m => match m with
    | 0 => 0
    | j+1 => if h : j + 1 < l.length then (pex j h).choose else 0 with hpf
  have lt : ∀ j, pf (j+1) < j+1 := by
    intro j
    show (if h : j + 1 < l.length then (pex j h).choose else 0) < j+1
    split
    · next h => exact (pex j h).choose_spec.1
    · omega
  refine ⟨⟨l.length, fun j => l[j.1], ?_, fun z => ?_, k0, top, pf, lt, fun j h => ?_⟩⟩
  · intro a b e
    exact Fin.ext ((List.Nodup.getElem_inj_iff nd (hi := a.2) (hj := b.2)).1 e)
  · refine (mem z).symm.trans ?_
    constructor
    · intro hz
      obtain ⟨i, hi, e⟩ := List.getElem_of_mem hz
      exact ⟨⟨i, hi⟩, e⟩
    · rintro ⟨j, rfl⟩
      exact List.getElem_mem j.2
  · have e : pf (j+1) = (pex j h).choose := dif_pos h
    obtain ⟨_, _, q⟩ := (pex j h).choose_spec
    simp only [e]
    exact q

theorem Order.card {S : Finset N} {t : N} (O : R.Order S t) : O.k = (R.piece S t).card := by
  have : R.piece S t = univ.image O.node := by
    ext z
    rw [O.mem, mem_image]
    simp
  rw [this, card_image_of_injective _ O.inj, card_univ, Fintype.card_fin]

end Rooted

end TwoStars
