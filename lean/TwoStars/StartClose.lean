import TwoStars.Bad

/-!
# Lemma 4 for a core test: one deviation event, and then the test is near its total weight
-/

open Finset

namespace TwoStars

open Env State

variable (B : Start) {I : Type} [DecidableEq I]

/-- **Lemma 4**, in the form: if the statistic over the good terms is near its mean, the test at the start (without
`S`) is near the total weight of its terms -/
theorem start_close (O : B.Ok) (n' : ℝ) (q : ℕ) (Φ : CTest I) (good : Finset I) (gJ : good ⊆ Φ.J) (N : ℕ)
    (bad : ∃ T : Finset I, T.card ≤ N ∧ ∀ j ∈ Φ.J, j ∉ good → Φ.κ j ≠ 0 → j ∈ T)
    (β P η : ℝ) (β0 : 0 ≤ β) (P1 : 1 ≤ P) (η0 : 0 ≤ η) (H : Shape Φ β)
    (A0pos : ∀ j ∈ good, ∀ el ∈ Φ.F j, 0 < A0 B el ∧ (A0 B el)⁻¹ ≤ P)
    (inX : ∀ j ∈ good, ∀ el ∈ Φ.F j, el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2))
    (distinct : ∀ j ∈ good, ∀ el ∈ Φ.F j, ∀ el' ∈ Φ.F j, B.fold el.2 = B.fold el'.2 → el = el')
    (ratio : ∀ j ∈ good, |(∏ el ∈ Φ.F j, (A0 B el)⁻¹ * B.pe el) - 1| ≤ η)
    (ιP : ∀ (ω : B.Ω) (el : Elem), (state0 B ω n' q ∅ ∅).ι el ≤ P)
    (ι0nn : ∀ (ω : B.Ω) (el : Elem), 0 ≤ (state0 B ω n' q ∅ ∅).ι el)
    (W : ℝ) (W0 : 0 < W) (hW : ∑ j ∈ Φ.J, Φ.κ j ≤ W) (t : ℝ) (t0 : 0 ≤ t) (β1 : 0 < β) :
    ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
      ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0)
        ≤ 2 * Real.exp (-(t^2 / (2 * (6 * (32 * β * P^4) * (W * P^4)))))
      ∧ ∀ ω, ¬ Bd ω → |Φ.ev (state0 B ω n' q ∅ ∅) - ∑ j ∈ Φ.J, Φ.κ j|
          ≤ t + η * W + N * (β * (P^4 + 1)) := by
  set f := Start.f0 (A0 B) good Φ.κ Φ.F with hf
  set m := ex (indep B.prob) B.H f with hm
  refine ⟨fun ω => t ≤ |f ω - m|, fun ω => Real.decidableLE _ _, ?_, ?_⟩
  · have P0 : (0:ℝ) ≤ P := le_trans zero_le_one P1
    have P4 : (0:ℝ) < P^4 := pow_pos (lt_of_lt_of_le one_pos P1) 4
    have κ0 : ∀ j ∈ good, 0 ≤ Φ.κ j := fun j hj => H.κ0 j (gJ hj)
    have top1 : ∀ j ∈ good, Start.top (A0 B) Φ.κ Φ.F j ≤ Φ.κ j * P^4 := by
      intro j hj
      refine mul_le_mul_of_nonneg_left ?_ (κ0 j hj)
      refine (prod_le_prod₀ (fun el h => (inv_pos.2 (A0pos j hj el h).1).le) (fun el h => (A0pos j hj el h).2)).trans ?_
      rw [prod_const]
      exact pow_le_pow_right₀ P1 (H.c4 j (gJ hj))
    refine Start.test_dev (A0 B) good Φ.κ Φ.F O (fun j hj el h => (A0pos j hj el h).1) κ0
      (fun j hj el h => (inX j hj el h).1) (fun j hj => (H.c4 j (gJ hj)).trans (by norm_num))
      (32 * β * P^4) (W * P^4) (by positivity) (mul_pos W0 P4) (fun i _ => ?_) ?_ t t0
    · -- the terms through one fold pair
      have key : ∀ (c : Bool) (u : ℤ), ∃ T : Finset I, T.card ≤ 8 ∧ ∀ j ∈ Φ.J, ((c, u) : Elem) ∈ Φ.F j → j ∈ T :=
        fun c u => H.few (c, u)
      choose T cT sub using key
      set u1 : ℤ := (i:ℤ) + 1 with hu1
      set U : Finset I := T false u1 ∪ T false (B.M - u1) ∪ (T true u1 ∪ T true (B.M - u1)) with hU
      have cU : U.card ≤ 32 := by
        have a := card_union_le (T false u1 ∪ T false (B.M - u1)) (T true u1 ∪ T true (B.M - u1))
        have b := card_union_le (T false u1) (T false (B.M - u1))
        have c := card_union_le (T true u1) (T true (B.M - u1))
        have := cT false u1; have := cT false (B.M - u1); have := cT true u1; have := cT true (B.M - u1)
        rw [hU]; omega
      have inU : good.filter (fun j => Start.touches Φ.F B i j) ⊆ U := by
        intro j hj
        obtain ⟨jg, el, he, q'⟩ := mem_filter.1 hj
        have x := (inX j jg el he).1
        have idx := (Start.fold_idx O x).2
        rw [q'] at idx
        have two : el.2 = u1 ∨ el.2 = B.M - u1 := by
          have : B.fold el.2 = u1 := idx.symm
          unfold Start.fold at this
          omega
        obtain ⟨c, u⟩ := el
        simp only at two
        rw [hU]
        simp only [mem_union]
        cases c <;> rcases two with r | r <;> subst r
        · exact Or.inl (Or.inl (sub _ _ j (gJ jg) he))
        · exact Or.inl (Or.inr (sub _ _ j (gJ jg) he))
        · exact Or.inr (Or.inl (sub _ _ j (gJ jg) he))
        · exact Or.inr (Or.inr (sub _ _ j (gJ jg) he))
      have each : ∀ j ∈ good.filter (fun j => Start.touches Φ.F B i j), Start.top (A0 B) Φ.κ Φ.F j ≤ β * P^4 := by
        intro j hj
        have jg := (mem_filter.1 hj).1
        exact (top1 j jg).trans (mul_le_mul_of_nonneg_right (H.κ1 j (gJ jg)) P4.le)
      refine (sum_le_card_nsmul _ _ _ each).trans ?_
      rw [nsmul_eq_mul]
      have c : ((good.filter (fun j => Start.touches Φ.F B i j)).card : ℝ) ≤ 32 := by
        exact_mod_cast (card_le_card inU).trans cU
      have := mul_le_mul_of_nonneg_right c (mul_nonneg β0 P4.le)
      linarith
    · refine (sum_le_sum top1).trans ?_
      rw [← sum_mul]
      refine mul_le_mul_of_nonneg_right ?_ P4.le
      exact le_trans (sum_le_sum_of_subset_of_nonneg gJ fun j hj _ => H.κ0 j hj) hW
  · intro ω hω
    push Not at hω
    have P0 : (0:ℝ) ≤ P := le_trans zero_le_one P1
    set S := state0 B ω n' q ∅ ∅ with hS
    have split : Φ.ev S = (∑ j ∈ good, Φ.κ j * term S (Φ.F j)) + ∑ j ∈ Φ.J \ good, Φ.κ j * term S (Φ.F j) := by
      unfold CTest.ev
      rw [add_comm, sum_sdiff gJ]
    have gf : ∑ j ∈ good, Φ.κ j * term S (Φ.F j) = f ω := by
      refine sum_congr rfl fun j hj => ?_
      congr 1
      refine prod_congr rfl fun el he => ?_
      exact ι_state0 B ω n' q el (inX j hj el he).2 (fun a => a.1)
    have mean : |m - ∑ j ∈ good, Φ.κ j| ≤ η * ∑ j ∈ good, Φ.κ j + 0 := by
      refine Start.test_mean (A0 B) good Φ.κ Φ.F O (fun j hj el h => (A0pos j hj el h).1)
        (fun j hj => H.κ0 j (gJ hj)) (fun j hj el h => (inX j hj el h).1) ∅ η η0
        (fun j hj _ => ⟨distinct j hj, ratio j hj⟩) 0 ?_
      simp
    obtain ⟨T, cT, sub⟩ := bad
    have restκ : ∑ j ∈ Φ.J \ good, Φ.κ j ≤ N * β := by
      have : ∑ j ∈ Φ.J \ good, Φ.κ j ≤ ∑ j ∈ (Φ.J \ good) ∩ T, Φ.κ j := by
        refine le_of_eq (sum_subset inter_subset_left fun j hj n => ?_).symm
        obtain ⟨jJ, jg⟩ := mem_sdiff.1 hj
        by_contra c
        exact n (mem_inter.2 ⟨hj, sub j jJ jg c⟩)
      refine this.trans ?_
      refine (sum_le_card_nsmul _ _ β fun j hj => H.κ1 j (mem_sdiff.1 (mem_inter.1 hj).1).1).trans ?_
      rw [nsmul_eq_mul]
      refine mul_le_mul_of_nonneg_right ?_ β0
      exact_mod_cast (card_le_card inter_subset_right).trans cT
    have restv : ∑ j ∈ Φ.J \ good, Φ.κ j * term S (Φ.F j) ≤ (∑ j ∈ Φ.J \ good, Φ.κ j) * P^4 := by
      rw [sum_mul]
      refine sum_le_sum fun j hj => ?_
      have jJ := (mem_sdiff.1 hj).1
      refine mul_le_mul_of_nonneg_left ?_ (H.κ0 j jJ)
      unfold term
      refine (prod_le_prod₀ (fun el _ => ι0nn ω el) (fun el _ => ιP ω el)).trans ?_
      rw [prod_const]
      exact pow_le_pow_right₀ P1 (H.c4 j jJ)
    have rest0 : 0 ≤ ∑ j ∈ Φ.J \ good, Φ.κ j * term S (Φ.F j) :=
      sum_nonneg fun j hj => mul_nonneg (H.κ0 j (mem_sdiff.1 hj).1) (prod_nonneg fun el _ => ι0nn ω el)
    have κ0s : 0 ≤ ∑ j ∈ Φ.J \ good, Φ.κ j := sum_nonneg fun j hj => H.κ0 j (mem_sdiff.1 hj).1
    have κsplit : ∑ j ∈ Φ.J, Φ.κ j = (∑ j ∈ good, Φ.κ j) + ∑ j ∈ Φ.J \ good, Φ.κ j := by
      rw [add_comm, sum_sdiff gJ]
    have goodW : ∑ j ∈ good, Φ.κ j ≤ W :=
      le_trans (sum_le_sum_of_subset_of_nonneg gJ fun j hj _ => H.κ0 j hj) hW
    have ηW := mul_le_mul_of_nonneg_left goodW η0
    have rv := restv.trans (mul_le_mul_of_nonneg_right restκ (pow_nonneg P0 4))
    rw [split, gf, κsplit]
    have a := abs_le.1 mean
    have b' := abs_lt.1 hω
    rw [abs_le]
    constructor <;> linarith [a.1, a.2, b'.1, b'.2]

end TwoStars
