import Mathlib
import SmallPower.Clock

/-!
# Section 6 of the page: the hypotheses, the invariant, and (a), "the drafts grow at the expected rate"
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] (X : Data W) (P : Par)

/-- a linear function of the coordinates -/
def lin (i : ℕ) (α : ℕ → ℝ) (w : W) : ℝ := ∑ k ∈ range (X.d i), α k * X.u w k

/-- the functions whose sums over child sets have to be linear for the parents -/
inductive Test (i : ℕ) : (W → ℝ) → Prop
  | u (k : ℕ) : k < X.d i → Test i (fun w => X.u w k)
  | uu (k l : ℕ) : k < X.d i → l < X.d i → Test i (fun w => X.u w k * X.u w l)
  | one : Test i (fun _ => 1)
  | mass : Test i (fun w => X.mass w)
  | s0 : Test i (fun w => X.s0 w)
  | s1 : Test i (fun w => X.s1 w)
  | e : Test i (fun w => X.e w)
  | c : Test i (fun w => X.c w)

/-- the sum of `χ` over the child sets of `v` in family `i` -/
def child (i : ℕ) (χ : W → ℝ) (v : W) : ℝ := ∑ w ∈ univ.filter (fun w => X.p w = some v ∧ X.fam w = i), χ w

/-- **What the plan needs**: what Lemma 2 gives about the families, and the sizes of the constants. -/
structure Hyp (D : ℕ) (Q : ℝ) (r : ℕ) (h : ℕ → ℕ) : Prop where
  n0 : 0 < X.total
  Q100 : 100 ≤ Q
  mQ : (X.m : ℝ) + 1 ≤ Q
  dr : ∀ i, 1 ≤ i → i ≤ X.m → X.d i ≤ r
  r1 : 1 ≤ r
  L1 : 1 ≤ P.L
  QL : 100 * r * P.L * Real.sqrt P.L ≤ Q
  NL : (Fintype.card W : ℝ) * P.L ≤ P.N
  N0 : 0 < P.N
  An : X.total ≤ P.A
  S1 : 1 ≤ P.S
  sS : ∀ w, (X.s0 w : ℝ) ≤ P.S ∧ (X.s1 w : ℝ) ≤ P.S ∧ (X.e w : ℝ) ≤ P.S ∧ X.c w ≤ 2
  s1 : ∀ w, 1 ≤ X.s w
  E : (2 * X.m * chooseErr P.N P.A r + 1) * P.L ≤ Q ^ 2
  nonempty : ∀ i, 1 ≤ i → i ≤ X.m → (X.F i).Nonempty
  ortho : ∀ i, 1 ≤ i → i ≤ X.m → ∀ k < X.d i, ∀ l < X.d i,
    ∑ w ∈ X.F i, X.u w k * X.u w l = if k = l then ((X.F i).card : ℝ) else 0
  regular : ∀ i, 1 ≤ i → i ≤ X.m → ∀ α : ℕ → ℝ, ∀ w ∈ X.F i,
    lin X i α w ^ 2 ≤ P.L / (X.F i).card * ∑ w' ∈ X.F i, lin X i α w' ^ 2
  self : ∀ i, 1 ≤ i → i ≤ X.m → Lin X i (fun w => X.mass w) ∧ Lin X i (fun _ => 1)
  childLin : ∀ i j, 1 ≤ j → j < i → i ≤ X.m → ∀ χ, Test X i χ → Lin X j (child X i χ)
  massPos : ∀ i, 1 ≤ i → i ≤ X.mi → 0 < ∑ w ∈ X.F i, (X.mass w : ℝ)
  M : ∀ i, 1 ≤ i → i ≤ X.mi → Q ^ (2 * D + 10) ≤ P.M i ∧ 2 * P.M i ≤ (X.F i).card
  hD : ∀ i, 1 ≤ i → i ≤ X.m → h i + 1 ≤ D
  h1 : ∀ i, 1 ≤ i → i ≤ X.mi → 1 ≤ h i
  order : ∀ i j, 1 ≤ i → i ≤ j → j ≤ X.mi → tau X P j ≤ tau X P i
  par : ∀ w v, X.p w = some v → h (X.fam w) < h (X.fam v)

/-! ## The scales -/

variable (D : ℕ) (Q : ℝ) (r : ℕ) (h : ℕ → ℕ)

/-- the length scale of a level; `n'` for level `0` -/
noncomputable def T (j : ℕ) : ℝ := if j = 0 then (X.total : ℝ) else tau X P j

/-- how far a moment of level `j` can move in one step -/
noncomputable def mv (j : ℕ) : ℝ := T X P j / (2 * Q ^ (2 * D + 6))

noncomputable def eta : ℝ := 1 / Q ^ (2 * D)

/-- the error of (a) for family `i` -/
noncomputable def zeta (i : ℕ) : ℝ := Q ^ (D - h i) * eta D Q / 2

/-- the error of the shares of family `i` -/
noncomputable def eps (i : ℕ) : ℝ := Q ^ (D - h i) * eta D Q + eta D Q

/-- the state at step `j` after the intervals are cut, before the clock is set anew -/
noncomputable def cut (j : ℕ) : St W := refine_ (run X P (j - 1)) (j - 1) (tau X P j)

/-! ## A step leaves what came before -/

theorem step_J (i : ℕ) (st : St W) : (step X P i st).J = (refine_ st (i - 1) (tau X P i)).J := rfl

theorem step_up (i : ℕ) (st : St W) : (step X P i st).up = (refine_ st (i - 1) (tau X P i)).up := rfl

theorem run_succ (k : ℕ) : run X P (k + 1) = step X P (k + 1) (run X P k) := rfl

theorem cut_succ (k : ℕ) : cut X P (k + 1) = refine_ (run X P k) k (tau X P (k + 1)) := rfl

theorem run_J_succ (k : ℕ) : (run X P (k + 1)).J = (cut X P (k + 1)).J := rfl

theorem run_up_succ (k : ℕ) : (run X P (k + 1)).up = (cut X P (k + 1)).up := rfl

/-- levels up to `j` are not touched by later steps -/
theorem run_keep {j k : ℕ} (jk : j ≤ k) :
    (∀ i ≤ j, (run X P k).J i = (run X P j).J i ∧ (run X P k).up i = (run X P j).up i) ∧
    (∀ w, X.fam w ≤ j → (run X P k).sig w = (run X P j).sig w ∧ (run X P k).dint w = (run X P j).dint w
      ∧ (run X P k).th w = (run X P j).th w) := by
  induction k, jk using Nat.le_induction with
  | base => exact ⟨fun _ _ => ⟨rfl, rfl⟩, fun _ _ => ⟨rfl, rfl, rfl⟩⟩
  | succ k jk ih =>
    refine ⟨fun i hi => ?_, fun w hw => ?_⟩
    · rw [run_J_succ, run_up_succ, cut_succ, refine_J_old _ _ _ _ (by omega), refine_up_old _ _ _ _ (by omega)]
      exact ih.1 i hi
    · have ne : X.fam w ≠ k + 1 := by omega
      have k3 := ih.2 w hw
      refine ⟨?_, ?_, ?_⟩
      · rw [← k3.1]
        exact if_neg ne
      · rw [← k3.2.1]
        exact if_neg ne
      · rw [← k3.2.2]
        exact if_neg ne

theorem anc_congr {up up' : ℕ → ℕ → ℕ} {j : ℕ} (e : ∀ i ≤ j, up i = up' i) (i b : ℕ) :
    anc up j i b = anc up' j i b := by
  induction j generalizing b with
  | zero => rfl
  | succ j ih =>
    rw [anc, anc, e (j + 1) le_rfl]
    split
    · rfl
    · exact ih (fun i hi => e i (by omega)) _

theorem beta_keep {j k : ℕ} (jk : j ≤ k) (v : W) (hv : X.fam v ≤ j) (a : ℕ) :
    beta X (run X P k) v a = beta X (run X P j) v a := by
  obtain ⟨k1, k2⟩ := run_keep X P jk
  obtain ⟨s, d, t⟩ := k2 v hv
  have J := (k1 _ hv).1
  unfold beta extra grp
  simp only [s, d, t, J]

/-! ## What regularity gives -/

variable {X P D Q r h}

theorem card_pos (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) : (0:ℝ) < (X.F i).card := by
  exact_mod_cast (H.nonempty i i1 im).card_pos

theorem Qpos (H : Hyp X P D Q r h) : 0 < Q := by linarith [H.Q100]

theorem Lpos (H : Hyp X P D Q r h) : 0 < P.L := by linarith [H.L1]

theorem abs_u (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {k : ℕ} (hk : k < X.d i) {w : W}
    (hw : w ∈ X.F i) : |X.u w k| ≤ Real.sqrt P.L := by
  have e : ∀ w, lin X i (fun j => if j = k then 1 else 0) w = X.u w k := fun w => by
    simp [lin, hk]
  have := H.regular i i1 im (fun j => if j = k then 1 else 0) w hw
  simp only [e] at this
  have o := H.ortho i i1 im k hk k hk
  rw [if_pos rfl] at o
  simp only [← sq] at o
  rw [o, div_mul_cancel₀ _ (card_pos H i1 im).ne'] at this
  exact Real.abs_le_sqrt this

/-- the coefficients of a linear function are at most `√r` times its root mean square -/
theorem coeff_le (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (α : ℕ → ℝ) (B : ℝ) (B0 : 0 ≤ B)
    (hB : ∑ w ∈ X.F i, lin X i α w ^ 2 ≤ (X.F i).card * B ^ 2) :
    ∑ k ∈ range (X.d i), |α k| ≤ Real.sqrt r * B := by
  have c := coeff_sq X (H.ortho i i1 im) (lin X i α) α (fun w _ => rfl)
  have s2 : ∑ k ∈ range (X.d i), α k ^ 2 ≤ B ^ 2 := by
    rw [c] at hB
    exact le_of_mul_le_mul_left hB (card_pos H i1 im)
  have cs := sq_sum_le_card_mul_sum_sq (s := range (X.d i)) (f := fun k => |α k|)
  simp only [sq_abs, card_range] at cs
  have : (∑ k ∈ range (X.d i), |α k|) ^ 2 ≤ (Real.sqrt r * B) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg r)]
    refine cs.trans (mul_le_mul ?_ s2 (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg r))
    exact_mod_cast H.dr i i1 im
  exact abs_le_of_sq_le_sq' this (mul_nonneg (Real.sqrt_nonneg _) B0) |>.2

/-- a nonnegative linear function is nowhere far above its mean -/
theorem nonneg_le (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (α : ℕ → ℝ)
    (f0 : ∀ w ∈ X.F i, 0 ≤ lin X i α w) :
    ∑ w ∈ X.F i, lin X i α w ^ 2 ≤ P.L * (∑ w ∈ X.F i, lin X i α w) ^ 2 / (X.F i).card := by
  have n0 := card_pos H i1 im
  obtain ⟨w0, hw0, mx⟩ := exists_max_image (X.F i) (lin X i α) (H.nonempty i i1 im)
  set M := lin X i α w0 with hM
  set s := ∑ w ∈ X.F i, lin X i α w with hs
  have M0 : 0 ≤ M := f0 _ hw0
  have s0 : 0 ≤ s := sum_nonneg f0
  have sq_le : ∑ w ∈ X.F i, lin X i α w ^ 2 ≤ M * s := by
    rw [hs, mul_sum]
    exact sum_le_sum fun w hw => by rw [sq]; exact mul_le_mul_of_nonneg_right (mx w hw) (f0 w hw)
  have r1 := H.regular i i1 im α w0 hw0
  rw [← hM] at r1
  have r2 : M ^ 2 ≤ P.L / (X.F i).card * (M * s) :=
    r1.trans (mul_le_mul_of_nonneg_left sq_le (div_nonneg (Lpos H).le n0.le))
  have Mle : M ≤ P.L / (X.F i).card * s := by
    rcases eq_or_lt_of_le M0 with c | c
    · rw [← c]; exact mul_nonneg (div_nonneg (Lpos H).le n0.le) s0
    · have : M * M ≤ (P.L / (X.F i).card * s) * M := by nlinarith
      exact le_of_mul_le_mul_right this c
  refine sq_le.trans ((mul_le_mul_of_nonneg_right Mle s0).trans_eq ?_)
  field_simp

/-- the coefficients of a sum over child sets, by the number of child sets -/
theorem child_coeff (H : Hyp X P D Q r h) {i j : ℕ} (j1 : 1 ≤ j) (ji : j < i) (im : i ≤ X.m) (χ : W → ℝ)
    (hχ : Test X i χ) (B : ℝ) (B0 : 0 ≤ B) (hB : ∀ w ∈ X.F i, |χ w| ≤ B) :
    ∃ α : ℕ → ℝ, (∀ v ∈ X.F j, child X i χ v = lin X j α v) ∧
      (∑ k ∈ range (X.d j), |α k|) * (X.F j).card
        ≤ Real.sqrt r * Real.sqrt P.L * B * ∑ v ∈ X.F j, child X i (fun _ => 1) v := by
  have jm : j ≤ X.m := by omega
  obtain ⟨α, hα⟩ := H.childLin i j j1 ji im χ hχ
  obtain ⟨β, hβ⟩ := H.childLin i j j1 ji im _ (Test.one)
  refine ⟨α, hα, ?_⟩
  have n0 := card_pos H j1 jm
  set K := ∑ v ∈ X.F j, child X i (fun _ => 1) v with hK
  have c0 : ∀ v, 0 ≤ child X i (fun _ => 1) v := fun v => sum_nonneg fun _ _ => zero_le_one
  have K0 : 0 ≤ K := sum_nonneg fun v _ => c0 v
  have ab : ∀ v, |child X i χ v| ≤ B * child X i (fun _ => 1) v := by
    intro v
    unfold child
    rw [mul_sum]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun w hw => ?_)
    rw [mul_one]
    exact hB w (mem_filter.2 ⟨mem_univ _, (mem_filter.1 hw).2.2⟩)
  have f2 := nonneg_le H j1 jm β (fun v hv => by
    have : child X i (fun _ => 1) v = lin X j β v := hβ v hv
    rw [← this]; exact c0 v)
  have e1 : ∑ v ∈ X.F j, lin X j β v = K := sum_congr rfl fun v hv => (hβ v hv).symm
  rw [e1] at f2
  have s1 : ∑ v ∈ X.F j, lin X j α v ^ 2 ≤ (X.F j).card * (B * Real.sqrt P.L * K / (X.F j).card) ^ 2 := by
    have s2 : ∑ v ∈ X.F j, lin X j α v ^ 2 ≤ B ^ 2 * ∑ v ∈ X.F j, lin X j β v ^ 2 := by
      rw [mul_sum]
      refine sum_le_sum fun v hv => ?_
      have a1 : child X i χ v = lin X j α v := hα v hv
      have a2 : child X i (fun _ => 1) v = lin X j β v := hβ v hv
      rw [← a1, ← a2, ← mul_pow, ← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) (ab v) 2
    refine (s2.trans (mul_le_mul_of_nonneg_left f2 (sq_nonneg _))).trans_eq ?_
    rw [div_pow, mul_pow, mul_pow, Real.sq_sqrt (Lpos H).le]
    field_simp
  have := coeff_le H j1 jm α _ (div_nonneg (mul_nonneg (mul_nonneg B0 (Real.sqrt_nonneg _)) K0) n0.le) s1
  refine (mul_le_mul_of_nonneg_right this n0.le).trans_eq ?_
  field_simp

/-! ## The invariant -/

variable (X P D Q r h)

/-- what is known of an inner family once it has been treated -/
structure FamOK (j : ℕ) : Prop where
  th : ∀ v ∈ X.F j, 0 ≤ (run X P j).th v ∧ (run X P j).th v ≤ 1
  grpJ : ∀ v ∈ X.F j, grp X (run X P j) v < (run X P j).J j
  th1 : ∀ v ∈ X.F j, grp X (run X P j) v = 0 → (run X P j).th v = 1
  JA : (run X P j).J j ≤ P.A
  exact : ∀ a, a + 1 < (run X P j).J j → ∀ α : ℕ → ℝ, ∀ σ : Bool,
    ∑ v ∈ (X.F j).filter (fun v => (run X P j).sig v = σ), beta X (run X P j) v a * lin X j α v
      = (∑ v ∈ X.F j, beta X (run X P j) v a * lin X j α v) / 2
  len : ∀ a < (run X P j).J j,
    3 / 4 * tau X P j ≤ Len (cut X P j) j j a ∧ Len (cut X P j) j j a ≤ 2 * tau X P j
  amt : ∀ a < (run X P j).J j, ∀ α : ℕ → ℝ,
    |∑ v ∈ X.F j, beta X (run X P j) v a * lin X j α v
        - Len (cut X P j) j j a / X.total * ∑ v ∈ X.F j, lin X j α v|
      ≤ Len (cut X P j) j j a * (X.F j).card / X.total * (∑ k ∈ range (X.d j), |α k|) * eps D Q h j

/-- the state after `k` steps -/
structure Inv (k : ℕ) : Prop where
  levels : Levels (run X P k).J (run X P k).up k
  cpos : ∀ b < (run X P k).J k, 0 < (run X P k).c b
  tot : ∑ b ∈ range ((run X P k).J k), (run X P k).c b = X.total
  dens : ∀ b < (run X P k).J k, ∑ j ∈ range (k + 1),
    amount X (run X P k) k j (anc (run X P k).up k j b) / Len (run X P k) k j (anc (run X P k).up k j b) = 1
  fam : ∀ j, 1 ≤ j → j ≤ k → FamOK X P D Q h j
  moves : ∀ j, 1 ≤ j → j ≤ k → ∀ a ≤ (run X P j).J j,
    |Start (run X P k) k j a - Start (cut X P j) j j a| ≤ (k - j + 1 : ℕ) * mv X P D Q j
  lb : ∀ a < (run X P k).J k, ∃ j ≤ k, T X P j - 2 * (k - j + 1 : ℕ) * mv X P D Q j ≤ Len (run X P k) k k a

variable {X P D Q r h}

/-! ## Sizes -/

theorem tau_pos (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.mi) : 0 < tau X P i := by
  have M := (H.M i i1 im).1
  have : (0:ℝ) < P.M i := lt_of_lt_of_le (pow_pos (Qpos H) _) M
  have n : (0:ℝ) < X.total := by exact_mod_cast H.n0
  exact div_pos (mul_pos (mul_pos two_pos this) n) (card_pos H i1 (le_trans im X.mi_le))

theorem tau_le (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.mi) : tau X P i ≤ X.total := by
  have n : (0:ℝ) ≤ X.total := Nat.cast_nonneg _
  unfold tau
  rw [div_le_iff₀ (card_pos H i1 (le_trans im X.mi_le))]
  nlinarith [(H.M i i1 im).2]

theorem T_pos (H : Hyp X P D Q r h) {j : ℕ} (jm : j ≤ X.mi) : 0 < T X P j := by
  unfold T
  split
  · exact_mod_cast H.n0
  · exact tau_pos H (by omega) jm

theorem T_anti (H : Hyp X P D Q r h) {j i : ℕ} (ji : j ≤ i) (i1 : 1 ≤ i) (im : i ≤ X.mi) :
    tau X P i ≤ T X P j := by
  unfold T
  split
  · exact tau_le H i1 im
  · exact H.order j i (by omega) ji im

theorem Q_pow_big (H : Hyp X P D Q r h) (e : ℕ) (e1 : 1 ≤ e) : 100 ≤ Q ^ e := by
  have q1 : 1 ≤ Q := by linarith [H.Q100]
  calc (100:ℝ) ≤ Q := H.Q100
    _ = Q ^ 1 := (pow_one Q).symm
    _ ≤ Q ^ e := pow_le_pow_right₀ q1 e1

/-- all the moves of a level together are far below its length -/
theorem moves_small (H : Hyp X P D Q r h) {j k : ℕ} (jk : j ≤ k) (km : k ≤ X.mi) :
    2 * (k - j + 1 : ℕ) * mv X P D Q j ≤ T X P j * eta D Q ∧ eta D Q ≤ 1 / 100 ∨ D = 0 := by
  rcases Nat.eq_zero_or_pos D with c | c
  · exact Or.inr c
  left
  have q := Qpos H
  have T0 := T_pos H (le_trans jk km)
  have big := Q_pow_big H (2 * D) (by omega)
  refine ⟨?_, ?_⟩
  · have le : ((k - j + 1 : ℕ) : ℝ) ≤ Q := by
      have h1 : k - j + 1 ≤ X.m + 1 := by have := X.mi_le; omega
      have : ((k - j + 1 : ℕ) : ℝ) ≤ X.m + 1 := by exact_mod_cast h1
      exact this.trans H.mQ
    unfold mv eta
    rw [show 2 * ((k - j + 1 : ℕ) : ℝ) * (T X P j / (2 * Q ^ (2 * D + 6)))
        = T X P j * (((k - j + 1 : ℕ) : ℝ) / Q ^ (2 * D + 6)) by field_simp]
    refine mul_le_mul_of_nonneg_left ?_ T0.le
    rw [div_le_div_iff₀ (pow_pos q _) (pow_pos q _), one_mul, pow_add]
    have q6 : Q ≤ Q ^ 6 := by
      calc Q = Q ^ 1 := (pow_one Q).symm
        _ ≤ Q ^ 6 := pow_le_pow_right₀ (by linarith [H.Q100]) (by norm_num)
    rw [mul_comm (Q ^ (2 * D))]
    exact mul_le_mul_of_nonneg_right (le.trans q6) (pow_pos q _).le
  · unfold eta
    exact one_div_le_one_div_of_le (by norm_num) big

theorem mv_nonneg (H : Hyp X P D Q r h) {j : ℕ} (jm : j ≤ X.mi) : 0 ≤ mv X P D Q j :=
  div_nonneg (T_pos H jm).le (mul_nonneg zero_le_two (pow_pos (Qpos H) _).le)

end SmallPower.Plan
