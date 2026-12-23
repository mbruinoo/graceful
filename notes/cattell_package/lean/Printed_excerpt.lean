import Graceful.Failures
import Graceful.Shapes
import Graceful.Classical.Zero
import Graceful.Classical.NoAlpha
import Graceful.Classical.Kotzig

/-!
# Printed against repaired

For every statement of `Graceful/Classical/` that needed a repair: the version before the repair, and a proof that it is
false, with the witness.  The repaired version has the plain name in the file for that paper.

* `…_AsPrinted`: the wording was checked in the paper (ledger rows 208, 218).
* `…_AsQuoted`: the wording of our notes; whether the paper prints the missing condition elsewhere is not checked.
-/

open SimpleGraph Finset

namespace GT.Classical

/-! ## Cattell 2007, and Cattell's quotation of Flandrin–Fournier–Germa 1983 -/

/-- Exceptions in Theorem 2 as printed (p. 3166): the centre of the path of 5 misses only 0; none for the path of 9. -/
def CattellMissingPrinted (n v : ℕ) : Set ℕ :=
  {t | (n % 4 = 1 ∧ 1 < n ∧ (v = 0 ∨ v + 1 = n) ∧ t = n / 4) ∨ (n = 5 ∧ v = 2 ∧ t = 0) ∨
    (n = 6 ∧ (v = 1 ∨ v = 4) ∧ t = 1)}

/-- Cattell 2007, Theorem 2 (p. 3166). -/
def Cattell2007_Theorem2_AsPrinted : Prop :=
  ∀ (n : ℕ) (v : Fin n), depthSet (pathGraph n) v = {t | t < far (pathGraph n) v} \ CattellMissingPrinted n v

/-- Witness: the centre of the path of 5, position 2. -/
theorem cattell2_printed_false : ¬ Cattell2007_Theorem2_AsPrinted := by
  intro h
  have h2 : 2 ∈ depthSet (pathGraph 5) 2 := by
    rw [h 5 2]
    refine ⟨?_, by rintro (h | h | h) <;> omega⟩
    change 2 < far (pathGraph 5) 2
    rw [path5_far]; decide
  exact absurd (path5_depth h2) (by decide)

/-- Second witness: the centre of the path of 9.  The printed theorem promises position 1; it does not occur. -/
theorem cattell2_printed_path9 : 1 ∈ {t | t < far (pathGraph 9) 4} \ CattellMissingPrinted 9 4 ∧
    1 ∉ depthSet (pathGraph 9) 4 := by
  refine ⟨⟨?_, by rintro (h | h | h) <;> omega⟩, path9_not1⟩
  change 1 < far (pathGraph 9) 4
  rw [path9_far]; decide

/-- Cattell 2007, Corollary 1 (p. 3168), for the centre of the path of 5: every label but 0 and 4 in an
α-labelling. -/
