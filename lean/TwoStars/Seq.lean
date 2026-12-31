import TwoStars.Base

/-!
# Finite sequential draws

Node `j` is drawn from `Q j y`, which depends on the values `y` of the earlier nodes.  `ex Q k f` is the mean of `f`
over the `k` draws.  This is all the probability that §6 needs.
-/

open Finset

namespace TwoStars

variable {α : Type} [Fintype α] [DecidableEq α]

/-- the mean of `f` over the first `k` draws -/
def ex (Q : (j : ℕ) → (Fin j → α) → α → ℝ) : (k : ℕ) → ((Fin k → α) → ℝ) → ℝ
  | 0, f => f Fin.elim0
  | k + 1, f => ex Q k fun y => ∑ z, Q k y z * f (Fin.snoc y z)

/-- every `Q j y` is a law -/
structure IsLaw (Q : (j : ℕ) → (Fin j → α) → α → ℝ) (k : ℕ) : Prop where
  nonneg : ∀ j < k, ∀ y z, 0 ≤ Q j y z
  one : ∀ j < k, ∀ y, ∑ z, Q j y z = 1

variable {Q : (j : ℕ) → (Fin j → α) → α → ℝ}

theorem IsLaw.mono {k l : ℕ} (L : IsLaw Q l) (h : k ≤ l) : IsLaw Q k :=
  ⟨fun j hj => L.nonneg j (lt_of_lt_of_le hj h), fun j hj => L.one j (lt_of_lt_of_le hj h)⟩

theorem ex_add (k : ℕ) (f g : (Fin k → α) → ℝ) : ex Q k (fun y => f y + g y) = ex Q k f + ex Q k g := by
  induction k with
  | zero => rfl
  | succ k ih => simp only [ex, mul_add, sum_add_distrib]; exact ih _ _

theorem ex_mul_left (k : ℕ) (c : ℝ) (f : (Fin k → α) → ℝ) : ex Q k (fun y => c * f y) = c * ex Q k f := by
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [ex, mul_left_comm _ c, ← mul_sum]
    exact ih _

theorem ex_zero (k : ℕ) : ex Q k (fun _ => 0) = 0 := by
  have := ex_mul_left (Q := Q) k 0 (fun _ => 0)
  simpa using this

theorem ex_sum {ι : Type} (k : ℕ) (s : Finset ι) (f : ι → (Fin k → α) → ℝ) :
    ex Q k (fun y => ∑ i ∈ s, f i y) = ∑ i ∈ s, ex Q k (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [ex_zero]
  | @insert a s as ih => simp only [sum_insert as]; rw [ex_add, ih]

theorem ex_le {k : ℕ} (L : IsLaw Q k) {f g : (Fin k → α) → ℝ} (h : ∀ y, f y ≤ g y) : ex Q k f ≤ ex Q k g := by
  induction k with
  | zero => exact h _
  | succ k ih =>
    refine ih (L.mono (Nat.le_succ k)) fun y => sum_le_sum fun z _ => ?_
    exact mul_le_mul_of_nonneg_left (h _) (L.nonneg k (Nat.lt_succ_self k) y z)

theorem ex_const {k : ℕ} (L : IsLaw Q k) (c : ℝ) : ex Q k (fun _ => c) = c := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have : (fun y : Fin k → α => ∑ z, Q k y z * c) = fun _ => c := by
      funext y
      rw [← sum_mul, L.one k (Nat.lt_succ_self k), one_mul]
    simp only [ex, this]
    exact ih (L.mono (Nat.le_succ k))

theorem ex_nonneg {k : ℕ} (L : IsLaw Q k) {f : (Fin k → α) → ℝ} (h : ∀ y, 0 ≤ f y) : 0 ≤ ex Q k f := by
  have := ex_le L (f := fun _ => 0) (g := f) h
  rwa [ex_const L] at this

theorem abs_ex_le {k : ℕ} (L : IsLaw Q k) {f g : (Fin k → α) → ℝ} (h : ∀ y, |f y| ≤ g y) :
    |ex Q k f| ≤ ex Q k g := by
  rw [abs_le]
  refine ⟨?_, ex_le L fun y => (abs_le.1 (h y)).2⟩
  have := ex_le L (f := fun y => -1 * g y) (g := f) fun y => by
    have := (abs_le.1 (h y)).1
    linarith
  rw [ex_mul_left] at this
  linarith

/-- the first `j` values -/
def upto {k : ℕ} (y : Fin k → α) (j : ℕ) (h : j ≤ k) : Fin j → α := fun i => y ⟨i, lt_of_lt_of_le i.2 h⟩

theorem upto_snoc {k j : ℕ} (y : Fin k → α) (z : α) (h : j ≤ k) :
    upto (Fin.snoc (α := fun _ => α) y z) j (h.trans (Nat.le_succ k)) = upto y j h := by
  funext i
  unfold upto
  have : (⟨i, lt_of_lt_of_le i.2 (h.trans (Nat.le_succ k))⟩ : Fin (k+1))
      = Fin.castSucc ⟨i, lt_of_lt_of_le i.2 h⟩ := rfl
  rw [this, Fin.snoc_castSucc]

/-- later draws do not change the mean of a function of the earlier ones -/
theorem ex_upto {j : ℕ} : ∀ {k : ℕ} (h : j ≤ k), IsLaw Q k → ∀ f : (Fin j → α) → ℝ,
    ex Q k (fun y => f (upto y j h)) = ex Q j f := by
  intro k
  induction k with
  | zero =>
    intro h L f
    obtain rfl : j = 0 := Nat.le_zero.1 h
    show f _ = f _
    congr 1
    try (funext i; exact i.elim0)
  | succ k ih =>
    intro h L f
    rcases Nat.of_le_succ h with c | c
    · have e : (fun y : Fin k → α => ∑ z, Q k y z * f (upto (Fin.snoc (α := fun _ => α) y z) j h))
          = fun y => f (upto y j c) := by
        funext y
        simp only [upto_snoc y _ c]
        rw [← sum_mul, L.one k (Nat.lt_succ_self k), one_mul]
      simp only [ex, e]
      exact ih c (L.mono (Nat.le_succ k)) f
    · subst c
      rfl

/-! ## §6.1: every choice is spread out -/

/-- one value of node `b`, from a set that depends on the earlier nodes, times any weight of the earlier nodes -/
theorem ex_hit {k b : ℕ} (L : IsLaw Q k) (bk : b < k) {μ : ℝ} (spread : ∀ y z, Q b y z ≤ μ)
    (W : (Fin b → α) → ℝ) (W0 : ∀ y, 0 ≤ W y) (T : (Fin b → α) → Finset α) {t : ℕ} (Tc : ∀ y, (T y).card ≤ t)
    (μ0 : 0 ≤ μ) :
    ex Q k (fun y => W (upto y b bk.le) * (if y ⟨b, bk⟩ ∈ T (upto y b bk.le) then 1 else 0))
      ≤ t * μ * ex Q b W := by
  have bk' : b + 1 ≤ k := bk
  have e : (fun y : Fin k → α => W (upto y b bk.le) * (if y ⟨b, bk⟩ ∈ T (upto y b bk.le) then 1 else 0))
      = fun y => (fun u : Fin (b+1) → α => W (Fin.init u) * (if u (Fin.last b) ∈ T (Fin.init u) then 1 else 0))
          (upto y (b+1) bk') := by
    funext y
    rfl
  rw [e]
  refine le_trans (le_of_eq (ex_upto bk' L (fun u : Fin (b+1) → α =>
    W (Fin.init u) * (if u (Fin.last b) ∈ T (Fin.init u) then 1 else 0)))) ?_
  simp only [ex, Fin.init_snoc, Fin.snoc_last]
  rw [← ex_mul_left]
  refine ex_le (L.mono bk.le) fun y => ?_
  have : ∑ z, Q b y z * (W y * if z ∈ T y then 1 else 0) = W y * ∑ z ∈ T y, Q b y z := by
    rw [mul_sum, ← sum_filter_add_sum_filter_not univ (fun z => z ∈ T y)]
    rw [filter_univ_mem, sum_eq_zero (s := univ.filter fun z => z ∉ T y), add_zero]
    · exact sum_congr rfl fun z hz => by rw [if_pos hz]; ring
    · exact fun z hz => by rw [if_neg (mem_filter.1 hz).2]; ring
  rw [this]
  have : ∑ z ∈ T y, Q b y z ≤ t * μ := by
    refine (sum_le_card_nsmul _ _ μ fun z _ => spread y z).trans ?_
    rw [nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast Tc y) μ0
  calc W y * ∑ z ∈ T y, Q b y z ≤ W y * (t * μ) := mul_le_mul_of_nonneg_left this (W0 y)
    _ = t * μ * W y := by ring

/-- **6.1(a)**: one item -/
theorem ex_one {k b : ℕ} (L : IsLaw Q k) (bk : b < k) {μ : ℝ} (μ0 : 0 ≤ μ) (spread : ∀ y z, Q b y z ≤ μ)
    (T : (Fin b → α) → Finset α) {t : ℕ} (Tc : ∀ y, (T y).card ≤ t) :
    ex Q k (fun y => if y ⟨b, bk⟩ ∈ T (upto y b bk.le) then 1 else 0) ≤ t * μ := by
  have := ex_hit L bk spread (fun _ => 1) (fun _ => zero_le_one) T Tc μ0
  simp only [one_mul] at this
  rwa [ex_const (L.mono bk.le), mul_one] at this

/-- **6.1(b)**: two items at different nodes -/
theorem ex_two {k a b : ℕ} (L : IsLaw Q k) (ab : a < b) (bk : b < k) {μ : ℝ} (μ0 : 0 ≤ μ)
    (spreada : ∀ y z, Q a y z ≤ μ) (spreadb : ∀ y z, Q b y z ≤ μ)
    (S : (Fin a → α) → Finset α) {s : ℕ} (Sc : ∀ y, (S y).card ≤ s)
    (T : (Fin b → α) → Finset α) {t : ℕ} (Tc : ∀ y, (T y).card ≤ t) :
    ex Q k (fun y => (if y ⟨a, ab.trans bk⟩ ∈ S (upto y a (ab.trans bk).le) then 1 else 0)
        * (if y ⟨b, bk⟩ ∈ T (upto y b bk.le) then 1 else 0)) ≤ t * s * μ ^ 2 := by
  set W : (Fin b → α) → ℝ := fun u => if u ⟨a, ab⟩ ∈ S (upto u a ab.le) then 1 else 0 with hW
  have h := ex_hit L bk spreadb W (fun _ => by simp only [hW]; split <;> norm_num) T Tc μ0
  have h' := ex_one (L.mono bk.le) ab μ0 spreada S Sc
  refine le_trans (le_of_eq ?_) (h.trans ((mul_le_mul_of_nonneg_left h' (by positivity)).trans (le_of_eq (by ring))))
  congr 1

end TwoStars
