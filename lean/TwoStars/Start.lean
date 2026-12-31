import TwoStars.McD
import TwoStars.Law

/-!
# §3 and Lemma 4: the random start

Each fold pair `{y, M − y}`, `y = j + 1 < M/2`, independently goes into the zone, gets a corner leaf of `u` or of `v`,
or is left alone.
-/

open Finset

namespace TwoStars

/-- product over independent coordinates -/
theorem ex_prod {α : Type} [Fintype α] [DecidableEq α] (p : ℕ → α → ℝ) :
    ∀ (k : ℕ) (g : ℕ → α → ℝ), ex (indep p) k (fun u => ∏ i : Fin k, g i (u i)) = ∏ i : Fin k, ∑ a, p i a * g i a := by
  intro k
  induction k with
  | zero => intro g; simp [ex]
  | succ k ih =>
    intro g
    show ex (indep p) k (fun y => ∑ a, p k a * ∏ i : Fin (k+1), g i ((Fin.snoc y a : Fin (k+1) → α) i)) = _
    have e : ∀ (y : Fin k → α), ∑ a, p k a * ∏ i : Fin (k+1), g i ((Fin.snoc y a : Fin (k+1) → α) i)
        = (∑ a, p k a * g k a) * ∏ i : Fin k, g i (y i) := by
      intro y
      rw [sum_mul]
      refine sum_congr rfl fun a _ => ?_
      rw [Fin.prod_univ_castSucc]
      simp only [Fin.snoc_castSucc, Fin.snoc_last, Fin.val_castSucc, Fin.val_last]
      ring
    simp only [e]
    rw [ex_mul_left, ih, Fin.prod_univ_castSucc, mul_comm]
    rfl

/-- the data of the start: `M` even, the strip, the share `ξ` to be used, and fold pairs taken out beforehand -/
structure Start where
  M : ℤ
  w : ℤ
  z : ℤ
  ξ : ℝ
  out : Finset ℤ

namespace Start

variable (B : Start)

/-- the number of fold pairs -/
def H : ℕ := (B.M / 2 - 1).toNat

/-- `0` zone, `1` a leaf of `u` on `M - y`, `2` a leaf of `v` on `y`, `3` nothing -/
abbrev Ω : Type := Fin B.H → Fin 4

noncomputable def cy (y : ℤ) : ℝ := 1 - b B.M B.w B.z (B.M - y)

noncomputable def prob (j : ℕ) (a : Fin 4) : ℝ :=
  if ((j:ℤ)+1) ∈ B.out then (if a = 3 then 1 else 0)
  else if a = 0 then 1 - B.ξ else if a = 3 then B.ξ * (1 - B.cy (j+1)) else B.ξ * B.cy (j+1) / 2

/-- the fold pair of `x` -/
def fold (x : ℤ) : ℤ := min x (B.M - x)

/-- the numbers in play -/
def Xn : Finset ℤ := (X B.M).filter fun x => B.fold x ∉ B.out ∧ 2 * x ≠ B.M

/-- the outcome of the pair of `x` -/
def at' (ω : B.Ω) (x : ℤ) : Fin 4 := if h : (B.fold x - 1).toNat < B.H then ω ⟨(B.fold x - 1).toNat, h⟩ else 3

/-- is the value `a` of its pair compatible with the element `el` being free? -/
def freeAt (el : Bool × ℤ) (a : Fin 4) : Bool :=
  if el.1 then decide (a ≠ 0) && !(decide (B.M / 2 < el.2) && (decide (a = 1) || decide (a = 2)))
  else decide (a ≠ 0) && !(decide (a = 1) && decide (el.2 = B.M - B.fold el.2))
    && !(decide (a = 2) && decide (el.2 = B.fold el.2))

/-- the element is available -/
def avail (ω : B.Ω) (el : Bool × ℤ) : Prop := el.2 ∈ B.Xn ∧ B.freeAt el (B.at' ω el.2) = true

instance (ω : B.Ω) (el : Bool × ℤ) : Decidable (B.avail ω el) := by unfold avail; infer_instance

/-- the chance of an element -/
noncomputable def pe (el : Bool × ℤ) : ℝ :=
  if el.1 then (if B.M / 2 < el.2 then B.ξ * b B.M B.w B.z (B.M - (B.M - el.2)) else B.ξ)
  else B.ξ * (1 - B.cy (B.fold el.2) / 2)

structure Ok : Prop where
  room : Room B.M B.w B.z
  even : 2 ∣ B.M
  ξ0 : 0 ≤ B.ξ
  ξ1 : B.ξ ≤ 1

variable {B}

theorem fold_range (O : B.Ok) {x : ℤ} (hx : x ∈ B.Xn) : 0 < B.fold x ∧ 2 * B.fold x < B.M := by
  obtain ⟨h1, _, h2⟩ := mem_filter.1 hx
  unfold X at h1
  rw [mem_Ioo] at h1
  have := O.even
  unfold fold
  omega

theorem fold_idx (O : B.Ok) {x : ℤ} (hx : x ∈ B.Xn) :
    (B.fold x - 1).toNat < B.H ∧ (((B.fold x - 1).toNat : ℕ) : ℤ) + 1 = B.fold x := by
  have := fold_range O hx
  have := O.even
  unfold H
  omega

theorem b_nn (O : B.Ok) (l : ℤ) : 0 ≤ b B.M B.w B.z l := by
  unfold b
  refine sum_nonneg fun x _ => ?_
  unfold k
  split
  · have := O.room.z0
    have := O.room.zw
    have : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by omega)
    positivity
  · exact le_rfl

theorem cy_range (O : B.Ok) {y : ℤ} (y0 : 0 < B.M - y) : 0 ≤ B.cy y ∧ B.cy y ≤ 1 := by
  unfold cy
  have h1 := b_le_one (M := B.M) (w := B.w) (z := B.z) O.room y0
  have h2 := b_nn O (B.M - y)
  constructor <;> linarith

/-- the pair's value is a law -/
theorem prob_nn (O : B.Ok) (j : ℕ) (hj : j < B.H) (a : Fin 4) : 0 ≤ B.prob j a := by
  have y0 : 0 < B.M - ((j:ℤ)+1) := by unfold H at hj; omega
  have c := cy_range O y0
  have := O.ξ0
  have := O.ξ1
  unfold prob
  split
  · split <;> norm_num
  split
  · linarith
  split
  · exact mul_nonneg O.ξ0 (by linarith)
  · exact div_nonneg (mul_nonneg O.ξ0 c.1) (by norm_num)

theorem prob_one (j : ℕ) : ∑ a, B.prob j a = 1 := by
  unfold prob
  by_cases o : ((j:ℤ)+1) ∈ B.out
  · simp [o]
  · simp only [o, if_false, Fin.sum_univ_four]
    simp
    ring

/-- an element in play, with a length that is not `M/2` excluded by `out` -/
def Inplay (B : Start) (el : Bool × ℤ) : Prop := el.2 ∈ B.Xn

/-- **the chance of one element** -/
theorem prob_free (O : B.Ok) {el : Bool × ℤ} (he : el.2 ∈ B.Xn) :
    ∑ a, B.prob ((B.fold el.2 - 1).toNat) a * (if B.freeAt el a then (1:ℝ) else 0) = B.pe el := by
  obtain ⟨_, idx⟩ := fold_idx O he
  have no : B.fold el.2 ∉ B.out := (mem_filter.1 he).2.1
  have f := fold_range O he
  have xX := (mem_filter.1 he).1
  unfold X at xX
  rw [mem_Ioo] at xX
  have even := O.even
  have pr : ∀ a, B.prob ((B.fold el.2 - 1).toNat) a
      = if a = 0 then 1 - B.ξ else if a = 3 then B.ξ * (1 - B.cy (B.fold el.2))
        else B.ξ * B.cy (B.fold el.2) / 2 := by
    intro a
    unfold prob
    rw [idx, if_neg no]
  simp only [pr, Fin.sum_univ_four]
  obtain ⟨t, x⟩ := el
  simp only at f xX idx no pr ⊢
  cases t
  · have two : x = B.fold x ∨ x = B.M - B.fold x := by unfold fold; omega
    have ne : B.fold x ≠ B.M - B.fold x := by omega
    have ev : ∀ a : Fin 4, B.freeAt (false, x) a
        = (decide (a ≠ 0) && !(decide (a = 1) && decide (x = B.M - B.fold x))
            && !(decide (a = 2) && decide (x = B.fold x))) := fun a => rfl
    have pv : B.pe (false, x) = B.ξ * (1 - B.cy (B.fold x) / 2) := rfl
    rw [pv]
    simp only [ev]
    have d0 : decide ((0 : Fin 4) ≠ 0) = false := by decide
    have d1 : decide ((1 : Fin 4) ≠ 0) = true := by decide
    have d2 : decide ((2 : Fin 4) ≠ 0) = true := by decide
    have d3 : decide ((3 : Fin 4) ≠ 0) = true := by decide
    have e1 : decide ((0 : Fin 4) = 1) = false := by decide
    have e2 : decide ((0 : Fin 4) = 2) = false := by decide
    have e3 : decide ((1 : Fin 4) = 2) = false := by decide
    have e4 : decide ((2 : Fin 4) = 1) = false := by decide
    have e5 : decide ((3 : Fin 4) = 1) = false := by decide
    have e6 : decide ((3 : Fin 4) = 2) = false := by decide
    have n1 : ¬ (3 : Fin 4) = 0 := by decide
    have n2 : ¬ (1 : Fin 4) = 0 := by decide
    have n3 : ¬ (1 : Fin 4) = 3 := by decide
    have n4 : ¬ (2 : Fin 4) = 0 := by decide
    have n5 : ¬ (2 : Fin 4) = 3 := by decide
    rcases two with h | h
    · have m1 : decide (x = B.M - B.fold x) = false := decide_eq_false (by omega)
      have m2 : decide (x = B.fold x) = true := decide_eq_true h
      simp only [d0, d1, d2, d3, e1, e2, e3, e4, e5, e6, m1, m2, n1, n2, n3, n4, n5, decide_true, Bool.and_false,
        Bool.false_and, Bool.and_true, Bool.true_and, Bool.not_false, Bool.not_true, Bool.false_eq_true, if_false,
        if_true, mul_zero, mul_one, zero_add, add_zero]
      ring
    · have m1 : decide (x = B.M - B.fold x) = true := decide_eq_true h
      have m2 : decide (x = B.fold x) = false := decide_eq_false (by omega)
      simp only [d0, d1, d2, d3, e1, e2, e3, e4, e5, e6, m1, m2, n1, n2, n3, n4, n5, decide_true, Bool.and_false,
        Bool.false_and, Bool.and_true, Bool.true_and, Bool.not_false, Bool.not_true, Bool.false_eq_true, if_false,
        if_true, mul_zero, mul_one, zero_add, add_zero]
      ring
  · unfold freeAt pe
    simp only [if_true]
    by_cases c : B.M / 2 < x
    · have fx : B.fold x = B.M - x := by unfold fold; omega
      simp [c]
      unfold cy
      rw [fx]
      ring_nf
      try exact Or.inl trivial
    · simp [c]
      ring_nf
      try exact Or.inl trivial

/-- **the chance that elements of different fold pairs are all available** -/
theorem all_free (O : B.Ok) (E : Finset (Bool × ℤ)) (hE : ∀ el ∈ E, el.2 ∈ B.Xn)
    (inj : ∀ el ∈ E, ∀ el' ∈ E, B.fold el.2 = B.fold el'.2 → el = el') :
    ex (indep B.prob) B.H (fun ω => if ∀ el ∈ E, B.avail ω el then 1 else 0) = ∏ el ∈ E, B.pe el := by
  set idx : Bool × ℤ → ℕ := fun el => (B.fold el.2 - 1).toNat with hidx
  set g : ℕ → Fin 4 → ℝ := fun i a => ∏ el ∈ E.filter (fun el => idx el = i), if B.freeAt el a then 1 else 0 with hg
  have lt : ∀ el ∈ E, idx el ∈ range B.H := fun el h => mem_range.2 (fold_idx O (hE el h)).1
  have ind : (fun ω : B.Ω => if ∀ el ∈ E, B.avail ω el then (1:ℝ) else 0) = fun ω => ∏ i : Fin B.H, g i (ω i) := by
    funext ω
    have at_eq : ∀ el ∈ E, ∀ i : Fin B.H, idx el = i.1 → B.at' ω el.2 = ω i := by
      intro el h i q
      have q' : (B.fold el.2 - 1).toNat = i.1 := q
      unfold at'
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
  have each : ∀ i : Fin B.H, ∑ a, B.prob i a * g i a = ∏ el ∈ E.filter (fun el => idx el = i.1), B.pe el := by
    intro i
    rcases (E.filter fun el => idx el = i.1).eq_empty_or_nonempty with h | ⟨el, h⟩
    · simp only [hg, h, prod_empty, mul_one]
      exact prob_one _
    · obtain ⟨he, q⟩ := mem_filter.1 h
      have single : E.filter (fun el => idx el = i.1) = {el} := by
        refine eq_singleton_iff_unique_mem.2 ⟨h, fun el' h' => ?_⟩
        obtain ⟨he', q'⟩ := mem_filter.1 h'
        refine inj el' he' el he ?_
        have a := (fold_idx O (hE el' he')).2
        have b' := (fold_idx O (hE el he)).2
        have : (B.fold el'.2 - 1).toNat = (B.fold el.2 - 1).toNat := q'.trans q.symm
        rw [← a, ← b', this]
      simp only [hg, single, prod_singleton]
      rw [show (i:ℕ) = idx el from q.symm]
      exact prob_free O (hE el he)
  simp only [each]
  rw [Fin.prod_univ_eq_prod_range (fun i => ∏ el ∈ E.filter (fun el => idx el = i), B.pe el),
    prod_fiberwise_of_maps_to lt]

end Start

end TwoStars
