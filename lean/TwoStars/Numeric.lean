import TwoStars.Walk

/-!
# The numbers of the run, for large `n`

`n` is the size of the tree, `H` a small power of `n`, `P` a far smaller one (`P^50000 ≤ H`, `H^160 ≤ n`).
-/

open Finset

namespace TwoStars

/-- everything the numbers of the run need -/
structure Sizes (n H P n' ξ : ℝ) (w z : ℤ) (C : ℕ → Piece) (N : ℕ) (sp : Finset ℕ) (card : ℕ) : Prop where
  P20 : (10:ℝ)^20 ≤ P
  H100 : (10:ℝ)^100 ≤ H
  PH : P^50000 ≤ H
  Hn : H^160 ≤ n
  n'lo : n / 2 ≤ n'
  n'hi : n' ≤ n
  wlo : n / P ≤ w
  zlo : n / P ≤ z
  zhi : (z:ℝ) ≤ n
  ξ0 : 0 ≤ ξ
  ξ1 : ξ ≤ 1
  left : 1 / P ≤ ξ - ∑ l ∈ range N, ((C l).size:ℝ) / n'
  size1 : ∀ i, 1 ≤ (C i).size
  big : ∀ i < N, ((C i).size:ℝ)^2 * H^16 ≤ n
  total : ∑ i ∈ range N, ((C i).size:ℝ) ≤ n
  many : (N:ℝ) * H^8 ≤ 3 * n
  special : sp ⊆ range N
  few : ∀ i ∈ sp, (sp.card:ℝ) * (C i).size * H^24 ≤ 4 * n
  types : Real.log (2 * card) ≤ H

noncomputable def constP (n' ξ P H : ℝ) (w z : ℤ) : Const where
  n' := n'
  s0 := ξ
  P := P
  w := w
  Q := P
  σ := 1000 * P^4 / z
  Wm := 3 * P^4
  nb := 4
  p := (H^8)⁻¹

set_option maxHeartbeats 2000000 in
set_option maxRecDepth 8000 in
theorem numbers {n H P n' ξ δ0 : ℝ} {w z : ℤ} {C : ℕ → Piece} {N : ℕ} {sp : Finset ℕ} {card : ℕ}
    (S : Sizes n H P n' ξ w z C N sp card) (δ00 : 0 ≤ δ0) (δ0H : δ0 ≤ (H^3)⁻¹) :
    let K := constP n' ξ P H w z
    Sane C K N
    ∧ (∀ i < N, 32 * ((C i).size:ℝ)^2 * (8 * P^4 / w) ≤ K.p)
    ∧ (∀ i < N, 4 * ((C i).size:ℝ) ≤ n' * K.sS C i)
    ∧ 16 * P^4 ≤ (4 * (H^4)⁻¹) * z
    ∧ 1/P ≤ K.sS C N
    ∧ Real.log (2 * card) / H^6 + H^6 * (∑ j ∈ range N, 4 * K.c C j ^ 2) / 2 ≤ (H^4)⁻¹
    ∧ ((H^4)⁻¹ + δ0 + (H^4)⁻¹ + ∑ i ∈ range N, K.R1 C sp i)
        * Real.exp (19200 * 2 * Real.log (K.sS C 0 / K.sS C N)) ≤ H⁻¹
    ∧ δ0 + (H^4)⁻¹ + ∑ i ∈ range N, K.R2 C sp H⁻¹ i ≤ (P^100)⁻¹ := by
  intro K
  have P1 : (1:ℝ) ≤ P := le_trans (one_le_pow₀ (by norm_num)) S.P20
  have P0 : (0:ℝ) < P := lt_of_lt_of_le one_pos P1
  have H1 : (1:ℝ) ≤ H := le_trans (one_le_pow₀ (by norm_num)) S.H100
  have H0 : (0:ℝ) < H := lt_of_lt_of_le one_pos H1
  have n1 : (1:ℝ) ≤ n := (one_le_pow₀ H1).trans S.Hn
  have n0 : (0:ℝ) < n := lt_of_lt_of_le one_pos n1
  have n'0 : 0 < n' := lt_of_lt_of_le (by positivity) S.n'lo
  have w0 : (0:ℝ) < w := lt_of_lt_of_le (div_pos n0 P0) S.wlo
  have z0 : (0:ℝ) < z := lt_of_lt_of_le (div_pos n0 P0) S.zlo
  -- powers of P are below H
  have Pk : ∀ k : ℕ, k ≤ 50000 → P^k ≤ H := fun k hk => (pow_le_pow_right₀ P1 hk).trans S.PH
  have cst : ∀ (c : ℝ), c ≤ 10^100 → c ≤ H := fun c h => h.trans S.H100
  have Pc : ∀ (c : ℝ) (a k : ℕ), c ≤ 10^(20*a) → a + k ≤ 50000 → c * P^k ≤ H := by
    intro c a k hc hk
    have : c ≤ P^a := hc.trans (by rw [pow_mul]; exact pow_le_pow_left₀ (by norm_num) S.P20 a)
    calc c * P^k ≤ P^a * P^k := mul_le_mul_of_nonneg_right this (by positivity)
      _ = P^(a+k) := by rw [pow_add]
      _ ≤ H := Pk _ hk
  -- the step sizes
  have sS0 : K.sS C 0 = ξ := by unfold Const.sS; simp [K, constP]
  have sSi : ∀ i ≤ N, 1/P ≤ K.sS C i := by
    intro i iN
    refine S.left.trans ?_
    unfold Const.sS
    change ξ - ∑ l ∈ range N, ((C l).size:ℝ) / n' ≤ ξ - ∑ l ∈ range i, ((C l).size:ℝ) / n'
    have : ∑ l ∈ range i, ((C l).size:ℝ) / n' ≤ ∑ l ∈ range N, ((C l).size:ℝ) / n' :=
      sum_le_sum_of_subset_of_nonneg (range_mono iN) fun _ _ _ => div_nonneg (Nat.cast_nonneg _) n'0.le
    linarith
  have sSpos : ∀ i ≤ N, 0 < K.sS C i := fun i iN => lt_of_lt_of_le (div_pos one_pos P0) (sSi i iN)
  have p0 : (0:ℝ) ≤ (H^8)⁻¹ := by positivity
  have V : Sane C K N := by
    refine
      { n' := n'0, P := P0.le, w := by exact_mod_cast w0, Q := P1
        σ := by show 0 ≤ 1000 * P^4 / (z:ℝ); positivity
        Wm := by show 0 ≤ 3 * P^4; positivity
        p := p0, p2 := ?_, sS := sSpos }
    show (H^8)⁻¹ ≤ 1/2
    rw [one_div]
    refine inv_anti₀ (by norm_num) ?_
    exact (cst 2 (by norm_num)).trans (le_self_pow₀ H1 (by norm_num))
  -- a single piece
  have s1 : ∀ i, (1:ℝ) ≤ (C i).size := fun i => by exact_mod_cast S.size1 i
  have sn : ∀ i < N, ((C i).size:ℝ)^2 ≤ n := fun i iN =>
    (le_mul_of_one_le_right (sq_nonneg _) (one_le_pow₀ H1)).trans (S.big i iN)
  have sle : ∀ i < N, ((C i).size:ℝ) ≤ n := fun i iN =>
    (le_self_pow₀ (s1 i) (by norm_num : (2:ℕ) ≠ 0)).trans (sn i iN)
  have μb : K.μ ≤ 8 * P^5 / n ∧ 0 ≤ K.μ := by
    have e : K.μ = 8 * P^4 / w := rfl
    rw [e]
    refine ⟨?_, by positivity⟩
    rw [div_le_div_iff₀ w0 n0]
    have := (div_le_iff₀ P0).1 S.wlo
    have := mul_le_mul_of_nonneg_left this (show 0 ≤ 8 * P^4 by positivity)
    nlinarith only [this]
  have σb : K.σ ≤ 1000 * P^5 / n ∧ 0 ≤ K.σ := by
    have e : K.σ = 1000 * P^4 / z := rfl
    rw [e]
    refine ⟨?_, by positivity⟩
    rw [div_le_div_iff₀ z0 n0]
    have := (div_le_iff₀ P0).1 S.zlo
    have := mul_le_mul_of_nonneg_left this (show 0 ≤ 1000 * P^4 by positivity)
    nlinarith only [this]
  have τb : ∀ i < N, K.τ C i ≤ 4 * P * (C i).size / n ∧ 0 ≤ K.τ C i := by
    intro i iN
    have e : K.τ C i = 2 * (C i).size / (n' * K.sS C i) := rfl
    have d : n / (2 * P) ≤ n' * K.sS C i := by
      have := mul_le_mul S.n'lo (sSi i iN.le) (by positivity) n'0.le
      refine le_trans (le_of_eq ?_) this
      field_simp
    have d0 : 0 < n' * K.sS C i := mul_pos n'0 (sSpos i iN.le)
    rw [e]
    refine ⟨?_, by positivity⟩
    rw [div_le_div_iff₀ d0 n0]
    have := mul_le_mul_of_nonneg_left d (show 0 ≤ 4 * P * (C i).size by positivity)
    refine le_trans (le_of_eq ?_) this
    field_simp
    ring
  -- the two step bounds
  have D1b : ∀ i < N, K.D1 C i ≤ 2 * 10^5 * P^5 * ((C i).size / n) ∧ 0 ≤ K.D1 C i := by
    intro i iN
    have σ0 := σb.2
    have τ0 := (τb i iN).2
    have e : K.D1 C i = 128 * (C i).size * K.σ + 384 * K.τ C i := rfl
    rw [e]
    refine ⟨?_, by positivity⟩
    have a := mul_le_mul_of_nonneg_left σb.1 (show (0:ℝ) ≤ 128 * (C i).size by positivity)
    have c := (τb i iN).1
    have P5 : P ≤ P^5 := le_self_pow₀ P1 (by norm_num)
    have q : 0 ≤ ((C i).size:ℝ) / n := by positivity
    have c' : 4 * P * (C i).size / n ≤ 4 * P^5 * ((C i).size / n) := by
      rw [mul_div_assoc]; exact mul_le_mul_of_nonneg_right (by linarith) q
    have a' : 128 * ((C i).size:ℝ) * (1000 * P^5 / n) = 128000 * P^5 * ((C i).size / n) := by ring
    have : 0 ≤ P^5 * ((C i).size / n) := by positivity
    linarith
  have bigP : big K.Q ≤ 390625 * P^8 ∧ 0 ≤ big K.Q := by
    have e : big K.Q = (3 * P + 2)^8 := rfl
    rw [e]
    refine ⟨?_, by positivity⟩
    refine (pow_le_pow_left₀ (by positivity) (show 3 * P + 2 ≤ 5 * P by linarith) 8).trans (le_of_eq ?_)
    ring
  have D2b : ∀ i < N, K.D2 C i ≤ 3 * 10^10 * P^14 * ((C i).size / n) ∧ 0 ≤ K.D2 C i := by
    intro i iN
    have σ0 := σb.2
    have τ0 := (τb i iN).2
    have B0 := bigP.2
    have e : K.D2 C i = big K.Q * (1 + P) * (32 * (C i).size * K.σ + 16 * K.τ C i * (3 * P^4)) := rfl
    rw [e]
    refine ⟨?_, by positivity⟩
    set q : ℝ := (C i).size / n with hq
    have q0 : 0 ≤ q := by positivity
    have X : 32 * ((C i).size:ℝ) * K.σ + 16 * K.τ C i * (3 * P^4) ≤ 32192 * P^5 * q := by
      have a := mul_le_mul_of_nonneg_left σb.1 (show (0:ℝ) ≤ 32 * (C i).size by positivity)
      have a' : 32 * ((C i).size:ℝ) * (1000 * P^5 / n) = 32000 * P^5 * q := by rw [hq]; ring
      have c := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (τb i iN).1 (by norm_num : (0:ℝ) ≤ 16))
        (show 0 ≤ 3 * P^4 by positivity)
      have c' : 16 * (4 * P * ((C i).size:ℝ) / n) * (3 * P^4) = 192 * P^5 * q := by rw [hq]; ring
      linarith
    have Y : big K.Q * (1 + P) ≤ 390625 * P^8 * (2 * P) :=
      mul_le_mul bigP.1 (by linarith) (by positivity) (by positivity)
    refine (mul_le_mul Y X (by positivity) (by positivity)).trans ?_
    have : 390625 * P^8 * (2 * P) * (32192 * P^5 * q) = (390625 * 2 * 32192) * (P^14 * q) := by ring
    rw [this]
    have : 0 ≤ P^14 * q := by positivity
    nlinarith only [this]
  have cb : ∀ i < N, K.c C i ≤ 3 * 10^10 * P^14 * ((C i).size / n) ∧ 0 ≤ K.c C i := by
    intro i iN
    have q : 0 ≤ ((C i).size:ℝ) / n := by positivity
    refine ⟨max_le ((D1b i iN).1.trans ?_) (D2b i iN).1, le_trans (D1b i iN).2 (le_max_left _ _)⟩
    refine mul_le_mul_of_nonneg_right ?_ q
    exact mul_le_mul (by norm_num) (pow_le_pow_right₀ P1 (by norm_num)) (by positivity) (by positivity)
  -- the small errors of a piece
  have om : ∀ i < N, K.om C i ≤ 10^4 * P^10 / n ∧ K.om2 C i ≤ 10^4 * P^10 / n
      ∧ 0 ≤ K.om C i ∧ 0 ≤ K.om2 C i := by
    intro i iN
    have μ0 := μb.2
    have τ0 := (τb i iN).2
    have e1 : K.om C i = 40 * K.μ + 128 * ((C i).size:ℝ)^2 * K.μ^2 := rfl
    have e2 : K.om2 C i = 64 * ((C i).size:ℝ)^2 * K.μ^2 + 24 * K.μ + 32 * (C i).size * K.μ * K.τ C i
        + 4 * K.τ C i ^ 2 := rfl
    have s0 : (0:ℝ) ≤ (C i).size := Nat.cast_nonneg _
    have P5 : P^5 ≤ P^10 := pow_le_pow_right₀ P1 (by norm_num)
    have P6 : P^6 ≤ P^10 := pow_le_pow_right₀ P1 (by norm_num)
    have P2 : P^2 ≤ P^10 := pow_le_pow_right₀ P1 (by norm_num)
    have q2 : ((C i).size:ℝ)^2 / n^2 ≤ 1 / n := by
      rw [div_le_div_iff₀ (by positivity) n0]
      have := mul_le_mul_of_nonneg_right (sn i iN) n0.le
      nlinarith only [this]
    have μn : K.μ ≤ 8 * P^10 / n := μb.1.trans (div_le_div_of_nonneg_right (by linarith) n0.le)
    have sμ : ((C i).size:ℝ)^2 * K.μ^2 ≤ 64 * P^10 / n := by
      have := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ μ0 μb.1 2) (sq_nonneg ((C i).size:ℝ))
      refine this.trans ?_
      have e : ((C i).size:ℝ)^2 * (8 * P^5 / n)^2 = 64 * P^10 * (((C i).size:ℝ)^2 / n^2) := by ring
      rw [e, show 64 * P^10 / n = 64 * P^10 * (1/n) by ring]
      exact mul_le_mul_of_nonneg_left q2 (by positivity)
    have sμτ : ((C i).size:ℝ) * K.μ * K.τ C i ≤ 32 * P^10 / n := by
      have := mul_le_mul (mul_le_mul_of_nonneg_left μb.1 s0) (τb i iN).1 τ0 (by positivity)
      refine this.trans ?_
      have e : ((C i).size:ℝ) * (8 * P^5 / n) * (4 * P * (C i).size / n)
          = 32 * P^6 * (((C i).size:ℝ)^2 / n^2) := by ring
      rw [e, show 32 * P^10 / n = 32 * P^10 * (1/n) by ring]
      exact mul_le_mul (by linarith) q2 (by positivity) (by positivity)
    have ττ : K.τ C i ^ 2 ≤ 16 * P^10 / n := by
      refine (pow_le_pow_left₀ τ0 (τb i iN).1 2).trans ?_
      have e : (4 * P * ((C i).size:ℝ) / n)^2 = 16 * P^2 * (((C i).size:ℝ)^2 / n^2) := by ring
      rw [e, show 16 * P^10 / n = 16 * P^10 * (1/n) by ring]
      exact mul_le_mul (by linarith) q2 (by positivity) (by positivity)
    have u : 0 ≤ P^10 / n := by positivity
    rw [e1, e2]
    have r : ∀ c : ℝ, c * P^10 / n = c * (P^10 / n) := fun c => mul_div_assoc _ _ _
    rw [r] at μn sμ sμτ ττ
    rw [r]
    refine ⟨by linarith, by linarith, by positivity, by positivity⟩
  have rem1b : ∀ i < N, K.rem1 C i ≤ 10^8 * P^10 * (1/n + (H^8)⁻¹ * ((C i).size / n)) ∧ 0 ≤ K.rem1 C i := by
    intro i iN
    obtain ⟨o1, o2, o10, o20⟩ := om i iN
    have μ0 := μb.2
    have σ0 := σb.2
    have τ0 := (τb i iN).2
    have s0 : (0:ℝ) ≤ (C i).size := Nat.cast_nonneg _
    have D0 := (D1b i iN).2
    have e : K.rem1 C i = 24 * K.om C i + 576 * K.om2 C i
        + 4 * K.σ * (128 * (4 * (C i).size * K.μ + K.τ C i)) + 4 * (H^8)⁻¹ * K.D1 C i := by
      unfold Const.rem1
      simp [K, constP]
    rw [e]
    refine ⟨?_, by positivity⟩
    set q : ℝ := (C i).size / n with hq
    have q0 : 0 ≤ q := by positivity
    have q1 : q ≤ 1 := by rw [hq, div_le_one n0]; exact sle i iN
    have P5 : P ≤ P^5 := le_self_pow₀ P1 (by norm_num)
    have B : 4 * ((C i).size:ℝ) * K.μ + K.τ C i ≤ 36 * P^5 * q := by
      have a := mul_le_mul_of_nonneg_left μb.1 (show (0:ℝ) ≤ 4 * (C i).size by positivity)
      have a' : 4 * ((C i).size:ℝ) * (8 * P^5 / n) = 32 * P^5 * q := by rw [hq]; ring
      have c := (τb i iN).1
      have c' : 4 * P * ((C i).size:ℝ) / n ≤ 4 * P^5 * q := by
        rw [mul_div_assoc]; exact mul_le_mul_of_nonneg_right (by linarith) q0
      linarith
    have X : 4 * K.σ * (128 * (4 * (C i).size * K.μ + K.τ C i)) ≤ 2 * 10^7 * (P^10 * (1/n)) := by
      have a := mul_le_mul (mul_le_mul_of_nonneg_left σb.1 (by norm_num : (0:ℝ) ≤ 4))
        (mul_le_mul_of_nonneg_left B (by norm_num : (0:ℝ) ≤ 128)) (by positivity) (by positivity)
      refine a.trans ?_
      have e : 4 * (1000 * P^5 / n) * (128 * (36 * P^5 * q)) = 18432000 * (P^10 * (1/n) * q) := by ring
      rw [e]
      have u : 0 ≤ P^10 * (1/n) := by positivity
      have := mul_le_of_le_one_right u q1
      linarith
    have Y : 4 * (H^8)⁻¹ * K.D1 C i ≤ 8 * 10^5 * (P^10 * ((H^8)⁻¹ * q)) := by
      have a := mul_le_mul_of_nonneg_left (D1b i iN).1 (show 0 ≤ 4 * (H^8)⁻¹ by positivity)
      refine a.trans ?_
      have e : 4 * (H^8)⁻¹ * (2 * 10^5 * P^5 * q) = 8 * 10^5 * (P^5 * ((H^8)⁻¹ * q)) := by ring
      rw [e]
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ P1 (by norm_num))
        (by positivity)) (by norm_num)
    have r : (10:ℝ)^4 * P^10 / n = 10^4 * (P^10 * (1/n)) := by ring
    rw [r] at o1 o2
    have u : 0 ≤ P^10 * (1/n) := by positivity
    have v : 0 ≤ P^10 * ((H^8)⁻¹ * q) := by positivity
    have : 10^8 * P^10 * (1/n + (H^8)⁻¹ * q) = 10^8 * (P^10 * (1/n)) + 10^8 * (P^10 * ((H^8)⁻¹ * q)) := by ring
    rw [this]
    linarith
  have rem2b : ∀ i < N, K.rem2 C i H⁻¹ ≤ 10^13 * P^24 * (1/n + H⁻¹ * ((C i).size / n))
      ∧ 0 ≤ K.rem2 C i H⁻¹ := by
    intro i iN
    obtain ⟨o1, o2, o10, o20⟩ := om i iN
    have μ0 := μb.2
    have σ0 := σb.2
    have τ0 := (τb i iN).2
    have s0 : (0:ℝ) ≤ (C i).size := Nat.cast_nonneg _
    have D0 := (D2b i iN).2
    have B0 := bigP.2
    have Hi : (0:ℝ) ≤ H⁻¹ := (inv_pos.2 H0).le
    have e : K.rem2 C i H⁻¹ = big K.Q * (3 * P^4 * (19200 * P * H⁻¹ * K.τ C i + 24 * P * K.om C i
          + 56 * (1+P)^2 * K.om2 C i)
        + 32 * K.σ * ((1+P) * (8 * (C i).size * K.μ + 2 * K.τ C i))) + 4 * (H^8)⁻¹ * K.D2 C i := by
      unfold Const.rem2
      have : (8:ℝ) * (K.nb:ℝ) = 32 := by simp [K, constP]; norm_num
      rw [this]
      rfl
    rw [e]
    refine ⟨?_, by positivity⟩
    set q : ℝ := (C i).size / n with hq
    have q0 : 0 ≤ q := by positivity
    have q1 : q ≤ 1 := by rw [hq, div_le_one n0]; exact sle i iN
    set u : ℝ := 1/n with hu
    have u0 : 0 ≤ u := by positivity
    have r : (10:ℝ)^4 * P^10 / n = 10^4 * P^10 * u := by rw [hu]; ring
    rw [r] at o1 o2
    have P2 : (1+P)^2 ≤ 4 * P^2 := by
      have : (1+P) ≤ 2 * P := by linarith
      exact (pow_le_pow_left₀ (by positivity) this 2).trans (le_of_eq (by ring))
    have T1 : 19200 * P * H⁻¹ * K.τ C i ≤ 76800 * P^2 * (H⁻¹ * q) := by
      have a := mul_le_mul_of_nonneg_left (τb i iN).1 (show 0 ≤ 19200 * P * H⁻¹ by positivity)
      refine a.trans (le_of_eq ?_)
      rw [hq]; ring
    have T2 : 24 * P * K.om C i ≤ 240000 * P^12 * u := by
      have a := mul_le_mul_of_nonneg_left o1 (show 0 ≤ 24 * P by positivity)
      refine a.trans ?_
      have e : 24 * P * (10^4 * P^10 * u) = 240000 * (P^11 * u) := by ring
      rw [e, show 240000 * P^12 * u = 240000 * (P^12 * u) by ring]
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ P1 (by norm_num)) u0)
        (by norm_num)
    have T3 : 56 * (1+P)^2 * K.om2 C i ≤ 2240000 * P^12 * u := by
      have a := mul_le_mul (mul_le_mul_of_nonneg_left P2 (by norm_num : (0:ℝ) ≤ 56)) o2 o20 (by positivity)
      refine a.trans (le_of_eq ?_)
      ring
    have W : 3 * P^4 * (19200 * P * H⁻¹ * K.τ C i + 24 * P * K.om C i + 56 * (1+P)^2 * K.om2 C i)
        ≤ 3 * 10^5 * P^6 * (H⁻¹ * q) + 10^7 * P^16 * u := by
      have a := mul_le_mul_of_nonneg_left (add_le_add (add_le_add T1 T2) T3) (show 0 ≤ 3 * P^4 by positivity)
      refine a.trans ?_
      have e : 3 * P^4 * (76800 * P^2 * (H⁻¹ * q) + 240000 * P^12 * u + 2240000 * P^12 * u)
          = 230400 * (P^6 * (H⁻¹ * q)) + 7440000 * (P^16 * u) := by ring
      rw [e]
      have x : 0 ≤ P^6 * (H⁻¹ * q) := by positivity
      have y : 0 ≤ P^16 * u := by positivity
      nlinarith only [x, y]
    have B : 8 * ((C i).size:ℝ) * K.μ + 2 * K.τ C i ≤ 72 * P^5 * q := by
      have a := mul_le_mul_of_nonneg_left μb.1 (show (0:ℝ) ≤ 8 * (C i).size by positivity)
      have a' : 8 * ((C i).size:ℝ) * (8 * P^5 / n) = 64 * P^5 * q := by rw [hq]; ring
      have c := mul_le_mul_of_nonneg_left (τb i iN).1 (by norm_num : (0:ℝ) ≤ 2)
      have c' : 2 * (4 * P * ((C i).size:ℝ) / n) ≤ 8 * P^5 * q := by
        have e : 2 * (4 * P * ((C i).size:ℝ) / n) = 8 * P * q := by rw [hq]; ring
        rw [e]
        exact mul_le_mul_of_nonneg_right (by have := le_self_pow₀ P1 (by norm_num : (5:ℕ) ≠ 0); linarith) q0
      linarith
    have Z : 32 * K.σ * ((1+P) * (8 * (C i).size * K.μ + 2 * K.τ C i)) ≤ 5 * 10^6 * P^16 * u := by
      have a := mul_le_mul (mul_le_mul_of_nonneg_left σb.1 (by norm_num : (0:ℝ) ≤ 32))
        (mul_le_mul (show 1 + P ≤ 2 * P by linarith) B (by positivity) (by positivity)) (by positivity)
        (by positivity)
      refine a.trans ?_
      have e : 32 * (1000 * P^5 / n) * (2 * P * (72 * P^5 * q)) = 4608000 * (P^11 * u * q) := by
        rw [hu]; ring
      rw [e, show 5 * 10^6 * P^16 * u = 5 * 10^6 * (P^16 * u) by ring]
      have h1 : P^11 * u * q ≤ P^16 * u :=
        (mul_le_of_le_one_right (by positivity) q1).trans
          (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ P1 (by norm_num)) u0)
      have : 0 ≤ P^16 * u := by positivity
      linarith
    have Y : 4 * (H^8)⁻¹ * K.D2 C i ≤ 1.2 * 10^11 * P^14 * (H⁻¹ * q) := by
      have a := mul_le_mul_of_nonneg_left (D2b i iN).1 (show 0 ≤ 4 * (H^8)⁻¹ by positivity)
      refine a.trans ?_
      have h8 : (H^8)⁻¹ ≤ H⁻¹ := inv_anti₀ H0 (le_self_pow₀ H1 (by norm_num))
      have e : 4 * (H^8)⁻¹ * (3 * 10^10 * P^14 * q) = 1.2 * 10^11 * P^14 * ((H^8)⁻¹ * q) := by ring
      rw [e]
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right h8 q0) (by positivity)
    have WZ := mul_le_mul bigP.1 (add_le_add W Z) (by positivity) (by positivity)
    refine (add_le_add WZ Y).trans ?_
    have e : 390625 * P^8 * (3 * 10^5 * P^6 * (H⁻¹ * q) + 10^7 * P^16 * u + 5 * 10^6 * P^16 * u)
          + 1.2 * 10^11 * P^14 * (H⁻¹ * q)
        = (390625 * 3 * 10^5 + 1.2 * 10^11) * (P^14 * (H⁻¹ * q)) + (390625 * 15000000) * (P^24 * u) := by ring
    have f : 10^13 * P^24 * (u + H⁻¹ * q) = 10^13 * (P^24 * (H⁻¹ * q)) + 10^13 * (P^24 * u) := by ring
    rw [e, f]
    have x : P^14 * (H⁻¹ * q) ≤ P^24 * (H⁻¹ * q) :=
      mul_le_mul_of_nonneg_right (pow_le_pow_right₀ P1 (by norm_num)) (by positivity)
    have y : 0 ≤ P^24 * u := by positivity
    have x0 : 0 ≤ P^14 * (H⁻¹ * q) := by positivity
    nlinarith only [x, y, x0]
  -- sums
  have sumu : ∑ _i ∈ range N, (1/n : ℝ) ≤ 3 * (H^8)⁻¹ := by
    rw [sum_const, card_range, nsmul_eq_mul, mul_one_div, div_le_iff₀ n0]
    have h8 : (0:ℝ) < H^8 := pow_pos H0 8
    rw [show 3 * (H^8)⁻¹ * n = 3 * n / H^8 by ring, le_div_iff₀ h8]
    exact S.many
  have sumq : ∑ i ∈ range N, ((C i).size:ℝ) / n ≤ 1 := by
    rw [← sum_div, div_le_one n0]; exact S.total
  have sumb : ∀ a : ℝ, 0 ≤ a → ∑ i ∈ range N, (1/n + a * (((C i).size:ℝ) / n)) ≤ 3 * (H^8)⁻¹ + a := by
    intro a a0
    rw [sum_add_distrib, ← mul_sum]
    exact add_le_add sumu (mul_le_of_le_one_right a0 sumq)
  have spN : ∀ i ∈ sp, i < N := fun i hi => mem_range.1 (S.special hi)
  have spsum : ∑ i ∈ sp, ((C i).size:ℝ) / n ≤ 4 * (H^24)⁻¹ := by
    by_cases e : sp = ∅
    · rw [e, sum_empty]; positivity
    have c0 : (0:ℝ) < sp.card := by exact_mod_cast card_pos.2 (nonempty_iff_ne_empty.2 e)
    have each : ∀ i ∈ sp, ((C i).size:ℝ) / n ≤ 4 * (H^24)⁻¹ / sp.card := by
      intro i hi
      have h24 : (0:ℝ) < H^24 := pow_pos H0 24
      rw [div_le_div_iff₀ n0 c0, show 4 * (H^24)⁻¹ * n = 4 * n / H^24 by ring, le_div_iff₀ h24]
      have := S.few i hi
      linarith
    refine (sum_le_card_nsmul _ _ _ each).trans (le_of_eq ?_)
    rw [nsmul_eq_mul, mul_div_cancel₀ _ c0.ne']
  have spc : ∑ i ∈ sp, K.c C i ≤ 12 * 10^10 * P^14 * (H^24)⁻¹ := by
    refine (sum_le_sum fun i hi => (cb i (spN i hi)).1).trans ?_
    rw [← mul_sum]
    refine (mul_le_mul_of_nonneg_left spsum (by positivity)).trans (le_of_eq (by ring))
  have split : ∀ (R : ℕ → ℝ), (∀ i < N, 0 ≤ R i) →
      ∑ i ∈ range N, (if i ∈ sp then K.c C i else R i) ≤ ∑ i ∈ sp, K.c C i + ∑ i ∈ range N, R i := by
    intro R R0
    have e : ∀ i ∈ range N, (if i ∈ sp then K.c C i else R i) ≤ (if i ∈ sp then K.c C i else 0) + R i := by
      intro i hi
      have := R0 i (mem_range.1 hi)
      split <;> linarith
    refine (sum_le_sum e).trans ?_
    rw [sum_add_distrib, sum_ite_mem, inter_eq_right.2 S.special]
  -- H against the constants
  have small : ∀ (c : ℝ) (a k : ℕ), c ≤ 10^(20*a) → a + k ≤ 50000 → ∀ j m : ℕ, j + 1 ≤ m →
      c * P^k * (H^m)⁻¹ ≤ (H^j)⁻¹ := by
    intro c a k hc hk j m jm
    have h1 := Pc c a k hc hk
    have hm : (0:ℝ) < H^m := pow_pos H0 m
    have hj : (0:ℝ) < H^j := pow_pos H0 j
    rw [mul_inv_le_iff₀ hm, inv_mul_eq_div, le_div_iff₀ hj]
    calc c * P^k * H^j ≤ H * H^j := mul_le_mul_of_nonneg_right h1 hj.le
      _ = H^(j+1) := by ring
      _ ≤ H^m := pow_le_pow_right₀ H1 jm
  have SR1 : ∑ i ∈ range N, K.R1 C sp i ≤ (H^4)⁻¹ := by
    have a := split (K.rem1 C) (fun i iN => (rem1b i iN).2)
    have b : ∑ i ∈ range N, K.rem1 C i ≤ 10^8 * P^10 * (3 * (H^8)⁻¹ + (H^8)⁻¹) := by
      refine (sum_le_sum fun i hi => (rem1b i (mem_range.1 hi)).1).trans ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (sumb _ (by positivity)) (by positivity)
    have c1 := small (4 * 10^8) 1 10 (by norm_num) (by norm_num) 6 8 (by norm_num)
    have c2 := small (12 * 10^10) 1 14 (by norm_num) (by norm_num) 6 24 (by norm_num)
    have e : 10^8 * P^10 * (3 * (H^8)⁻¹ + (H^8)⁻¹) = 4 * 10^8 * P^10 * (H^8)⁻¹ := by ring
    have h6 : 2 * (H^6)⁻¹ ≤ (H^4)⁻¹ := by
      have := small 2 1 0 (by norm_num) (by norm_num) 4 6 (by norm_num)
      simpa using this
    unfold Const.R1
    linarith [spc]
  have SR2 : ∑ i ∈ range N, K.R2 C sp H⁻¹ i ≤ 10^14 * P^24 * H⁻¹ := by
    have a := split (fun i => K.rem2 C i H⁻¹) (fun i iN => (rem2b i iN).2)
    have b : ∑ i ∈ range N, K.rem2 C i H⁻¹ ≤ 10^13 * P^24 * (3 * (H^8)⁻¹ + H⁻¹) := by
      refine (sum_le_sum fun i hi => (rem2b i (mem_range.1 hi)).1).trans ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (sumb _ (inv_pos.2 H0).le) (by positivity)
    have h8 : (H^8)⁻¹ ≤ H⁻¹ := inv_anti₀ H0 (le_self_pow₀ H1 (by norm_num))
    have h24 : (H^24)⁻¹ ≤ H⁻¹ := inv_anti₀ H0 (le_self_pow₀ H1 (by norm_num))
    have P14 : P^14 ≤ P^24 := pow_le_pow_right₀ P1 (by norm_num)
    have c1 : 12 * 10^10 * P^14 * (H^24)⁻¹ ≤ 12 * 10^10 * (P^24 * H⁻¹) := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left (mul_le_mul P14 h24 (by positivity) (by positivity)) (by norm_num)
    have c2 : 10^13 * P^24 * (3 * (H^8)⁻¹ + H⁻¹) ≤ 4 * 10^13 * (P^24 * H⁻¹) := by
      have := mul_le_mul_of_nonneg_left (show 3 * (H^8)⁻¹ + H⁻¹ ≤ 4 * H⁻¹ by linarith)
        (show 0 ≤ 10^13 * P^24 by positivity)
      linarith
    have x : 0 ≤ P^24 * H⁻¹ := by positivity
    unfold Const.R2
    nlinarith only [spc, a, b, c1, c2, x]
  have c4 : ∀ j, (0:ℝ) < H^j := fun j => pow_pos H0 j
  refine ⟨V, fun i iN => ?_, fun i iN => ?_, ?_, sSi N le_rfl, ?_, ?_, ?_⟩
  · have a := mul_le_mul_of_nonneg_left μb.1 (show 0 ≤ 32 * ((C i).size:ℝ)^2 by positivity)
    refine a.trans ?_
    show 32 * ((C i).size:ℝ)^2 * (8 * P^5 / n) ≤ (H^8)⁻¹
    have h16 := S.big i iN
    have q : ((C i).size:ℝ)^2 / n ≤ (H^16)⁻¹ := by
      rw [div_le_iff₀ n0, inv_mul_eq_div, le_div_iff₀ (c4 16)]; exact h16
    have e : 32 * ((C i).size:ℝ)^2 * (8 * P^5 / n) = 256 * P^5 * (((C i).size:ℝ)^2 / n) := by ring
    rw [e]
    exact (mul_le_mul_of_nonneg_left q (by positivity)).trans
      (small 256 1 5 (by norm_num) (by norm_num) 8 16 (by norm_num))
  · have d : n / (2 * P) ≤ n' * K.sS C i := by
      have := mul_le_mul S.n'lo (sSi i iN.le) (by positivity) n'0.le
      refine le_trans (le_of_eq ?_) this
      field_simp
    refine le_trans ?_ d
    rw [le_div_iff₀ (by positivity)]
    have h16 := S.big i iN
    have h1 : (8 * P)^2 ≤ H^16 := by
      refine le_trans ?_ (le_self_pow₀ H1 (by norm_num : (16:ℕ) ≠ 0))
      rw [mul_pow]
      exact Pc (8^2) 1 2 (by norm_num) (by norm_num)
    have h2 : (8 * P * (C i).size)^2 ≤ n := by
      rw [mul_pow]
      refine le_trans (mul_le_mul_of_nonneg_right h1 (sq_nonneg _)) ?_
      rw [mul_comm]; exact h16
    have h3 : 8 * P * (C i).size ≤ n :=
      (le_self_pow₀ (by
        have := mul_le_mul P1 (s1 i) zero_le_one P0.le
        nlinarith only [this, P0]) (by norm_num : (2:ℕ) ≠ 0)).trans h2
    linarith
  · have zP := (div_le_iff₀ P0).1 S.zlo
    have h5 : 4 * P^5 * H^4 ≤ n := by
      have h1 := Pc 4 1 5 (by norm_num) (by norm_num)
      refine le_trans (mul_le_mul_of_nonneg_right h1 (c4 4).le) (le_trans ?_ S.Hn)
      rw [show H * H^4 = H^5 by ring]
      exact pow_le_pow_right₀ H1 (by norm_num)
    rw [show 4 * (H^4)⁻¹ * (z:ℝ) = 4 * z / H^4 by ring, le_div_iff₀ (c4 4)]
    have : 16 * P^4 * H^4 * P ≤ 4 * z * P := by
      have e : 16 * P^4 * H^4 * P = 4 * (4 * P^5 * H^4) := by ring
      rw [e]
      have := h5.trans zP
      linarith only [this]
    exact le_of_mul_le_mul_right this P0
  · have h1 : Real.log (2 * card) / H^6 ≤ (H^5)⁻¹ := by
      rw [div_le_iff₀ (c4 6), show (H^5)⁻¹ * H^6 = H by field_simp]
      exact S.types
    have h2 : ∑ j ∈ range N, 4 * K.c C j ^ 2 ≤ 36 * 10^20 * P^28 * (H^80)⁻¹ := by
      have each : ∀ j ∈ range N, 4 * K.c C j ^ 2 ≤ 36 * 10^20 * P^28 * (H^80)⁻¹ * (((C j).size:ℝ) / n) := by
        intro j hj
        have jN := mem_range.1 hj
        have s0 : (0:ℝ) ≤ (C j).size := Nat.cast_nonneg _
        have a := pow_le_pow_left₀ (cb j jN).2 (cb j jN).1 2
        have q : ((C j).size:ℝ) / n ≤ (H^80)⁻¹ := by
          rw [div_le_iff₀ n0, inv_mul_eq_div, le_div_iff₀ (c4 80)]
          have h1 : (((C j).size:ℝ) * H^80)^2 ≤ n^2 := by
            have e : (((C j).size:ℝ) * H^80)^2 = ((C j).size:ℝ)^2 * H^160 := by ring
            rw [e, sq n]
            exact mul_le_mul (sn j jN) S.Hn (c4 160).le n0.le
          exact (sq_le_sq₀ (mul_nonneg s0 (c4 80).le) n0.le).1 h1
        have e : 4 * (3 * 10^10 * P^14 * (((C j).size:ℝ) / n))^2
            = 36 * 10^20 * P^28 * (((C j).size:ℝ) / n) * (((C j).size:ℝ) / n) := by ring
        have f : 36 * 10^20 * P^28 * (H^80)⁻¹ * (((C j).size:ℝ) / n)
            = 36 * 10^20 * P^28 * (((C j).size:ℝ) / n) * (H^80)⁻¹ := by ring
        refine (mul_le_mul_of_nonneg_left a (by norm_num : (0:ℝ) ≤ 4)).trans ?_
        rw [e, f]
        exact mul_le_mul_of_nonneg_left q (by positivity)
      refine (sum_le_sum each).trans ?_
      rw [← mul_sum]
      exact mul_le_of_le_one_right (by positivity) sumq
    have h3 : H^6 * (∑ j ∈ range N, 4 * K.c C j ^ 2) / 2 ≤ (H^5)⁻¹ := by
      have a := mul_le_mul_of_nonneg_left h2 (c4 6).le
      have b := small (18 * 10^20) 2 28 (by norm_num) (by norm_num) 5 74 (by norm_num)
      have e : H^6 * (36 * 10^20 * P^28 * (H^80)⁻¹) / 2 = 18 * 10^20 * P^28 * (H^74)⁻¹ := by
        field_simp
        ring
      exact (div_le_div_of_nonneg_right a (by norm_num)).trans (e ▸ b)
    have h4 : 2 * (H^5)⁻¹ ≤ (H^4)⁻¹ := by
      have := small 2 1 0 (by norm_num) (by norm_num) 4 5 (by norm_num)
      simpa using this
    linarith
  · have r : K.sS C 0 / K.sS C N ≤ P := by
      rw [sS0, div_le_iff₀ (sSpos N le_rfl)]
      have := mul_le_mul_of_nonneg_left (sSi N le_rfl) P0.le
      rw [mul_one_div, div_self P0.ne'] at this
      exact S.ξ1.trans this
    have ge : 1 ≤ K.sS C 0 / K.sS C N := by
      rw [le_div_iff₀ (sSpos N le_rfl), one_mul]
      unfold Const.sS
      have : (0:ℝ) ≤ ∑ l ∈ range N, ((C l).size:ℝ) / K.n' :=
        sum_nonneg fun _ _ => div_nonneg (Nat.cast_nonneg _) V.n'.le
      simp only [range_zero, sum_empty, sub_zero]
      linarith
    have ex : Real.exp (19200 * 2 * Real.log (K.sS C 0 / K.sS C N)) ≤ H := by
      have e : (19200:ℝ) * 2 = ((38400:ℕ):ℝ) := by norm_num
      rw [e, Real.exp_nat_mul, Real.exp_log (lt_of_lt_of_le one_pos ge)]
      exact (pow_le_pow_left₀ (le_trans zero_le_one ge) r _).trans (Pk _ (by norm_num))
    have L : (H^4)⁻¹ + δ0 + (H^4)⁻¹ + ∑ i ∈ range N, K.R1 C sp i ≤ 4 * (H^3)⁻¹ := by
      have : (H^4)⁻¹ ≤ (H^3)⁻¹ := inv_anti₀ (c4 3) (pow_le_pow_right₀ H1 (by norm_num))
      linarith
    refine (mul_le_mul L ex (Real.exp_pos _).le (by positivity)).trans ?_
    have := small 4 1 0 (by norm_num) (by norm_num) 1 2 (by norm_num)
    rw [pow_zero, mul_one, pow_one] at this
    refine le_trans (le_of_eq ?_) this
    field_simp
  · have a : (H^3)⁻¹ ≤ H⁻¹ := inv_anti₀ H0 (le_self_pow₀ H1 (by norm_num))
    have b : (H^4)⁻¹ ≤ H⁻¹ := inv_anti₀ H0 (le_self_pow₀ H1 (by norm_num))
    have P24 : (1:ℝ) ≤ P^24 := one_le_pow₀ P1
    have c : 2 * H⁻¹ + 10^14 * P^24 * H⁻¹ ≤ 2 * 10^14 * P^24 * H⁻¹ := by
      have Hi : (0:ℝ) ≤ H⁻¹ := (inv_pos.2 H0).le
      have : H⁻¹ * 1 ≤ H⁻¹ * P^24 := mul_le_mul_of_nonneg_left P24 Hi
      nlinarith only [this, Hi]
    have d : 2 * 10^14 * P^24 * H⁻¹ ≤ (P^100)⁻¹ := by
      have h1 := Pc (2 * 10^14) 1 124 (by norm_num) (by norm_num)
      rw [mul_inv_le_iff₀ H0, inv_mul_eq_div, le_div_iff₀ (pow_pos P0 100), mul_assoc, ← pow_add,
        show (24:ℕ) + 100 = 124 by norm_num]
      exact h1
    linarith

end TwoStars
