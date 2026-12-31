import TwoStars.StartUnion
import TwoStars.Good
import TwoStars.Numeric

/-!
# The sizes of everything, for large `n`

`X = n^c ≥ 10^30` and `c ≤ γ/10^8` are all that is used.
-/

open Finset

namespace TwoStars

structure Large (c γ : ℝ) (n : ℕ) : Prop where
  c0 : 0 < c
  γ1 : γ ≤ 1 / 10
  cγ : c ≤ γ / 10^8
  X30 : (10:ℝ)^30 ≤ (n:ℝ)^c
  logn : 100 * Real.log n ≤ (n:ℝ)^(γ/16)

noncomputable def Xp (c : ℝ) (n : ℕ) : ℝ := (n:ℝ)^c
noncomputable def PP (c : ℝ) (n : ℕ) : ℝ := Xp c n ^ 26
noncomputable def HH (γ : ℝ) (n : ℕ) : ℝ := (n:ℝ)^(γ/16)
noncomputable def sR (n : ℕ) : ℝ := (n:ℝ)^((1:ℝ)/8)
noncomputable def τR (γ : ℝ) (n : ℕ) : ℝ := (HH γ n ^ 4)⁻¹

namespace Large

variable {c γ : ℝ} {n : ℕ} (L : Large c γ n)
include L

theorem c1 : c ≤ 1 / 10^9 := by
  have := L.cγ; have := L.γ1; linarith

theorem n1 : (1:ℝ) ≤ n := by
  rcases Nat.eq_zero_or_pos n with h | h
  · have := L.X30
    rw [h, Nat.cast_zero, Real.zero_rpow L.c0.ne'] at this
    exact absurd this (by norm_num)
  · exact_mod_cast h

theorem n0 : (0:ℝ) < n := lt_of_lt_of_le one_pos L.n1

theorem X_le : (10:ℝ)^30 ≤ Xp c n := L.X30

theorem X0 : 0 < Xp c n := lt_of_lt_of_le (by norm_num) L.X30

theorem X1 : 1 ≤ Xp c n := le_trans (by norm_num) L.X30

theorem Xpow (k : ℕ) : Xp c n ^ k = (n:ℝ)^(c * k) := by
  unfold Xp
  rw [← Real.rpow_natCast, ← Real.rpow_mul L.n0.le]

theorem Xpow_le (k : ℕ) (a : ℝ) (h : c * k ≤ a) : Xp c n ^ k ≤ (n:ℝ)^a := by
  rw [L.Xpow]
  exact Real.rpow_le_rpow_of_exponent_le L.n1 h

theorem X_n (k : ℕ) (hk : k ≤ 1000000) : Xp c n ^ k ≤ n := by
  have := L.Xpow_le k 1 (by
    have h1 := L.c1
    have : (k:ℝ) ≤ 1000000 := by exact_mod_cast hk
    have := mul_le_mul h1 this (Nat.cast_nonneg k) (by norm_num)
    linarith)
  rwa [Real.rpow_one] at this

/-- `n` over a small power of `n` is still large -/
theorem big (k : ℕ) (hk : k ≤ 999999) : Xp c n ≤ n / Xp c n ^ k := by
  rw [le_div_iff₀ (pow_pos L.X0 _), ← pow_succ']
  exact L.X_n _ (by omega)

theorem eps_eq : eps c n = (Xp c n)⁻¹ := by
  unfold eps Xp
  rw [Real.rpow_neg L.n0.le]

theorem w_lo : n / Xp c n ^ 2 ≤ (wP c n : ℝ) := by
  unfold wP
  refine le_trans (le_of_eq ?_) (Int.le_ceil _)
  rw [L.eps_eq, inv_pow, inv_mul_eq_div]

theorem w_hi : (wP c n : ℝ) ≤ n / Xp c n ^ 2 + 1 := by
  unfold wP
  refine (Int.ceil_lt_add_one _).le.trans (le_of_eq ?_)
  rw [L.eps_eq, inv_pow, inv_mul_eq_div]

theorem z_lo : n / Xp c n ^ 15 - 1 ≤ (zP c n : ℝ) := by
  unfold zP
  refine le_trans ?_ (Int.sub_one_lt_floor _).le
  refine sub_le_sub_right ?_ _
  rw [L.eps_eq, inv_pow, inv_mul_eq_div, le_div_iff₀ (pow_pos L.X0 _), div_mul_eq_mul_div,
    div_le_iff₀ (pow_pos L.X0 _)]
  have := L.w_lo
  rw [div_le_iff₀ (pow_pos L.X0 _)] at this
  have h := mul_le_mul_of_nonneg_right this (pow_nonneg L.X0.le 13)
  refine h.trans (le_of_eq ?_)
  ring

theorem z_hi : (zP c n : ℝ) ≤ wP c n / Xp c n ^ 13 := by
  unfold zP
  refine (Int.floor_le _).trans (le_of_eq ?_)
  rw [L.eps_eq, inv_pow, inv_mul_eq_div]

theorem q_lo : n / Xp c n ^ 3 ≤ (qP c n : ℝ) := by
  unfold qP
  refine le_trans (le_of_eq ?_) (Nat.le_ceil _)
  rw [L.eps_eq, inv_pow, inv_mul_eq_div]

theorem q_hi : (qP c n : ℝ) ≤ n / Xp c n ^ 3 + 1 := by
  unfold qP
  refine (Nat.ceil_lt_add_one ?_).le.trans (le_of_eq ?_)
  · rw [L.eps_eq]
    exact mul_nonneg (pow_nonneg (inv_nonneg.2 L.X0.le) _) (Nat.cast_nonneg _)
  · rw [L.eps_eq, inv_pow, inv_mul_eq_div]

/-- any `n / X^k` with a constant in front -/
theorem cmp (a b : ℕ) (C : ℝ) (C0 : 0 ≤ C) (hC : C ≤ 10^30) (h : a + 1 ≤ b) :
    C * (n / Xp c n ^ b) ≤ n / Xp c n ^ a := by
  have X0 := L.X0
  have h1 : C ≤ Xp c n ^ (b - a) := by
    refine hC.trans (L.X_le.trans ?_)
    calc Xp c n = Xp c n ^ 1 := (pow_one _).symm
      _ ≤ Xp c n ^ (b - a) := pow_le_pow_right₀ L.X1 (by omega)
  have e : Xp c n ^ b = Xp c n ^ a * Xp c n ^ (b - a) := by rw [← pow_add]; congr 1; omega
  have p1 := pow_pos X0 a
  have p2 := pow_pos X0 (b - a)
  rw [e, mul_div_assoc', div_le_div_iff₀ (mul_pos p1 p2) p1]
  have := mul_le_mul_of_nonneg_right h1 (mul_nonneg L.n0.le p1.le)
  linarith [show C * (n:ℝ) * Xp c n ^ a = C * (n * Xp c n ^ a) by ring,
    show (n:ℝ) * (Xp c n ^ a * Xp c n ^ (b - a)) = Xp c n ^ (b - a) * (n * Xp c n ^ a) by ring]

theorem nX_big (k : ℕ) (hk : k ≤ 999999) : (10:ℝ)^30 ≤ n / Xp c n ^ k := L.X_le.trans (L.big k hk)

/-- the integers of the start -/
theorem zw_facts : 1 ≤ zP c n ∧ (10:ℝ)^29 ≤ zP c n ∧ 64 * (2 * zP c n + 120) ≤ wP c n ∧ 4 * zP c n + 8 ≤ wP c n
    ∧ 8 ≤ wP c n ∧ zP c n < wP c n := by
  have h15 := L.nX_big 15 (by norm_num)
  have zl := L.z_lo
  have z29 : (10:ℝ)^29 ≤ zP c n := by
    have : (10:ℝ)^29 ≤ 10^30 - 1 := by norm_num
    linarith
  have z1 : 1 ≤ zP c n := by
    have : (1:ℝ) ≤ zP c n := le_trans (by norm_num) z29
    exact_mod_cast this
  have h13 : (10:ℝ)^30 ≤ Xp c n ^ 13 :=
    L.X_le.trans (le_trans (le_of_eq (pow_one _).symm) (pow_le_pow_right₀ L.X1 (by norm_num)))
  have zw : (zP c n : ℝ) * 10^30 ≤ wP c n := by
    have := L.z_hi
    rw [le_div_iff₀ (pow_pos L.X0 _)] at this
    exact (mul_le_mul_of_nonneg_left h13 (le_trans (by norm_num) z29)).trans this
  have w10 : (64 * (2 * (zP c n:ℝ) + 120)) ≤ wP c n := by
    have z1' : (1:ℝ) ≤ zP c n := by exact_mod_cast z1
    refine le_trans ?_ zw
    have : (zP c n:ℝ) * 10^30 = zP c n * 10^30 := rfl
    nlinarith
  have w64 : 64 * (2 * zP c n + 120) ≤ wP c n := by exact_mod_cast w10
  exact ⟨z1, z29, w64, by omega, by omega, by omega⟩

end Large

/-! ## The start -/

noncomputable def outO (O : Finset ℤ) : Finset ℤ := if O = ∅ then ∅ else {2}

theorem card_outO (O : Finset ℤ) : (outO O).card ≤ 1 := by
  unfold outO; split <;> simp

/-- what the tree gives: `M`, the excluded fold pair, and the number `m` of non-special nodes of the rest -/
noncomputable def startB (M : ℤ) (c : ℝ) (n m : ℕ) (out : Finset ℤ) : Start :=
  ⟨M, wP c n, zP c n, ((m:ℝ) + eps c n ^ 12 * n) / nP M c n, out⟩

noncomputable def midR (M : ℤ) : Finset ℤ := Icc ((M + 3) / 4) (3 * M / 4)

theorem mem_midR {M g : ℤ} (h : g ∈ midR M) : M ≤ 4 * g ∧ 4 * g ≤ 3 * M := by
  obtain ⟨a, b⟩ := mem_Icc.1 h
  omega

namespace Large

variable {c γ : ℝ} {n m : ℕ} (L : Large c γ n) {M : ℤ}
include L

theorem n_big : (10:ℝ)^60 ≤ n := by
  have h := L.X_n 2 (by norm_num)
  refine le_trans ?_ h
  have := pow_le_pow_left₀ (by positivity) L.X_le 2
  rwa [← pow_mul] at this

theorem room (even : 2 ∣ M) (lo : (n:ℤ) ≤ M + 4) (hi : M + 1 ≤ n) : Room M (wP c n) (zP c n) := by
  obtain ⟨z1, _, _, wz, _, zw⟩ := L.zw_facts
  refine ⟨by omega, zw, ?_⟩
  have w := L.w_hi
  have h2 := L.cmp 0 2 100 (by norm_num) (by norm_num) (by norm_num)
  rw [pow_zero, div_one] at h2
  have nb := L.n_big
  have : (2 * (wP c n:ℝ)) + 8 ≤ n := by linarith
  have : 2 * wP c n + 8 ≤ (n:ℤ) := by exact_mod_cast this
  omega

theorem nP_bounds (even : 2 ∣ M) (lo : (n:ℤ) ≤ M + 4) (hi : M + 1 ≤ n) :
    (n:ℝ) - 4 * (n / Xp c n ^ 2) ≤ nP M c n ∧ nP M c n ≤ n := by
  obtain ⟨z1, _, _, wz, w8, zw⟩ := L.zw_facts
  have R := L.room even lo hi
  have h2 := L.nX_big 2 (by norm_num)
  have nb := L.n_big
  have wM := R.wM
  have M0 : 0 < M := by omega
  have MR : (n:ℝ) - 4 ≤ M := by
    have : ((n:ℤ):ℝ) ≤ ((M + 4 : ℤ) : ℝ) := by exact_mod_cast lo
    push_cast at this; linarith
  have MR' : (M:ℝ) + 1 ≤ n := by
    have : ((M + 1 : ℤ) : ℝ) ≤ ((n:ℤ):ℝ) := by exact_mod_cast hi
    push_cast at this; linarith
  constructor
  · unfold nP
    refine le_trans ?_ (sum_h_ge R (by omega))
    have w0 : (0:ℝ) < wP c n := by exact_mod_cast (show 0 < wP c n by omega)
    have wl := L.w_lo
    have wh := L.w_hi
    have zh : (zP c n:ℝ) ≤ wP c n := by exact_mod_cast zw.le
    -- M / w is at most X^2
    have Mw : (M:ℝ) / wP c n ≤ n / Xp c n ^ 2 := by
      have h1 : (M:ℝ) / wP c n ≤ Xp c n ^ 2 := by
        rw [div_le_iff₀ w0]
        rw [div_le_iff₀ (pow_pos L.X0 _)] at wl
        linarith
      refine h1.trans ?_
      rw [le_div_iff₀ (pow_pos L.X0 _), ← pow_add]
      exact L.X_n _ (by norm_num)
    linarith
  · unfold nP
    have : ∑ x ∈ X M, h M (wP c n) (zP c n) x ≤ ∑ _x ∈ X M, (1:ℝ) := by
      refine sum_le_sum fun x hx => ?_
      unfold TwoStars.X at hx
      obtain ⟨a, b⟩ := mem_Ioo.1 hx
      exact h_le_one R a b
    refine this.trans ?_
    rw [sum_const, nsmul_eq_mul, mul_one]
    unfold TwoStars.X
    rw [Int.card_Ioo]
    have : (((M - 0 - 1).toNat : ℕ) : ℤ) ≤ (n:ℤ) := by rw [Int.toNat_of_nonneg (by omega)]; omega
    exact_mod_cast this

/-- **the start of the tree is in the regime**, and large -/
theorem start (even : 2 ∣ M) (lo : (n:ℤ) ≤ M + 4) (hi : M + 1 ≤ n) (out : Finset ℤ) (oc : out.card ≤ 1)
    (mn : (m:ℝ) ≤ n - 2 * (n / Xp c n)) :
    Reg (startB M c n m out) (PP c n) (sR n) (τR γ n) n (nP M c n)
      ∧ Setup1 (startB M c n m out) (midR M) (PP c n) := by
  obtain ⟨z1, z29, small, wz, w8, zw⟩ := L.zw_facts
  have R := L.room even lo hi
  obtain ⟨n'lo, n'hi⟩ := L.nP_bounds even lo hi
  have n0 := L.n0
  have nb := L.n_big
  have X0 := L.X0
  have X1 := L.X1
  have h2 := L.cmp 1 2 100 (by norm_num) (by norm_num) (by norm_num)
  have h02 := L.cmp 0 2 100 (by norm_num) (by norm_num) (by norm_num)
  rw [pow_one] at h2
  rw [pow_zero, div_one] at h02
  have d2 : 0 ≤ (n:ℝ) / Xp c n ^ 2 := div_nonneg n0.le (pow_nonneg X0.le _)
  have half : (n:ℝ) / 2 ≤ nP M c n := by linarith
  have n'0 : 0 < nP M c n := lt_of_lt_of_le (by positivity) half
  have P0 : 0 < PP c n := pow_pos X0 _
  have P1 : 1 ≤ PP c n := one_le_pow₀ X1
  have MR : (n:ℝ) - 4 ≤ M := by
    have : ((n:ℤ):ℝ) ≤ ((M + 4 : ℤ) : ℝ) := by exact_mod_cast lo
    push_cast at this; linarith
  have MR' : (M:ℝ) ≤ n := by
    have : ((M:ℤ):ℝ) ≤ ((n:ℤ):ℝ) := by exact_mod_cast (show M ≤ (n:ℤ) by omega)
    simpa using this
  have e12 : eps c n ^ 12 * n = n / Xp c n ^ 12 := by rw [L.eps_eq, inv_pow, inv_mul_eq_div]
  set ξ := ((m:ℝ) + eps c n ^ 12 * n) / nP M c n with hξ
  have d12 : 0 ≤ (n:ℝ) / Xp c n ^ 12 := div_nonneg n0.le (pow_nonneg X0.le _)
  have ξlo : 1 / Xp c n ^ 12 ≤ ξ := by
    rw [hξ, e12, le_div_iff₀ n'0]
    have h1 : 1 / Xp c n ^ 12 * nP M c n ≤ 1 / Xp c n ^ 12 * n :=
      mul_le_mul_of_nonneg_left n'hi (div_nonneg zero_le_one (pow_nonneg X0.le _))
    rw [one_div_mul_eq_div (Xp c n ^ 12) (n:ℝ)] at h1
    linarith [Nat.cast_nonneg (α := ℝ) m]
  have PX : ∀ k, k ≤ 26 → 1 / PP c n ≤ 1 / Xp c n ^ k := fun k hk =>
    one_div_le_one_div_of_le (pow_pos X0 _) (pow_le_pow_right₀ X1 hk)
  have ξP : 1 / PP c n ≤ ξ := (PX 12 (by norm_num)).trans ξlo
  have ξP1 : 1 / PP c n ≤ 1 - ξ := by
    refine (PX 2 (by norm_num)).trans ?_
    have h12 := L.cmp 2 12 1 (by norm_num) (by norm_num) (by norm_num)
    rw [one_mul] at h12
    have h01 := L.cmp 1 2 5 (by norm_num) (by norm_num) (by norm_num)
    rw [pow_one] at h01
    have key : ξ * nP M c n ≤ (1 - 1 / Xp c n ^ 2) * nP M c n := by
      rw [hξ, div_mul_cancel₀ _ n'0.ne', e12, sub_mul, one_mul, one_div_mul_eq_div]
      have h1 : nP M c n / Xp c n ^ 2 ≤ n / Xp c n ^ 2 := div_le_div_of_nonneg_right n'hi (pow_nonneg X0.le _)
      have h3 := L.cmp 1 12 1 (by norm_num) (by norm_num) (by norm_num)
      rw [one_mul, pow_one] at h3
      have d1 : 0 ≤ (n:ℝ) / Xp c n := div_nonneg n0.le X0.le
      have h4 := L.cmp 1 2 6 (by norm_num) (by norm_num) (by norm_num)
      rw [pow_one] at h4
      have h5 := L.cmp 1 12 6 (by norm_num) (by norm_num) (by norm_num)
      rw [pow_one] at h5
      linarith
    have := le_of_mul_le_mul_right key n'0
    linarith
  have ξ0 : 0 ≤ ξ := le_trans (by positivity) ξP
  have ξ1 : ξ ≤ 1 := by
    have : 0 ≤ 1 / PP c n := by positivity
    linarith
  have wn : n / PP c n ≤ (wP c n : ℝ) := by
    refine le_trans ?_ L.w_lo
    exact div_le_div_of_nonneg_left n0.le (pow_pos X0 _) (pow_le_pow_right₀ X1 (by norm_num))
  have zn : n / PP c n ≤ (zP c n : ℝ) := by
    refine le_trans ?_ L.z_lo
    have h := L.cmp 15 26 2 (by norm_num) (by norm_num) (by norm_num)
    have h15 := L.nX_big 15 (by norm_num)
    have : (1:ℝ) ≤ 10^30 := by norm_num
    unfold PP
    linarith
  have sn : (n:ℝ) = sR n ^ 8 := by
    unfold sR
    rw [← Real.rpow_natCast, ← Real.rpow_mul n0.le]
    norm_num
  have sX : ∀ k : ℕ, k ≤ 1000000 → Xp c n ^ k ≤ sR n := by
    intro k hk
    refine L.Xpow_le k _ ?_
    have h1 := L.c1
    have : (k:ℝ) ≤ 1000000 := by exact_mod_cast hk
    have := mul_le_mul h1 this (Nat.cast_nonneg k) (by norm_num)
    linarith
  have H0 : 0 < HH γ n := Real.rpow_pos_of_pos n0 _
  have H1 : 1 ≤ HH γ n := by
    refine Real.one_le_rpow L.n1 ?_
    have := L.cγ
    have := L.c0
    linarith
  have Reg' : Reg (startB M c n m out) (PP c n) (sR n) (τR γ n) n (nP M c n) := by
    refine
      { s0 := ?_, ns := sn, P20 := ?_, Ps := ?_, τ0 := inv_pos.2 (pow_pos H0 _), τs := ?_
        τ1 := inv_le_one_of_one_le₀ (one_le_pow₀ H1), ξP := ξP, ξ1 := ξP1, wn := wn, zn := zn
        Mn := MR, nM := MR', zn' := ?_, n'lo := half, n'hi := n'hi }
    · refine le_trans ?_ (sX 1 (by norm_num))
      rw [pow_one]
      exact le_trans (by norm_num) L.X_le
    · exact le_trans (le_trans (by norm_num) L.X_le) (le_trans (le_of_eq (pow_one _).symm)
        (pow_le_pow_right₀ X1 (by norm_num)))
    · unfold PP
      rw [← pow_mul]
      exact sX _ (by norm_num)
    · have e : (τR γ n)⁻¹^2 = HH γ n ^ 8 := by
        unfold τR; rw [inv_inv, ← pow_mul]
      rw [e]
      unfold HH sR
      rw [← Real.rpow_natCast, ← Real.rpow_mul n0.le]
      refine Real.rpow_le_rpow_of_exponent_le L.n1 ?_
      have := L.γ1
      push_cast
      linarith
    · change (zP c n : ℝ) ≤ _
      have hz := L.z_hi
      have hw := L.w_hi
      have : (zP c n : ℝ) ≤ wP c n := by exact_mod_cast zw.le
      have h100 := L.cmp 0 2 100 (by norm_num) (by norm_num) (by norm_num)
      rw [pow_zero, div_one] at h100
      linarith
  have M8 : 8 * wP c n ≤ M := by
    have w := L.w_hi
    have : (8 * (wP c n:ℝ)) ≤ M := by linarith
    exact_mod_cast this
  have PPξ : 2 ≤ PP c n * ξ := by
    have h1 : PP c n * (1 / Xp c n ^ 12) ≤ PP c n * ξ := mul_le_mul_of_nonneg_left ξlo P0.le
    have e : PP c n * (1 / Xp c n ^ 12) = Xp c n ^ 14 := by
      unfold PP
      rw [mul_one_div, div_eq_iff (pow_pos X0 _).ne', ← pow_add]
    have : 2 ≤ Xp c n ^ 14 := le_trans (le_trans (by norm_num) L.X_le) (le_trans (le_of_eq (pow_one _).symm)
      (pow_le_pow_right₀ X1 (by norm_num)))
    linarith
  refine ⟨Reg', ⟨?_, small⟩⟩
  refine
    { ok := ⟨R, even, ξ0, ξ1⟩, z1 := z1, wz := wz, w8 := w8, big := M8
      outc := oc.trans (by norm_num), ξpos := lt_of_lt_of_le (by positivity) ξP, P1 := P1, Pξ := PPξ
      Pz := ?_, G := fun g hg => mem_midR hg }
  change (wP c n : ℝ) ≤ PP c n * ξ * zP c n
  have h1 : PP c n * (1 / Xp c n ^ 12) ≤ PP c n * ξ := mul_le_mul_of_nonneg_left ξlo P0.le
  have e : PP c n * (1 / Xp c n ^ 12) = Xp c n ^ 14 := by
    unfold PP
    rw [mul_one_div, div_eq_iff (pow_pos X0 _).ne', ← pow_add]
  have zl : (n:ℝ) / Xp c n ^ 15 / 2 ≤ zP c n := by
    have := L.z_lo
    have h15 := L.nX_big 15 (by norm_num)
    have : (2:ℝ) ≤ 10^30 := by norm_num
    linarith
  have h2' : Xp c n ^ 14 * (n / Xp c n ^ 15 / 2) ≤ PP c n * ξ * zP c n := by
    refine mul_le_mul (e ▸ h1) zl ?_ (mul_nonneg P0.le ξ0)
    exact div_nonneg (div_nonneg n0.le (pow_nonneg X0.le _)) (by norm_num)
  refine le_trans ?_ h2'
  have e2 : Xp c n ^ 14 * (n / Xp c n ^ 15 / 2) = n / Xp c n / 2 := by
    rw [show Xp c n ^ 15 = Xp c n ^ 14 * Xp c n by rw [← pow_succ]]
    field_simp
  rw [e2]
  have h3 := L.cmp 1 2 4 (by norm_num) (by norm_num) (by norm_num)
  rw [pow_one] at h3
  have := L.w_hi
  have h4 := L.nX_big 2 (by norm_num)
  have : (1:ℝ) ≤ 10^30 := by norm_num
  linarith

end Large

end TwoStars
