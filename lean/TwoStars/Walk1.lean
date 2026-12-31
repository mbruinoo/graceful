import TwoStars.Pieces2
import TwoStars.Base0

/-!
# One tree: the run of all pieces but the last
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

/-! ## the states -/

noncomputable def UN (f : V → ℤ) : Finset ℤ := (X.D.F.Sp ∪ X.Sc).image f
noncomputable def UL (f : V → ℤ) : Finset ℤ := (inside G (X.D.F.Sp ∪ X.Sc)).image (elen f)
noncomputable def S0 (ω : X.B.Ω) (f : V → ℤ) : State := state0 X.B ω X.n' (qP c X.nV) (X.UN f) (X.UL f)
noncomputable def Sb : State := S00 X.B X.n' (qP c X.nV)
/-- the state after the start, before `S` takes anything -/
noncomputable def Se (ω : X.B.Ω) : State := state0 X.B ω X.n' (qP c X.nV) ∅ ∅
noncomputable def Gn (f : V → ℤ) : Finset ℤ := X.Sc.image f
noncomputable def Gc (f : V → ℤ) : Finset ℤ := (X.Sc \ X.D.F.E).image f

/-- the pieces of the run: all but the last -/
noncomputable def Cw (f : V → ℤ) (i : ℕ) : Piece := if i < X.len - 1 then X.Cs f i else dummy
noncomputable def rw' (i : ℕ) : ℕ := if i < X.len - 1 then X.rr i else 1
noncomputable def Kw (f : V → ℤ) (i : ℕ) : Finset (Fin (X.Cw f i).size) :=
  if h : i < X.len - 1 then
    (X.Kc f i).map (finCongr (show (X.Cs f i).size = (X.Cw f i).size by unfold Cw; rw [if_pos h])).toEmbedding
  else ∅

theorem card_Kw (f : V → ℤ) {i : ℕ} (h : i < X.len - 1) : (X.Kw f i).card = (X.Kc f i).card := by
  unfold Kw; rw [dif_pos h, card_map]

theorem Cw_eq (f : V → ℤ) {i : ℕ} (h : i < X.len - 1) : X.Cw f i = X.Cs f i := if_pos h

/-! ## the repair tests -/

abbrev Rj := Fin 3 × {x // x ∈ TwoStars.X X.D.F.M} × {x // x ∈ TwoStars.X X.D.F.M} × {x // x ∈ TwoStars.X X.D.F.M}

noncomputable def Nr : ℤ := ((X.nV / 8 : ℕ) : ℤ)

noncomputable def repD (j : Fin 3) (y0 d0 x : ℤ) : Forms :=
  if j = 0 then evenD X.B X.Nr y0 d0 else if j = 1 then firstD X.B X.Nr y0 d0 else secondD X.B X.Nr y0 d0 x

def repOK (j : Fin 3) (y0 d0 x : ℤ) : Prop :=
  Rep0 X.B X.Nr y0 d0 ∧ (j = 0 → 2 ∣ (y0 + d0))
    ∧ (j = 2 → ¬ 2 ∣ (y0 + d0) ∧ 0 < x ∧ x < X.D.F.M ∧ ¬ 2 ∣ x ∧ x ∉ badB X.D.F.M y0 d0)

noncomputable def repT (t : X.Rj) : RepSpec := by
  classical
  exact if X.repOK t.1 t.2.1.1 t.2.2.1.1 t.2.2.2.1 then (X.repD t.1 t.2.1.1 t.2.2.1.1 t.2.2.2.1).spec X.B
    else ⟨∅, fun _ => [], fun _ => 0, fun _ => 0⟩

noncomputable def repF (t : X.Rj) : ℝ := by
  classical
  exact if X.repOK t.1 t.2.1.1 t.2.2.1.1 t.2.2.2.1 then
    repφ X.B X.nV X.n' (qP c X.nV) ((X.repD t.1 t.2.1.1 t.2.2.1.1 t.2.2.2.1).spec X.B) else 0

theorem repD_ok {j : Fin 3} {y0 d0 x : ℤ} (h : X.repOK j y0 d0 x) : (X.repD j y0 d0 x).Ok X.B := by
  obtain ⟨R, h0, h2⟩ := h
  unfold repD
  split
  · next e => exact even_ok X.B R (h0 e)
  split
  · exact first_ok X.B R
  · next e0 e1 =>
    obtain ⟨a, b, c', d, e⟩ := h2 (by
      apply Fin.ext
      have a : j.1 ≠ 0 := fun h => e0 (Fin.ext h)
      have b : j.1 ≠ 1 := fun h => e1 (Fin.ext h)
      have := j.2
      show j.1 = 2
      omega)
    exact second_ok X.B R a b c' d e

theorem rep_good (t : X.Rj) : (X.repT t).Good X.B 24 := by
  classical
  unfold repT
  split
  · next h => exact Forms.spec_good (X.repD_ok h)
  · exact
      { zX := fun n hn => absurd hn (notMem_empty _), aX := fun n hn => absurd hn (notMem_empty _)
        bX := fun n hn => absurd hn (notMem_empty _), nd := fun n hn => absurd hn (notMem_empty _)
        len := fun n hn => absurd hn (notMem_empty _)
        few := fun i => by simp }

theorem rep_card (t : X.Rj) : ((X.repT t).J.card : ℝ) ≤ X.nV := by
  classical
  suffices h : (X.repT t).J.card ≤ X.nV by exact_mod_cast h
  unfold repT
  split
  swap
  · exact Nat.zero_le _
  next h =>
  have sub : ((X.repD t.1 t.2.1.1 t.2.2.1.1 t.2.2.2.1).spec X.B).J ⊆ Ico 1 X.Nr := by
    intro a ha
    have a' : a ∈ (X.repD t.1 t.2.1.1 t.2.2.1.1 t.2.2.2.1).Ts := (mem_filter.1 ha).1
    have : a ∈ Tset X.B.M X.Nr t.2.2.1.1 := by
      unfold repD at a'
      split at a'
      · exact a'
      split at a'
      · exact a'
      · exact a'
    have := Tset_mem this
    exact mem_Ico.2 ⟨this.1, this.2.2.1⟩
  refine (card_le_card sub).trans ?_
  rw [Int.card_Ico]
  unfold Nr
  omega

theorem repD_start {ω : X.B.Ω} (F : X.Facts ω) (j : Fin 3) (y0 d0 x : ℤ) (h : X.repOK j y0 d0 x) :
    repφ X.B X.nV X.n' (qP c X.nV) ((X.repD j y0 d0 x).spec X.B) - τR γ X.nV
      ≤ (((X.repD j y0 d0 x).spec X.B).tst X.B ω X.nV).ev (X.Se ω) := by
  obtain ⟨R, h0, h2⟩ := h
  have hj : j = 0 ∨ j = 1 ∨ j = 2 := by
    have := j.2
    simp only [Fin.ext_iff]
    show j.1 = 0 ∨ j.1 = 1 ∨ j.1 = 2
    omega
  rcases hj with rfl | rfl | rfl
  · have e : X.repD 0 y0 d0 x = evenD X.B X.Nr y0 d0 := if_pos rfl
    rw [e]; exact F.even y0 d0 R (h0 rfl)
  · have e : X.repD 1 y0 d0 x = firstD X.B X.Nr y0 d0 := by
      unfold repD; rw [if_neg (by decide), if_pos rfl]
    rw [e]; exact F.first y0 d0 R
  · have e : X.repD 2 y0 d0 x = secondD X.B X.Nr y0 d0 x := by
      unfold repD; rw [if_neg (by decide), if_neg (by decide)]
    obtain ⟨a, b, c', d, e'⟩ := h2 rfl
    rw [e]; exact F.second y0 d0 x R a b c' d e'

theorem rep_start {ω : X.B.Ω} (F : X.Facts ω) (t : X.Rj) :
    X.repF t - τR γ X.nV ≤ ((X.repT t).tst X.B ω X.nV).ev (X.Se ω) := by
  classical
  unfold repT repF
  split
  · next h => exact X.repD_start F _ _ _ _ h
  · have τ0 := X.reg.1.τ0
    have e : ((⟨∅, fun _ => [], fun _ => 0, fun _ => 0⟩ : RepSpec).tst X.B ω (X.nV:ℝ)).ev (X.Se ω) = 0 := by
      unfold Tst.ev RepSpec.tst; simp
    rw [e]; linarith

/-! ## the family of followers -/

abbrev T2 (f : V → ℤ) := Fk X.B (X.Gn f) ⊕ X.Rj

noncomputable def fol (ω : X.B.Ω) (f : V → ℤ) : X.T2 f → Tst
  | .inl t => asTst (folC X.B (X.Gn f) X.Sb t)
  | .inr t => (X.repT t).tst X.B ω X.nV

/-- the floor of a follower before the run -/
noncomputable def folF (f : V → ℤ) : X.T2 f → ℝ
  | .inl t => folφ X.B (X.Gn f) t - τR γ X.nV
  | .inr t => X.repF t - τR γ X.nV

end Ctx

end TwoStars
