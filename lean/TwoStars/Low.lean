import TwoStars.StartRF

/-!
# A lower bound at the start, for the follower tests

Only a floor is needed, so the bad terms may be many: their weight is simply dropped.
-/

open Finset

namespace TwoStars

open Env State

variable (B : Start) {I : Type} [DecidableEq I]

theorem pe_range (O : B.Ok) {el : Bool × ℤ} (he : el.2 ∈ B.Xn) : 0 ≤ B.pe el ∧ B.pe el ≤ 1 := by
  rw [← Start.prob_free O he]
  have idx := (Start.fold_idx O he).1
  constructor
  · exact sum_nonneg fun a _ => mul_nonneg (Start.prob_nn O _ idx a) (by split <;> norm_num)
  · refine le_trans (sum_le_sum fun a _ => ?_) (le_of_eq (Start.prob_one (B := B) ((B.fold el.2 - 1).toNat)))
    have := Start.prob_nn O _ idx a
    split <;> linarith

/-- if each term has at most one number per fold pair, the events of one pair form a chain -/
theorem all_free_ge (O : B.Ok) (E : Finset (Bool × ℤ)) (hE : ∀ el ∈ E, el.2 ∈ B.Xn)
    (inj : ∀ el ∈ E, ∀ el' ∈ E, el.1 = false → el'.1 = false → B.fold el.2 = B.fold el'.2 → el = el') :
    ∏ el ∈ E, B.pe el ≤ ex (indep B.prob) B.H (fun ω => if ∀ el ∈ E, B.avail ω el then 1 else 0) := by
  set idx : Bool × ℤ → ℕ := fun el => (B.fold el.2 - 1).toNat with hidx
  set g : ℕ → Fin 4 → ℝ := fun i a => ∏ el ∈ E.filter (fun el => idx el = i), if B.freeAt el a then 1 else 0 with hg
  have lt : ∀ el ∈ E, idx el ∈ range B.H := fun el h => mem_range.2 (Start.fold_idx O (hE el h)).1
  have ind : (fun ω : B.Ω => if ∀ el ∈ E, B.avail ω el then (1:ℝ) else 0) = fun ω => ∏ i : Fin B.H, g i (ω i) := by
    funext ω
    have at_eq : ∀ el ∈ E, ∀ i : Fin B.H, idx el = i.1 → B.at' ω el.2 = ω i := by
      intro el h i q
      have q' : (B.fold el.2 - 1).toNat = i.1 := q
      unfold Start.at'
      rw [dif_pos (q' ▸ i.2)]
      exact congrArg ω (Fin.ext q')
    have e1 : ∏ i : Fin B.H, g i (ω i) = ∏ el ∈ E, if B.freeAt el (B.at' ω el.2) then (1:ℝ) else 0 := by
      rw [← prod_fiberwise_of_maps_to lt fun el => if B.freeAt el (B.at' ω el.2) then (1:ℝ) else 0,
        ← Fin.prod_univ_eq_prod_range]
      refine prod_congr rfl fun i _ => prod_congr rfl fun el h => ?_
      obtain ⟨he, q⟩ := mem_filter.1 h
      rw [at_eq el he i q]
    rw [e1]
    by_cases h : ∀ el ∈ E, B.avail ω el
    · rw [if_pos h, prod_eq_one]
      intro el he
      rw [if_pos (h el he).2]
    · rw [if_neg h]
      push Not at h
      obtain ⟨el, he, na⟩ := h
      symm
      refine prod_eq_zero he (if_neg fun q => na ⟨hE el he, q⟩)
  rw [ind, ex_prod]
  have each : ∀ i : Fin B.H, ∏ el ∈ E.filter (fun el => idx el = i.1), B.pe el ≤ ∑ a, B.prob i a * g i a := by
    intro i
    set F := E.filter (fun el => idx el = i.1) with hF
    have sub : ∀ el ∈ F, el ∈ E ∧ idx el = i.1 := fun el h => mem_filter.1 h
    rcases F.eq_empty_or_nonempty with h | ne
    · simp only [hg, ← hF, h, prod_empty, mul_one]
      exact le_of_eq (Start.prob_one (B := B) _).symm
    -- the smallest event of the pair
    have small : ∃ el0 ∈ F, ∀ a, B.freeAt el0 a = true → ∀ el ∈ F, B.freeAt el a = true := by
      by_cases long : ∃ el ∈ F, el.1 = true ∧ B.M / 2 < el.2
      · obtain ⟨el0, h0, c, d⟩ := long
        refine ⟨el0, h0, fun a ha el _ => ?_⟩
        have : a = 3 := by
          unfold Start.freeAt at ha
          rw [if_pos c] at ha
          simp only [d, decide_true, Bool.true_and, Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true',
            Bool.or_eq_false_iff, decide_eq_false_iff_not] at ha
          revert ha; revert a; decide
        subst this
        unfold Start.freeAt
        split <;> simp
      · have short : ∀ el ∈ F, el.1 = true → ∀ a : Fin 4, a ≠ 0 → B.freeAt el a = true := by
          intro el h c a a0
          have n : ¬ B.M / 2 < el.2 := fun d => long ⟨el, h, c, d⟩
          unfold Start.freeAt
          rw [if_pos c]
          simp [a0, n]
        have nz : ∀ (el : Bool × ℤ) (a : Fin 4), B.freeAt el a = true → a ≠ 0 := by
          intro el a ha h
          subst h
          unfold Start.freeAt at ha
          split at ha <;> simp at ha
        by_cases num : ∃ el ∈ F, el.1 = false
        · obtain ⟨el0, h0, c0⟩ := num
          refine ⟨el0, h0, fun a ha el h => ?_⟩
          cases c : el.1
          · have q : (B.fold el.2 - 1).toNat = (B.fold el0.2 - 1).toNat := (sub el h).2.trans (sub el0 h0).2.symm
            have f := Start.fold_range O (hE el (sub el h).1)
            have f0 := Start.fold_range O (hE el0 (sub el0 h0).1)
            have := inj el (sub el h).1 el0 (sub el0 h0).1 c c0 (by omega)
            rw [this]; exact ha
          · exact short el h c a (nz el0 a ha)
        · obtain ⟨el0, h0⟩ := ne
          refine ⟨el0, h0, fun a ha el h => ?_⟩
          have c : el.1 = true := by
            cases c : el.1
            exacts [absurd ⟨el, h, c⟩ num, rfl]
          exact short el h c a (nz el0 a ha)
    obtain ⟨el0, h0, min⟩ := small
    have x0 := hE el0 (sub el0 h0).1
    have le1 : ∏ el ∈ F, B.pe el ≤ B.pe el0 := by
      rw [← mul_prod_erase F _ h0]
      have p0 := (pe_range B O x0).1
      refine mul_le_of_le_one_right p0 (prod_le_one₀ (fun el h => ?_) fun el h => ?_)
      exacts [(pe_range B O (hE el (sub el (mem_of_mem_erase h)).1)).1,
        (pe_range B O (hE el (sub el (mem_of_mem_erase h)).1)).2]
    refine le1.trans ?_
    rw [← Start.prob_free O x0]
    have q : (B.fold el0.2 - 1).toNat = i.1 := (sub el0 h0).2
    rw [q]
    refine sum_le_sum fun a _ => mul_le_mul_of_nonneg_left ?_ (Start.prob_nn O _ i.2 a)
    by_cases f : B.freeAt el0 a
    · rw [if_pos f]
      simp only [hg, ← hF]
      rw [prod_eq_one fun el h => if_pos (min a f el h)]
    · rw [if_neg f]
      exact prod_nonneg fun el _ => by split <;> norm_num
  set f : ℕ → ℝ := fun i => ∏ el ∈ E.filter (fun el => idx el = i), B.pe el with hf
  have eq : ∏ el ∈ E, B.pe el = ∏ i : Fin B.H, f i := by
    rw [Fin.prod_univ_eq_prod_range f]
    exact (prod_fiberwise_of_maps_to lt _).symm
  rw [eq]
  refine prod_le_prod₀ (fun i _ => prod_nonneg fun el h => ?_) fun i _ => each i
  exact (pe_range B O (hE el (mem_filter.1 h).1)).1

theorem low_close (O : B.Ok) (n' : ℝ) (q : ℕ) (Φ : CTest I) (good : Finset I) (gJ : good ⊆ Φ.J)
    (β P η : ℝ) (β0 : 0 ≤ β) (P1 : 1 ≤ P) (η0 : 0 ≤ η) (H : Shape Φ β)
    (A0pos : ∀ j ∈ good, ∀ el ∈ Φ.F j, 0 < A0 B el ∧ (A0 B el)⁻¹ ≤ P)
    (inX : ∀ j ∈ good, ∀ el ∈ Φ.F j, el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2))
    (single : ∀ j ∈ good, ∀ el ∈ Φ.F j, ∀ el' ∈ Φ.F j, el.1 = false → el'.1 = false →
      B.fold el.2 = B.fold el'.2 → el = el')
    (ratio : ∀ j ∈ good, 1 - η ≤ ∏ el ∈ Φ.F j, (A0 B el)⁻¹ * B.pe el)
    (ι0nn : ∀ (ω : B.Ω) (el : Elem), 0 ≤ (state0 B ω n' q ∅ ∅).ι el)
    (W : ℝ) (W0 : 0 < W) (hW : ∑ j ∈ Φ.J, Φ.κ j ≤ W) (t : ℝ) (t0 : 0 ≤ t) (β1 : 0 < β) :
    ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
      ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0)
        ≤ 2 * Real.exp (-(t^2 / (2 * (6 * (32 * β * P^4) * (W * P^4)))))
      ∧ ∀ ω, ¬ Bd ω → (1 - η) * (∑ j ∈ good, Φ.κ j) - t ≤ Φ.ev (state0 B ω n' q ∅ ∅) := by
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
    set S := state0 B ω n' q ∅ ∅ with hS
    have gf : ∑ j ∈ good, Φ.κ j * term S (Φ.F j) = f ω := by
      refine sum_congr rfl fun j hj => ?_
      congr 1
      refine prod_congr rfl fun el he => ?_
      exact ι_state0 B ω n' q el (inX j hj el he).2 (fun a => a.1)
    have le : ∑ j ∈ good, Φ.κ j * term S (Φ.F j) ≤ Φ.ev S :=
      sum_le_sum_of_subset_of_nonneg gJ fun j hj _ => mul_nonneg (H.κ0 j hj) (prod_nonneg fun el _ => ι0nn ω el)
    have mean : (1 - η) * ∑ j ∈ good, Φ.κ j ≤ m := by
      rw [hm, hf, Start.test_mean_eq (A0 B) good Φ.κ Φ.F O, mul_sum]
      refine sum_le_sum fun j hj => ?_
      have κ0 := H.κ0 j (gJ hj)
      have P0 := all_free_ge B O (Φ.F j) (fun el h => (inX j hj el h).1) (single j hj)
      have top0 : 0 ≤ Start.top (A0 B) Φ.κ Φ.F j :=
        mul_nonneg κ0 (prod_nonneg fun el h => inv_nonneg.2 (A0pos j hj el h).1.le)
      refine le_trans ?_ (mul_le_mul_of_nonneg_left P0 top0)
      unfold Start.top
      rw [mul_assoc, ← prod_mul_distrib, mul_comm]
      exact mul_le_mul_of_nonneg_left (ratio j hj) κ0
    have b' := abs_lt.1 hω
    rw [gf] at le
    linarith [b'.1]

end TwoStars
