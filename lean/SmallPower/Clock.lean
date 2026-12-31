import Mathlib
import SmallPower.PlanBasic

/-!
# The clock: boundaries, the splitting of an amount at a boundary, and the cutting of intervals
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] (st : St W)

/-- the time after the first `n` finest intervals -/
def cum (n : ℕ) : ℝ := ∑ b ∈ range n, st.c b

theorem cum_mono {m : ℕ} (c0 : ∀ b < m, 0 ≤ st.c b) {x y : ℕ} (hxy : x ≤ y) (hy : y ≤ m) :
    cum st x ≤ cum st y :=
  sum_le_sum_of_subset_of_nonneg (range_mono hxy) fun b hb _ => c0 b (by have := mem_range.1 hb; omega)

theorem downclosed_eq_range {s : Finset ℕ} (h : ∀ a b, a ≤ b → b ∈ s → a ∈ s) : s = range s.card := by
  have : s ⊆ range s.card := by
    intro x hx
    rw [mem_range]
    have sub : range (x + 1) ⊆ s := fun a ha => h a x (by have := mem_range.1 ha; omega) hx
    have := card_le_card sub
    rw [card_range] at this
    omega
  exact eq_of_subset_of_card_le this (by rw [card_range])

/-- the number of finest intervals before the interval `a` of level `i` -/
def pre (ℓ i a : ℕ) : ℕ := ((range (st.J ℓ)).filter fun b => anc st.up ℓ i b < a).card

variable {st}

theorem pre_le (ℓ i a : ℕ) : pre st ℓ i a ≤ st.J ℓ :=
  (card_filter_le _ _).trans (by rw [card_range])

theorem filter_lt_eq_range {ℓ : ℕ} (h : Levels st.J st.up ℓ) (i a : ℕ) :
    (range (st.J ℓ)).filter (fun b => anc st.up ℓ i b < a) = range (pre st ℓ i a) := by
  refine downclosed_eq_range fun x y xy hy => ?_
  rw [mem_filter, mem_range] at hy ⊢
  exact ⟨by omega, lt_of_le_of_lt (h.anc_mono ℓ le_rfl i xy) hy.2⟩

theorem mem_pre {ℓ : ℕ} (h : Levels st.J st.up ℓ) (i a b : ℕ) :
    b < pre st ℓ i a ↔ b < st.J ℓ ∧ anc st.up ℓ i b < a := by
  rw [← mem_range, ← filter_lt_eq_range h, mem_filter, mem_range]

theorem start_cum {ℓ : ℕ} (h : Levels st.J st.up ℓ) (i a : ℕ) : Start st ℓ i a = cum st (pre st ℓ i a) := by
  rw [start_eq, filter_lt_eq_range h]; rfl

theorem ov_cum {ℓ : ℕ} (h : Levels st.J st.up ℓ) (c0 : ∀ b < st.J ℓ, 0 ≤ st.c b) (i a n : ℕ)
    (hn : n ≤ st.J ℓ) :
    ov st ℓ i a (cum st n) = ∑ b ∈ (range n).filter (fun b => anc st.up ℓ i b = a), st.c b := by
  have mn : ∀ x y, x ≤ st.J ℓ → y ≤ st.J ℓ → min (cum st x) (cum st y) = cum st (min x y) := by
    intro x y hx hy
    rcases le_total x y with c | c
    · rw [min_eq_left c, min_eq_left (cum_mono st c0 c hy)]
    · rw [min_eq_right c, min_eq_right (cum_mono st c0 c hx)]
  have pmono : pre st ℓ i a ≤ pre st ℓ i (a + 1) :=
    card_le_card (fun b hb => by
      rw [mem_filter] at hb ⊢; exact ⟨hb.1, by omega⟩)
  unfold ov
  rw [start_cum h, start_cum h, mn _ _ hn (pre_le _ _ _), mn _ _ hn (pre_le _ _ _)]
  unfold cum
  rw [← sum_Ico_eq_sub _ (min_le_min_left n pmono)]
  refine sum_congr ?_ fun _ _ => rfl
  ext b
  rw [mem_Ico, mem_filter, mem_range]
  have h1 := mem_pre h i a b
  have h2 := mem_pre h i (a + 1) b
  constructor
  · rintro ⟨x, y⟩
    have bn : b < n := lt_of_lt_of_le y (min_le_left _ _)
    have q := h2.1 (lt_of_lt_of_le y (min_le_right _ _))
    have nq : ¬ anc st.up ℓ i b < a := fun c => by
      have := h1.2 ⟨q.1, c⟩
      rw [min_le_iff] at x; omega
    exact ⟨bn, by omega⟩
  · rintro ⟨bn, e⟩
    have bJ : b < st.J ℓ := by omega
    have q2 := h2.2 ⟨bJ, by omega⟩
    have q1 : ¬ b < pre st ℓ i a := fun c => by have := (h1.1 c).2; omega
    exact ⟨(min_le_right _ _).trans (by omega), lt_min bn q2⟩

/-- **Splitting at a boundary.** `a` is a boundary of level `k + 1` inside the interval `I` of level `k`.  Between
the beginning of `I` and the boundary: the finer levels give whole amounts, the coarser ones their density. -/
theorem split_at {ℓ : ℕ} (h : Levels st.J st.up ℓ) (c0 : ∀ b < st.J ℓ, 0 < st.c b) (z : ℕ → ℕ → ℝ)
    (k : ℕ) (hk : k < ℓ) (I a : ℕ) (hI1 : ∀ a' < a, st.up (k + 1) a' ≤ I)
    (hI2 : ∀ a' < st.J (k + 1), a ≤ a' → I ≤ st.up (k + 1) a') :
    let s := Start st ℓ k I
    let t := Start st ℓ (k + 1) a
    s ≤ t ∧
    ∑ j ∈ range (ℓ + 1), ∑ a' ∈ range (st.J j), z j a' * (ov st ℓ j a' t - ov st ℓ j a' s) / Len st ℓ j a'
      = (∑ j ∈ Ico (k + 1) (ℓ + 1),
          ∑ a' ∈ (range (st.J j)).filter (fun a' => anc st.up j k a' = I ∧ anc st.up j (k + 1) a' < a), z j a')
        + (∑ j ∈ range (k + 1), z j (anc st.up k j I) / Len st ℓ j (anc st.up k j I)) * (t - s) := by
  intro s t
  have c0' : ∀ b < st.J ℓ, 0 ≤ st.c b := fun b hb => (c0 b hb).le
  have up1 : ∀ b, anc st.up (k + 1) k b = st.up (k + 1) b := fun b => by
    rw [anc_succ st.up k k b le_rfl, anc_self]
  -- the finest intervals between
  set B := (range (st.J ℓ)).filter (fun b => anc st.up ℓ k b = I ∧ anc st.up ℓ (k + 1) b < a) with hB
  have two : ∀ b, anc st.up ℓ k b = st.up (k + 1) (anc st.up ℓ (k + 1) b) := fun b => by
    rw [← up1, h.anc_anc ℓ le_rfl k (k + 1) (by omega) (by omega)]
  have m12 : pre st ℓ k I ≤ pre st ℓ (k + 1) a := by
    refine card_le_card fun b hb => ?_
    rw [mem_filter] at hb ⊢
    refine ⟨hb.1, ?_⟩
    by_contra c
    have := hI2 _ (h.anc_lt ℓ le_rfl (k + 1) (by omega) b (mem_range.1 hb.1)) (not_lt.1 c)
    rw [← two] at this
    exact absurd hb.2 (not_lt.2 this)
  have BI : B = Ico (pre st ℓ k I) (pre st ℓ (k + 1) a) := by
    ext b
    rw [hB, mem_filter, mem_range, mem_Ico]
    constructor
    · rintro ⟨bJ, e1, e2⟩
      refine ⟨not_lt.1 fun c => ?_, (mem_pre h _ _ _).2 ⟨bJ, e2⟩⟩
      have := ((mem_pre h _ _ _).1 c).2
      omega
    · rintro ⟨x, y⟩
      have q := (mem_pre h _ _ _).1 y
      have n1 : ¬ anc st.up ℓ k b < I := fun c => by
        have := (mem_pre h _ _ _).2 ⟨q.1, c⟩
        omega
      have : anc st.up ℓ k b ≤ I := by rw [two]; exact hI1 _ q.2
      exact ⟨q.1, by omega, q.2⟩
  have ts : t - s = ∑ b ∈ B, st.c b := by
    simp only [s, t]
    rw [start_cum h, start_cum h, BI, cum, cum, sum_Ico_eq_sub _ m12]
  have sB : s ≤ t := by
    have : 0 ≤ ∑ b ∈ B, st.c b := sum_nonneg fun b hb => c0' b (mem_range.1 (mem_filter.1 hb).1)
    linarith [ts]
  refine ⟨sB, ?_⟩
  -- every stretch meets the piece in the finest intervals of `B` below it
  have ovd : ∀ j a', ov st ℓ j a' t - ov st ℓ j a' s
      = ∑ b ∈ B.filter (fun b => anc st.up ℓ j b = a'), st.c b := by
    intro j a'
    simp only [s, t]
    rw [start_cum h, start_cum h, ov_cum h c0' _ _ _ (pre_le _ _ _), ov_cum h c0' _ _ _ (pre_le _ _ _), BI,
      sum_filter, sum_filter, sum_filter, sum_Ico_eq_sub _ m12]
  have inner : ∀ j ≤ ℓ, ∑ a' ∈ range (st.J j), z j a' * (ov st ℓ j a' t - ov st ℓ j a' s) / Len st ℓ j a'
      = ∑ b ∈ B, st.c b * (z j (anc st.up ℓ j b) / Len st ℓ j (anc st.up ℓ j b)) := by
    intro j hj
    rw [← sum_fiberwise_of_maps_to (g := anc st.up ℓ j) (t := range (st.J j)) (s := B)
      (fun b hb => mem_range.2 (h.anc_lt ℓ le_rfl j hj b (mem_range.1 (mem_filter.1 hb).1)))]
    refine sum_congr rfl fun a' _ => ?_
    have : ∀ b ∈ B.filter (fun b => anc st.up ℓ j b = a'),
        st.c b * (z j (anc st.up ℓ j b) / Len st ℓ j (anc st.up ℓ j b))
          = st.c b * (z j a' / Len st ℓ j a') := fun b hb => by rw [(mem_filter.1 hb).2]
    rw [sum_congr rfl this, ← sum_mul, ovd]
    ring
  rw [sum_congr rfl fun j hj => inner j (by have := mem_range.1 hj; omega),
    ← sum_range_add_sum_Ico _ (show k + 1 ≤ ℓ + 1 by omega), add_comm]
  congr 1
  · refine sum_congr rfl fun j hj => ?_
    have hj' := mem_Ico.1 hj
    have jl : j ≤ ℓ := by omega
    set T := (range (st.J j)).filter (fun a' => anc st.up j k a' = I ∧ anc st.up j (k + 1) a' < a) with hT
    have a1 : ∀ b, anc st.up j k (anc st.up ℓ j b) = anc st.up ℓ k b := fun b =>
      h.anc_anc ℓ le_rfl k j (by omega) jl b
    have a2 : ∀ b, anc st.up j (k + 1) (anc st.up ℓ j b) = anc st.up ℓ (k + 1) b := fun b =>
      h.anc_anc ℓ le_rfl (k + 1) j (by omega) jl b
    rw [← sum_fiberwise_of_maps_to (g := anc st.up ℓ j) (t := T) (s := B)]
    · refine sum_congr rfl fun a' ha' => ?_
      have ha'' := mem_filter.1 ha'
      have fib : B.filter (fun b => anc st.up ℓ j b = a')
          = (range (st.J ℓ)).filter (fun b => anc st.up ℓ j b = a') := by
        ext b
        simp only [hB, mem_filter]
        constructor
        · rintro ⟨⟨x, _⟩, e⟩; exact ⟨x, e⟩
        · rintro ⟨x, e⟩
          refine ⟨⟨x, ?_, ?_⟩, e⟩
          · rw [← a1, e]; exact ha''.2.1
          · rw [← a2, e]; exact ha''.2.2
      have : ∀ b ∈ B.filter (fun b => anc st.up ℓ j b = a'),
          st.c b * (z j (anc st.up ℓ j b) / Len st ℓ j (anc st.up ℓ j b))
            = st.c b * (z j a' / Len st ℓ j a') := fun b hb => by rw [(mem_filter.1 hb).2]
      rw [sum_congr rfl this, ← sum_mul, fib]
      have pos : 0 < Len st ℓ j a' := by
        obtain ⟨b, hb, e⟩ := h.anc_surj ℓ le_rfl j jl a' (mem_range.1 ha''.1)
        exact sum_pos (fun x hx => c0 x (mem_range.1 (mem_filter.1 hx).1))
          ⟨b, mem_filter.2 ⟨mem_range.2 hb, e⟩⟩
      change Len st ℓ j a' * _ = _
      field_simp
    · intro b hb
      have hb' := mem_filter.1 hb
      rw [hT, mem_filter, mem_range, a1, a2]
      exact ⟨h.anc_lt ℓ le_rfl j jl b (mem_range.1 hb'.1), hb'.2⟩
  · rw [ts, sum_mul]
    have : ∀ j ∈ range (k + 1), ∑ b ∈ B, st.c b * (z j (anc st.up ℓ j b) / Len st ℓ j (anc st.up ℓ j b))
        = z j (anc st.up k j I) / Len st ℓ j (anc st.up k j I) * ∑ b ∈ B, st.c b := by
      intro j hj
      have hj' := mem_range.1 hj
      rw [mul_sum]
      refine sum_congr rfl fun b hb => ?_
      have : anc st.up ℓ j b = anc st.up k j I := by
        rw [← (mem_filter.1 hb).2.1, h.anc_anc ℓ le_rfl j k (by omega) (by omega)]
      rw [this, mul_comm]
    exact sum_congr rfl this

/-! ## Cutting every finest interval into equal parts -/

section refine

variable (st) (ℓ : ℕ) (τ : ℝ)

/-- the number of new intervals before the old interval `b` -/
noncomputable def before (b : ℕ) : ℕ := ∑ b' ∈ range b, cnt st τ b'

theorem cnt_pos (b : ℕ) : 0 < cnt st τ b := by unfold cnt; omega

theorem before_succ (b : ℕ) : before st τ (b + 1) = before st τ b + cnt st τ b := sum_range_succ _ _

theorem before_strict : StrictMono (before st τ) :=
  strictMono_nat_of_lt_succ fun b => by rw [before_succ]; have := cnt_pos st τ b; omega

theorem refine_J : (refine_ st ℓ τ).J = Function.update st.J (ℓ + 1) (before st τ (st.J ℓ)) := rfl

theorem refine_J_top : (refine_ st ℓ τ).J (ℓ + 1) = before st τ (st.J ℓ) := by
  rw [refine_J, Function.update_self]

theorem refine_J_old (i : ℕ) (h : i ≤ ℓ) : (refine_ st ℓ τ).J i = st.J i := by
  rw [refine_J, Function.update_of_ne (by omega)]

theorem refine_up_top (j : ℕ) : (refine_ st ℓ τ).up (ℓ + 1) j
    = ((range (st.J ℓ)).filter fun b => before st τ (b + 1) ≤ j).card := by
  change Function.update st.up (ℓ + 1) _ (ℓ + 1) j = _
  rw [Function.update_self]
  rfl

theorem refine_up_old (i : ℕ) (h : i ≤ ℓ) : (refine_ st ℓ τ).up i = st.up i := by
  change Function.update st.up (ℓ + 1) _ i = _
  rw [Function.update_of_ne (by omega)]

theorem refine_c (j : ℕ) : (refine_ st ℓ τ).c j
    = st.c ((refine_ st ℓ τ).up (ℓ + 1) j) / cnt st τ ((refine_ st ℓ τ).up (ℓ + 1) j) := by
  change _ / _ = _
  rw [refine_up_top]
  rfl

/-- which old interval a new one lies in -/
theorem up_eq_iff (j b : ℕ) (hb : b < st.J ℓ) (hj : j < before st τ (st.J ℓ)) :
    (refine_ st ℓ τ).up (ℓ + 1) j = b ↔ before st τ b ≤ j ∧ j < before st τ (b + 1) := by
  have key : ∀ b < st.J ℓ, before st τ b ≤ j → j < before st τ (b + 1) →
      (refine_ st ℓ τ).up (ℓ + 1) j = b := by
    intro b hb x y
    rw [refine_up_top]
    have : (range (st.J ℓ)).filter (fun b' => before st τ (b' + 1) ≤ j) = range b := by
      ext b'
      rw [mem_filter, mem_range, mem_range]
      constructor
      · rintro ⟨_, h⟩
        by_contra c
        have := (before_strict st τ).monotone (show b + 1 ≤ b' + 1 by omega)
        omega
      · intro h
        exact ⟨by omega, le_trans ((before_strict st τ).monotone (show b' + 1 ≤ b by omega)) x⟩
    rw [this, card_range]
  constructor
  · intro e
    have ex : ∀ n, j < before st τ n → ∃ b < n, before st τ b ≤ j ∧ j < before st τ (b + 1) := by
      intro n
      induction n with
      | zero => simp [before]
      | succ n ih =>
        intro h
        rcases Nat.lt_or_ge j (before st τ n) with c | c
        · obtain ⟨b, hb, q⟩ := ih c
          exact ⟨b, by omega, q⟩
        · exact ⟨n, by omega, c, h⟩
    obtain ⟨b', hb', x, y⟩ := ex _ hj
    have := key b' hb' x y
    rw [e] at this
    exact this ▸ ⟨x, y⟩
  · rintro ⟨x, y⟩
    exact key b hb x y

theorem refine_up_lt (j : ℕ) (hj : j < before st τ (st.J ℓ)) : (refine_ st ℓ τ).up (ℓ + 1) j < st.J ℓ := by
  rw [refine_up_top]
  have le := card_filter_le (range (st.J ℓ)) (fun b => before st τ (b + 1) ≤ j)
  rw [card_range] at le
  refine lt_of_le_of_ne le fun e => ?_
  have all : (range (st.J ℓ)).filter (fun b => before st τ (b + 1) ≤ j) = range (st.J ℓ) :=
    eq_of_subset_of_card_le (filter_subset _ _) (by rw [e, card_range])
  rcases Nat.eq_zero_or_pos (st.J ℓ) with c | c
  · rw [c] at hj; simp [before] at hj
  · have : st.J ℓ - 1 ∈ range (st.J ℓ) := mem_range.2 (by omega)
    rw [← all, mem_filter, Nat.sub_add_cancel c] at this
    omega

theorem refine_fib (b : ℕ) (hb : b < st.J ℓ) :
    (range (before st τ (st.J ℓ))).filter (fun j => (refine_ st ℓ τ).up (ℓ + 1) j = b)
      = Ico (before st τ b) (before st τ (b + 1)) := by
  ext j
  rw [mem_filter, mem_range, mem_Ico]
  constructor
  · rintro ⟨hj, e⟩
    exact (up_eq_iff st ℓ τ j b hb hj).1 e
  · rintro ⟨x, y⟩
    have hj : j < before st τ (st.J ℓ) := lt_of_lt_of_le y ((before_strict st τ).monotone hb)
    exact ⟨hj, (up_eq_iff st ℓ τ j b hb hj).2 ⟨x, y⟩⟩

theorem refine_levels (h : Levels st.J st.up ℓ) : Levels (refine_ st ℓ τ).J (refine_ st ℓ τ).up (ℓ + 1) := by
  refine ⟨by rw [refine_J_old st ℓ τ 0 (by omega)]; exact h.one, ?_, ?_, ?_⟩
  · intro i hi b hb
    rcases Nat.lt_or_ge i ℓ with c | c
    · rw [refine_J_old st ℓ τ _ (by omega)] at hb ⊢
      rw [refine_up_old st ℓ τ _ (by omega)]
      exact h.maps i c b hb
    · obtain rfl : i = ℓ := by omega
      rw [refine_J_top] at hb
      rw [refine_J_old st _ τ _ le_rfl]
      exact refine_up_lt st _ τ b hb
  · intro i hi a ha
    rcases Nat.lt_or_ge i ℓ with c | c
    · rw [refine_J_old st ℓ τ _ (by omega)] at ha
      rw [refine_J_old st ℓ τ _ (by omega), refine_up_old st ℓ τ _ (by omega)]
      exact h.surj i c a ha
    · obtain rfl : i = ℓ := by omega
      rw [refine_J_old st _ τ _ le_rfl] at ha
      have m : before st τ a ∈ Ico (before st τ a) (before st τ (a + 1)) :=
        mem_Ico.2 ⟨le_rfl, before_strict st τ (by omega)⟩
      rw [← refine_fib st _ τ a ha, mem_filter, mem_range] at m
      exact ⟨_, by rw [refine_J_top]; exact m.1, m.2⟩
  · intro i hi
    rcases Nat.lt_or_ge i ℓ with c | c
    · rw [refine_up_old st ℓ τ _ (by omega)]; exact h.mono i c
    · obtain rfl : i = ℓ := by omega
      intro x y xy
      rw [refine_up_top, refine_up_top]
      refine card_le_card fun b hb => ?_
      rw [mem_filter] at hb ⊢
      exact ⟨hb.1, hb.2.trans xy⟩

theorem refine_anc (i b : ℕ) (hi : i ≤ ℓ) :
    anc (refine_ st ℓ τ).up (ℓ + 1) i b = anc st.up ℓ i ((refine_ st ℓ τ).up (ℓ + 1) b) := by
  rw [anc_succ _ _ _ _ hi]
  have : ∀ k ≤ ℓ, ∀ x, anc (refine_ st ℓ τ).up k i x = anc st.up k i x := by
    intro k
    induction k with
    | zero => intro _ x; rfl
    | succ k ih =>
      intro hk x
      rw [anc, anc]
      split
      · rfl
      · rw [refine_up_old st ℓ τ _ hk, ih (by omega)]
  exact this ℓ le_rfl _

theorem refine_len (h : Levels st.J st.up ℓ) (i a : ℕ) (hi : i ≤ ℓ) :
    Len (refine_ st ℓ τ) (ℓ + 1) i a = Len st ℓ i a := by
  unfold Len
  rw [refine_J_top]
  have maps : ∀ j ∈ (range (before st τ (st.J ℓ))).filter
        (fun b => anc (refine_ st ℓ τ).up (ℓ + 1) i b = a),
      (refine_ st ℓ τ).up (ℓ + 1) j ∈ (range (st.J ℓ)).filter (fun b => anc st.up ℓ i b = a) := by
    intro j hj
    rw [mem_filter, mem_range, refine_anc st ℓ τ i _ hi] at hj
    exact mem_filter.2 ⟨mem_range.2 (refine_up_lt st ℓ τ j hj.1), hj.2⟩
  rw [← sum_fiberwise_of_maps_to maps]
  refine sum_congr rfl fun b hb => ?_
  rw [mem_filter, mem_range] at hb
  have fib : ((range (before st τ (st.J ℓ))).filter
        (fun b => anc (refine_ st ℓ τ).up (ℓ + 1) i b = a)).filter (fun j => (refine_ st ℓ τ).up (ℓ + 1) j = b)
      = Ico (before st τ b) (before st τ (b + 1)) := by
    rw [← refine_fib st ℓ τ b hb.1, filter_filter]
    refine filter_congr fun j _ => ?_
    rw [refine_anc st ℓ τ i _ hi]
    constructor
    · exact fun x => x.2
    · exact fun x => ⟨by rw [x]; exact hb.2, x⟩
  rw [fib]
  have : ∀ j ∈ Ico (before st τ b) (before st τ (b + 1)), (refine_ st ℓ τ).c j = st.c b / cnt st τ b := by
    intro j hj
    rw [← refine_fib st ℓ τ b hb.1, mem_filter] at hj
    rw [refine_c, hj.2]
  rw [sum_congr rfl this, sum_const, Nat.card_Ico, before_succ, Nat.add_sub_cancel_left, nsmul_eq_mul]
  have := cnt_pos st τ b
  field_simp

theorem refine_c_pos (c0 : ∀ b < st.J ℓ, 0 < st.c b) :
    ∀ j < (refine_ st ℓ τ).J (ℓ + 1), 0 < (refine_ st ℓ τ).c j := by
  intro j hj
  rw [refine_J_top] at hj
  rw [refine_c]
  exact div_pos (c0 _ (refine_up_lt st ℓ τ j hj)) (by exact_mod_cast cnt_pos st τ _)

/-- an interval at least `3τ/4` long is cut into parts between `3τ/4` and `2τ` -/
theorem part_len (τ0 : 0 < τ) (b : ℕ) (hb : 3 / 4 * τ ≤ st.c b) :
    3 / 4 * τ ≤ st.c b / cnt st τ b ∧ st.c b / cnt st τ b ≤ 2 * τ := by
  have cp : (0:ℝ) < cnt st τ b := by exact_mod_cast cnt_pos st τ b
  have x0 : 0 ≤ st.c b / τ := div_nonneg (by linarith) τ0.le
  have fl := Nat.floor_le x0
  have lt := Nat.lt_floor_add_one (st.c b / τ)
  rw [le_div_iff₀ cp, div_le_iff₀ cp]
  unfold cnt
  rcases Nat.eq_zero_or_pos ⌊st.c b / τ⌋₊ with c | c
  · rw [c] at lt ⊢
    simp only [Nat.cast_zero, zero_add] at lt
    rw [div_lt_one τ0] at lt
    simp only [zero_le, max_eq_left, Nat.cast_one, mul_one]
    exact ⟨hb, by linarith⟩
  · rw [max_eq_right (by omega : 1 ≤ ⌊st.c b / τ⌋₊)]
    have c1 : (1:ℝ) ≤ ⌊st.c b / τ⌋₊ := by exact_mod_cast c
    rw [le_div_iff₀ τ0] at fl
    rw [div_lt_iff₀ τ0] at lt
    constructor
    · nlinarith
    · nlinarith

end refine

end SmallPower.Plan
