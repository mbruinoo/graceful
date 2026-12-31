import TwoStars.Seq
import TwoStars.Strip

/-!
# The free draw on a piece, and the tests it uses (§4, §5)

`ιN`, `ιL` are the page's `ι` on numbers and on lengths, `n'` the total weight, `gs` the numbers of `S` a node touches.
`R gs` and `F x gs` are the page's tests of the same names; `Hl` is `H_ℓ`.
-/

open Finset

namespace TwoStars

structure Env where
  M : ℤ
  w : ℤ
  z : ℤ
  n' : ℝ
  ιN : ℤ → ℝ
  ιL : ℤ → ℝ

variable (E : Env)

namespace Env

/-- the lengths to `S` -/
def lens (gs : List ℤ) (y : ℤ) : List ℤ := gs.map fun g => |y - g|

def prodS (gs : List ℤ) (y : ℤ) : ℝ := ((lens gs y).map E.ιL).prod

/-- the weight of the top node -/
noncomputable def top (gs : List ℤ) (y : ℤ) : ℝ :=
  h E.M E.w E.z y / E.n' * E.ιN y * E.prodS gs y * (if (lens gs y).Nodup then 1 else 0)

/-- the weight of a child of a node on `x` -/
noncomputable def child (gs : List ℤ) (x y : ℤ) : ℝ :=
  k E.M E.w E.z x y * E.ιN y * E.ιL |x - y| * E.prodS gs y * (if (|x - y| :: lens gs y).Nodup then 1 else 0)

/-- the test `R` -/
noncomputable def Rt (gs : List ℤ) : ℝ := ∑ y ∈ X E.M, E.top gs y
/-- the test `F_x` -/
noncomputable def Ft (x : ℤ) (gs : List ℤ) : ℝ := ∑ y ∈ X E.M, E.child gs x y
/-- the test `H_ℓ`: ordered pairs of length `ℓ` -/
noncomputable def Ht (l : ℤ) (gs : List ℤ) : ℝ :=
  ∑ x ∈ X E.M, ∑ y ∈ X E.M, if |x - y| = l then
    k E.M E.w E.z x y / b E.M E.w E.z l * E.ιN x * E.ιN y * E.prodS gs x * (if (l :: lens gs x).Nodup then 1 else 0)
  else 0

/-! ## The draw -/

/-- the numbers `1 .. M-1` as a type -/
abbrev Num (E : Env) := {x : ℤ // x ∈ X E.M}

/-- a weight made into a law (uniform if the weight vanishes) -/
noncomputable def norm [Nonempty (Num E)] (f : Num E → ℝ) (z : Num E) : ℝ :=
  if ∑ u, f u = 0 then 1 / (Fintype.card (Num E) : ℝ) else f z / ∑ u, f u

theorem norm_one [Nonempty (Num E)] (f : Num E → ℝ) : ∑ z, E.norm f z = 1 := by
  unfold norm
  by_cases c : ∑ u, f u = 0
  · simp only [c, if_true, sum_const, card_univ, nsmul_eq_mul]
    have : (Fintype.card (Num E) : ℝ) ≠ 0 := Nat.cast_ne_zero.2 Fintype.card_ne_zero
    field_simp
  · simp only [c, if_false, ← sum_div]
    exact div_self c

theorem norm_nonneg [Nonempty (Num E)] (f : Num E → ℝ) (f0 : ∀ u, 0 ≤ f u) (z : Num E) : 0 ≤ E.norm f z := by
  unfold norm
  split
  · positivity
  · exact div_nonneg (f0 z) (sum_nonneg fun u _ => f0 u)

end Env

/-- a piece: nodes `0 .. size-1`, each after its parent, and the numbers of `S` each touches -/
structure Piece where
  size : ℕ
  par : ℕ → ℕ
  lt : ∀ j, par (j + 1) < j + 1
  tch : ℕ → List ℤ

namespace Env

variable (C : Piece) [Nonempty (Num E)]

/-- **the free draw** -/
noncomputable def Q : (j : ℕ) → (Fin j → Num E) → Num E → ℝ
  | 0 => fun _ z => E.norm (fun u => E.top (C.tch 0) u.1) z
  | j + 1 => fun prev z => E.norm (fun u => E.child (C.tch (j + 1)) (prev ⟨C.par (j + 1), C.lt j⟩).1 u.1) z

/-- the law of node `j` -/
noncomputable def law (j : ℕ) (x : Num E) : ℝ := ex (E.Q C) (j + 1) fun u => if u (Fin.last j) = x then 1 else 0

/-- everything is non-negative -/
structure Pos : Prop where
  w : 0 < E.w
  n' : 0 < E.n'
  ιN : ∀ x, 0 ≤ E.ιN x
  ιL : ∀ x, 0 ≤ E.ιL x

variable {E}

theorem k_nn (P : E.Pos) (x y : ℤ) : 0 ≤ k E.M E.w E.z x y := by
  unfold k
  have : (0:ℝ) ≤ E.w := by exact_mod_cast P.w.le
  split
  · positivity
  · exact le_rfl

theorem h_nn (P : E.Pos) (x : ℤ) : 0 ≤ h E.M E.w E.z x :=
  mul_nonneg (by norm_num) (sum_nonneg fun _ _ => k_nn P _ _)

theorem prodS_nn (P : E.Pos) (gs : List ℤ) (y : ℤ) : 0 ≤ E.prodS gs y := by
  unfold prodS
  refine List.prod_nonneg fun a ha => ?_
  obtain ⟨l, _, rfl⟩ := List.mem_map.1 ha
  exact P.ιL l

theorem top_nn (P : E.Pos) (gs : List ℤ) (y : ℤ) : 0 ≤ E.top gs y := by
  unfold top
  have := P.n'
  exact mul_nonneg (mul_nonneg (mul_nonneg (div_nonneg (h_nn P y) this.le) (P.ιN y)) (prodS_nn P _ _))
    (by split <;> norm_num)

theorem child_nn (P : E.Pos) (gs : List ℤ) (x y : ℤ) : 0 ≤ E.child gs x y :=
  mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (k_nn P x y) (P.ιN y)) (P.ιL _)) (prodS_nn P _ _))
    (by split <;> norm_num)

theorem isLaw (P : E.Pos) (n : ℕ) : IsLaw (E.Q C) n := by
  refine ⟨fun j _ y z => ?_, fun j _ y => ?_⟩
  · cases j with
    | zero => exact E.norm_nonneg _ (fun u => top_nn P _ _) z
    | succ j => exact E.norm_nonneg _ (fun u => child_nn P _ _ _) z
  · cases j with
    | zero => exact E.norm_one _
    | succ j => exact E.norm_one _

theorem law_top (x : Num E) : E.law C 0 x = E.norm (fun u => E.top (C.tch 0) u.1) x := by
  unfold law
  show ∑ z, E.Q C 0 Fin.elim0 z * (if (Fin.snoc (α := fun _ => Num E) Fin.elim0 z) (Fin.last 0) = x then (1:ℝ) else 0) = _
  simp only [Fin.snoc_last, mul_ite, mul_one, mul_zero, sum_ite_eq', mem_univ, if_true]
  rfl

/-- the law of a node from the law of its parent -/
theorem ex_parent (P : E.Pos) (j : ℕ) (g : Num E → ℝ) :
    ex (E.Q C) (j + 1) (fun u => g (u ⟨C.par (j + 1), C.lt j⟩)) = ∑ a, E.law C (C.par (j + 1)) a * g a := by
  have hj : C.par (j + 1) + 1 ≤ j + 1 := C.lt j
  have split : (fun u : Fin (j + 1) → Num E => g (u ⟨C.par (j + 1), C.lt j⟩))
      = fun u => ∑ a, g a * (fun v : Fin (C.par (j+1) + 1) → Num E =>
          if v (Fin.last _) = a then 1 else 0) (upto u _ hj) := by
    funext u
    have : ∀ a, (upto u _ hj) (Fin.last (C.par (j+1))) = a ↔ u ⟨C.par (j + 1), C.lt j⟩ = a := fun a => Iff.rfl
    simp only [this, mul_ite, mul_one, mul_zero, sum_ite_eq, mem_univ, if_true]
  rw [split, ex_sum]
  refine sum_congr rfl fun a _ => ?_
  rw [ex_mul_left, mul_comm]
  congr 1
  exact ex_upto hj (isLaw C P _) (fun v => if v (Fin.last _) = a then 1 else 0)

theorem law_step (P : E.Pos) (j : ℕ) (x : Num E) :
    E.law C (j + 1) x
      = ∑ a, E.law C (C.par (j + 1)) a * E.norm (fun u => E.child (C.tch (j + 1)) a.1 u.1) x := by
  unfold law
  show ex (E.Q C) (j+1) (fun y => ∑ z, E.Q C (j+1) y z
      * (if (Fin.snoc (α := fun _ => Num E) y z) (Fin.last (j+1)) = x then (1:ℝ) else 0)) = _
  simp only [Fin.snoc_last, mul_ite, mul_one, mul_zero, sum_ite_eq', mem_univ, if_true]
  exact ex_parent C P j (fun a => E.norm (fun u => E.child (C.tch (j + 1)) a.1 u.1) x)

theorem law_nn (P : E.Pos) (j : ℕ) (x : Num E) : 0 ≤ E.law C j x :=
  ex_nonneg (isLaw C P _) fun _ => by split <;> norm_num

end Env

end TwoStars
