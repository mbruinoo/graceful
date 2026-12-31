import Mathlib

/-!
# The choice lemma (section 1 of `small_power_B_31dec.md`; the method of Beck and Fiala)

Items choose one of their options, with given chances.  There are rows; each option adds a number to each row, in
absolute value at most `b` over all rows together.  Then one can choose so that every row ends within `2b` of its
expected value.
-/

open Finset

namespace SmallPower

variable {α : Type} [Fintype α] [DecidableEq α] {β : α → Type} [∀ a, Fintype (β a)] [∀ a, DecidableEq (β a)]
  {ρ : Type} [Fintype ρ]

/-- The options that are still open. -/
noncomputable def openSet (p : (Σ a, β a) → ℝ) : Finset (Σ a, β a) := univ.filter fun x => 0 < p x ∧ p x < 1

/-- The fractional statement, by induction on the number of open options. -/
theorem round_aux (A : ρ → (Σ a, β a) → ℝ) (b : ℝ) (b0 : 0 ≤ b) (hA : ∀ x, ∑ r, |A r x| ≤ b) (p : (Σ a, β a) → ℝ)
    (p0 : ∀ x, 0 ≤ p x) (p1 : ∀ a, ∑ o, p ⟨a, o⟩ = 1) :
    ∃ q : (Σ a, β a) → ℝ, (∀ x, q x = 0 ∨ q x = 1) ∧ (∀ a, ∑ o, q ⟨a, o⟩ = 1) ∧ (∀ x, p x = 0 → q x = 0) ∧
      (∀ x, p x = 1 → q x = 1) ∧
      ∀ r, 2 * b < ∑ x ∈ openSet p, |A r x| → |∑ x, A r x * q x - ∑ x, A r x * p x| ≤ 2 * b := by
  classical
  induction hn : (openSet p).card using Nat.strong_induction_on generalizing p with
  | _ n ih =>
  have le1 : ∀ x, p x ≤ 1 := by
    rintro ⟨a, o⟩
    rw [← p1 a]
    exact single_le_sum (f := fun o => p ⟨a, o⟩) (fun o _ => p0 _) (mem_univ o)
  have closed : ∀ x ∉ openSet p, p x = 0 ∨ p x = 1 := by
    intro x hx
    simp only [openSet, mem_filter, mem_univ, true_and, not_and, not_lt] at hx
    rcases (p0 x).lt_or_eq with c | c
    · exact Or.inr (le_antisymm (le1 x) (hx c))
    · exact Or.inl c.symm
  rcases (openSet p).eq_empty_or_nonempty with he | ne
  · refine ⟨p, fun x => closed x (by simp [he]), p1, fun _ h => h, fun _ h => h, fun r h => ?_⟩
    rw [he, sum_empty] at h
    rw [sub_self, abs_zero]
    linarith
  obtain ⟨x0, hx0⟩ := ne
  set O := openSet p with hO
  set I : Finset α := O.image Sigma.fst with hI
  set K : Finset ρ := univ.filter fun r => 2 * b < ∑ x ∈ O, |A r x| with hK
  -- each item with an open option has two
  have two : ∀ a ∈ I, 2 ≤ (O.filter fun x => x.1 = a).card := by
    intro a ha
    obtain ⟨⟨a', o⟩, hx, rfl⟩ := mem_image.1 ha
    by_contra lt
    have only : ∀ o', o' ≠ o → p ⟨a', o'⟩ = 0 ∨ p ⟨a', o'⟩ = 1 := by
      intro o' ne
      apply closed
      intro mem
      have : 1 < (O.filter fun x => x.1 = a').card :=
        one_lt_card.2 ⟨⟨a', o'⟩, mem_filter.2 ⟨mem, rfl⟩, ⟨a', o⟩, mem_filter.2 ⟨hx, rfl⟩,
          fun e => ne (by simpa using e)⟩
      simp only at lt this
      omega
    have po : 0 < p ⟨a', o⟩ ∧ p ⟨a', o⟩ < 1 := by
      have := hx
      rw [hO, openSet, mem_filter] at this
      exact this.2
    have split := add_sum_erase univ (fun o => p ⟨a', o⟩) (mem_univ o)
    rw [p1 a'] at split
    by_cases ex : ∃ o' ∈ univ.erase o, p ⟨a', o'⟩ = 1
    · obtain ⟨o', ho', one⟩ := ex
      have := single_le_sum (f := fun o => p ⟨a', o⟩) (fun o _ => p0 _) ho'
      linarith [po.1]
    · have : ∑ o' ∈ univ.erase o, p ⟨a', o'⟩ = 0 := by
        refine sum_eq_zero fun o' ho' => ?_
        rcases only o' (ne_of_mem_erase ho') with c | c
        · exact c
        · exact absurd ⟨o', ho', c⟩ ex
      linarith [po.2]
  have cardI : 2 * I.card ≤ O.card := by
    have := card_eq_sum_card_image (Sigma.fst : (Σ a, β a) → α) O
    rw [this]
    have := card_nsmul_le_sum I (fun a => (O.filter fun x => x.1 = a).card) 2 two
    simpa [mul_comm] using this
  have Opos : 0 < O.card := card_pos.2 ⟨x0, hx0⟩
  have cardK : K.card = 0 ∨ 2 * K.card < O.card := by
    rcases K.eq_empty_or_nonempty with c | c
    · exact Or.inl (by simp [c])
    right
    have low : ∑ r ∈ K, 2 * b < ∑ r ∈ K, ∑ x ∈ O, |A r x| :=
      sum_lt_sum_of_nonempty c fun r hr => (mem_filter.1 hr).2
    have high : ∑ r ∈ K, ∑ x ∈ O, |A r x| ≤ ∑ x ∈ O, b := by
      rw [sum_comm]
      refine sum_le_sum fun x _ => le_trans ?_ (hA x)
      exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => abs_nonneg _
    rw [sum_const, nsmul_eq_mul] at low high
    have h : ((2 * K.card : ℕ) : ℝ) * b < (O.card : ℝ) * b := by push_cast; linarith
    have : ((2 * K.card : ℕ) : ℝ) < (O.card : ℝ) := lt_of_mul_lt_mul_right h b0
    exact_mod_cast this
  -- a direction which keeps every item's sum and every kept row
  set ext : (O → ℝ) → (Σ a, β a) → ℝ := fun v x => if h : x ∈ O then v ⟨x, h⟩ else 0 with hext
  let F : (O → ℝ) →ₗ[ℝ] (I → ℝ) × (K → ℝ) :=
    { toFun := fun v => (fun a => ∑ o, ext v ⟨a.1, o⟩, fun r => ∑ x, A r.1 x * ext v x)
      map_add' := by
        intro u v
        have add : ∀ x, ext (u + v) x = ext u x + ext v x := by
          intro x; simp only [hext]; split <;> simp
        ext i <;> simp [add, sum_add_distrib, mul_add]
      map_smul' := by
        intro c v
        have smul : ∀ x, ext (c • v) x = c * ext v x := by
          intro x; simp only [hext]; split <;> simp
        ext i <;> simp [smul, mul_sum, mul_left_comm] }
  have ker : LinearMap.ker F ≠ ⊥ := by
    apply LinearMap.ker_ne_bot_of_finrank_lt
    rw [Module.finrank_prod, Module.finrank_fintype_fun_eq_card, Module.finrank_fintype_fun_eq_card,
      Module.finrank_fintype_fun_eq_card, Fintype.card_coe, Fintype.card_coe, Fintype.card_coe]
    omega
  obtain ⟨v, hv, v0⟩ := (Submodule.ne_bot_iff _).1 ker
  rw [LinearMap.mem_ker] at hv
  set d := ext v with hd
  have dO : ∀ x ∉ O, d x = 0 := fun x hx => by simp only [hd, hext]; exact dif_neg hx
  have ditem : ∀ a, ∑ o, d ⟨a, o⟩ = 0 := by
    intro a
    by_cases ha : a ∈ I
    · exact congrFun (congrArg Prod.fst hv) ⟨a, ha⟩
    · refine sum_eq_zero fun o _ => dO _ fun mem => ha ?_
      exact mem_image.2 ⟨_, mem, rfl⟩
  have drow : ∀ r ∈ K, ∑ x, A r x * d x = 0 := fun r hr => congrFun (congrArg Prod.snd hv) ⟨r, hr⟩
  have dne : (O.filter fun x => d x ≠ 0).Nonempty := by
    obtain ⟨y, hy⟩ := Function.ne_iff.1 v0
    refine ⟨y.1, mem_filter.2 ⟨y.2, ?_⟩⟩
    simpa [hd, hext] using hy
  -- move along the line until one more option closes
  set step : (Σ a, β a) → ℝ := fun x => if 0 < d x then (1 - p x) / d x else p x / (-d x) with hstep
  obtain ⟨y, hy, ymin⟩ := exists_min_image (O.filter fun x => d x ≠ 0) step dne
  set t := step y with ht
  have inO : ∀ x ∈ O, 0 < p x ∧ p x < 1 := fun x hx => by
    rw [hO, openSet, mem_filter] at hx; exact hx.2
  have t0 : 0 ≤ t := by
    have := inO y (mem_filter.1 hy).1
    simp only [ht, hstep]
    split
    · exact div_nonneg (by linarith) (by linarith)
    · exact div_nonneg this.1.le (by linarith)
  set p' : (Σ a, β a) → ℝ := fun x => p x + t * d x with hp'
  have same : ∀ x, d x = 0 → p' x = p x := fun x h => by simp [hp', h]
  have box : ∀ x, 0 ≤ p' x ∧ p' x ≤ 1 := by
    intro x
    by_cases c : d x = 0
    · rw [same x c]; exact ⟨p0 x, le1 x⟩
    have xO : x ∈ O := by
      by_contra h; exact c (dO x h)
    have le := ymin x (mem_filter.2 ⟨xO, c⟩)
    have px := inO x xO
    simp only [hp']
    rcases lt_or_gt_of_ne c with neg | pos
    · rw [show step x = p x / (-d x) by simp only [hstep]; rw [if_neg (by linarith)]] at le
      rw [le_div_iff₀ (by linarith)] at le
      constructor
      · nlinarith
      · nlinarith [mul_nonpos_of_nonneg_of_nonpos t0 neg.le]
    · rw [show step x = (1 - p x) / d x by simp only [hstep]; rw [if_pos pos]] at le
      rw [le_div_iff₀ pos] at le
      constructor
      · nlinarith [mul_nonneg t0 pos.le]
      · linarith
  have p'1 : ∀ a, ∑ o, p' ⟨a, o⟩ = 1 := by
    intro a
    simp only [hp']
    rw [sum_add_distrib, ← mul_sum, p1, ditem, mul_zero, add_zero]
  have yclosed : p' y = 0 ∨ p' y = 1 := by
    have dy := (mem_filter.1 hy).2
    simp only [hp', ht, hstep]
    split
    · right
      rw [div_mul_cancel₀ _ dy]; ring
    · left
      have e : p y / -d y * d y = -p y := by
        rw [div_neg, neg_mul, div_mul_cancel₀ _ dy]
      rw [e]; ring
  have sub : openSet p' ⊂ O := by
    refine (ssubset_iff_of_subset fun x hx => ?_).2 ⟨y, (mem_filter.1 hy).1, fun h => ?_⟩
    · by_contra no
      rw [openSet, mem_filter, same x (dO x no)] at hx
      apply no
      rw [hO, openSet, mem_filter]; exact hx
    · rw [openSet, mem_filter] at h
      rcases yclosed with c | c <;> rw [c] at h <;> linarith [h.2.1, h.2.2]
  obtain ⟨q, q01, q1, qz, qo, qrow⟩ :=
    ih _ (hn ▸ card_lt_card sub) p' (fun x => (box x).1) p'1 rfl
  have notO : ∀ x, p x = 0 ∨ p x = 1 → p' x = p x := by
    intro x h
    refine same x (dO x fun mem => ?_)
    have := inO x mem
    rcases h with h | h <;> linarith [this.1, this.2]
  refine ⟨q, q01, q1, fun x h => qz x ((notO x (Or.inl h)).trans h),
    fun x h => qo x ((notO x (Or.inr h)).trans h), fun r hr => ?_⟩
  have rK : r ∈ K := mem_filter.2 ⟨mem_univ _, hr⟩
  have val : ∑ x, A r x * p' x = ∑ x, A r x * p x := by
    have : ∑ x, A r x * p' x = ∑ x, A r x * p x + t * ∑ x, A r x * d x := by
      rw [mul_sum, ← sum_add_distrib]
      exact sum_congr rfl fun x _ => by simp only [hp']; ring
    rw [this, drow r rK, mul_zero, add_zero]
  rw [← val]
  by_cases c : 2 * b < ∑ x ∈ openSet p', |A r x|
  · exact qrow r c
  push Not at c
  have key : ∀ x, |A r x * q x - A r x * p' x| ≤ if x ∈ openSet p' then |A r x| else 0 := by
    intro x
    split
    · rw [← mul_sub, abs_mul]
      refine mul_le_of_le_one_right (abs_nonneg _) (abs_le.2 ?_)
      have := box x
      rcases q01 x with e | e <;> rw [e] <;> constructor <;> linarith
    · next h =>
      have cl : p' x = 0 ∨ p' x = 1 := by
        rw [openSet, mem_filter] at h
        push Not at h
        rcases (box x).1.lt_or_eq with c | c
        · exact Or.inr (le_antisymm (box x).2 (h (mem_univ _) c))
        · exact Or.inl c.symm
      have : q x = p' x := by
        rcases cl with e | e
        · rw [qz x e, e]
        · rw [qo x e, e]
      rw [this, sub_self, abs_zero]
  calc |∑ x, A r x * q x - ∑ x, A r x * p' x|
      = |∑ x, (A r x * q x - A r x * p' x)| := by rw [sum_sub_distrib]
    _ ≤ ∑ x, |A r x * q x - A r x * p' x| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ x, if x ∈ openSet p' then |A r x| else 0 := sum_le_sum fun x _ => key x
    _ = ∑ x ∈ openSet p', |A r x| := by rw [sum_ite_mem, univ_inter]
    _ ≤ 2 * b := c

/-- **The choice lemma.** -/
theorem choice (A : ρ → (Σ a, β a) → ℝ) (b : ℝ) (b0 : 0 ≤ b) (hA : ∀ x, ∑ r, |A r x| ≤ b) (p : (Σ a, β a) → ℝ)
    (p0 : ∀ x, 0 ≤ p x) (p1 : ∀ a, ∑ o, p ⟨a, o⟩ = 1) :
    ∃ c : ∀ a, β a, (∀ a, 0 < p ⟨a, c a⟩) ∧ ∀ r, |∑ a, A r ⟨a, c a⟩ - ∑ x, A r x * p x| ≤ 2 * b := by
  classical
  obtain ⟨q, q01, q1, qz, -, qrow⟩ := round_aux A b b0 hA p p0 p1
  have ex : ∀ a, ∃ o, q ⟨a, o⟩ = 1 := by
    intro a
    by_contra no
    push Not at no
    have : ∑ o, q ⟨a, o⟩ = 0 := sum_eq_zero fun o _ => (q01 _).resolve_right (no o)
    rw [q1] at this
    exact one_ne_zero this
  choose c hc using ex
  have qeq : ∀ a o, q ⟨a, o⟩ = if o = c a then 1 else 0 := by
    intro a o
    split
    · next h => rw [h, hc]
    · next h =>
      refine (q01 _).resolve_right fun one => ?_
      have two : q ⟨a, o⟩ + q ⟨a, c a⟩ ≤ ∑ o, q ⟨a, o⟩ :=
        add_le_sum (f := fun o => q ⟨a, o⟩) (fun o _ => by rcases q01 ⟨a, o⟩ with e | e <;> simp [e])
          (mem_univ o) (mem_univ (c a)) h
      rw [q1, one, hc] at two
      norm_num at two
  have val : ∀ r, ∑ x, A r x * q x = ∑ a, A r ⟨a, c a⟩ := by
    intro r
    rw [Fintype.sum_sigma]
    exact sum_congr rfl fun a _ => by simp [qeq]
  refine ⟨c, fun a => (p0 _).lt_of_ne fun h => ?_, fun r => ?_⟩
  · have := qz _ h.symm
    rw [hc] at this
    exact one_ne_zero this
  rw [← val]
  by_cases h : 2 * b < ∑ x ∈ openSet p, |A r x|
  · exact qrow r h
  push Not at h
  have key : ∀ x, |A r x * q x - A r x * p x| ≤ if x ∈ openSet p then |A r x| else 0 := by
    intro x
    have le1 : p x ≤ 1 := by
      obtain ⟨a, o⟩ := x
      rw [← p1 a]
      exact single_le_sum (f := fun o => p ⟨a, o⟩) (fun o _ => p0 _) (mem_univ o)
    split
    · rw [← mul_sub, abs_mul]
      refine mul_le_of_le_one_right (abs_nonneg _) (abs_le.2 ?_)
      have := p0 x
      rcases q01 x with e | e <;> rw [e] <;> constructor <;> linarith
    · next hx =>
      have : q x = p x := by
        rcases (p0 x).lt_or_eq with c0 | c0
        · have e : p x = 1 := by
            rw [openSet, mem_filter] at hx
            push Not at hx
            exact le_antisymm le1 (hx (mem_univ _) c0)
          -- the other options of the item have chance 0
          obtain ⟨a, o⟩ := x
          have others : ∀ o', o' ≠ o → p ⟨a, o'⟩ = 0 := by
            intro o' ne
            have two : p ⟨a, o'⟩ + p ⟨a, o⟩ ≤ ∑ o, p ⟨a, o⟩ :=
              add_le_sum (f := fun o => p ⟨a, o⟩) (fun o _ => p0 _) (mem_univ o') (mem_univ o) ne
            rw [p1, e] at two
            linarith [p0 ⟨a, o'⟩]
          have : c a = o := by
            by_contra ne
            have := qz _ (others _ ne)
            rw [hc] at this
            exact one_ne_zero this
          rw [← this, hc, this, e]
        · rw [qz x c0.symm, ← c0]
      rw [this, sub_self, abs_zero]
  calc |∑ x, A r x * q x - ∑ x, A r x * p x|
      = |∑ x, (A r x * q x - A r x * p x)| := by rw [sum_sub_distrib]
    _ ≤ ∑ x, |A r x * q x - A r x * p x| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ x, if x ∈ openSet p then |A r x| else 0 := sum_le_sum fun x _ => key x
    _ = ∑ x ∈ openSet p, |A r x| := by rw [sum_ite_mem, univ_inter]
    _ ≤ 2 * b := by linarith

/-! ## Along a line -/

/-- `c < t` split into dyadic blocks. -/
theorem lt_split (c t N : ℕ) :
    (if c < t then (1 : ℝ) else 0) =
      (∑ j ∈ range N, if t / 2 ^ j % 2 = 1 ∧ c / 2 ^ j + 1 = t / 2 ^ j then (1 : ℝ) else 0)
        + if c / 2 ^ N < t / 2 ^ N then 1 else 0 := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [ih, sum_range_succ, add_assoc]
    congr 1
    have hc : c / 2 ^ (N + 1) = c / 2 ^ N / 2 := by rw [pow_succ, Nat.div_div_eq_div_mul]
    have ht : t / 2 ^ (N + 1) = t / 2 ^ N / 2 := by rw [pow_succ, Nat.div_div_eq_div_mul]
    rw [hc, ht]
    generalize c / 2 ^ N = x
    generalize t / 2 ^ N = y
    by_cases h1 : x < y
    · by_cases h2 : y % 2 = 1 ∧ x + 1 = y
      · rw [if_pos h1, if_pos h2, if_neg (by omega)]; simp
      · rw [if_pos h1, if_neg h2, if_pos (by omega)]; simp
    · rw [if_neg h1, if_neg (by omega), if_neg (by omega)]; simp

/-- **The choice lemma along a line.**  Every option lies in a cell `0, …, 2^m - 1`; then the choice can be made so
that every row is right on every beginning of the line. -/
theorem prefix_choice (m : ℕ) (cell : (Σ a, β a) → ℕ) (hcell : ∀ x, cell x < 2 ^ m) (A : ρ → (Σ a, β a) → ℝ) (b : ℝ)
    (b0 : 0 ≤ b) (hA : ∀ x, ∑ r, |A r x| ≤ b) (p : (Σ a, β a) → ℝ) (p0 : ∀ x, 0 ≤ p x)
    (p1 : ∀ a, ∑ o, p ⟨a, o⟩ = 1) :
    ∃ c : ∀ a, β a, (∀ a, 0 < p ⟨a, c a⟩) ∧ ∀ r, ∀ t ≤ 2 ^ m,
      |(∑ a, if cell ⟨a, c a⟩ < t then A r ⟨a, c a⟩ else 0) - ∑ x, (if cell x < t then A r x else 0) * p x|
        ≤ 2 * (m + 1) ^ 2 * b := by
  classical
  -- one row for each old row, level and block
  let A' : ρ × Fin (m + 1) × Fin (2 ^ m) → (Σ a, β a) → ℝ := fun r x =>
    if cell x / 2 ^ (r.2.1 : ℕ) = r.2.2 then A r.1 x else 0
  have hA' : ∀ x, ∑ r, |A' r x| ≤ (m + 1) * b := by
    intro x
    rw [Fintype.sum_prod_type]
    have : ∀ r : ρ, ∑ y : Fin (m + 1) × Fin (2 ^ m), |A' (r, y) x| = (m + 1) * |A r x| := by
      intro r
      rw [Fintype.sum_prod_type]
      have one : ∀ j : Fin (m + 1), ∑ k : Fin (2 ^ m), |A' (r, j, k) x| = |A r x| := by
        intro j
        have lt : cell x / 2 ^ (j : ℕ) < 2 ^ m := (Nat.div_le_self _ _).trans_lt (hcell x)
        rw [sum_eq_single (⟨_, lt⟩ : Fin (2 ^ m))]
        · simp [A']
        · intro k _ ne
          have : cell x / 2 ^ (j : ℕ) ≠ k := fun e => ne (Fin.ext e.symm)
          simp [A', this]
        · simp
      simp [one]
    simp only [this]
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (hA x) (by positivity)
  obtain ⟨c, cp, near⟩ := choice A' ((m + 1) * b) (by positivity) hA' p p0 p1
  refine ⟨c, cp, fun r t ht => ?_⟩
  set err : ρ × Fin (m + 1) × Fin (2 ^ m) → ℝ := fun r => ∑ a, A' r ⟨a, c a⟩ - ∑ x, A' r x * p x with herr
  -- the block used at level `j`
  set use : Fin (m + 1) → ℝ := fun j =>
    ∑ k : Fin (2 ^ m), if t / 2 ^ (j : ℕ) % 2 = 1 ∧ (k : ℕ) + 1 = t / 2 ^ (j : ℕ) then err (r, j, k) else 0
    with huse
  have split : ∀ x, (if cell x < t then A r x else 0) =
      ∑ j : Fin (m + 1), ∑ k : Fin (2 ^ m),
        if t / 2 ^ (j : ℕ) % 2 = 1 ∧ (k : ℕ) + 1 = t / 2 ^ (j : ℕ) then A' (r, j, k) x else 0 := by
    intro x
    have inner : ∀ j : Fin (m + 1), (∑ k : Fin (2 ^ m),
          if t / 2 ^ (j : ℕ) % 2 = 1 ∧ (k : ℕ) + 1 = t / 2 ^ (j : ℕ) then A' (r, j, k) x else 0) =
        (if t / 2 ^ (j : ℕ) % 2 = 1 ∧ cell x / 2 ^ (j : ℕ) + 1 = t / 2 ^ (j : ℕ) then (1 : ℝ) else 0) * A r x := by
      intro j
      have lt : cell x / 2 ^ (j : ℕ) < 2 ^ m := (Nat.div_le_self _ _).trans_lt (hcell x)
      rw [sum_eq_single (⟨_, lt⟩ : Fin (2 ^ m))]
      · simp [A']
      · intro k _ ne
        have : cell x / 2 ^ (j : ℕ) ≠ k := fun e => ne (Fin.ext e.symm)
        simp [A', this]
      · simp
    simp only [inner]
    rw [← sum_mul, Fin.sum_univ_eq_sum_range
      (fun j => if t / 2 ^ j % 2 = 1 ∧ cell x / 2 ^ j + 1 = t / 2 ^ j then (1 : ℝ) else 0)]
    have h := lt_split (cell x) t (m + 1)
    have z : t / 2 ^ (m + 1) = 0 := Nat.div_eq_of_lt (ht.trans_lt (Nat.pow_lt_pow_right (by norm_num) (by omega)))
    rw [z, if_neg (Nat.not_lt_zero (cell x / 2 ^ (m + 1))), add_zero] at h
    rw [← h]
    simp [ite_mul]
  have total : (∑ a, if cell ⟨a, c a⟩ < t then A r ⟨a, c a⟩ else 0) - ∑ x, (if cell x < t then A r x else 0) * p x
      = ∑ j, use j := by
    have s1 : (∑ a, if cell ⟨a, c a⟩ < t then A r ⟨a, c a⟩ else 0) = ∑ j : Fin (m + 1), ∑ k : Fin (2 ^ m),
        if t / 2 ^ (j : ℕ) % 2 = 1 ∧ (k : ℕ) + 1 = t / 2 ^ (j : ℕ) then ∑ a, A' (r, j, k) ⟨a, c a⟩ else 0 := by
      simp only [split]
      rw [sum_comm]
      refine sum_congr rfl fun j _ => ?_
      rw [sum_comm]
      refine sum_congr rfl fun k _ => ?_
      rw [sum_ite_irrel, sum_const_zero]
    have s2 : (∑ x, (if cell x < t then A r x else 0) * p x) = ∑ j : Fin (m + 1), ∑ k : Fin (2 ^ m),
        if t / 2 ^ (j : ℕ) % 2 = 1 ∧ (k : ℕ) + 1 = t / 2 ^ (j : ℕ) then ∑ x, A' (r, j, k) x * p x else 0 := by
      simp only [split, sum_mul]
      rw [sum_comm]
      refine sum_congr rfl fun j _ => ?_
      rw [sum_comm]
      refine sum_congr rfl fun k _ => ?_
      simp only [ite_mul, zero_mul]
      rw [sum_ite_irrel, sum_const_zero]
    rw [s1, s2, ← sum_sub_distrib]
    refine sum_congr rfl fun j _ => ?_
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun k _ => ?_
    split <;> simp [herr]
  have each : ∀ j, |use j| ≤ 2 * ((m + 1) * b) := by
    intro j
    by_cases h : t / 2 ^ (j : ℕ) % 2 = 1 ∧ t / 2 ^ (j : ℕ) - 1 < 2 ^ m
    · have : use j = err (r, j, ⟨_, h.2⟩) := by
        simp only [huse]
        rw [sum_eq_single (⟨_, h.2⟩ : Fin (2 ^ m))]
        · have h1 : 1 ≤ t / 2 ^ (j : ℕ) := by
            rcases Nat.eq_zero_or_pos (t / 2 ^ (j : ℕ)) with z | z
            · have := h.1; rw [z] at this; simp at this
            · exact z
          exact if_pos ⟨h.1, Nat.sub_add_cancel h1⟩
        · intro k _ ne
          refine if_neg fun e => ne (Fin.ext ?_)
          simp only
          omega
        · simp
      rw [this]
      exact near _
    · have : use j = 0 := by
        simp only [huse]
        refine sum_eq_zero fun k _ => if_neg fun e => h ⟨e.1, ?_⟩
        have := k.2
        have := Nat.div_le_self t (2 ^ (j : ℕ))
        omega
      rw [this, abs_zero]
      positivity
  rw [total]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum fun j _ => each j).trans (le_of_eq ?_))
  rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
  push_cast
  ring

end SmallPower
