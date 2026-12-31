import TwoStars.Finish

/-!
# Section 2: the strip

`w` is half the width, `z` (the page's `z₀`) how near to `M` a length is never used.  The `O(1/w)` of the page are
given as explicit numbers.
-/

open Finset

namespace TwoStars

variable (M w z : ℤ)

/-- the room the three parameters need -/
structure Room (M w z : ℤ) : Prop where
  z0 : 0 ≤ z
  zw : z < w
  wM : 2 * w ≤ M

/-- the numbers `1 .. M-1` -/
def X : Finset ℤ := Ioo 0 M

def Adj (x y : ℤ) : Prop := x ≠ y ∧ |x + y - M| < w ∧ z < M - |x - y|

instance (x y : ℤ) : Decidable (Adj M w z x y) := by unfold Adj; infer_instance

noncomputable def k (x y : ℤ) : ℝ := if Adj M w z x y then 1 / (w:ℝ) else 0

noncomputable def h (x : ℤ) : ℝ := (1 / 2) * ∑ y ∈ X M, k M w z x y

/-- the weight of the length `l`: all unordered pairs `{x, x + l}` -/
noncomputable def b (l : ℤ) : ℝ := ∑ x ∈ (X M).filter (fun x => x + l ∈ X M), k M w z x (x + l)

theorem sum_k (s : Finset ℤ) (f : ℤ → ℤ) (x : ℤ → ℤ) :
    ∑ y ∈ s, k M w z (x y) (f y) = ((s.filter fun y => Adj M w z (x y) (f y)).card : ℝ) / w := by
  unfold k
  rw [sum_ite, sum_const_zero, add_zero, sum_const, nsmul_eq_mul, mul_one_div]

variable {M w z}

theorem k_nonneg (R : Room M w z) (x y : ℤ) : 0 ≤ k M w z x y := by
  unfold k
  have : (0:ℝ) ≤ w := by
    have := R.z0
    have := R.zw
    exact_mod_cast (show 0 ≤ w by omega)
  split
  · positivity
  · exact le_rfl

/-! ## Lengths -/

theorem b_zero {l : ℤ} (hl : M - l ≤ z) (l0 : 0 < l) : b M w z l = 0 := by
  refine sum_eq_zero fun x _ => ?_
  unfold k
  rw [if_neg]
  rintro ⟨_, _, c⟩
  rw [show x - (x + l) = -l by ring, abs_neg, abs_of_pos l0] at c
  omega

theorem b_count (R : Room M w z) {l : ℤ} (l0 : 0 < l) (hl : z < M - l) :
    ∃ c : ℕ, b M w z l = c / w ∧ min (M - l) w - 1 ≤ (c:ℤ) ∧ (c:ℤ) ≤ min (M - l) w := by
  have := R.z0
  have := R.zw
  have := R.wM
  set d := M - l with hd
  have e : ((X M).filter fun x => x + l ∈ X M).filter (fun x => Adj M w z x (x + l))
      = Icc (max 1 ((d - w) / 2 + 1)) (min (d - 1) ((d + w - 1) / 2)) := by
    ext x
    have e1 : x - (x + l) = -l := by ring
    simp only [X, mem_filter, mem_Ioo, mem_Icc, Adj, e1, abs_neg, abs_of_pos l0, abs_lt]
    omega
  refine ⟨(Icc (max 1 ((d - w) / 2 + 1)) (min (d - 1) ((d + w - 1) / 2))).card, ?_, ?_, ?_⟩
  · unfold b
    rw [sum_k M w z _ (fun x => x + l) (fun x => x), e]
  · rw [Int.card_Icc]; omega
  · rw [Int.card_Icc]; omega

theorem b_le_one (R : Room M w z) {l : ℤ} (l0 : 0 < l) : b M w z l ≤ 1 := by
  rcases le_or_gt (M - l) z with c | c
  · rw [b_zero c l0]; exact zero_le_one
  obtain ⟨n, e, _, h2⟩ := b_count R l0 c
  have w0 : (0:ℝ) < w := by
    have := R.z0; have := R.zw
    exact_mod_cast (show 0 < w by omega)
  rw [e, div_le_one w0]
  exact_mod_cast (show (n:ℤ) ≤ w by omega)

/-- where `b` is not zero it is at least `z / w` -/
theorem b_ge (R : Room M w z) {l : ℤ} (l0 : 0 < l) (hl : z < M - l) : (z:ℝ) / w ≤ b M w z l := by
  obtain ⟨n, e, h1, _⟩ := b_count R l0 hl
  have := R.z0; have := R.zw
  have w0 : (0:ℝ) < w := by exact_mod_cast (show 0 < w by omega)
  rw [e]
  refine div_le_div_of_nonneg_right ?_ w0.le
  exact_mod_cast (show z ≤ (n:ℤ) by omega)

/-! ## Numbers -/

theorem h_mirror (x : ℤ) : h M w z (M - x) = h M w z x := by
  unfold h
  congr 1
  refine sum_nbij' (fun y => M - y) (fun y => M - y) (fun y hy => ?_) (fun y hy => ?_) (fun y _ => by ring)
    (fun y _ => by ring) (fun y _ => ?_)
  · unfold X at *; rw [mem_Ioo] at *; omega
  · unfold X at *; rw [mem_Ioo] at *; omega
  · have : Adj M w z (M - x) y ↔ Adj M w z x (M - y) := by
      unfold Adj
      rw [show M - x + y - M = -(x + (M - y) - M) by ring, abs_neg,
        show M - x - y = -(x - (M - y)) by ring, abs_neg]
      constructor <;> rintro ⟨a, b, c⟩ <;> exact ⟨by omega, b, c⟩
    unfold k
    simp only [this]

theorem h_count (R : Room M w z) {x : ℤ} (x0 : 0 < x) (xM : 2 * x ≤ M) :
    ∃ c : ℕ, h M w z x = (1 / 2) * (c / w) ∧ w + min x w - max 0 (z - x) - 2 ≤ (c:ℤ) ∧
      (c:ℤ) ≤ w + min x w - max 0 (z - x) - 1 := by
  have := R.z0
  have := R.zw
  have := R.wM
  set J := min (w - 1) (min (x - 1) (2 * x - z - 1)) with hJ
  have e : (X M).filter (fun y => Adj M w z x y) = (Icc (M - x - w + 1) (M - x + J)).erase x := by
    ext y
    simp only [X, mem_filter, mem_Ioo, mem_erase, mem_Icc, Adj, abs_lt]
    rcases le_total y x with c | c
    · rw [abs_of_nonneg (by omega : 0 ≤ x - y)]; omega
    · rw [abs_of_nonpos (by omega : x - y ≤ 0)]; omega
  have card : (((Icc (M - x - w + 1) (M - x + J)).card : ℕ) : ℤ) = w + min x w - max 0 (z - x) - 1 := by
    rw [Int.card_Icc]; omega
  refine ⟨((Icc (M - x - w + 1) (M - x + J)).erase x).card, ?_, ?_, ?_⟩
  · unfold h
    rw [sum_k M w z _ (fun y => y) (fun _ => x), e]
  · have := pred_card_le_card_erase (s := Icc (M - x - w + 1) (M - x + J)) (a := x)
    omega
  · have := card_erase_le (s := Icc (M - x - w + 1) (M - x + J)) (a := x)
    omega

/-- `h` is `(1 + b(M - t)) / 2` up to the loss near the ends -/
theorem h_vs_b (R : Room M w z) {x : ℤ} (x0 : 0 < x) (xM : x < M) :
    |h M w z x - (1 + b M w z (M - min x (M - x))) / 2| ≤ ((z:ℝ) + 3) / (2 * w) := by
  have := R.z0
  have := R.zw
  have := R.wM
  have w0 : (0:ℝ) < w := by exact_mod_cast (show 0 < w by omega)
  have main : ∀ t : ℤ, 0 < t → 2 * t ≤ M → |h M w z t - (1 + b M w z (M - t)) / 2| ≤ ((z:ℝ) + 3) / (2 * w) := by
    intro t t0 tM
    obtain ⟨c, e, c1, c2⟩ := h_count R t0 tM
    have key : ∃ d : ℤ, b M w z (M - t) = (d:ℝ) / w ∧ |(c:ℤ) - w - d| ≤ z + 3 := by
      rcases le_or_gt t z with s | s
      · refine ⟨0, ?_, ?_⟩
        · rw [b_zero (by omega) (by omega), Int.cast_zero, zero_div]
        · rw [abs_le]; omega
      · obtain ⟨n, en, n1, n2⟩ := b_count R (l := M - t) (by omega) (by omega)
        refine ⟨n, by rw [en]; push_cast; rfl, ?_⟩
        rw [show M - (M - t) = t by ring] at n1 n2
        rw [abs_le]; omega
    obtain ⟨d, ed, dd⟩ := key
    have v : h M w z t - (1 + b M w z (M - t)) / 2 = (((c:ℤ) - w - d : ℤ) : ℝ) / (2 * w) := by
      rw [e, ed]
      push_cast
      field_simp
      ring
    rw [v, abs_div, abs_of_pos (by positivity : (0:ℝ) < 2 * w)]
    refine div_le_div_of_nonneg_right ?_ (by positivity)
    exact_mod_cast dd
  rcases le_total x (M - x) with c | c
  · rw [min_eq_left c]
    exact main x x0 (by omega)
  · rw [min_eq_right c, ← h_mirror x]
    exact main (M - x) (by omega) (by omega)

theorem h_nonneg (R : Room M w z) (x : ℤ) : 0 ≤ h M w z x :=
  mul_nonneg (by norm_num) (sum_nonneg fun _ _ => k_nonneg R _ _)

theorem h_le_one (R : Room M w z) {x : ℤ} (x0 : 0 < x) (xM : x < M) : h M w z x ≤ 1 := by
  have := R.z0
  have := R.zw
  have := R.wM
  have w0 : (0:ℝ) < w := by exact_mod_cast (show 0 < w by omega)
  have main : ∀ t : ℤ, 0 < t → 2 * t ≤ M → h M w z t ≤ 1 := by
    intro t t0 tM
    obtain ⟨c, e, _, c2⟩ := h_count R t0 tM
    have : (c:ℝ) / w ≤ 2 := by
      rw [div_le_iff₀ w0]
      exact_mod_cast (show (c:ℤ) ≤ 2 * w by omega)
    rw [e]; linarith
  rcases le_total x (M - x) with c | c
  · exact main x x0 (by omega)
  · rw [← h_mirror x]; exact main (M - x) (by omega) (by omega)

/-- `h ≥ 1/4` once `w` is a little larger than `z` -/
theorem h_ge (R : Room M w z) (wz : 4 * z + 8 ≤ w) {x : ℤ} (x0 : 0 < x) (xM : x < M) : 1 / 4 ≤ h M w z x := by
  have := R.z0
  have := R.zw
  have := R.wM
  have w0 : (0:ℝ) < w := by exact_mod_cast (show 0 < w by omega)
  have main : ∀ t : ℤ, 0 < t → 2 * t ≤ M → 1 / 4 ≤ h M w z t := by
    intro t t0 tM
    obtain ⟨c, e, c1, _⟩ := h_count R t0 tM
    have : 1 / 2 ≤ (c:ℝ) / w := by
      rw [le_div_iff₀ w0]
      have : (w:ℝ) ≤ 2 * c := by exact_mod_cast (show w ≤ 2 * (c:ℤ) by omega)
      linarith
    rw [e]; linarith
  rcases le_total x (M - x) with c | c
  · exact main x x0 (by omega)
  · rw [← h_mirror x]; exact main (M - x) (by omega) (by omega)

/-! ## The total weight -/

/-- numbers and lengths weigh the same: both sums are over all unordered pairs -/
theorem sum_h_eq_sum_b (M w z : ℤ) : ∑ x ∈ X M, h M w z x = ∑ l ∈ X M, b M w z l := by
  have sym : ∀ x y, k M w z x y = k M w z y x := fun x y => by
    have : Adj M w z x y ↔ Adj M w z y x := by
      unfold Adj
      rw [add_comm x y, abs_sub_comm x y]
      constructor <;> rintro ⟨a, b⟩ <;> exact ⟨a.symm, b⟩
    unfold k
    simp only [this]
  have diag : ∀ x, k M w z x x = 0 := fun x => if_neg fun c => c.1 rfl
  -- ordered pairs, split by which is larger
  have split : ∀ x ∈ X M, ∑ y ∈ X M, k M w z x y
      = ∑ y ∈ (X M).filter (x < ·), k M w z x y + ∑ y ∈ (X M).filter (· < x), k M w z x y := by
    intro x _
    rw [← sum_filter_add_sum_filter_not (X M) (x < ·)]
    congr 1
    rw [sum_filter, sum_filter]
    refine sum_congr rfl fun y _ => ?_
    rcases lt_trichotomy x y with c | c | c
    · rw [if_neg (by omega), if_neg (by omega)]
    · subst c; simp [diag]
    · rw [if_pos (by omega), if_pos c]
  have swap : ∑ x ∈ X M, ∑ y ∈ (X M).filter (· < x), k M w z x y
      = ∑ x ∈ X M, ∑ y ∈ (X M).filter (x < ·), k M w z x y := by
    simp only [sum_filter]
    rw [sum_comm]
    exact sum_congr rfl fun x _ => sum_congr rfl fun y _ => by rw [sym y x]
  have up : ∑ x ∈ X M, ∑ y ∈ (X M).filter (x < ·), k M w z x y = ∑ l ∈ X M, b M w z l := by
    unfold b
    rw [sum_sigma', sum_sigma']
    refine sum_nbij' (fun p => ⟨p.2 - p.1, p.1⟩) (fun p => ⟨p.2, p.2 + p.1⟩) (fun p hp => ?_) (fun p hp => ?_)
      (fun p _ => ?_) (fun p _ => ?_) (fun p _ => ?_)
    · simp only [mem_sigma, mem_filter, X, mem_Ioo] at hp ⊢
      omega
    · simp only [mem_sigma, mem_filter, X, mem_Ioo] at hp ⊢
      omega
    · simp
    · simp
    · simp
  unfold h
  rw [← mul_sum, sum_congr rfl split, sum_add_distrib, swap, up]
  ring

/-- the total weight `n'` is at most `M - 1` -/
theorem sum_h_le (R : Room M w z) : ∑ x ∈ X M, h M w z x ≤ (M:ℝ) - 1 := by
  have M0 : 0 < M := by have := R.z0; have := R.zw; have := R.wM; omega
  refine (sum_le_card_nsmul _ _ 1 fun x hx => ?_).trans ?_
  · unfold X at hx
    exact h_le_one R (mem_Ioo.1 hx).1 (mem_Ioo.1 hx).2
  · rw [nsmul_eq_mul, mul_one]
    unfold X
    rw [Int.card_Ioo]
    exact_mod_cast (show (((M - 0 - 1).toNat : ℕ) : ℤ) ≤ M - 1 by omega)

/-- and at least `M - 1 - (w + z + 1 + M / w)` -/
theorem sum_h_ge (R : Room M w z) (zw2 : z + 2 ≤ w) :
    (M:ℝ) - 1 - ((w:ℝ) + z + 1 + M / w) ≤ ∑ x ∈ X M, h M w z x := by
  have := R.z0
  have := R.zw
  have := R.wM
  have M0 : 0 < M := by omega
  have w0 : (0:ℝ) < w := by exact_mod_cast (show 0 < w by omega)
  have zR : (0:ℝ) ≤ z := by exact_mod_cast R.z0
  set near : ℤ → ℝ := fun x => if x < w then ((w:ℝ) + z + 1) / (2 * w) else 0 with hn
  have near0 : ∀ x, 0 ≤ near x := fun x => by
    simp only [hn]; split
    · positivity
    · exact le_rfl
  have half : ∀ x : ℤ, 0 < x → 2 * x ≤ M → 1 - h M w z x ≤ near x + 1 / w := by
    intro x x0 xM
    obtain ⟨c, e, c1, _⟩ := h_count R x0 xM
    have key : 1 - h M w z x = (2 * (w:ℝ) - c) / (2 * w) := by
      rw [e]; field_simp
    rw [key]
    simp only [hn]
    split
    · next c' =>
      rw [div_add_div _ _ (by positivity) w0.ne', div_le_div_iff₀ (by positivity) (by positivity)]
      have h2 : 2 * (w:ℝ) - c ≤ w + z + 1 := by
        exact_mod_cast (show 2 * w - (c:ℤ) ≤ w + z + 1 by omega)
      have : (2 * (w:ℝ) - c) * (2 * w * w) ≤ (w + z + 1) * (2 * w * w) :=
        mul_le_mul_of_nonneg_right h2 (by positivity)
      nlinarith [mul_pos w0 w0]
    · next c' =>
      rw [zero_add, div_le_div_iff₀ (by positivity) w0]
      have h2 : 2 * (w:ℝ) - c ≤ 2 := by exact_mod_cast (show 2 * w - (c:ℤ) ≤ 2 by omega)
      nlinarith
  have each : ∀ x ∈ X M, 1 - h M w z x ≤ near x + near (M - x) + 1 / w := by
    intro x hx
    unfold X at hx
    rw [mem_Ioo] at hx
    rcases le_total (2 * x) M with c | c
    · exact (half x hx.1 c).trans (by have := near0 (M - x); linarith)
    · have := half (M - x) (by omega) (by omega)
      rw [h_mirror] at this
      exact this.trans (by have := near0 x; linarith)
  have nearsum : ∑ x ∈ X M, near x ≤ ((w:ℝ) + z + 1) / 2 := by
    simp only [hn]
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    have : ((X M).filter fun x => x < w) ⊆ Ioo 0 w := by
      intro x hx
      obtain ⟨a, b⟩ := mem_filter.1 hx
      unfold X at a
      exact mem_Ioo.2 ⟨(mem_Ioo.1 a).1, b⟩
    have c := card_le_card this
    rw [Int.card_Ioo] at c
    have : ((((X M).filter fun x => x < w).card : ℕ) : ℝ) ≤ w := by
      exact_mod_cast (show ((((X M).filter fun x => x < w).card : ℕ) : ℤ) ≤ w by omega)
    refine (mul_le_mul_of_nonneg_right this (by positivity)).trans (le_of_eq ?_)
    field_simp
  have mirror : ∑ x ∈ X M, near (M - x) = ∑ x ∈ X M, near x := by
    refine sum_nbij' (fun y => M - y) (fun y => M - y) (fun y hy => ?_) (fun y hy => ?_) (fun y _ => by ring)
      (fun y _ => by ring) (fun y _ => rfl)
    · unfold X at *; rw [mem_Ioo] at *; omega
    · unfold X at *; rw [mem_Ioo] at *; omega
  have card : (((X M).card : ℕ) : ℝ) = (M:ℝ) - 1 := by
    unfold X
    rw [Int.card_Ioo]
    exact_mod_cast (show (((M - 0 - 1).toNat : ℕ) : ℤ) = M - 1 by omega)
  have := sum_le_sum each
  rw [sum_sub_distrib, sum_add_distrib, sum_add_distrib, mirror, sum_const, sum_const, nsmul_eq_mul,
    nsmul_eq_mul, mul_one, card, mul_one_div] at this
  have : ((M:ℝ) - 1) / w ≤ M / w := div_le_div_of_nonneg_right (by linarith) w0.le
  linarith

end TwoStars
