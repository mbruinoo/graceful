import Mathlib
import SmallPower.Induction

/-!
# The drafts of one family: they can be chosen well, and what has been drafted before a moment is as expected
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-! ## Chances -/

/-- the parents of family `i` have usable shares -/
structure ParOK (X : Data W) (P : Par) (st : St W) (i : ℕ) : Prop where
  one : st.J 0 = 1
  JA : ∀ j < i, st.J j ≤ P.A
  ok : ∀ w ∈ X.F i, ∀ v, X.p w = some v → 0 ≤ st.th v ∧ st.th v ≤ 1 ∧ grp X st v < st.J (X.fam v)
    ∧ st.J (X.fam v) ≤ P.A ∧ (grp X st v = 0 → st.th v = 1)

theorem beta_nonneg (st : St W) (v : W) (a : ℕ) (t0 : 0 ≤ st.th v) (t1 : st.th v ≤ 1) : 0 ≤ beta X st v a := by
  unfold beta
  split
  · split <;> norm_num
  · refine add_nonneg ?_ ?_ <;> split <;> linarith

theorem beta_zero (st : St W) (v : W) (a : ℕ) (g : grp X st v < st.J (X.fam v)) (ha : st.J (X.fam v) ≤ a) :
    beta X st v a = 0 := by
  unfold beta
  split
  · rw [if_neg (by omega)]
  · rw [if_neg (show a ≠ grp X st v by omega), if_neg (show a + 1 ≠ grp X st v by omega), add_zero]

theorem sum_beta (st : St W) (v : W) (n : ℕ) (g : grp X st v < st.J (X.fam v)) (hn : st.J (X.fam v) ≤ n)
    (g0 : grp X st v = 0 → st.th v = 1) : ∑ a ∈ range n, beta X st v a = 1 := by
  unfold beta
  by_cases e : extra X st v
  · simp only [if_pos e]
    have : ∀ a, (a + 1 = st.J (X.fam v)) = (a = st.J (X.fam v) - 1) := fun a => propext (by omega)
    simp only [this, sum_ite_eq', mem_range]
    rw [if_pos (by omega)]
  · simp only [if_neg e, sum_add_distrib, sum_ite_eq', mem_range]
    rw [if_pos (by omega)]
    rcases Nat.eq_zero_or_pos (grp X st v) with c | c
    · rw [sum_eq_zero (fun a _ => if_neg (by omega)), add_zero, g0 c]
    · have : ∀ a, (a + 1 = grp X st v) = (a = grp X st v - 1) := fun a => propext (by omega)
      simp only [this, sum_ite_eq', mem_range]
      rw [if_pos (by omega)]
      ring

theorem betaP_some (st : St W) {w v : W} (e : X.p w = some v) (a : ℕ) : betaP X st w a = beta X st v a := by
  unfold betaP; rw [e]

theorem betaP_none (st : St W) {w : W} (e : X.p w = none) (a : ℕ) : betaP X st w a = if a = 0 then 1 else 0 := by
  unfold betaP; rw [e]

theorem cls_some {w v : W} (e : X.p w = some v) : X.cls w = X.fam v := by unfold Data.cls; rw [e]

theorem cls_none {w : W} (e : X.p w = none) : X.cls w = 0 := by unfold Data.cls; rw [e]

theorem betaP_nonneg {st : St W} {i : ℕ} (H : ParOK X P st i) {w : W} (hw : w ∈ X.F i) (a : ℕ) :
    0 ≤ betaP X st w a := by
  cases e : X.p w with
  | none => rw [betaP_none st e]; split <;> norm_num
  | some v =>
    obtain ⟨a0, a1, _⟩ := H.ok w hw v e
    rw [betaP_some st e]; exact beta_nonneg st v a a0 a1

theorem sum_betaP {st : St W} {i : ℕ} (H : ParOK X P st i) {w : W} (hw : w ∈ X.F i) (n : ℕ)
    (hn : st.J (X.cls w) ≤ n) : ∑ a ∈ range n, betaP X st w a = 1 := by
  cases e : X.p w with
  | none =>
    simp only [betaP_none st e, sum_ite_eq', mem_range]
    rw [cls_none e, H.one] at hn
    rw [if_pos (by omega)]
  | some v =>
    obtain ⟨_, _, g, _, g0⟩ := H.ok w hw v e
    simp only [betaP_some st e]
    exact sum_beta st v n g (by rwa [cls_some e] at hn) g0

theorem kid_nonneg {st : St W} {i : ℕ} (H : ParOK X P st i) {w : W} (hw : w ∈ X.F i) (σ : Bool) (a : ℕ) :
    0 ≤ kid X st w σ a := by
  unfold kid
  cases e : X.p w with
  | none => dsimp only; split <;> norm_num
  | some v =>
    obtain ⟨a0, a1, _⟩ := H.ok w hw v e
    have b := beta_nonneg (X := X) st v a a0 a1
    dsimp only
    split
    · linarith
    · split
      · exact b
      · exact le_rfl

theorem sum_kid_sig {st : St W} {i : ℕ} (H : ParOK X P st i) {w : W} (hw : w ∈ X.F i) (a : ℕ) :
    ∑ σ : Bool, kid X st w σ a = betaP X st w a := by
  rw [Fintype.sum_bool]
  unfold kid betaP
  cases e : X.p w with
  | none => dsimp only; split <;> norm_num
  | some v =>
    dsimp only
    split
    · ring
    · cases st.sig v <;> simp

/-- a chance is positive only inside the stretches there are -/
theorem kid_lt {st : St W} {i : ℕ} (H : ParOK X P st i) {w : W} (hw : w ∈ X.F i) (σ : Bool) (a : ℕ)
    (pos : 0 < kid X st w σ a) : a < st.J (X.cls w) := by
  by_contra c
  have z : betaP X st w a = 0 := by
    cases e : X.p w with
    | none =>
      rw [cls_none e, H.one] at c
      rw [betaP_none st e, if_neg (by omega)]
    | some v =>
      obtain ⟨_, _, g, _⟩ := H.ok w hw v e
      rw [betaP_some st e]
      exact beta_zero st v a g (by rw [cls_some e] at c; omega)
  rw [← sum_kid_sig H hw, Fintype.sum_bool] at z
  have a1 := kid_nonneg H hw true a
  have a2 := kid_nonneg H hw false a
  cases σ <;> linarith

theorem J_le_A {st : St W} {i : ℕ} (H : ParOK X P st i) {w : W} (hw : w ∈ X.F i) (A1 : 1 ≤ P.A) :
    st.J (X.cls w) ≤ P.A := by
  cases e : X.p w with
  | none => rw [cls_none e, H.one]; exact A1
  | some v => rw [cls_some e]; exact (H.ok w hw v e).2.2.2.1

/-! ## Good drafts exist -/

theorem chi_le (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {w : W} (hw : w ∈ X.F i)
    (c : Coord (X.d i)) : |chi X P.S P.L (X.d i) w c| ≤ 1 := by
  have L0 := Lpos H
  have S0 : (0:ℝ) < P.S := by linarith [H.S1]
  obtain ⟨a0, a1, a2, a3⟩ := H.sS w
  have frac : ∀ x y : ℝ, 0 ≤ x → x ≤ y → 0 < y → |x / y| ≤ 1 := fun x y x0 xy y0 => by
    rw [abs_of_nonneg (div_nonneg x0 y0.le), div_le_one y0]; exact xy
  rcases c with k | ⟨k, l⟩ | k
  · simp only [chi]
    rw [abs_div, abs_of_nonneg (Real.sqrt_nonneg _), div_le_one (Real.sqrt_pos.2 L0)]
    exact abs_u H i1 im k.2 hw
  · simp only [chi]
    rw [abs_div, abs_of_pos L0, div_le_one L0, abs_mul]
    have := mul_le_mul (abs_u H i1 im k.2 hw) (abs_u H i1 im l.2 hw) (abs_nonneg _) (Real.sqrt_nonneg _)
    rwa [Real.mul_self_sqrt L0.le] at this
  · simp only [chi]
    fin_cases k
    · exact frac _ _ (Nat.cast_nonneg _) a0 S0
    · exact frac _ _ (Nat.cast_nonneg _) a1 S0
    · exact frac _ _ (Nat.cast_nonneg _) a2 S0
    · exact frac _ _ (Nat.cast_nonneg _) (by exact_mod_cast a3) two_pos

theorem exists_good (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) {st : St W} (K : ParOK X P st i) :
    ∃ ch : W → Opt, Good X st P.S P.L P.N P.A i ch := by
  have A1 : 1 ≤ P.A := le_trans H.n0 H.An
  have N0 := H.N0
  have Nr : (0:ℝ) < P.N := by exact_mod_cast N0
  set I := {w // w ∈ X.F i}
  set m := Nat.clog 2 (P.A * P.N) with hm
  have pow : P.A * P.N ≤ 2 ^ m := Nat.le_pow_clog one_lt_two _
  have cellA : ∀ o : Opts P.A P.N, cellNo P.N o.val < P.A * P.N := by
    intro o
    have h1 := o.2.1.2
    have h2 := o.2.2.2
    unfold cellNo Opts.val
    dsimp only
    calc o.2.1.val * P.N + o.2.2.val < (o.2.1.val + 1) * P.N := by rw [add_mul, one_mul]; omega
      _ ≤ P.A * P.N := Nat.mul_le_mul_right _ h1
  have cls : ∀ w : I, X.cls w.1 < i := fun w => by
    have := X.cls_lt w.1
    rwa [(mem_filter.1 w.2).2] at this
  set cell : (Σ _ : I, Opts P.A P.N) → ℕ := fun x => cellNo P.N x.2.val with hcell
  set A : Row i (X.d i) → (Σ _ : I, Opts P.A P.N) → ℝ :=
    fun rr x => rowVal X st P.S P.L i x.1.1 x.2.val rr with hA
  set p : (Σ _ : I, Opts P.A P.N) → ℝ := fun x => kid X st x.1.1 x.2.1 x.2.2.1 / P.N with hp
  have bsum : ∀ x, ∑ rr, |A rr x| ≤ ((X.d i + X.d i * X.d i + 4 : ℕ) : ℝ) := by
    classical
    intro x
    set w := x.1.1
    set o := x.2.val
    let row : Coord (X.d i) → Row i (X.d i) := fun c => (⟨X.cls w, cls x.1⟩, o.1, o.1 == psig X st w, c)
    have le : ∀ rr, |A rr x| ≤ if rr ∈ univ.image row then 1 else 0 := by
      intro rr
      change |rowVal X st P.S P.L i w o rr| ≤ _
      unfold rowVal
      split
      · next c =>
        have : rr ∈ univ.image row := by
          refine mem_image.2 ⟨rr.2.2.2, mem_univ _, ?_⟩
          obtain ⟨a, b, c', d⟩ := rr
          simp only [row]
          dsimp only at c
          exact Prod.ext (Fin.ext c.1) (Prod.ext c.2.1 (Prod.ext c.2.2 rfl))
        rw [if_pos this]
        exact chi_le H i1 im x.1.2 _
      · rw [abs_zero]; split <;> norm_num
    refine (sum_le_sum fun rr _ => le rr).trans ?_
    rw [sum_ite_mem, univ_inter, sum_const, nsmul_eq_mul, mul_one]
    refine Nat.cast_le.2 (card_image_le.trans (le_of_eq ?_))
    simp [Coord, add_assoc]
  have p0 : ∀ x, 0 ≤ p x := fun x => div_nonneg (kid_nonneg K x.1.2 _ _) Nr.le
  have p1 : ∀ a : I, ∑ o : Opts P.A P.N, p ⟨a, o⟩ = 1 := by
    intro a
    simp only [hp]
    rw [Fintype.sum_prod_type]
    simp only [Fintype.sum_prod_type, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
    have : ∀ σ : Bool, ∀ x : Fin P.A, (P.N:ℝ) * (kid X st a.1 σ x / P.N) = kid X st a.1 σ x := fun _ _ => by
      field_simp
    simp only [this]
    rw [sum_comm]
    simp only [sum_kid_sig K a.2]
    rw [Fin.sum_univ_eq_sum_range (fun x => betaP X st a.1 x) P.A]
    exact sum_betaP K a.2 P.A (J_le_A K a.2 A1)
  obtain ⟨c, cpos, cerr⟩ := prefix_choice (α := I) (β := fun _ => Opts P.A P.N) m cell
    (fun x => lt_of_lt_of_le (cellA x.2) pow) A _ (Nat.cast_nonneg _) bsum p p0 p1
  refine ⟨fun w => if hw : w ∈ X.F i then (c ⟨w, hw⟩).val else (false, 0, 0), ?_, ?_, ?_, ?_⟩
  · intro w hw
    dsimp only; rw [dif_pos hw]; exact (c ⟨w, hw⟩).2.1.2
  · intro w hw
    dsimp only; rw [dif_pos hw]; exact (c ⟨w, hw⟩).2.2.2
  · intro w hw
    dsimp only; rw [dif_pos hw]
    have := cpos ⟨w, hw⟩
    simp only [hp] at this
    exact (div_pos_iff_of_pos_right Nr).1 this
  · intro rr t
    -- beyond the last cell nothing changes
    set t' := min t (2 ^ m) with ht'
    have cut : ∀ o : Opts P.A P.N, (cellNo P.N o.val < t) = (cellNo P.N o.val < t') := by
      intro o
      have := lt_of_lt_of_le (cellA o) pow
      exact propext (by omega)
    have e1 : (∑ w ∈ X.F i, if cellNo P.N (if hw : w ∈ X.F i then (c ⟨w, hw⟩).val else (false, 0, 0)) < t then
          rowVal X st P.S P.L i w (if hw : w ∈ X.F i then (c ⟨w, hw⟩).val else (false, 0, 0)) rr else 0)
        = ∑ a : I, if cell ⟨a, c a⟩ < t' then A rr ⟨a, c a⟩ else 0 := by
      rw [← sum_coe_sort (X.F i)]
      refine sum_congr rfl fun a _ => ?_
      rw [dif_pos a.2]
      simp only [hcell, hA, Subtype.coe_eta, cut]
    have e2 : (∑ w ∈ X.F i, ∑ o : Opts P.A P.N,
          (if cellNo P.N o.val < t then rowVal X st P.S P.L i w o.val rr else 0) * (kid X st w o.1 o.2.1 / P.N))
        = ∑ x, (if cell x < t' then A rr x else 0) * p x := by
      rw [← sum_coe_sort (X.F i), Fintype.sum_sigma]
      refine sum_congr rfl fun a _ => sum_congr rfl fun o _ => ?_
      simp only [hcell, hA, hp, cut]
    rw [e1, e2]
    refine (cerr rr t' (min_le_right _ _)).trans (le_of_eq ?_)
    unfold chooseErr
    push_cast
    rw [hm]

/-! ## Where a time lies -/

theorem locate_lt {W' : Type} (st : St W') (ℓ : ℕ) (len0 : ∀ a < st.J ℓ, 0 < Len st ℓ ℓ a) (t : ℝ) (t0 : 0 ≤ t)
    (b : ℕ) (hb : b ≤ st.J ℓ) : locate st ℓ t < b ↔ t < Start st ℓ ℓ b := by
  have ss : ∀ x, Start st ℓ ℓ (x + 1) = Start st ℓ ℓ x + Len st ℓ ℓ x := fun x => by
    unfold Start; rw [sum_range_succ]
  have mono : ∀ x y, x ≤ y → y ≤ st.J ℓ → Start st ℓ ℓ x ≤ Start st ℓ ℓ y := by
    intro x y xy hy
    exact sum_le_sum_of_subset_of_nonneg (range_mono xy) fun a ha _ =>
      (len0 a (by have := mem_range.1 ha; omega)).le
  set s := (range (st.J ℓ)).filter fun j => Start st ℓ ℓ j + Len st ℓ ℓ j ≤ t with hs
  change s.card < b ↔ _
  constructor
  · intro c
    by_contra nc
    have : range b ⊆ s := by
      intro x hx
      have hx' := mem_range.1 hx
      refine mem_filter.2 ⟨mem_range.2 (by omega), ?_⟩
      rw [← ss]
      exact (mono _ _ (by omega) hb).trans (not_lt.1 nc)
    have := card_le_card this
    rw [card_range] at this
    omega
  · intro c
    have b1 : 1 ≤ b := by
      by_contra z
      obtain rfl : b = 0 := by omega
      have : Start st ℓ ℓ 0 = 0 := by simp [Start]
      linarith
    have : s ⊆ range (b - 1) := by
      intro x hx
      obtain ⟨xJ, hx'⟩ := mem_filter.1 hx
      have xJ' := mem_range.1 xJ
      rw [mem_range]
      by_contra nc
      rw [← ss] at hx'
      have := mono b (x + 1) (by omega) (by omega)
      linarith
    have := card_le_card this
    rw [card_range] at this
    omega

/-- the number of the midpoints of `N` equal cells below a point -/
theorem count_mid (N : ℕ) (y : ℝ) :
    |(((range N).filter fun q : ℕ => (q:ℝ) + 1 / 2 < y).card : ℝ) - max 0 (min y N)| ≤ 1 := by
  set s := (range N).filter fun q : ℕ => (q:ℝ) + 1 / 2 < y with hs
  have sr : s = range s.card := by
    refine downclosed_eq_range fun a b ab hb => ?_
    obtain ⟨x, z⟩ := mem_filter.1 hb
    have := mem_range.1 x
    refine mem_filter.2 ⟨mem_range.2 (by omega), ?_⟩
    have : (a:ℝ) ≤ b := by exact_mod_cast ab
    linarith
  have cN : s.card ≤ N := (card_filter_le _ _).trans_eq (card_range N)
  have cN' : (s.card : ℝ) ≤ N := by exact_mod_cast cN
  have c0 : (0:ℝ) ≤ s.card := Nat.cast_nonneg _
  have up : 0 < s.card → (s.card : ℝ) - 1 + 1 / 2 < y := by
    intro c
    have : s.card - 1 ∈ s := by
      have m : s.card - 1 ∈ range s.card := mem_range.2 (by omega)
      rwa [← sr] at m
    have := (mem_filter.1 this).2
    rwa [Nat.cast_sub (show 1 ≤ s.card by omega), Nat.cast_one] at this
  have lo : s.card < N → y ≤ (s.card : ℝ) + 1 / 2 := by
    intro c
    by_contra nc
    have : s.card ∈ s := mem_filter.2 ⟨mem_range.2 c, not_le.1 nc⟩
    have m : s.card ∈ range s.card := by rwa [← sr]
    simp at m
  have lo' : y ≤ (s.card : ℝ) + 1 / 2 ∨ (s.card : ℝ) = N := by
    rcases lt_or_eq_of_le cN with c | c
    · exact Or.inl (lo c)
    · exact Or.inr (by exact_mod_cast c)
  have up' : (s.card : ℝ) - 1 + 1 / 2 < y ∨ (s.card : ℝ) = 0 := by
    rcases Nat.eq_zero_or_pos s.card with c | c
    · exact Or.inr (by rw [c]; simp)
    · exact Or.inl (up c)
  have mm : min y N ≤ (s.card : ℝ) + 1 ∧ (s.card : ℝ) - 1 ≤ max 0 (min y N) := by
    constructor
    · rcases lo' with c | c
      · exact (min_le_left _ _).trans (by linarith)
      · exact (min_le_right _ _).trans (by linarith)
    · rcases up' with c | c
      · refine le_trans ?_ (le_max_right _ _)
        exact le_min (by linarith) (by linarith)
      · exact le_trans (by linarith) (le_max_left _ _)
  rw [abs_le]
  constructor
  · have : max 0 (min y N) ≤ (s.card : ℝ) + 1 := max_le (by linarith) mm.1
    linarith
  · linarith [mm.2]

/-! ## What has been drafted before a moment -/

/-- the expected sum of `χ` over the sets of family `i` with one orientation drafted before the time `u` -/
noncomputable def pie (X : Data W) (S : St W) (ℓ i : ℕ) (χ : W → ℝ) (u : ℝ) : ℝ :=
  (∑ w ∈ X.F i, χ w * ∑ a ∈ range (S.J (X.cls w)),
    betaP X S w a * ov S ℓ (X.cls w) a u / Len S ℓ (X.cls w) a) / 2

/-- the same, class by class -/
theorem pie_classes (S : St W) (ℓ i : ℕ) (χ : W → ℝ) (u : ℝ) :
    pie X S ℓ i χ u = (∑ j ∈ range i, ∑ a ∈ range (S.J j),
      (∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X S w a * χ w) * (ov S ℓ j a u / Len S ℓ j a)) / 2 := by
  unfold pie
  congr 1
  rw [← sum_fiberwise_of_maps_to (g := X.cls) (t := range i) (s := X.F i)
    (fun w hw => mem_range.2 (by have := X.cls_lt w; rwa [(mem_filter.1 hw).2] at this))]
  refine sum_congr rfl fun j _ => ?_
  have : ∀ w ∈ (X.F i).filter (fun w => X.cls w = j),
      χ w * ∑ a ∈ range (S.J (X.cls w)), betaP X S w a * ov S ℓ (X.cls w) a u / Len S ℓ (X.cls w) a
        = ∑ a ∈ range (S.J j), betaP X S w a * χ w * (ov S ℓ j a u / Len S ℓ j a) := by
    intro w hw
    rw [(mem_filter.1 hw).2, mul_sum]
    exact sum_congr rfl fun a _ => by ring
  rw [sum_congr rfl this, sum_comm]
  exact sum_congr rfl fun a _ => by rw [sum_mul]

/-- **(5)**: what is drafted before a moment is what is expected, up to the errors of the choice. -/
theorem drafted (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (st S : St W) (K : ParOK X P st i)
    (ch : W → Opt) (G : Good X st P.S P.L P.N P.A i ch)
    (lev : Levels S.J S.up i) (c0 : ∀ b < S.J i, 0 < S.c b) (AN : ∀ j < i, S.J j = st.J j)
    (same : ∀ w ∈ X.F i, ∀ a, betaP X S w a = betaP X st w a)
    (start : ∀ j < i, ∀ a, Start S i j a = Start st (i - 1) j a ∧ Len S i j a = Len st (i - 1) j a)
    (after : St W) (sig : ∀ w ∈ X.F i, after.sig w = (ch w).1)
    (dint : ∀ w ∈ X.F i, after.dint w = locate S i (pos X st (i - 1) P.N w (ch w).2.1 (ch w).2.2))
    (c : Coord (X.d i)) (σ : Bool)
    (hex : ∀ j < i, ∀ a, ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), chi X P.S P.L (X.d i) w c * kid X st w σ a
      = (∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X S w a * chi X P.S P.L (X.d i) w c) / 2)
    (b : ℕ) (hb : b ≤ S.J i) :
    |Pm X after i σ b (fun w => chi X P.S P.L (X.d i) w c)
        - pie X S i i (fun w => chi X P.S P.L (X.d i) w c) (Start S i i b)|
      ≤ 2 * i * chooseErr P.N P.A (X.d i) + 1 := by
  obtain ⟨Ga, Gq, Gk, Gr⟩ := G
  set φ : W → ℝ := fun w => chi X P.S P.L (X.d i) w c with hφ
  set t := Start S i i b with ht
  have A1 : 1 ≤ P.A := le_trans H.n0 H.An
  have N0 := H.N0
  have Nr : (0:ℝ) < P.N := by exact_mod_cast N0
  have c0' : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (c0 b hb).le
  have len0 : ∀ j ≤ i, ∀ a < S.J j, 0 < Len S i j a := by
    intro j hj a ha
    obtain ⟨b, hb, e⟩ := lev.anc_surj i le_rfl j hj a ha
    exact sum_pos (fun x hx => c0 x (mem_range.1 (mem_filter.1 hx).1)) ⟨b, mem_filter.2 ⟨mem_range.2 hb, e⟩⟩
  -- the midpoints of the cells of a class, in order
  set mid : ℕ → ℕ → ℝ := fun j n => Start S i j (n / P.N) + ((n % P.N : ℕ) + 1 / 2) / P.N * Len S i j (n / P.N)
    with hmid
  have ss : ∀ j a, Start S i j (a + 1) = Start S i j a + Len S i j a := fun j a => start_succ S i j a
  have half : ∀ q < P.N, (0:ℝ) < ((q:ℕ) + 1 / 2) / P.N ∧ ((q:ℕ) + 1 / 2 : ℝ) / P.N < 1 := by
    intro q hq
    have : (q:ℝ) + 1 ≤ P.N := by exact_mod_cast hq
    have q0 : (0:ℝ) ≤ q := Nat.cast_nonneg _
    exact ⟨div_pos (by linarith) Nr, by rw [div_lt_one Nr]; linarith⟩
  have midmono : ∀ j ≤ i, ∀ n n', n < n' → n' < S.J j * P.N → mid j n < mid j n' := by
    intro j hj n n' lt lt'
    have d' : n' / P.N < S.J j := Nat.div_lt_of_lt_mul (by rwa [mul_comm] at lt')
    have dle : n / P.N ≤ n' / P.N := Nat.div_le_div_right lt.le
    have d : n / P.N < S.J j := lt_of_le_of_lt dle d'
    have h1 := half _ (Nat.mod_lt n N0)
    have h2 := half _ (Nat.mod_lt n' N0)
    have l1 := len0 j hj _ d
    have l2 := len0 j hj _ d'
    simp only [hmid]
    rcases lt_or_eq_of_le dle with q | q
    · have up : Start S i j (n / P.N + 1) ≤ Start S i j (n' / P.N) := start_mono S c0' j (by omega)
      rw [ss] at up
      have u1 := mul_lt_mul_of_pos_right h1.2 l1
      have u2 := mul_pos h2.1 l2
      linarith
    · rw [← q]
      have : n % P.N < n' % P.N := by
        have e1 := Nat.div_add_mod n P.N
        have e2 := Nat.div_add_mod n' P.N
        rw [← q] at e2
        omega
      have : ((n % P.N : ℕ) : ℝ) < ((n' % P.N : ℕ) : ℝ) := by exact_mod_cast this
      have := mul_lt_mul_of_pos_right (div_lt_div_of_pos_right (show ((n % P.N : ℕ) : ℝ) + 1 / 2
        < ((n' % P.N : ℕ) : ℝ) + 1 / 2 by linarith) Nr) l1
      linarith
  set Tj : ℕ → ℕ := fun j => ((range (S.J j * P.N)).filter fun n => mid j n < t).card with hTj
  have TjN : ∀ j, Tj j ≤ S.J j * P.N := fun j => (card_filter_le _ _).trans_eq (card_range _)
  have below : ∀ j ≤ i, ∀ n < S.J j * P.N, (n < Tj j ↔ mid j n < t) := by
    intro j hj n hn
    have e : (range (S.J j * P.N)).filter (fun n => mid j n < t) = range (Tj j) := by
      refine downclosed_eq_range fun x y xy hy => ?_
      obtain ⟨y1, y2⟩ := mem_filter.1 hy
      have y1' := mem_range.1 y1
      refine mem_filter.2 ⟨mem_range.2 (by omega), ?_⟩
      rcases lt_or_eq_of_le xy with c | c
      · exact (midmono j hj x y c y1').trans y2
      · rw [c]; exact y2
    rw [← mem_range, ← e, mem_filter, mem_range]
    exact ⟨fun x => x.2, fun x => ⟨hn, x⟩⟩
  have clsi : ∀ w ∈ X.F i, X.cls w < i := fun w hw => by
    have := X.cls_lt w
    rwa [(mem_filter.1 hw).2] at this
  have Jcls : ∀ w ∈ X.F i, S.J (X.cls w) = st.J (X.cls w) := fun w hw => AN _ (clsi w hw)
  have opt : ∀ w ∈ X.F i, (ch w).2.1 < S.J (X.cls w) ∧ (ch w).2.2 < P.N := fun w hw =>
    ⟨by rw [Jcls w hw]; exact kid_lt K hw _ _ (Gk w hw), Gq w hw⟩
  -- drafted before the moment means: in a cell before `Tj`
  have dr : ∀ w ∈ X.F i, (after.dint w < b ↔ cellNo P.N (ch w) < Tj (X.cls w)) := by
    intro w hw
    obtain ⟨oa, oq⟩ := opt w hw
    set a := (ch w).2.1
    set q := (ch w).2.2
    have nlt : a * P.N + q < S.J (X.cls w) * P.N := by
      calc a * P.N + q < (a + 1) * P.N := by rw [add_mul, one_mul]; omega
        _ ≤ S.J (X.cls w) * P.N := Nat.mul_le_mul_right _ oa
    have dq : (a * P.N + q) / P.N = a := by
      rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt oq, zero_add]
    have mq : (a * P.N + q) % P.N = q := by rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt oq]
    have pm : pos X st (i - 1) P.N w a q = mid (X.cls w) (a * P.N + q) := by
      simp only [pos, hmid, dq, mq]
      obtain ⟨s1, s2⟩ := start _ (clsi w hw) a
      rw [s1, s2]
    have m0 : 0 ≤ mid (X.cls w) (a * P.N + q) := by
      simp only [hmid, dq, mq]
      have s0 : 0 ≤ Start S i (X.cls w) a := by
        have := start_mono S c0' (X.cls w) (Nat.zero_le a)
        rwa [start_zero] at this
      exact add_nonneg s0 (mul_nonneg (half q oq).1.le (len0 _ (clsi w hw).le a oa).le)
    rw [dint w hw, pm, locate_lt S i (fun x hx => len0 i le_rfl x hx) _ m0 b hb]
    exact (below _ (clsi w hw).le _ nlt).symm
  -- split the drafted sum by classes
  set G' : ℕ → ℕ → ℝ := fun j a => ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X S w a * φ w with hG
  set act : ℕ → ℝ := fun j => ∑ w ∈ (X.F i).filter (fun w => X.cls w = j),
    if (ch w).1 = σ ∧ cellNo P.N (ch w) < Tj j then φ w else 0 with hact
  have split : Pm X after i σ b φ = ∑ j ∈ range i, act j := by
    unfold Pm
    rw [sum_filter, ← sum_fiberwise_of_maps_to (g := X.cls) (t := range i) (s := X.F i)
      (fun w hw => mem_range.2 (clsi w hw))]
    refine sum_congr rfl fun j _ => sum_congr rfl fun w hw => ?_
    obtain ⟨hw1, hw2⟩ := mem_filter.1 hw
    rw [sig w hw1]
    refine if_congr ?_ rfl rfl
    rw [dr w hw1, hw2]
  -- each class is what its cells expect
  have cls_err : ∀ j < i, |act j - (∑ n ∈ range (Tj j), G' j (n / P.N) / P.N) / 2|
      ≤ 2 * chooseErr P.N P.A (X.d i) := by
    intro j hj
    have row := fun sm : Bool => Gr (⟨j, hj⟩, σ, sm, c) (Tj j)
    set act' : Bool → ℝ := fun sm => ∑ w ∈ X.F i, if cellNo P.N (ch w) < Tj j then
      rowVal X st P.S P.L i w (ch w) (⟨j, hj⟩, σ, sm, c) else 0 with ha'
    set exp' : Bool → ℝ := fun sm => ∑ w ∈ X.F i, ∑ o : Opts P.A P.N,
      (if cellNo P.N o.val < Tj j then rowVal X st P.S P.L i w o.val (⟨j, hj⟩, σ, sm, c) else 0)
        * (kid X st w o.1 o.2.1 / P.N) with he'
    have both : ∀ (w : W) (o : Opt), ∑ sm : Bool, rowVal X st P.S P.L i w o (⟨j, hj⟩, σ, sm, c)
        = if X.cls w = j ∧ o.1 = σ then φ w else 0 := by
      intro w o
      unfold rowVal
      rw [Fintype.sum_bool]
      dsimp only
      by_cases c1 : X.cls w = j ∧ o.1 = σ
      · rw [if_pos c1]
        cases hb' : (o.1 == psig X st w) <;> simp [c1, hφ] <;> simp_all
      · rw [if_neg c1, if_neg (fun x => c1 ⟨x.1, x.2.1⟩), if_neg (fun x => c1 ⟨x.1, x.2.1⟩), add_zero]
    have sum_act : ∑ sm, act' sm = act j := by
      simp only [ha', hact]
      rw [sum_comm, sum_filter]
      refine sum_congr rfl fun w _ => ?_
      have : ∀ sm : Bool, (if cellNo P.N (ch w) < Tj j then rowVal X st P.S P.L i w (ch w) (⟨j, hj⟩, σ, sm, c) else 0)
          = if cellNo P.N (ch w) < Tj j then rowVal X st P.S P.L i w (ch w) (⟨j, hj⟩, σ, sm, c) else 0 :=
        fun _ => rfl
      rw [sum_ite_irrel, sum_const_zero, both]
      by_cases c1 : X.cls w = j
      · rw [if_pos c1]
        by_cases c2 : cellNo P.N (ch w) < Tj j <;> by_cases c3 : (ch w).1 = σ <;> simp [c1, c2, c3]
      · rw [if_neg c1]
        simp [c1]
    have sum_exp : ∑ sm, exp' sm = (∑ n ∈ range (Tj j), G' j (n / P.N) / P.N) / 2 := by
      have e1 : ∑ sm, exp' sm = ∑ w ∈ (X.F i).filter (fun w => X.cls w = j), ∑ o : Opts P.A P.N,
          if o.1 = σ ∧ cellNo P.N o.val < Tj j then φ w * (kid X st w σ o.2.1 / P.N) else 0 := by
        simp only [he']
        rw [sum_comm, sum_filter]
        refine sum_congr rfl fun w _ => ?_
        rw [sum_comm]
        have : ∀ o : Opts P.A P.N, ∑ sm : Bool,
              (if cellNo P.N o.val < Tj j then rowVal X st P.S P.L i w o.val (⟨j, hj⟩, σ, sm, c) else 0)
                * (kid X st w o.1 o.2.1 / P.N)
            = if X.cls w = j then
                (if o.1 = σ ∧ cellNo P.N o.val < Tj j then φ w * (kid X st w σ o.2.1 / P.N) else 0) else 0 := by
          intro o
          rw [← sum_mul, sum_ite_irrel, sum_const_zero, both]
          have ov1 : o.val.1 = o.1 := rfl
          rw [ov1]
          by_cases c1 : X.cls w = j <;> by_cases c2 : cellNo P.N o.val < Tj j <;>
            by_cases c3 : o.1 = σ <;> simp [c1, c2, c3]
        rw [sum_congr rfl fun o _ => this o, sum_ite_irrel, sum_const_zero]
      rw [e1, sum_comm]
      -- the options of one orientation are the cells
      have e2 : ∀ o : Opts P.A P.N, (∑ w ∈ (X.F i).filter (fun w => X.cls w = j),
              if o.1 = σ ∧ cellNo P.N o.val < Tj j then φ w * (kid X st w σ o.2.1 / P.N) else 0)
            = if o.1 = σ then (if cellNo P.N o.val < Tj j then G' j o.2.1 / P.N / 2 else 0) else 0 := by
        intro o
        by_cases c3 : o.1 = σ
        · by_cases c2 : cellNo P.N o.val < Tj j
          · rw [if_pos c3, if_pos c2]
            have : ∀ w ∈ (X.F i).filter (fun w => X.cls w = j),
                (if o.1 = σ ∧ cellNo P.N o.val < Tj j then φ w * (kid X st w σ o.2.1 / P.N) else 0)
                  = φ w * kid X st w σ o.2.1 / P.N := fun w _ => by rw [if_pos ⟨c3, c2⟩, mul_div_assoc]
            rw [sum_congr rfl this, ← sum_div, hex j hj]
            simp only [hG, hφ]
            ring
          · rw [if_pos c3, if_neg c2]
            exact sum_eq_zero fun w _ => if_neg fun x => c2 x.2
        · rw [if_neg c3]
          exact sum_eq_zero fun w _ => if_neg fun x => c3 x.1
      rw [sum_congr rfl fun o _ => e2 o, Fintype.sum_prod_type]
      simp only [sum_ite_irrel, sum_const_zero]
      rw [sum_ite_eq' univ σ, if_pos (mem_univ _), sum_div]
      have TA : Tj j ≤ P.A * P.N := by
        refine (TjN j).trans (Nat.mul_le_mul_right _ ?_)
        rw [AN j hj]
        exact K.JA j hj
      rw [← sum_filter]
      refine sum_bij' (fun (o : Fin P.A × Fin P.N) _ => o.1.val * P.N + o.2.val)
        (fun n hn => (⟨n / P.N, Nat.div_lt_of_lt_mul (by
          have := mem_range.1 hn; rw [mul_comm]; omega)⟩, ⟨n % P.N, Nat.mod_lt _ N0⟩)) ?_ ?_ ?_ ?_ ?_
      · intro o ho
        exact mem_range.2 (mem_filter.1 ho).2
      · intro n hn
        refine mem_filter.2 ⟨mem_univ _, ?_⟩
        change n / P.N * P.N + n % P.N < Tj j
        rw [Nat.div_add_mod']
        exact mem_range.1 hn
      · intro o _
        have q := o.2.2
        refine Prod.ext (Fin.ext ?_) (Fin.ext ?_)
        · change (o.1.val * P.N + o.2.val) / P.N = o.1.val
          rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt q, zero_add]
        · change (o.1.val * P.N + o.2.val) % P.N = o.2.val
          rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt q]
      · intro n _
        exact Nat.div_add_mod' n P.N
      · intro o _
        have q := o.2.2
        have : (o.1.val * P.N + o.2.val) / P.N = o.1.val := by
          rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt q, zero_add]
        rw [this]
    have : act j - (∑ n ∈ range (Tj j), G' j (n / P.N) / P.N) / 2 = ∑ sm, (act' sm - exp' sm) := by
      rw [sum_sub_distrib, sum_act, sum_exp]
    rw [this, Fintype.sum_bool]
    have r1 := row true
    have r2 := row false
    exact (abs_add_le _ _).trans (by rw [two_mul]; exact add_le_add r1 r2)
  -- the cells against the exact times
  have cell_err : ∀ j < i, |(∑ n ∈ range (Tj j), G' j (n / P.N) / P.N)
        - ∑ a ∈ range (S.J j), G' j a * (ov S i j a t / Len S i j a)|
      ≤ ((X.F i).filter (fun w => X.cls w = j)).card / P.N := by
    intro j hj
    set cnt' : ℕ → ℕ := fun a => ((range P.N).filter fun q => mid j (a * P.N + q) < t).card with hcnt
    have regroup : ∑ n ∈ range (Tj j), G' j (n / P.N) / P.N = ∑ a ∈ range (S.J j), G' j a * (cnt' a / P.N) := by
      have e : range (Tj j) = (range (S.J j * P.N)).filter (fun n => mid j n < t) := by
        ext n
        rw [mem_range, mem_filter, mem_range]
        constructor
        · intro x
          have nl : n < S.J j * P.N := lt_of_lt_of_le x (TjN j)
          exact ⟨nl, (below j hj.le n nl).1 x⟩
        · exact fun x => (below j hj.le n x.1).2 x.2
      have blocks : ∀ (g : ℕ → ℝ) (M : ℕ), ∑ n ∈ range (M * P.N), g n
          = ∑ a ∈ range M, ∑ q ∈ range P.N, g (a * P.N + q) := by
        intro g M
        induction M with
        | zero => simp
        | succ M ih => rw [add_mul, one_mul, sum_range_add, ih, sum_range_succ]
      rw [e, sum_filter, blocks]
      refine sum_congr rfl fun a _ => ?_
      have : ∀ q ∈ range P.N, (if mid j (a * P.N + q) < t then G' j ((a * P.N + q) / P.N) / P.N else 0)
          = if mid j (a * P.N + q) < t then G' j a / P.N else 0 := by
        intro q hq
        have : (a * P.N + q) / P.N = a := by
          rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt (mem_range.1 hq), zero_add]
        rw [this]
      rw [sum_congr rfl this, ← sum_filter, sum_const, nsmul_eq_mul]
      simp only [hcnt]
      ring
    have near : ∀ a < S.J j, |(cnt' a : ℝ) / P.N - ov S i j a t / Len S i j a| ≤ 1 / P.N := by
      intro a ha
      have l0 := len0 j hj.le a ha
      set y := P.N * (t - Start S i j a) / Len S i j a with hy
      have e1 : (range P.N).filter (fun q => mid j (a * P.N + q) < t)
          = (range P.N).filter (fun q : ℕ => (q:ℝ) + 1 / 2 < y) := by
        refine filter_congr fun q hq => ?_
        have hq' := mem_range.1 hq
        have d : (a * P.N + q) / P.N = a := by
          rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt hq', zero_add]
        have m : (a * P.N + q) % P.N = q := by rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hq']
        simp only [hmid, d, m]
        rw [hy, lt_div_iff₀ l0, ← lt_sub_iff_add_lt', div_mul_eq_mul_div, div_lt_iff₀ Nr, mul_comm (t - _)]
      have e2 : ov S i j a t / Len S i j a = max 0 (min y P.N) / P.N := by
        have ovc : ov S i j a t = max 0 (min (t - Start S i j a) (Len S i j a)) := by
          unfold ov
          rw [ss]
          set x := Start S i j a
          set l := Len S i j a
          rcases le_total t x with c1 | c1
          · rw [min_eq_left c1, min_eq_left (c1.trans (by linarith)), sub_self,
              max_eq_left ((min_le_left _ _).trans (by linarith))]
          · rcases le_total t (x + l) with c2 | c2
            · rw [min_eq_left c2, min_eq_right c1, min_eq_left (by linarith : t - x ≤ l),
                max_eq_right (by linarith)]
            · rw [min_eq_right c2, min_eq_right c1, min_eq_right (by linarith : l ≤ t - x),
                max_eq_right l0.le]
              ring
        have k : 0 < (P.N:ℝ) / Len S i j a := div_pos Nr l0
        have ey : y = (P.N / Len S i j a) * (t - Start S i j a) := by rw [hy]; ring
        have eN : (P.N:ℝ) = (P.N / Len S i j a) * Len S i j a := by field_simp
        have : max 0 (min y P.N) = (P.N / Len S i j a) * ov S i j a t := by
          rw [ovc, mul_max_of_nonneg _ _ k.le, mul_zero, mul_min_of_nonneg _ _ k.le, ← ey, ← eN]
        rw [this]
        field_simp
      simp only [hcnt]
      rw [e1, e2, ← sub_div, abs_div, abs_of_pos Nr]
      exact div_le_div_of_nonneg_right (count_mid _ _) Nr.le
    rw [regroup, ← sum_sub_distrib]
    have bound : ∀ a ∈ range (S.J j), |G' j a * ((cnt' a : ℝ) / P.N) - G' j a * (ov S i j a t / Len S i j a)|
        ≤ (∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X S w a) / P.N := by
      intro a ha
      rw [← mul_sub, abs_mul, ← mul_one_div (∑ w ∈ (X.F i).filter (fun w => X.cls w = j), betaP X S w a)]
      refine mul_le_mul ?_ (near a (mem_range.1 ha)) (abs_nonneg _) (sum_nonneg fun w hw => ?_)
      · refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun w hw => ?_)
        have hw1 := (mem_filter.1 hw).1
        have b0 : 0 ≤ betaP X S w a := by rw [same w hw1]; exact betaP_nonneg K hw1 a
        rw [abs_mul, abs_of_nonneg b0]
        exact mul_le_of_le_one_right b0 (chi_le H i1 im hw1 c)
      · have hw1 := (mem_filter.1 hw).1
        rw [same w hw1]; exact betaP_nonneg K hw1 a
    refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum bound).trans (le_of_eq ?_))
    rw [← sum_div, sum_comm]
    congr 1
    rw [card_eq_sum_ones, Nat.cast_sum]
    refine sum_congr rfl fun w hw => ?_
    obtain ⟨hw1, hw2⟩ := mem_filter.1 hw
    rw [Nat.cast_one, sum_congr rfl fun a _ => same w hw1 a]
    exact sum_betaP K hw1 _ (by rw [← Jcls w hw1, hw2])
  -- together
  rw [split, pie_classes, sum_div]
  have each : ∀ j ∈ range i, |act j - (∑ a ∈ range (S.J j), G' j a * (ov S i j a t / Len S i j a)) / 2|
      ≤ 2 * chooseErr P.N P.A (X.d i) + ((X.F i).filter (fun w => X.cls w = j)).card / P.N := by
    intro j hj
    have hj' := mem_range.1 hj
    have h1 := cls_err j hj'
    have h2 := cell_err j hj'
    have h3 := abs_sub_le (act j) ((∑ n ∈ range (Tj j), G' j (n / P.N) / P.N) / 2)
      ((∑ a ∈ range (S.J j), G' j a * (ov S i j a t / Len S i j a)) / 2)
    have h4 : |(∑ n ∈ range (Tj j), G' j (n / P.N) / P.N) / 2
          - (∑ a ∈ range (S.J j), G' j a * (ov S i j a t / Len S i j a)) / 2|
        ≤ ((X.F i).filter (fun w => X.cls w = j)).card / P.N := by
      rw [← sub_div, abs_div, abs_two]
      exact (half_le_self (abs_nonneg _)).trans h2
    linarith
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum each).trans ?_)
  rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, ← sum_div]
  have tot : ∑ j ∈ range i, (((X.F i).filter (fun w => X.cls w = j)).card : ℝ) = (X.F i).card := by
    rw [← Nat.cast_sum, ← card_eq_sum_card_fiberwise (fun w hw => mem_range.2 (clsi w hw))]
  rw [tot]
  have : ((X.F i).card : ℝ) / P.N ≤ 1 := by
    rw [div_le_one Nr]
    refine le_trans ?_ H.NL
    have c1 : ((X.F i).card : ℝ) ≤ Fintype.card W := by exact_mod_cast card_le_univ _
    exact c1.trans (le_mul_of_one_le_right (Nat.cast_nonneg _) H.L1)
  nlinarith

end SmallPower.Plan
