import TwoStars.Base

/-!
# §6.5: choosing the outcomes so that every test stays near its drift, and Gronwall

The page stops the process at the first bad time and uses Azuma's inequality.  Here the outcomes are chosen one piece
at a time so that a sum of exponentials never grows: no martingale, no stopping time, no maximum.
-/

open Finset

namespace TwoStars

theorem exp_chord (t a : ℝ) (a1 : -1 ≤ a) (a2 : a ≤ 1) :
    Real.exp (t * a) ≤ Real.cosh t + a * Real.sinh t := by
  have := convexOn_exp.2 (Set.mem_univ t) (Set.mem_univ (-t))
    (show 0 ≤ (1 + a) / 2 by linarith) (show 0 ≤ (1 - a) / 2 by linarith) (by ring)
  simp only [smul_eq_mul] at this
  have e : (1 + a) / 2 * t + (1 - a) / 2 * -t = t * a := by ring
  rw [e] at this
  refine this.trans (le_of_eq ?_)
  rw [Real.cosh_eq, Real.sinh_eq]
  ring

/-- Hoeffding's lemma for a finite law, with a weak constant -/
theorem hoeffding {α : Type} [Fintype α] (p Y : α → ℝ) (p0 : ∀ a, 0 ≤ p a) (p1 : ∑ a, p a = 1)
    (d : ℝ) (d0 : 0 ≤ d) (Yd : ∀ a, 0 < p a → |Y a| ≤ d) (mean : ∑ a, p a * Y a = 0) (l : ℝ) :
    ∑ a, p a * Real.exp (l * Y a) ≤ Real.exp ((l * d)^2 / 2) := by
  refine le_trans ?_ (Real.cosh_le_exp_half_sq (l * d))
  rcases eq_or_lt_of_le d0 with dz | dp
  · have : ∀ a, p a * Real.exp (l * Y a) = p a := by
      intro a
      rcases eq_or_lt_of_le (p0 a) with h | h
      · rw [← h, zero_mul]
      have := Yd a h
      rw [← dz] at this
      rw [abs_nonpos_iff.1 this, mul_zero, Real.exp_zero, mul_one]
    rw [sum_congr rfl fun a _ => this a, p1, ← dz, mul_zero, Real.cosh_zero]
  have key : ∀ a, p a * Real.exp (l * Y a)
      ≤ p a * Real.cosh (l * d) + p a * Y a * (Real.sinh (l * d) / d) := by
    intro a
    rcases eq_or_lt_of_le (p0 a) with h | h
    · rw [← h]; simp
    have y := abs_le.1 (Yd a h)
    have c := exp_chord (l * d) (Y a / d) (by rw [le_div_iff₀ dp]; linarith)
      (by rw [div_le_one dp]; exact y.2)
    have e : l * d * (Y a / d) = l * Y a := by field_simp
    rw [e] at c
    refine (mul_le_mul_of_nonneg_left c (p0 a)).trans (le_of_eq ?_)
    ring
  refine (sum_le_sum fun a _ => key a).trans (le_of_eq ?_)
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, p1, mean]
  ring

section

variable {σ T : Type} [Fintype T] {Out : ℕ → Type} [∀ i, Fintype (Out i)]
  (next : (i : ℕ) → σ → Out i → σ) (law : (i : ℕ) → σ → Out i → ℝ) (val : T → σ → ℝ)

/-- the mean change of `t` at step `i` -/
noncomputable def mean (i : ℕ) (s : σ) (t : T) : ℝ := ∑ o, law i s o * (val t (next i s o) - val t s)

/-- what is left of the change after the means -/
noncomputable def dev (s0 : σ) (p : ℕ → σ) (t : T) (i : ℕ) : ℝ :=
  val t (p i) - val t s0 - ∑ j ∈ range i, mean next law val j (p j) t

/-- `p` follows the process for `i` steps -/
def Path (s0 : σ) (p : ℕ → σ) (i : ℕ) : Prop :=
  p 0 = s0 ∧ ∀ j < i, ∃ o, 0 < law j (p j) o ∧ p (j+1) = next j (p j) o

/-- **the outcomes can be chosen so that every test stays within `x` of its drift** -/
theorem drive (s0 : σ) (N : ℕ) (c : ℕ → ℝ) (x l : ℝ) (l0 : 0 < l) (c0 : ∀ i < N, 0 ≤ c i)
    (room : Real.log (2 * Fintype.card T) / l + l * (∑ j ∈ range N, 4 * c j ^ 2) / 2 ≤ x)
    (step : ∀ i < N, ∀ p, Path next law s0 p i → (∀ j ≤ i, ∀ t, |dev next law val s0 p t j| ≤ x) →
      (∀ o, 0 ≤ law i (p i) o) ∧ ∑ o, law i (p i) o = 1 ∧
        ∀ o, 0 < law i (p i) o → ∀ t, |val t (next i (p i) o) - val t (p i)| ≤ c i) :
    ∃ p, Path next law s0 p N ∧ ∀ j ≤ N, ∀ t, |dev next law val s0 p t j| ≤ x := by
  classical
  set C : ℕ → ℝ := fun i => ∑ j ∈ range i, 4 * c j ^ 2 with hC
  set Ψ : (ℕ → σ) → ℕ → ℝ := fun p i => ∑ t : T,
    (Real.exp (l * dev next law val s0 p t i - l^2 * C i / 2)
      + Real.exp (-l * dev next law val s0 p t i - l^2 * C i / 2)) with hΨ
  have small : ∀ p i, i ≤ N → Ψ p i ≤ 2 * Fintype.card T → ∀ t, |dev next law val s0 p t i| ≤ x := by
    intro p i iN h t
    have term : ∀ u ∈ (univ : Finset T), 0 ≤ Real.exp (l * dev next law val s0 p u i - l^2 * C i / 2)
        + Real.exp (-l * dev next law val s0 p u i - l^2 * C i / 2) := fun u _ => by positivity
    have one := (single_le_sum term (mem_univ t)).trans h
    set d := dev next law val s0 p t i with hd
    have e : Real.exp (l * |d| - l^2 * C i / 2) ≤ 2 * Fintype.card T := by
      refine le_trans ?_ one
      rcases abs_cases d with ⟨a, _⟩ | ⟨a, _⟩
      · rw [a]; exact le_add_of_nonneg_right (Real.exp_pos _).le
      · rw [a, mul_neg, ← neg_mul]; exact le_add_of_nonneg_left (Real.exp_pos _).le
    have lg : l * |d| - l^2 * C i / 2 ≤ Real.log (2 * Fintype.card T) := by
      have := Real.log_le_log (Real.exp_pos _) e
      rwa [Real.log_exp] at this
    have mono : C i ≤ C N :=
      sum_le_sum_of_subset_of_nonneg (range_mono iN) fun _ _ _ => by positivity
    have : |d| ≤ Real.log (2 * Fintype.card T) / l + l * C N / 2 := by
      have h1 := mul_le_mul_of_nonneg_left mono (sq_nonneg l)
      have e2 : Real.log (2 * Fintype.card T) / l + l * C N / 2
          = (Real.log (2 * Fintype.card T) + l^2 * C N / 2) / l := by
        have := l0.ne'
        field_simp
      rw [e2, le_div_iff₀ l0]
      linarith
    exact this.trans room
  have main : ∀ i ≤ N, ∃ p, Path next law s0 p i ∧ (∀ j ≤ i, ∀ t, |dev next law val s0 p t j| ≤ x)
      ∧ Ψ p i ≤ 2 * Fintype.card T := by
    intro i
    induction i with
    | zero =>
      intro _
      have Ψ0 : Ψ (fun _ => s0) 0 = 2 * Fintype.card T := by
        have d0 : ∀ t : T, dev next law val s0 (fun _ => s0) t 0 = 0 := fun t => by simp [dev]
        simp only [hΨ, hC, d0, mul_zero, range_zero, sum_empty, zero_div, sub_zero, Real.exp_zero, sum_const,
          card_univ, nsmul_eq_mul]
        ring
      refine ⟨fun _ => s0, ⟨rfl, fun j hj => absurd hj (Nat.not_lt_zero j)⟩, fun j hj t => ?_, Ψ0.le⟩
      have j0 : j = 0 := Nat.le_zero.1 hj
      subst j0
      exact small _ 0 (Nat.zero_le _) Ψ0.le t
    | succ i ih =>
      intro iN
      have iN' : i < N := iN
      obtain ⟨p, path, near, pot⟩ := ih iN'.le
      obtain ⟨n0, n1, bd⟩ := step i iN' p path near
      set q : Out i → (ℕ → σ) := fun o => Function.update p (i+1) (next i (p i) o) with hq
      have old : ∀ o, ∀ j ≤ i, q o j = p j := fun o j hj =>
        Function.update_of_ne (by omega) _ _
      have new : ∀ o, q o (i+1) = next i (p i) o := fun o => Function.update_self _ _ _
      have devold : ∀ o t, ∀ j ≤ i, dev next law val s0 (q o) t j = dev next law val s0 p t j := by
        intro o t j hj
        unfold dev
        rw [old o j hj]
        congr 1
        refine sum_congr rfl fun a ha => ?_
        rw [old o a (le_trans (mem_range.1 ha).le hj)]
      have devnew : ∀ o t, dev next law val s0 (q o) t (i+1) = dev next law val s0 p t i
          + ((val t (next i (p i) o) - val t (p i)) - mean next law val i (p i) t) := by
        intro o t
        have : ∑ j ∈ range i, mean next law val j (q o j) t = ∑ j ∈ range i, mean next law val j (p j) t :=
          sum_congr rfl fun a ha => by rw [old o a (mem_range.1 ha).le]
        unfold dev
        rw [sum_range_succ, new, old o i le_rfl, this]
        ring
      have c0i := c0 i iN'
      have Ymean : ∀ t, ∑ o, law i (p i) o
          * ((val t (next i (p i) o) - val t (p i)) - mean next law val i (p i) t) = 0 := by
        intro t
        simp only [mul_sub _ _ (mean next law val i (p i) t), sum_sub_distrib]
        rw [← sum_mul, n1, one_mul]
        unfold mean
        simp only [mul_sub, sum_sub_distrib]
        ring
      have Ybd : ∀ t o, 0 < law i (p i) o
          → |(val t (next i (p i) o) - val t (p i)) - mean next law val i (p i) t| ≤ 2 * c i := by
        intro t o po
        have m : |mean next law val i (p i) t| ≤ c i := by
          unfold mean
          refine (abs_sum_le_sum_abs _ _).trans ?_
          have : ∀ o ∈ (univ : Finset (Out i)),
              |law i (p i) o * (val t (next i (p i) o) - val t (p i))| ≤ law i (p i) o * c i := by
            intro o _
            rw [abs_mul, abs_of_nonneg (n0 o)]
            rcases eq_or_lt_of_le (n0 o) with h | h
            · rw [← h, zero_mul, zero_mul]
            exact mul_le_mul_of_nonneg_left (bd o h t) (n0 o)
          refine (sum_le_sum this).trans (le_of_eq ?_)
          rw [← sum_mul, n1, one_mul]
        refine (abs_sub _ _).trans ?_
        have := bd o po t
        linarith
      have Ci : C (i+1) = C i + 4 * c i ^ 2 := sum_range_succ _ _
      -- the potential does not grow on average
      have avg : ∑ o, law i (p i) o * Ψ (q o) (i+1) ≤ Ψ p i := by
        have each : ∀ t : T, ∀ s : ℝ, s^2 = 1 →
            ∑ o, law i (p i) o * Real.exp (s * l * dev next law val s0 (q o) t (i+1) - l^2 * C (i+1) / 2)
              ≤ Real.exp (s * l * dev next law val s0 p t i - l^2 * C i / 2) := by
          intro t s s1
          have split : ∀ o, law i (p i) o * Real.exp (s * l * dev next law val s0 (q o) t (i+1) - l^2 * C (i+1) / 2)
              = Real.exp (s * l * dev next law val s0 p t i - l^2 * C i / 2) * Real.exp (-(l^2 * (4 * c i^2) / 2))
                * (law i (p i) o * Real.exp (s * l
                  * ((val t (next i (p i) o) - val t (p i)) - mean next law val i (p i) t))) := by
            intro o
            have : s * l * dev next law val s0 (q o) t (i+1) - l^2 * C (i+1) / 2
                = (s * l * dev next law val s0 p t i - l^2 * C i / 2) + (-(l^2 * (4 * c i^2) / 2))
                  + s * l * ((val t (next i (p i) o) - val t (p i)) - mean next law val i (p i) t) := by
              rw [devnew, Ci]; ring
            rw [this, Real.exp_add, Real.exp_add]
            ring
          rw [sum_congr rfl fun o _ => split o, ← mul_sum]
          have h := hoeffding (law i (p i)) _ n0 n1 (2 * c i) (by linarith) (Ybd t) (Ymean t) (s * l)
          have e : (s * l * (2 * c i))^2 / 2 = l^2 * (4 * c i^2) / 2 := by
            linear_combination (l^2 * (4 * c i^2) / 2) * s1
          rw [e] at h
          refine (mul_le_mul_of_nonneg_left h (by positivity)).trans (le_of_eq ?_)
          rw [mul_assoc, ← Real.exp_add, neg_add_cancel, Real.exp_zero, mul_one]
        simp only [hΨ, mul_sum, mul_add]
        rw [sum_comm]
        refine sum_le_sum fun t _ => ?_
        rw [sum_add_distrib]
        have a := each t 1 (by norm_num)
        have b' := each t (-1) (by norm_num)
        simp only [one_mul, neg_one_mul] at a b'
        exact add_le_add a b'
      -- so some outcome does not make it grow
      obtain ⟨o, po, le⟩ : ∃ o, 0 < law i (p i) o ∧ Ψ (q o) (i+1) ≤ Ψ p i := by
        by_contra h
        push Not at h
        have lt : ∑ o, law i (p i) o * Ψ p i < ∑ o, law i (p i) o * Ψ (q o) (i+1) := by
          refine sum_lt_sum (fun o _ => ?_) ?_
          · rcases eq_or_lt_of_le (n0 o) with z | z
            · rw [← z, zero_mul, zero_mul]
            exact mul_le_mul_of_nonneg_left (h o z).le (n0 o)
          · have : ∃ o, 0 < law i (p i) o := by
              by_contra q'
              push Not at q'
              have : ∑ o, law i (p i) o ≤ 0 := sum_nonpos fun o _ => q' o
              linarith
            obtain ⟨o, z⟩ := this
            exact ⟨o, mem_univ _, mul_lt_mul_of_pos_left (h o z) z⟩
        rw [← sum_mul, n1, one_mul] at lt
        linarith
      have pot' := le.trans pot
      refine ⟨q o, ⟨?_, fun j hj => ?_⟩, fun j hj t => ?_, pot'⟩
      · rw [old o 0 (Nat.zero_le _)]; exact path.1
      · rcases Nat.lt_succ_iff_lt_or_eq.1 hj with h | h
        · obtain ⟨o', a, b'⟩ := path.2 j h
          refine ⟨o', ?_, ?_⟩
          · rw [old o j h.le]; exact a
          · rw [old o j h.le, old o (j+1) h]; exact b'
        · subst h
          refine ⟨o, ?_, ?_⟩
          · rw [old o j le_rfl]; exact po
          · rw [old o j le_rfl, new]
      · rcases Nat.lt_succ_iff_lt_or_eq.1 (Nat.lt_succ_of_le hj) with h | h
        · have h' : j ≤ i := Nat.lt_succ_iff.1 h
          rw [devold o t j h']
          exact near j h' t
        · rw [h]; exact small _ _ iN pot' t
  obtain ⟨p, path, near, _⟩ := main N le_rfl
  exact ⟨p, path, near⟩

end

/-- discrete Gronwall -/
theorem gronwall (e a : ℕ → ℝ) (δ : ℝ) (N : ℕ) (δ0 : 0 ≤ δ) (a0 : ∀ j < N, 0 ≤ a j)
    (h : ∀ i ≤ N, e i ≤ δ + ∑ j ∈ range i, a j * e j) :
    ∀ i ≤ N, e i ≤ δ * Real.exp (∑ j ∈ range i, a j) := by
  have sum : ∀ i ≤ N, δ + ∑ j ∈ range i, a j * e j ≤ δ * Real.exp (∑ j ∈ range i, a j) := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro iN
      have iN' : i < N := iN
      have a0i := a0 i iN'
      have IH := ih iN'.le
      rw [sum_range_succ, sum_range_succ, Real.exp_add]
      have h1 := mul_le_mul_of_nonneg_left ((h i iN'.le).trans IH) a0i
      have h2 := Real.add_one_le_exp (a i)
      have h3 := mul_le_mul_of_nonneg_left h2 (show 0 ≤ δ * Real.exp (∑ j ∈ range i, a j) by positivity)
      linarith
  exact fun i iN => (h i iN).trans (sum i iN)

/-- `∑ (s_j − s_{j+1})/s_j ≤ log (s_0/s_N)` -/
theorem sum_drop_le (s : ℕ → ℝ) (N : ℕ) (pos : ∀ j ≤ N, 0 < s j) :
    ∑ j ∈ range N, (s j - s (j+1)) / s j ≤ Real.log (s 0 / s N) := by
  have : ∀ j ∈ range N, (s j - s (j+1)) / s j ≤ Real.log (s j) - Real.log (s (j+1)) := by
    intro j hj
    have jN := mem_range.1 hj
    have a := pos j jN.le
    have b' := pos (j+1) jN
    have := Real.log_le_sub_one_of_pos (div_pos b' a)
    rw [Real.log_div b'.ne' a.ne'] at this
    have e : (s j - s (j+1)) / s j = 1 - s (j+1) / s j := by
      have := a.ne'
      field_simp
    rw [e]; linarith
  refine (sum_le_sum this).trans (le_of_eq ?_)
  rw [sum_range_sub' (fun j => Real.log (s j)), Real.log_div (pos 0 (Nat.zero_le _)).ne' (pos N le_rfl).ne']

end TwoStars
