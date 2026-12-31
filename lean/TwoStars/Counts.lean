import TwoStars.RepTests

/-!
# The zone is rich in cherry pairs, and the corner is small
-/

open Finset

namespace TwoStars

variable (B : Start)

/-- the zone of an outcome -/
def Zset (ω : B.Ω) : Finset ℤ := B.Xn.filter fun y => B.at' ω y = 0

/-- the number of fold pairs that put a leaf of `u` or of `v` -/
noncomputable def corner (ω : B.Ω) : ℝ := ∑ i : Fin B.H, if ω i = 1 ∨ ω i = 2 then 1 else 0

/-- **the corner is small** -/
theorem corner_dev (O : B.Ok) (t : ℝ) (t0 : 0 ≤ t) (H0 : 0 < B.H) :
    ex (indep B.prob) B.H (fun ω => if t ≤ |corner B ω - ex (indep B.prob) B.H (corner B)| then 1 else 0)
      ≤ 2 * Real.exp (-(t^2 / (2 * B.H))) := by
  refine mcdiarmid B.prob B.H (fun _ => 1) (corner B) (fun j hj a => Start.prob_nn O j hj a)
    (fun j _ => Start.prob_one (B := B) j) (fun _ => zero_le_one) (fun i u a => ?_) t _ t0 (by exact_mod_cast H0)
    (by simp)
  unfold corner
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  have : ∀ j ∈ (univ : Finset (Fin B.H)), |(if Function.update u i a j = 1 ∨ Function.update u i a j = 2 then (1:ℝ) else 0)
      - (if u j = 1 ∨ u j = 2 then 1 else 0)| ≤ if j = i then 1 else 0 := by
    intro j _
    by_cases c : j = i
    · rw [if_pos c]
      split <;> split <;> norm_num
    · rw [if_neg c, Function.update_of_ne c, sub_self, abs_zero]
  refine (sum_le_sum this).trans (le_of_eq ?_)
  rw [sum_ite_eq' univ i, if_pos (mem_univ _)]

theorem corner_mean (O : B.Ok) :
    ex (indep B.prob) B.H (corner B) ≤ ∑ i : Fin B.H, B.cy ((i:ℤ) + 1) := by
  have L := indep_law B.prob B.H (fun j hj a => Start.prob_nn O j hj a) (fun j _ => Start.prob_one (B := B) j)
  have e : corner B = fun ω => ∑ i : Fin B.H, if ω i = 1 ∨ ω i = 2 then (1:ℝ) else 0 := rfl
  rw [e, ex_sum]
  refine sum_le_sum fun i _ => ?_
  set g : ℕ → Fin 4 → ℝ := fun j a => if j = i.1 then (if a = 1 ∨ a = 2 then 1 else 0) else 1 with hg
  have pr : (fun ω : B.Ω => if ω i = 1 ∨ ω i = 2 then (1:ℝ) else 0) = fun ω => ∏ j : Fin B.H, g j (ω j) := by
    funext ω
    rw [prod_eq_single i]
    · simp [hg]
    · intro j _ ne
      have : j.1 ≠ i.1 := fun c => ne (Fin.ext c)
      simp [hg, this]
    · simp
  rw [pr, ex_prod B.prob B.H g]
  have each : ∀ j : Fin B.H, ∑ a, B.prob j a * g j a
      = if j = i then ∑ a, B.prob j a * (if a = 1 ∨ a = 2 then 1 else 0) else 1 := by
    intro j
    by_cases c : j = i
    · subst c; simp [hg]
    · have : j.1 ≠ i.1 := fun q => c (Fin.ext q)
      simp only [hg, if_neg this, mul_one, if_neg c]
      exact Start.prob_one (B := B) j
  rw [prod_congr rfl fun j _ => each j, prod_ite_eq' univ i, if_pos (mem_univ _)]
  have yM : 0 < B.M - ((i:ℤ)+1) := by have := i.2; unfold Start.H at this; omega
  have c := Start.cy_range O yM
  have ξ0 := O.ξ0
  have ξ1 := O.ξ1
  have v : ∑ a, B.prob i a * (if a = 1 ∨ a = 2 then (1:ℝ) else 0) = B.prob i 1 + B.prob i 2 := by
    rw [Fin.sum_univ_four]
    norm_num [Fin.ext_iff]
  rw [v]
  unfold Start.prob
  split
  · norm_num [Fin.ext_iff]
    exact c.1
  · norm_num [Fin.ext_iff]
    have := mul_le_of_le_one_left c.1 ξ1
    linarith

/-- the candidates `y` for a cherry with centre `a` -/
def chJ (a : ℤ) : Finset ℤ :=
  B.Xn.filter fun y => mate B.M a y ∈ B.Xn ∧ B.fold y ≠ B.fold (mate B.M a y)

noncomputable def chF : Start.Fac ℤ where
  pos y := (B.fold y - 1).toNat
  ok _ o := decide (o = 0)
  val _ := 1

noncomputable def chT (a : ℤ) : ℤ → Finset ℤ := fun y => {y, mate B.M a y}

theorem chL (O : B.Ok) (a : ℤ) : Start.LOk B (chF B) (chJ B a) (fun _ => 1) (chT B a) where
  val _ _ _ _ := zero_le_one
  pos j hj x hx := by
    obtain ⟨jX, mX, _⟩ := mem_filter.1 hj
    simp only [chT, mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl
    exacts [(Start.fold_idx O jX).1, (Start.fold_idx O mX).1]
  κ _ _ := zero_le_one
  card j _ := card_le_two.trans (by norm_num)

/-- **many cherry pairs in the zone** -/
theorem cherry_low (O : B.Ok) (a : ℤ) (ξ0 : 0 ≤ 1 - B.ξ) (μ : ℝ) (hμ : μ ≤ (1 - B.ξ)^2 * (chJ B a).card)
    (μ0 : 0 < μ) (W : ℝ) (W0 : 0 < W) (hW : ((chJ B a).card : ℝ) ≤ W) :
    ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
      ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0)
        ≤ 2 * Real.exp (-((μ/2)^2 / (2 * (8 * 8 * W))))
      ∧ ∀ ω, ¬ Bd ω → μ / 2 ≤ ((candCherry B.M (Zset B ω) a).card : ℝ) := by
  classical
  set J := chJ B a with hJ
  set Φ := chF B with hΦ
  set F := chT B a with hF
  have L := chL B O a
  have neq : ∀ y ∈ J, y ≠ mate B.M a y := fun y hy c => (mem_filter.1 hy).2.2 (congrArg B.fold c)
  have inj : ∀ y ∈ J, ∀ x ∈ F y, ∀ x' ∈ F y, Φ.pos x = Φ.pos x' → x = x' := by
    intro y hy x hx x' hx' e
    obtain ⟨yX, mX, ne⟩ := mem_filter.1 hy
    have f1 := Start.fold_range O yX
    have f2 := Start.fold_range O mX
    change (B.fold x - 1).toNat = (B.fold x' - 1).toNat at e
    simp only [hF, chT, mem_insert, mem_singleton] at hx hx'
    rcases hx with rfl | rfl <;> rcases hx' with rfl | rfl
    · rfl
    · exact absurd (by omega) ne
    · exact absurd (show B.fold x' = B.fold (mate B.M a x') by omega) ne
    · rfl
  have mean : ex (indep B.prob) B.H (Start.lt_ Φ J (fun _ => 1) F) = (1 - B.ξ)^2 * J.card := by
    have lin : ex (indep B.prob) B.H (Start.lt_ Φ J (fun _ => 1) F)
        = ∑ j ∈ J, ex (indep B.prob) B.H (fun ω => ∏ x ∈ F j, Start.fv Φ ω x) := by
      unfold Start.lt_
      simp only [one_mul]
      rw [ex_sum]
    have each : ∀ j ∈ J, ex (indep B.prob) B.H (fun ω => ∏ x ∈ F j, Start.fv Φ ω x) = (1 - B.ξ)^2 := by
      intro j hj
      rw [Start.term_mean_local Φ J (fun _ => 1) F L hj (inj j hj)]
      have pf : ∀ x ∈ F j, Φ.val x * Start.pf (B := B) Φ x = 1 - B.ξ := by
        intro x hx
        have xX : x ∈ B.Xn := by
          obtain ⟨yX, mX, _⟩ := mem_filter.1 hj
          simp only [hF, chT, mem_insert, mem_singleton] at hx
          rcases hx with rfl | rfl
          exacts [yX, mX]
        have f := Start.fold_range O xX
        have no : B.fold x ∉ B.out := (mem_filter.1 xX).2.1
        change 1 * Start.pf (B := B) Φ x = _
        rw [one_mul]
        unfold Start.pf
        change ∑ o, B.prob (B.fold x - 1).toNat o * (if decide (o = 0) = true then (1:ℝ) else 0) = _
        simp only [decide_eq_true_eq, mul_ite, mul_one, mul_zero]
        rw [sum_ite_eq' univ (0 : Fin 4), if_pos (mem_univ _)]
        unfold Start.prob
        have e : (((B.fold x - 1).toNat : ℤ) + 1) = B.fold x := by omega
        rw [e, if_neg no, if_pos rfl]
      rw [prod_congr rfl pf, prod_const]
      congr 1
      exact card_pair (neq j hj)
    rw [lin, sum_congr rfl each, sum_const, nsmul_eq_mul, mul_comm]
  have dev := Start.local_dev Φ J (fun _ => 1) F O L 8 W (by norm_num) W0
    (fun i _ => by
      have top : ∀ j ∈ J.filter (fun j => ∃ x ∈ F j, Φ.pos x = i), Start.ltop Φ (fun _ => 1) F j ≤ 1 := by
        intro j _
        unfold Start.ltop
        change 1 * ∏ x ∈ F j, (1:ℝ) ≤ 1
        simp
      refine (sum_le_card_nsmul _ _ 1 top).trans ?_
      rw [nsmul_eq_mul, mul_one]
      have sub : J.filter (fun j => ∃ x ∈ F j, Φ.pos x = i)
          ⊆ {(i:ℤ)+1, B.M - ((i:ℤ)+1), mate B.M a ((i:ℤ)+1) , mate B.M a (B.M - ((i:ℤ)+1))}
            ∪ {a - ((i:ℤ)+1), a - (B.M - ((i:ℤ)+1)), B.M + a - ((i:ℤ)+1), B.M + a - (B.M - ((i:ℤ)+1))} := by
        intro j hj
        obtain ⟨jJ, x, hx, e⟩ := mem_filter.1 hj
        obtain ⟨jX, mX, _⟩ := mem_filter.1 jJ
        have xX : x ∈ B.Xn := by
          simp only [hF, chT, mem_insert, mem_singleton] at hx
          rcases hx with rfl | rfl
          exacts [jX, mX]
        have f := Start.fold_range O xX
        have v : x = (i:ℤ)+1 ∨ x = B.M - ((i:ℤ)+1) := by
          change (B.fold x - 1).toNat = i at e
          have e' : B.fold x = (i:ℤ)+1 := by omega
          unfold Start.fold at e'
          omega
        rw [mem_union]
        simp only [mem_insert, mem_singleton]
        simp only [hF, chT, mem_insert, mem_singleton] at hx
        rcases hx with h | h
        · rw [← h]
          rcases v with v | v
          · exact Or.inl (Or.inl v)
          · exact Or.inl (Or.inr (Or.inl v))
        · refine Or.inr ?_
          rw [h] at v
          unfold mate at v
          split at v <;> omega
      have c := card_le_card sub
      have c4 : ∀ p q r s : ℤ, ({p, q, r, s} : Finset ℤ).card ≤ 4 := fun p q r s => by
        refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
        refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
        exact card_le_two
      have c' := (card_union_le _ _).trans (Nat.add_le_add
        (c4 ((i:ℤ)+1) (B.M - ((i:ℤ)+1)) (mate B.M a ((i:ℤ)+1)) (mate B.M a (B.M - ((i:ℤ)+1))))
        (c4 (a - ((i:ℤ)+1)) (a - (B.M - ((i:ℤ)+1))) (B.M + a - ((i:ℤ)+1)) (B.M + a - (B.M - ((i:ℤ)+1)))))
      have c'' := c.trans c'
      exact_mod_cast c'')
    (by
      have : ∀ j ∈ J, Start.ltop Φ (fun _ => 1) F j ≤ 1 := fun j _ => by
        unfold Start.ltop
        change 1 * ∏ x ∈ F j, (1:ℝ) ≤ 1
        simp
      refine (sum_le_card_nsmul _ _ 1 this).trans ?_
      rw [nsmul_eq_mul, mul_one]
      exact hW)
    (μ/2) (by positivity)
  refine ⟨fun ω => μ/2 ≤ |Start.lt_ Φ J (fun _ => 1) F ω - ex (indep B.prob) B.H (Start.lt_ Φ J (fun _ => 1) F)|,
    fun _ => Real.decidableLE _ _, dev, fun ω hω => ?_⟩
  push Not at hω
  have val : Start.lt_ Φ J (fun _ => 1) F ω ≤ ((candCherry B.M (Zset B ω) a).card : ℝ) := by
    unfold Start.lt_
    have each : ∀ j ∈ J, 1 * ∏ x ∈ F j, Start.fv Φ ω x ≤ if j ∈ candCherry B.M (Zset B ω) a then 1 else 0 := by
      intro j hj
      rw [one_mul]
      unfold candCherry
      obtain ⟨jX, mX, _⟩ := mem_filter.1 hj
      have zf : ∀ x ∈ F j, x ∈ B.Xn → Start.fv Φ ω x = if x ∈ Zset B ω then 1 else 0 := by
        intro x _ xX
        have idx := (Start.fold_idx O xX).1
        unfold Start.fv
        have pos : Φ.pos x < B.H := idx
        rw [dif_pos pos]
        refine if_congr ?_ rfl rfl
        change decide (ω ⟨_, idx⟩ = 0) = true ↔ _
        rw [decide_eq_true_iff]
        have e : B.at' ω x = ω ⟨_, idx⟩ := by unfold Start.at'; rw [dif_pos idx]
        unfold Zset
        rw [mem_filter, e]
        exact ⟨fun h => ⟨xX, h⟩, fun h => h.2⟩
      have m1 : j ∈ F j := mem_insert_self _ _
      have m2 : mate B.M a j ∈ F j := mem_insert_of_mem (mem_singleton_self _)
      have e : ∏ x ∈ F j, Start.fv Φ ω x = Start.fv Φ ω j * Start.fv Φ ω (mate B.M a j) := prod_pair (neq j hj)
      rw [e, zf j m1 jX, zf _ m2 mX]
      by_cases c1 : j ∈ Zset B ω
      · by_cases c2 : mate B.M a j ∈ Zset B ω
        · rw [if_pos c1, if_pos c2, mul_one, if_pos (mem_filter.2 ⟨c1, c2, neq j hj⟩)]
        · rw [if_neg c2, mul_zero]
          split <;> norm_num
      · rw [if_neg c1, zero_mul]
        split <;> norm_num
    refine (sum_le_sum each).trans ?_
    rw [sum_ite_mem, sum_const, nsmul_eq_mul, mul_one]
    exact_mod_cast card_le_card inter_subset_right
  have a' := abs_lt.1 hω
  rw [mean] at a'
  linarith [a'.1]

end TwoStars
