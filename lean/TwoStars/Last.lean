import TwoStars.Run

/-!
# §6.6: the last piece can be drawn without collision and with one node on the wanted side

`A v` is the set of values that make (★) true, given the nodes `v` drawn before the node `s`.
-/

open Finset

namespace TwoStars

namespace Env

variable {E : Env} {C : Piece} {e P : ℝ} {r : ℕ} [Nonempty (Num E)]

theorem last_choice (T : E.Time C e P r) (s : Fin C.size) (A : (Fin s.1 → Num E) → Finset (Num E)) (q : ℝ)
    (h : ∀ v, q ≤ ∑ z ∈ A v, E.Q C s.1 v z) (col : E.Pr C (fun u => ¬ Good6 C u) < q) :
    ∃ u : Fin C.size → Num E, (∀ j : Fin C.size, 0 < E.Q C j (upto u j.1 j.2.le) (u j)) ∧ Good6 C u
      ∧ u s ∈ A (upto u s.1 s.2.le) := by
  have hit : q ≤ E.Pr C (fun u => u s ∈ A (upto u s.1 s.2.le)) := by
    have e1 : E.Pr C (fun u => u s ∈ A (upto u s.1 s.2.le))
        = ex (E.Q C) (s.1 + 1) (fun w => if w (Fin.last s.1) ∈ A (upto w s.1 (Nat.le_succ _)) then 1 else 0) := by
      unfold Pr
      refine Eq.trans ?_ (ex_upto (show s.1 + 1 ≤ C.size from s.2) (isLaw C T.pos _) _)
      rfl
    rw [e1]
    show q ≤ ex (E.Q C) s.1 (fun y => ∑ z, E.Q C s.1 y z
      * if (Fin.snoc y z : Fin (s.1+1) → Num E) (Fin.last s.1)
          ∈ A (upto (Fin.snoc y z : Fin (s.1+1) → Num E) s.1 (Nat.le_succ _)) then 1 else 0)
    have inner : ∀ y : Fin s.1 → Num E, q ≤ ∑ z, E.Q C s.1 y z
        * if (Fin.snoc y z : Fin (s.1+1) → Num E) (Fin.last s.1)
            ∈ A (upto (Fin.snoc y z : Fin (s.1+1) → Num E) s.1 (Nat.le_succ _)) then 1 else 0 := by
      intro y
      have : ∀ z, upto (Fin.snoc y z : Fin (s.1+1) → Num E) s.1 (Nat.le_succ _) = y := by
        intro z
        funext i
        unfold upto
        exact Fin.snoc_castSucc (α := fun _ => Num E) z y i
      simp only [Fin.snoc_last, this, mul_ite, mul_one, mul_zero]
      rw [sum_ite_mem, univ_inter]
      exact h y
    have := ex_le ((isLaw C T.pos C.size).mono s.2.le) (f := fun _ => q) inner
    rwa [ex_const ((isLaw C T.pos C.size).mono s.2.le)] at this
  have both : 0 < E.Pr C (fun u => u s ∈ A (upto u s.1 s.2.le) ∧ Good6 C u) := by
    have : E.Pr C (fun u => u s ∈ A (upto u s.1 s.2.le))
        ≤ E.Pr C (fun u => u s ∈ A (upto u s.1 s.2.le) ∧ Good6 C u) + E.Pr C (fun u => ¬ Good6 C u) := by
      unfold Pr
      rw [← ex_add]
      refine ex_le (isLaw C T.pos _) fun u => ?_
      by_cases a : u s ∈ A (upto u s.1 s.2.le) <;> by_cases g : Good6 C u <;> simp [a, g]
    linarith
  unfold Pr at both
  rw [ex_eq_sum] at both
  obtain ⟨u, _, pos⟩ := exists_lt_of_sum_lt (s := univ) (f := fun _ : Fin C.size → Num E => (0:ℝ))
    (by simpa using both)
  have w0 : 0 ≤ ∏ j : Fin C.size, E.Q C j (upto u j.1 j.2.le) (u j) :=
    prod_nonneg fun j _ => (isLaw C T.pos C.size).nonneg j.1 j.2 _ _
  split at pos
  swap
  · simp at pos
  next c =>
  refine ⟨u, fun j => ?_, c.2, c.1⟩
  refine lt_of_le_of_ne ((isLaw C T.pos C.size).nonneg j.1 j.2 _ _) fun z => ?_
  exact pos.ne' (prod_eq_zero (mem_univ j) z.symm)

end Env

end TwoStars
