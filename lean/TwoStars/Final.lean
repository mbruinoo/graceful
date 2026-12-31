import TwoStars.Walk16

/-!
# Trees with two leafy nodes: the good placement exists, hence the theorem
-/

open Finset SimpleGraph Filter Asymptotics

namespace TwoStars

theorem large_eventually {c γ : ℝ} (c0 : 0 < c) (γ0 : 0 < γ) (γ1 : γ ≤ 1/10) (cγ : c ≤ γ / 10^8) :
    ∀ᶠ n : ℕ in atTop, Large c γ n := by
  have X : ∀ᶠ n : ℕ in atTop, (10:ℝ)^30 ≤ (n:ℝ)^c :=
    ((tendsto_rpow_atTop c0).comp tendsto_natCast_atTop_atTop).eventually_ge_atTop _
  have L : ∀ᶠ n : ℕ in atTop, 100 * Real.log n ≤ (n:ℝ)^(γ/16) := by
    have h := (isLittleO_log_rpow_atTop (r := γ/16) (by positivity)).def (show (0:ℝ) < 1/100 by norm_num)
    have h' := tendsto_natCast_atTop_atTop.eventually h
    filter_upwards [h', eventually_ge_atTop 1] with n hn n1
    have l0 : 0 ≤ Real.log n := Real.log_nonneg (by exact_mod_cast n1)
    have p0 : 0 ≤ (n:ℝ)^(γ/16) := Real.rpow_nonneg (Nat.cast_nonneg _) _
    rw [Real.norm_of_nonneg l0, Real.norm_of_nonneg p0] at hn
    linarith
  filter_upwards [X, L] with n h1 h2
  exact { c0 := c0, γ1 := γ1, cγ := cγ, X30 := h1, logn := h2 }

section

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
variable {c γ : ℝ}

/-- there are enough leaves, and enough cherry nodes to build the special nodes -/
theorem enough_leaves (L : Large c γ (Fintype.card V)) (γ0 : 0 < γ) (u v : V)
    (lu : (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G u)
    (many : (Fintype.card V : ℝ) ^ (1 - c) ≤ ((univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w).card : ℝ)) :
    4 ≤ leaves G u ∧ (∃ w, w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w) ∧ 24 ≤ Fintype.card V
      ∧ 1 ≤ LP γ (Fintype.card V)
      ∧ qP c (Fintype.card V) + 2 * (Fintype.card V / (LP γ (Fintype.card V) + 1) + 4) + 4
          ≤ (univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w).card := by
  set n := Fintype.card V with hn
  have n0 : (0:ℝ) < n := L.n0
  have n1 : (1:ℝ) ≤ n := L.n1
  have X0 := L.X0
  have X30 := L.X_le
  have nb := L.n_big
  have e : (n:ℝ) ^ (1 - c) = n / Xp c n := by
    unfold Xp
    rw [Real.rpow_sub n0, Real.rpow_one]
  rw [e] at lu many
  have big : (1000:ℝ) ≤ n / Xp c n := by
    have s := L.X_n 2 (by norm_num)
    rw [le_div_iff₀ X0]
    have : 1000 * Xp c n ≤ Xp c n ^ 2 := by
      rw [sq]
      exact mul_le_mul_of_nonneg_right (le_trans (by norm_num) X30) X0.le
    linarith
  have a : 4 ≤ leaves G u := by
    have : (4:ℝ) ≤ leaves G u := le_trans (le_trans (by norm_num) big) lu
    exact_mod_cast this
  have b : ∃ w, w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w := by
    have : (0:ℝ) < ((univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w).card : ℝ) :=
      lt_of_lt_of_le (lt_of_lt_of_le (by norm_num) big) many
    have h : 0 < (univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w).card := by exact_mod_cast this
    obtain ⟨w, hw⟩ := card_pos.1 h
    exact ⟨w, (mem_filter.1 hw).2⟩
  have c24 : 24 ≤ n := by
    have : (24:ℝ) ≤ n := by
      have c3 : (10:ℝ)^2 ≤ 10^60 := pow_le_pow_right₀ (by norm_num) (by norm_num)
      exact le_trans (by norm_num) (c3.trans nb)
    exact_mod_cast this
  have L1 : 1 ≤ LP γ n := by
    unfold LP
    rw [Nat.one_le_floor_iff]
    exact Real.one_le_rpow n1 (by have := L.γ1; linarith)
  refine ⟨a, b, c24, L1, ?_⟩
  have dL : ((n / (LP γ n + 1) : ℕ) : ℝ) ≤ (n:ℝ) ^ (1/2 + γ) := by
    have h1 : (n:ℝ) ^ (1/2 - γ) ≤ (LP γ n : ℝ) + 1 := by
      unfold LP
      exact (Nat.lt_floor_add_one _).le
    have p : (0:ℝ) < (n:ℝ) ^ (1/2 - γ) := Real.rpow_pos_of_pos n0 _
    refine (Nat.cast_div_le).trans ?_
    push_cast
    refine (div_le_div_of_nonneg_left n0.le p h1).trans (le_of_eq ?_)
    rw [div_eq_iff p.ne', ← Real.rpow_add n0]
    ring_nf
    rw [Real.rpow_one]
  have small : Xp c n ^ 1000 * (n:ℝ) ^ (1/2 + γ) ≤ n := by
    have h : Xp c n ^ 1000 ≤ (n:ℝ) ^ (1/10 : ℝ) := by
      refine L.Xpow_le 1000 _ ?_
      have := L.c1
      push_cast; linarith
    have h2 : (n:ℝ) ^ (1/10:ℝ) * (n:ℝ) ^ (1/2+γ) ≤ (n:ℝ) ^ (1:ℝ) := by
      rw [← Real.rpow_add n0]
      refine Real.rpow_le_rpow_of_exponent_le n1 ?_
      have := L.γ1
      linarith
    rw [Real.rpow_one] at h2
    exact (mul_le_mul_of_nonneg_right h (Real.rpow_nonneg n0.le _)).trans h2
  have q := L.q_hi
  have half : (1:ℝ) ≤ (n:ℝ) ^ (1/2 + γ) := Real.one_le_rpow n1 (by linarith)
  have real : (qP c n : ℝ) + 2 * (((n / (LP γ n + 1) : ℕ) : ℝ) + 4) + 4
      ≤ ((univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w).card : ℝ) := by
    refine le_trans ?_ many
    have ten : (10:ℝ)^6 ≤ Xp c n := le_trans (by norm_num) X30
    -- `q ≤ n / (4 X)` and `n^{1/2+γ} ≤ n / (100 X)`
    have s1 : (n:ℝ) ^ (1/2 + γ) * 100 ≤ n / Xp c n := by
      rw [le_div_iff₀ X0]
      refine le_trans ?_ small
      have h : 100 * Xp c n ≤ Xp c n ^ 1000 := by
        have h1 : 100 * Xp c n ≤ Xp c n ^ 2 := by
          rw [sq]
          exact mul_le_mul_of_nonneg_right (le_trans (by norm_num) ten) X0.le
        exact h1.trans (pow_le_pow_right₀ L.X1 (by norm_num))
      have := mul_le_mul_of_nonneg_right h (Real.rpow_nonneg n0.le (1/2 + γ))
      linarith
    have s2 : (n:ℝ) / Xp c n ^ 3 * 100 ≤ n / Xp c n := by
      have h := L.cmp 1 3 100 (by norm_num) (by norm_num) (by norm_num)
      rw [pow_one] at h
      linarith
    linarith
  exact_mod_cast real

end

theorem goodExists : GoodExists := by
  intro γ γ0 γ1
  refine ⟨γ / 10^8, by positivity, fun c c0 cγ => ?_⟩
  obtain ⟨n₀, H⟩ := eventually_atTop.1 (large_eventually c0 γ0 γ1 cγ)
  refine ⟨n₀, ?_⟩
  intro V _ _ G _ T hn u v uv lu lv many deg iu iv
  have L := H _ hn
  obtain ⟨a, ⟨w, wu, wv, lw⟩, n24, L1, cnt⟩ := enough_leaves G L γ0 u v lu many
  have b : 4 ≤ leaves G v := by
    have many' : (Fintype.card V : ℝ) ^ (1 - c) ≤ ((univ.filter fun w => w ≠ v ∧ w ≠ u ∧ 2 ≤ leaves G w).card : ℝ) := by
      have e : (univ.filter fun w => w ≠ v ∧ w ≠ u ∧ 2 ≤ leaves G w)
          = univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w :=
        filter_congr fun w _ => and_left_comm
      rw [e]; exact many
    exact (enough_leaves G L γ0 v u lv many').1
  have two : ∀ x : V, 4 ≤ leaves G x → 2 ≤ G.degree x := by
    intro x h
    have : leaves G x ≤ G.degree x := by
      unfold leaves
      rw [← card_neighborFinset_eq_degree]
      exact card_filter_le _ _
    omega
  rcases exists_frame T u v uv a b w wu wv lw n24 with ⟨⟨F⟩⟩ | ⟨⟨F⟩⟩
  · left
    obtain ⟨D⟩ := exists_treeData G T u v F (LP γ (Fintype.card V)) (qP c (Fintype.card V)) L1 (two u a) cnt
    exact Ctx.good (X := ⟨L, γ0, T, D, uv, lu, lv, deg, iu, iv⟩)
  · right
    have e : (univ.filter fun w => w ≠ v ∧ w ≠ u ∧ 2 ≤ leaves G w)
        = univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w :=
      filter_congr fun w _ => and_left_comm
    obtain ⟨D⟩ := exists_treeData G T v u F (LP γ (Fintype.card V)) (qP c (Fintype.card V)) L1 (two v b)
      (by rw [e]; exact cnt)
    exact Ctx.good (X := ⟨L, γ0, T, D, uv.symm, lv, lu, fun x hv hu => deg x hu hv, iv, iu⟩)

/-- **Trees with two leafy nodes are graceful.** -/
theorem twoStars : TwoStarsStatement := twoStars_of_good goodExists

end TwoStars
