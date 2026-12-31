import TwoStars.Named
import TwoStars.Run

/-!
# §5: the core tests as one family, and what their closeness gives
-/

open Finset

namespace TwoStars

open Env State

variable (S0 : State) (G0 : Finset ℤ)

/-- the lists of at most two different numbers of `G0` -/
def opts : Finset (List ℤ) :=
  insert [] (G0.image (fun g => [g]) ∪ (G0.offDiag).image (fun p => [p.1, p.2]))

theorem opts_len {gs : List ℤ} (h : gs ∈ opts G0) : gs.length ≤ 2 ∧ gs.Nodup ∧ ∀ g ∈ gs, g ∈ G0 := by
  unfold opts at h
  rcases mem_insert.1 h with h | h
  · subst h; simp
  rcases mem_union.1 h with h | h
  · obtain ⟨g, hg, rfl⟩ := mem_image.1 h
    simpa using hg
  · obtain ⟨p, hp, rfl⟩ := mem_image.1 h
    obtain ⟨a, b, ne⟩ := mem_offDiag.1 hp
    exact ⟨le_rfl, by simpa using ne, by simp [a, b]⟩

/-- which test: `R`, `F_x`, `H_ℓ`, `D_z` -/
abbrev Kind := Unit ⊕ {x // x ∈ X S0.M} ⊕ {l // l ∈ X S0.M} ⊕ {z // z ∈ X S0.M}

abbrev Tc := {gs // gs ∈ opts G0} × Kind S0

/-- the index type of the terms -/
abbrev Ic (t : Tc S0 G0) : Type :=
  match t.2 with
  | .inr (.inr (.inl _)) => ℤ × ℤ
  | _ => ℤ

/-- `F_x(gs)` is asked only for `x ∉ gs`; the others are replaced by an empty test with ideal value `0` -/
noncomputable def coreT : (t : Tc S0 G0) → CTest (Ic S0 G0 t)
  | (gs, .inl _) => testR S0 gs.1
  | (gs, .inr (.inl x)) =>
      if x.1 ∈ gs.1 then ⟨∅, fun _ => 0, fun _ => ∅⟩ else testF S0 x.1 gs.1
  | (gs, .inr (.inr (.inl l))) =>
      if l.1 ∈ gs.1 ∨ S0.M - l.1 ∈ gs.1 ∨ S0.M - l.1 ≤ S0.z then
        (⟨∅, fun _ => 0, fun _ => ∅⟩ : CTest (ℤ × ℤ)) else testH S0 l.1 gs.1
  | (_, .inr (.inr (.inr u))) => testD S0 u.1

/-- the ideal values -/
noncomputable def coreφ : Tc S0 G0 → ℝ
  | (_, .inl _) => 1
  | (gs, .inr (.inl x)) => if x.1 ∈ gs.1 then 0 else 2 * h S0.M S0.w S0.z x.1
  | (gs, .inr (.inr (.inl l))) =>
      if l.1 ∈ gs.1 ∨ S0.M - l.1 ∈ gs.1 ∨ S0.M - l.1 ≤ S0.z then 0 else 2
  | (_, .inr (.inr (.inr u))) =>
      ∑ l ∈ (X S0.M).filter (fun l => S0.M - l ≤ u.1), b S0.M S0.w S0.z l / S0.n'

/-- what a state of the run satisfies, whatever the tests say -/
structure Inv (S : State) (P : ℝ) : Prop where
  M : S.M = S0.M
  w : S.w = S0.w
  z : S.z = S0.z
  n' : S.n' = S0.n'
  avN : ∀ x ∈ S.avN, x ∈ X S.M
  avL : ∀ l ∈ S.avL, 0 < l ∧ S.z < S.M - l
  A0 : ∀ x ∈ S.avN, 0 < S.A x
  s0 : 0 < S.s
  hs : ∀ x ∈ S.avN, h S.M S.w S.z x * S.s ≤ 2 * S.A x
  cher : ∀ x ∈ S.avN, x ∉ S.cher
  ιN : ∀ x, S.env.ιN x ≤ P
  ιL : ∀ l, S.env.ιL l ≤ P
  used : ∀ g ∈ G0, g ∉ S.avN

theorem pos_of (S : State) (P : ℝ) (R : Room S0.M S0.w S0.z) (z1 : 1 ≤ S0.z) (n0 : 0 < S0.n') (I : Inv S0 G0 S P) :
    S.env.Pos := by
  have w0 : 0 < S0.w := by have := R.zw; omega
  refine ⟨?_, ?_, fun x => ?_, fun l => ?_⟩
  · show 0 < S.w; rw [I.w]; exact w0
  · show 0 < S.n'; rw [I.n']; exact n0
  · show 0 ≤ if x ∈ S.avN then (S.A x)⁻¹ else 0
    split
    · next c => exact (inv_pos.2 (I.A0 x c)).le
    · exact le_rfl
  · show 0 ≤ if l ∈ S.avL then (b S.M S.w S.z l * S.s)⁻¹ else 0
    split
    · next c =>
      have a := I.avL l c
      have R' : Room S.M S.w S.z := by rw [I.M, I.w, I.z]; exact R
      have := b_ge R' a.1 a.2
      have zw : (0:ℝ) ≤ (S.z:ℝ) / S.w := by
        have z0 : (0:ℤ) ≤ S.z := R'.z0
        have w0' : (0:ℤ) ≤ S.w := by have := R'.zw; omega
        exact div_nonneg (by exact_mod_cast z0) (by exact_mod_cast w0')
      exact inv_nonneg.2 (mul_nonneg (zw.trans this) I.s0.le)
    · exact le_rfl

/-- the tests only see `M`, `w`, `z`, `n'` in their weights -/
theorem coreT_congr (S : State) (M : S.M = S0.M) (w : S.w = S0.w) (z : S.z = S0.z) (n : S.n' = S0.n') (gs : List ℤ) :
    testR S gs = testR S0 gs ∧ (∀ x, testF S x gs = testF S0 x gs) ∧ (∀ l, testH S l gs = testH S0 l gs)
      ∧ (∀ u, testD S u = testD S0 u) := by
  refine ⟨?_, fun x => ?_, fun l => ?_, fun u => ?_⟩
  · unfold testR; simp only [M, w, z, n]
  · unfold testF; simp only [M, w, z]
  · unfold testH; simp only [M, w, z]
  · unfold testD; simp only [M, w, z, n]

/-- **closeness of the core tests gives the facts about the draw** -/
theorem time_of (S : State) (C : Piece) [Nonempty (Env.Num S.env)] (e P : ℝ) (r : ℕ)
    (R : Room S0.M S0.w S0.z) (wz : 4 * S0.z + 8 ≤ S0.w) (z1 : 1 ≤ S0.z) (n0 : 0 < S0.n')
    (total : S0.n' = ∑ x ∈ X S0.M, h S0.M S0.w S0.z x) (I : Inv S0 G0 S P)
    (e0 : 0 ≤ e) (e1 : e ≤ 1 / 40000) (P1 : 1 ≤ P) (excl : 16 * P ^ 4 ≤ (4 * e) * S0.z)
    (tch : ∀ j < C.size, C.tch j ∈ opts G0) (tch0 : ∀ j, C.tch j ∈ opts G0) (C0 : 0 < C.size)
    (others : ∀ j, 0 < j → j < C.size → j ≠ r → C.tch j = [])
    (second : r < C.size → 0 < r ∧ (C.tch 0).length ≤ 1 ∧ (C.tch r).length ≤ 1)
    (close : ∀ t : Tc S0 G0, |(coreT S0 G0 t).ev S - coreφ S0 G0 t| ≤ e) :
    S.env.Time C (4 * e) P r := by
  have P0 : S.env.Pos := pos_of S0 G0 S P R z1 n0 I
  have R' : Room S.M S.w S.z := by rw [I.M, I.w, I.z]; exact R
  have nil : ([] : List ℤ) ∈ opts G0 := mem_insert_self _ _
  have hq : ∀ x ∈ X S0.M, 1/4 ≤ h S0.M S0.w S0.z x := by
    intro x hx
    unfold X at hx
    exact h_ge R wz (mem_Ioo.1 hx).1 (mem_Ioo.1 hx).2
  have F : ∀ gs ∈ opts G0, ∀ x ∈ X S.env.M, x ∉ gs →
      Near (S.env.Ft x gs) (2 * h S.env.M S.env.w S.env.z x) (4 * e) := by
    intro gs hgs x hx nx
    have hx' : x ∈ X S0.M := by rw [← I.M]; exact hx
    have c := close (⟨gs, hgs⟩, .inr (.inl ⟨x, hx'⟩))
    simp only [coreT, coreφ, if_neg nx] at c
    rw [← (coreT_congr S0 S I.M I.w I.z I.n' gs).2.1, testF_ev] at c
    show |S.env.Ft x gs - 2 * h S.M S.w S.z x| ≤ 4 * e * (2 * h S.M S.w S.z x)
    rw [I.M, I.w, I.z]
    refine c.trans ?_
    have := mul_le_mul_of_nonneg_left (hq x hx') (show 0 ≤ 8 * e by linarith)
    linarith
  have Rr : ∀ gs ∈ opts G0, |S.env.Rt gs - 1| ≤ 4 * e := by
    intro gs hgs
    have c := close (⟨gs, hgs⟩, .inl ())
    simp only [coreT, coreφ] at c
    rw [← (coreT_congr S0 S I.M I.w I.z I.n' gs).1, testR_ev] at c
    linarith
  refine
    { pos := P0, room := R', wz := by show 4 * S.z + 8 ≤ S.w; rw [I.w, I.z]; exact wz
      z1 := by show 1 ≤ S.z; rw [I.z]; exact z1
      e0 := by linarith, e1 := by linarith, P1 := P1
      ιN := I.ιN, ιL := I.ιL
      excl := by show 16 * P ^ 4 ≤ 4 * e * (S.z:ℝ); rw [I.z]; exact excl
      total := by
        show S.n' = ∑ x ∈ X S.M, h S.M S.w S.z x
        rw [I.M, I.w, I.z, I.n']; exact total
      used := fun j g hg => by
        show (if g ∈ S.avN then (S.A g)⁻¹ else 0) = 0
        rw [if_neg (I.used g ((opts_len G0 (tch0 j)).2.2 g hg))]
      top := (opts_len G0 (tch 0 C0)).1
      others := others, second := second
      F0 := fun x hx => F [] nil x hx List.not_mem_nil
      F := fun j hj x hx nx => F _ (tch j hj) x hx nx
      R0 := Rr [] nil
      R := Rr _ (tch 0 C0) }

/-! ## The other facts about the core tests -/

theorem k_le_w (w0 : 0 < S0.w) (x y : ℤ) : k S0.M S0.w S0.z x y ≤ 1 / (S0.w:ℝ) := by
  have : (0:ℝ) < S0.w := by exact_mod_cast w0
  unfold k
  split
  · exact le_rfl
  · positivity

theorem coreOk (S : State) (P : ℝ) (R : Room S0.M S0.w S0.z) (z1 : 1 ≤ S0.z) (n0 : 0 < S0.n')
    (total : S0.n' = ∑ x ∈ X S0.M, h S0.M S0.w S0.z x) (I : Inv S0 G0 S P) (e : ℝ) (e1 : e ≤ 1)
    (close : ∀ t : Tc S0 G0, |(coreT S0 G0 t).ev S - coreφ S0 G0 t| ≤ e) (t : Tc S0 G0) :
    (coreT S0 G0 t).Ok S := by
  have w0 : 0 < S0.w := by have := R.zw; omega
  have wr : (0:ℝ) ≤ S0.w := by exact_mod_cast w0.le
  have kn : ∀ x y, 0 ≤ k S0.M S0.w S0.z x y := fun x y => by
    unfold k
    split
    · exact div_nonneg zero_le_one wr
    · exact le_rfl
  have hn : ∀ x, 0 ≤ h S0.M S0.w S0.z x := fun x =>
    mul_nonneg (by norm_num) (sum_nonneg fun _ _ => kn _ _)
  have bn : ∀ l, 0 ≤ b S0.M S0.w S0.z l := fun l => sum_nonneg fun _ _ => kn _ _
  have le3 : (coreT S0 G0 t).ev S ≤ 3 := by
    have c := (abs_le.1 (close t)).2
    have φ2 : coreφ S0 G0 t ≤ 2 := by
      obtain ⟨gs, kd⟩ := t
      rcases kd with u | x | l | u
      · show (1:ℝ) ≤ 2; norm_num
      · show (if x.1 ∈ gs.1 then (0:ℝ) else 2 * h S0.M S0.w S0.z x.1) ≤ 2
        split
        · norm_num
        · have := x.2
          unfold X at this
          have := h_le_one R (mem_Ioo.1 this).1 (mem_Ioo.1 this).2
          linarith
      · show (if l.1 ∈ gs.1 ∨ S0.M - l.1 ∈ gs.1 ∨ S0.M - l.1 ≤ S0.z then (0:ℝ) else 2) ≤ 2
        split <;> norm_num
      · show ∑ l ∈ (X S0.M).filter (fun l => S0.M - l ≤ u.1), b S0.M S0.w S0.z l / S0.n' ≤ 2
        rw [← sum_div, div_le_iff₀ n0, total, sum_h_eq_sum_b]
        have := sum_le_sum_of_subset_of_nonneg (filter_subset (fun l => S0.M - l ≤ u.1) (X S0.M))
          (f := fun l => b S0.M S0.w S0.z l) fun l _ _ => bn l
        have := sum_nonneg (s := X S0.M) (f := fun l => b S0.M S0.w S0.z l) fun l _ => bn l
        linarith
    linarith
  have two : ∀ (gs : List ℤ), gs.length ≤ 2 → ∀ y, (lenEls gs y).card ≤ 2 := fun gs lg y =>
    (List.toFinset_card_le _).trans (by simpa using lg)
  obtain ⟨gs, kd⟩ := t
  have lg := (opts_len G0 gs.2).1
  rcases kd with u | x | l | u
  · refine ⟨fun y _ => ?_, fun y _ => ?_, le3⟩
    · show 0 ≤ h S0.M S0.w S0.z y / S0.n'
      exact div_nonneg (hn _) n0.le
    · show (insert ((false, y) : Elem) (lenEls gs.1 y)).card ≤ 4
      exact (card_insert_le _ _).trans (by have := two gs.1 lg y; omega)
  · by_cases c : x.1 ∈ gs.1
    · have e : coreT S0 G0 (gs, .inr (.inl x)) = ⟨∅, fun _ => 0, fun _ => ∅⟩ := if_pos c
      rw [e] at le3 ⊢
      exact ⟨fun y hy => (by simp at hy), fun y hy => (by simp at hy), le3⟩
    · have e : coreT S0 G0 (gs, .inr (.inl x)) = testF S0 x.1 gs.1 := if_neg c
      rw [e] at le3 ⊢
      refine ⟨fun y _ => kn _ _, fun y _ => ?_, le3⟩
      show (insert ((false, y) : Elem) (insert (true, |x.1 - y|) (lenEls gs.1 y))).card ≤ 4
      refine (card_insert_le _ _).trans (Nat.add_le_add_right ((card_insert_le _ _).trans ?_) 1)
      have := two gs.1 lg y
      omega
  · by_cases c : l.1 ∈ gs.1 ∨ S0.M - l.1 ∈ gs.1 ∨ S0.M - l.1 ≤ S0.z
    · have e : coreT S0 G0 (gs, .inr (.inr (.inl l))) = (⟨∅, fun _ => 0, fun _ => ∅⟩ : CTest (ℤ × ℤ)) := if_pos c
      rw [e] at le3 ⊢
      exact ⟨fun y hy => (by simp at hy), fun y hy => (by simp at hy), le3⟩
    · have e : coreT S0 G0 (gs, .inr (.inr (.inl l))) = testH S0 l.1 gs.1 := if_neg c
      rw [e] at le3 ⊢
      refine ⟨fun p _ => ?_, fun p _ => ?_, le3⟩
      · show 0 ≤ k S0.M S0.w S0.z p.1 p.2 / b S0.M S0.w S0.z l.1
        exact div_nonneg (kn _ _) (bn _)
      · show (insert ((false, p.1) : Elem) (insert (false, p.2) (lenEls gs.1 p.1))).card ≤ 4
        refine (card_insert_le _ _).trans (Nat.add_le_add_right ((card_insert_le _ _).trans ?_) 1)
        have := two gs.1 lg p.1
        omega
  · refine ⟨fun l _ => ?_, fun l _ => ?_, le3⟩
    · show 0 ≤ b S0.M S0.w S0.z l / S0.n'
      exact div_nonneg (bn _) n0.le
    · show ({((true, l) : Elem)} : Finset Elem).card ≤ 4
      simp

/-- a term with a non-zero value uses only free elements -/
theorem free_of_term (S : State) (F : Finset Elem) (i0 : term S F ≠ 0) : ∀ el ∈ F, free S el := by
  intro el he
  have : S.ι el ≠ 0 := fun c => i0 (prod_eq_zero he c)
  unfold State.ι at this
  unfold free
  obtain ⟨c, x⟩ := el
  cases c
  · simp only [Bool.false_eq_true, if_false] at this ⊢
    change (if x ∈ S.avN then (S.A x)⁻¹ else 0) ≠ 0 at this
    by_contra n
    exact this (if_neg n)
  · simp only [if_true] at this ⊢
    change (if x ∈ S.avL then (b S.M S.w S.z x * S.s)⁻¹ else 0) ≠ 0 at this
    by_contra n
    exact this (if_neg n)

theorem coreBad_ok (S : State) (Xc : Finset ℤ) (F : Finset Elem) (i0 : term S F ≠ 0)
    (nb : ∀ el ∈ F, el ∉ Xc.image (fun l => ((true, l) : Elem))) : ∀ el ∈ F, ok Xc S el := by
  intro el he
  have fr := free_of_term S F i0 el he
  have n := nb el he
  unfold free at fr
  unfold ok
  obtain ⟨c, x⟩ := el
  cases c
  · simpa using fr
  · simp only [if_true] at fr ⊢
    exact ⟨fr, fun h => n (mem_image_of_mem _ h)⟩

/-! ### The weight of the terms with a given element -/

theorem at_le {I : Type} [DecidableEq I] (S : State) (Φ : CTest I) (el : Elem) (T : Finset I) (β P : ℝ)
    (P1 : 1 ≤ P) (ι0 : ∀ e, 0 ≤ S.ι e) (ι1 : ∀ e, S.ι e ≤ P) (c4 : ∀ j ∈ Φ.J, (Φ.F j).card ≤ 4)
    (κ0 : ∀ j ∈ Φ.J, 0 ≤ Φ.κ j) (κ1 : ∀ j ∈ Φ.J, Φ.κ j ≤ β) (β0 : 0 ≤ β)
    (sub : ∀ j ∈ Φ.J, el ∈ Φ.F j → j ∈ T) (cT : T.card ≤ 8) : Φ.at S el ≤ 8 * β * P^4 := by
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one P1
  unfold CTest.at
  have each : ∀ j ∈ Φ.J.filter (fun j => el ∈ Φ.F j), Φ.κ j * term S (Φ.F j) ≤ β * P^4 := by
    intro j hj
    have jJ := (mem_filter.1 hj).1
    refine mul_le_mul (κ1 j jJ) ?_ (prod_nonneg fun e _ => ι0 e) β0
    unfold term
    refine (prod_le_prod₀ (fun e _ => ι0 e) (fun e _ => ι1 e)).trans ?_
    rw [prod_const]
    exact pow_le_pow_right₀ P1 (c4 j jJ)
  refine (sum_le_card_nsmul _ _ _ each).trans ?_
  rw [nsmul_eq_mul]
  have : (Φ.J.filter (fun j => el ∈ Φ.F j)).card ≤ 8 :=
    (card_le_card fun j hj => sub j (mem_filter.1 hj).1 (mem_filter.1 hj).2).trans cT
  have c : ((Φ.J.filter (fun j => el ∈ Φ.F j)).card : ℝ) ≤ 8 := by exact_mod_cast this
  have := mul_le_mul_of_nonneg_right c (mul_nonneg β0 (pow_nonneg P0 4))
  linarith

theorem mem_lenEls {gs : List ℤ} {y : ℤ} {el : Elem} (h : el ∈ lenEls gs y) :
    el.1 = true ∧ ∃ g ∈ gs, y = g + el.2 ∨ y = g - el.2 := by
  unfold lenEls at h
  obtain ⟨g, hg, rfl⟩ := List.mem_map.1 (List.mem_toFinset.1 h)
  refine ⟨rfl, g, hg, ?_⟩
  show y = g + |y - g| ∨ y = g - |y - g|
  rcases abs_cases (y - g) with ⟨a, _⟩ | ⟨a, _⟩ <;> omega

/-- the values `g ± l` -/
def near2 (gs : List ℤ) (l : ℤ) : Finset ℤ := gs.toFinset.biUnion fun g => {g + l, g - l}

theorem card_near2 (gs : List ℤ) (lg : gs.length ≤ 2) (l : ℤ) : (near2 gs l).card ≤ 4 := by
  refine card_biUnion_le.trans ?_
  refine (sum_le_card_nsmul _ _ 2 fun g _ => card_le_two).trans ?_
  rw [smul_eq_mul]
  have := (List.toFinset_card_le gs).trans lg
  omega

theorem mem_near2 {gs : List ℤ} {y l g : ℤ} (hg : g ∈ gs) (h : y = g + l ∨ y = g - l) : y ∈ near2 gs l :=
  mem_biUnion.2 ⟨g, List.mem_toFinset.2 hg, by simpa using h⟩

/-- terms of a core test: at most 4 factors, weight between `0` and `1/z`, at most 8 of them through one element -/
structure Shape {I : Type} (Φ : CTest I) (β : ℝ) : Prop where
  c4 : ∀ j ∈ Φ.J, (Φ.F j).card ≤ 4
  κ0 : ∀ j ∈ Φ.J, 0 ≤ Φ.κ j
  κ1 : ∀ j ∈ Φ.J, Φ.κ j ≤ β
  few : ∀ el : Elem, ∃ T : Finset I, T.card ≤ 8 ∧ ∀ j ∈ Φ.J, el ∈ Φ.F j → j ∈ T

theorem coreShape (R : Room S0.M S0.w S0.z) (z1 : 1 ≤ S0.z)
    (zn : (S0.z:ℝ) ≤ S0.n') (t : Tc S0 G0) : Shape (coreT S0 G0 t) (1 / (S0.z:ℝ)) := by
  have w0 : 0 < S0.w := by have := R.zw; omega
  have zr : (0:ℝ) < S0.z := by exact_mod_cast (show 0 < S0.z by omega)
  have n0 : 0 < S0.n' := lt_of_lt_of_le zr zn
  have wr : (0:ℝ) < S0.w := by exact_mod_cast w0
  have zw : (S0.z:ℝ) ≤ S0.w := by exact_mod_cast R.zw.le
  have β0 : (0:ℝ) ≤ 1 / (S0.z:ℝ) := by positivity
  have kn : ∀ x y, 0 ≤ k S0.M S0.w S0.z x y := fun x y => by
    unfold k
    split
    · exact div_nonneg zero_le_one wr.le
    · exact le_rfl
  have trivial' : ∀ {J : Type}, Shape (⟨∅, fun _ => 0, fun _ => ∅⟩ : CTest J) (1 / (S0.z:ℝ)) := by
    intro J
    exact ⟨fun j h => (by simp at h), fun j h => (by simp at h), fun j h => (by simp at h),
      fun _ => ⟨∅, by simp, fun j h => (by simp at h)⟩⟩
  have nz : 1 / S0.n' ≤ 1 / (S0.z:ℝ) := one_div_le_one_div_of_le zr zn
  have two : ∀ (gs : List ℤ), gs.length ≤ 2 → ∀ y, (lenEls gs y).card ≤ 2 := fun gs lg y =>
    (List.toFinset_card_le _).trans (by simpa using lg)
  obtain ⟨gs, kd⟩ := t
  have lg := (opts_len G0 gs.2).1
  rcases kd with u | x | l | u
  · refine ⟨fun y _ => ?_, fun y _ => ?_, fun y hy => ?_,
      fun el => ⟨insert el.2 (near2 gs.1 el.2), ?_, fun y _ hy => ?_⟩⟩
    · exact (card_insert_le _ _).trans (by have := two gs.1 lg y; omega)
    · exact div_nonneg (mul_nonneg (by norm_num) (sum_nonneg fun _ _ => kn _ _)) n0.le
    · have yX : y ∈ X S0.M := (mem_filter.1 hy).1
      unfold X at yX
      have h1 := h_le_one R (mem_Ioo.1 yX).1 (mem_Ioo.1 yX).2
      exact (div_le_div_of_nonneg_right h1 n0.le).trans nz
    · have := card_near2 gs.1 lg el.2
      exact (card_insert_le _ _).trans (by omega)
    · rcases mem_insert.1 hy with h | h
      · have : el.2 = y := by rw [h]
        exact mem_insert.2 (Or.inl this.symm)
      · obtain ⟨_, g, hg, c⟩ := mem_lenEls h
        exact mem_insert_of_mem (mem_near2 hg c)
  · by_cases c : x.1 ∈ gs.1
    · have e : coreT S0 G0 (gs, .inr (.inl x)) = ⟨∅, fun _ => 0, fun _ => ∅⟩ := if_pos c
      rw [e]; exact trivial'
    · have e : coreT S0 G0 (gs, .inr (.inl x)) = testF S0 x.1 gs.1 := if_neg c
      rw [e]
      refine ⟨fun y _ => ?_, fun y _ => kn _ _, fun y _ => ?_,
        fun el => ⟨insert el.2 ({x.1 + el.2, x.1 - el.2} ∪ near2 gs.1 el.2), ?_, fun y _ hy => ?_⟩⟩
      · refine (card_insert_le _ _).trans (Nat.add_le_add_right ((card_insert_le _ _).trans ?_) 1)
        have := two gs.1 lg y
        omega
      · exact (k_le_w S0 w0 _ _).trans (one_div_le_one_div_of_le zr zw)
      · refine (card_insert_le _ _).trans (Nat.add_le_add_right ((card_union_le _ _).trans ?_) 1)
        have := card_near2 gs.1 lg el.2
        have : ({x.1 + el.2, x.1 - el.2} : Finset ℤ).card ≤ 2 := card_le_two
        omega
      · rcases mem_insert.1 hy with h | h
        · have : el.2 = y := by rw [h]
          exact mem_insert.2 (Or.inl this.symm)
        refine mem_insert_of_mem (mem_union.2 ?_)
        rcases mem_insert.1 h with h | h
        · left
          have : el.2 = |x.1 - y| := by rw [h]
          rw [mem_insert, mem_singleton, this]
          rcases abs_cases (x.1 - y) with ⟨a, _⟩ | ⟨a, _⟩
          exacts [Or.inr (by rw [a]; ring), Or.inl (by rw [a]; ring)]
        · obtain ⟨_, g, hg, c⟩ := mem_lenEls h
          exact Or.inr (mem_near2 hg c)
  · by_cases c : l.1 ∈ gs.1 ∨ S0.M - l.1 ∈ gs.1 ∨ S0.M - l.1 ≤ S0.z
    · have e : coreT S0 G0 (gs, .inr (.inr (.inl l))) = (⟨∅, fun _ => 0, fun _ => ∅⟩ : CTest (ℤ × ℤ)) := if_pos c
      rw [e]; exact trivial'
    · have e : coreT S0 G0 (gs, .inr (.inr (.inl l))) = testH S0 l.1 gs.1 := if_neg c
      rw [e]
      push Not at c
      have l0 : 0 < l.1 := by
        have := l.2
        unfold X at this
        exact (mem_Ioo.1 this).1
      have bge := b_ge R l0 c.2.2
      have bpos : 0 < b S0.M S0.w S0.z l.1 := lt_of_lt_of_le (div_pos zr wr) bge
      refine ⟨fun p _ => ?_, fun p _ => div_nonneg (kn _ _) bpos.le, fun p _ => ?_, fun el => ?_⟩
      · refine (card_insert_le _ _).trans (Nat.add_le_add_right ((card_insert_le _ _).trans ?_) 1)
        have := two gs.1 lg p.1
        omega
      · show k S0.M S0.w S0.z p.1 p.2 / b S0.M S0.w S0.z l.1 ≤ 1 / (S0.z:ℝ)
        rw [div_le_iff₀ bpos]
        refine (k_le_w S0 w0 _ _).trans ?_
        have := mul_le_mul_of_nonneg_left bge β0
        refine le_trans (le_of_eq ?_) this
        field_simp
      set T : Finset (ℤ × ℤ) := ({el.2} : Finset ℤ) ×ˢ {el.2 + l.1, el.2 - l.1}
        ∪ ({el.2 + l.1, el.2 - l.1} : Finset ℤ) ×ˢ {el.2} with hT
      set T' : Finset (ℤ × ℤ) := (near2 gs.1 el.2).biUnion fun a => ({a} : Finset ℤ) ×ˢ {a + l.1, a - l.1} with hT'
      refine ⟨if el.1 then T' else T, ?_, fun p hp hy => ?_⟩
      · split
        · rw [hT']
          refine card_biUnion_le.trans ?_
          refine (sum_le_card_nsmul _ _ 2 fun a _ => ?_).trans ?_
          · rw [card_product, card_singleton, one_mul]; exact card_le_two
          · rw [smul_eq_mul]
            have := card_near2 gs.1 lg el.2
            omega
        · rw [hT]
          refine (card_union_le _ _).trans ?_
          rw [card_product, card_product, card_singleton, one_mul, mul_one]
          have : ({el.2 + l.1, el.2 - l.1} : Finset ℤ).card ≤ 2 := card_le_two
          omega
      · have dist : |p.1 - p.2| = l.1 := (mem_filter.1 hp).2.1
        have d : p.1 = p.2 + l.1 ∨ p.1 = p.2 - l.1 := by
          rcases (abs_eq l0.le).1 dist with a | a <;> omega
        have other : ∀ a b : ℤ, (a = b + l.1 ∨ a = b - l.1) → b = a + l.1 ∨ b = a - l.1 := by
          intro a b h; omega
        rcases mem_insert.1 hy with h | h
        · have h1 : el.1 = false := by rw [h]
          have h2 : el.2 = p.1 := by rw [h]
          rw [h1, if_neg Bool.false_ne_true, hT]
          refine mem_union_left _ (mem_product.2 ⟨mem_singleton.2 h2.symm, ?_⟩)
          rw [mem_insert, mem_singleton, h2]
          exact other _ _ d
        rcases mem_insert.1 h with h | h
        · have h1 : el.1 = false := by rw [h]
          have h2 : el.2 = p.2 := by rw [h]
          rw [h1, if_neg Bool.false_ne_true, hT]
          refine mem_union_right _ (mem_product.2 ⟨?_, mem_singleton.2 h2.symm⟩)
          rw [mem_insert, mem_singleton, h2]
          exact d
        · obtain ⟨h1, g, hg, c'⟩ := mem_lenEls h
          rw [h1, if_pos rfl, hT']
          refine mem_biUnion.2 ⟨p.1, mem_near2 hg c', mem_product.2 ⟨mem_singleton_self _, ?_⟩⟩
          rw [mem_insert, mem_singleton]
          exact other _ _ d
  · refine ⟨fun y _ => (by
      show ({((true, y) : Elem)} : Finset Elem).card ≤ 4
      simp), fun y _ => div_nonneg (sum_nonneg fun _ _ => kn _ _) n0.le, fun y hy => ?_,
      fun el => ⟨{el.2}, by simp, fun y _ hy => ?_⟩⟩
    · have yI : y ∈ Ioo 0 S0.M := (mem_filter.1 hy).1
      have h1 := b_le_one R (mem_Ioo.1 yI).1
      exact (div_le_div_of_nonneg_right h1 n0.le).trans nz
    · have : el = (true, y) := mem_singleton.1 hy
      rw [this]
      exact mem_singleton_self y


theorem coreAt (S : State) (P : ℝ) (P1 : 1 ≤ P) (R : Room S0.M S0.w S0.z) (z1 : 1 ≤ S0.z)
    (zn : (S0.z:ℝ) ≤ S0.n') (I : Inv S0 G0 S P)
    (t : Tc S0 G0) (el : Elem) : (coreT S0 G0 t).at S el ≤ 8 * (1 / (S0.z:ℝ)) * P^4 := by
  have zr : (0:ℝ) < S0.z := by exact_mod_cast (show 0 < S0.z by omega)
  have P0 : S.env.Pos := pos_of S0 G0 S P R z1 (lt_of_lt_of_le zr zn) I
  classical
  have H := coreShape S0 G0 R z1 zn t
  obtain ⟨T, cT, sub⟩ := H.few el
  refine at_le S _ el T _ P P1 (fun e => ?_) (fun e => ?_) H.c4 H.κ0 H.κ1 (by positivity) sub cT
  · unfold State.ι; split
    exacts [P0.ιL _, P0.ιN _]
  · unfold State.ι; split
    exacts [I.ιL _, I.ιN _]

end TwoStars
