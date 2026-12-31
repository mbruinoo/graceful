import TwoStars.StartClose

/-!
# Lemma 4 for `R` and `F_x`
-/

open Finset

namespace TwoStars

open Env State

variable (B : Start)

/-- what the parameters of the start satisfy; `G0` are the numbers of `S` -/
structure Setup (B : Start) (G0 : Finset ℤ) (P : ℝ) : Prop where
  ok : B.Ok
  z1 : 1 ≤ B.z
  wz : 4 * B.z + 8 ≤ B.w
  w8 : 8 ≤ B.w
  big : 8 * B.w ≤ B.M
  outc : B.out.card ≤ 4
  ξpos : 0 < B.ξ
  P1 : 1 ≤ P
  Pξ : 2 ≤ P * B.ξ
  Pz : (B.w:ℝ) ≤ P * B.ξ * B.z
  G : ∀ g ∈ G0, B.M ≤ 4 * g ∧ 4 * g ≤ 3 * B.M

/-- the values to avoid -/
def Vb : Finset ℤ := B.out ∪ B.out.image (fun v => B.M - v) ∪ {0, B.M / 2}

theorem card_Vb (h : B.out.card ≤ 4) : (Vb B).card ≤ 10 := by
  unfold Vb
  have a := card_union_le (B.out ∪ B.out.image (fun v => B.M - v)) ({0, B.M / 2} : Finset ℤ)
  have b := card_union_le B.out (B.out.image (fun v => B.M - v))
  have c := card_image_le (s := B.out) (f := fun v => B.M - v)
  have d : ({0, B.M / 2} : Finset ℤ).card ≤ 2 := card_le_two
  omega

variable {B} {G0 : Finset ℤ} {P : ℝ}

theorem in_Xn (S : Setup B G0 P) {u : ℤ} (u0 : 0 ≤ u) (uM : u < B.M) (h : u ∉ Vb B) : u ∈ B.Xn ∧ 0 < u := by
  unfold Vb at h
  rw [mem_union, mem_union, not_or, not_or, mem_insert, mem_singleton, not_or] at h
  obtain ⟨⟨o1, o2⟩, n0, nh⟩ := h
  have pos : 0 < u := by omega
  have even := S.ok.even
  refine ⟨mem_filter.2 ⟨?_, ?_, ?_⟩, pos⟩
  · unfold X; exact mem_Ioo.2 ⟨pos, uM⟩
  · unfold Start.fold
    intro c
    rcases le_total u (B.M - u) with a | a
    · rw [min_eq_left a] at c; exact o1 c
    · rw [min_eq_right a] at c
      exact o2 (mem_image.2 ⟨B.M - u, c, by ring⟩)
  · omega

theorem b_near (S : Setup B G0 P) {l : ℤ} (l0 : 0 < l) (h : B.w ≤ B.M - l) : 1 - 1 / (B.w:ℝ) ≤ b B.M B.w B.z l := by
  have wz := S.wz
  have z1 := S.z1
  obtain ⟨n, e, h1, _⟩ := b_count S.ok.room l0 (by omega : B.z < B.M - l)
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by omega)
  rw [e, min_eq_right h] at *
  rw [le_div_iff₀ w0, sub_mul, one_mul, one_div_mul_cancel w0.ne']
  have : B.w ≤ (n:ℤ) + 1 := by omega
  have : (B.w:ℝ) ≤ (n:ℝ) + 1 := by exact_mod_cast this
  linarith

/-- availability and chance of one element -/
theorem elem_facts (S : Setup B G0 P) (el : Elem) (x : el.2 ∈ B.Xn) (far : el.1 = true → B.z < B.M - el.2) :
    0 < A0 B el ∧ (A0 B el)⁻¹ ≤ P ∧ 1 ≤ (A0 B el)⁻¹ * B.pe el ∧ (A0 B el)⁻¹ * B.pe el ≤ 1 + 2 / (B.w:ℝ) := by
  have xX := Xn_X B x
  unfold X at xX
  obtain ⟨x0, xM⟩ := mem_Ioo.1 xX
  have ξ0 := S.ξpos
  have w8 := S.w8
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by omega)
  have w8' : (8:ℝ) ≤ B.w := by exact_mod_cast w8
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one S.P1
  have two : (0:ℝ) ≤ 2 / (B.w:ℝ) := by positivity
  obtain ⟨c, u⟩ := el
  cases c
  · have f := Start.fold_range S.ok x
    have f' : 0 < B.fold u ∧ 2 * B.fold u < B.M := f
    have cy := Start.cy_range S.ok (y := B.fold u) (by omega)
    have A : A0 B (false, u) = B.ξ * (1 - B.cy (B.fold u) / 2) := rfl
    have pe : B.pe (false, u) = B.ξ * (1 - B.cy (B.fold u) / 2) := rfl
    have half : B.ξ / 2 ≤ A0 B (false, u) := by
      rw [A]
      have := mul_le_mul_of_nonneg_left (show 1/2 ≤ 1 - B.cy (B.fold u) / 2 by linarith [cy.2]) ξ0.le
      linarith
    have Apos : 0 < A0 B (false, u) := lt_of_lt_of_le (by linarith) half
    refine ⟨Apos, ?_, ?_, ?_⟩
    · rw [inv_le_iff_one_le_mul₀ Apos]
      have := mul_le_mul_of_nonneg_left half P0
      have := S.Pξ
      linarith
    · rw [pe, ← A, inv_mul_cancel₀ Apos.ne']
    · rw [pe, ← A, inv_mul_cancel₀ Apos.ne']; linarith
  · have f : B.z < B.M - u := far rfl
    have bg := b_ge S.ok.room x0 f
    have zw : (0:ℝ) < (B.z:ℝ) / B.w := div_pos (by exact_mod_cast (show 0 < B.z by have := S.z1; omega)) w0
    have bp : 0 < b B.M B.w B.z u := lt_of_lt_of_le zw bg
    have A : A0 B (true, u) = b B.M B.w B.z u * B.ξ := rfl
    have Apos : 0 < A0 B (true, u) := by rw [A]; exact mul_pos bp ξ0
    have inv : (A0 B (true, u))⁻¹ ≤ P := by
      rw [inv_le_iff_one_le_mul₀ Apos, A]
      have h1 : (B.z:ℝ) / B.w * B.ξ ≤ b B.M B.w B.z u * B.ξ := mul_le_mul_of_nonneg_right bg ξ0.le
      have h2 := mul_le_mul_of_nonneg_left h1 P0
      refine le_trans ?_ h2
      rw [show P * ((B.z:ℝ) / B.w * B.ξ) = P * B.ξ * B.z / B.w by ring, le_div_iff₀ w0, one_mul]
      exact S.Pz
    refine ⟨Apos, inv, ?_⟩
    have pe : B.pe (true, u) = if B.M / 2 < u then B.ξ * b B.M B.w B.z (B.M - (B.M - u)) else B.ξ := rfl
    by_cases c : B.M / 2 < u
    · have : B.pe (true, u) = A0 B (true, u) := by
        rw [pe, if_pos c, A, sub_sub_cancel, mul_comm]
      rw [this, inv_mul_cancel₀ Apos.ne']
      exact ⟨le_rfl, by linarith⟩
    · have ev := S.ok.even
      have bw := S.big
      have low := b_near S x0 (show B.w ≤ B.M - u by omega)
      have b1 := b_le_one S.ok.room (M := B.M) (w := B.w) (z := B.z) x0
      have e : (A0 B (true, u))⁻¹ * B.pe (true, u) = (b B.M B.w B.z u)⁻¹ := by
        rw [pe, if_neg c, A]
        have := bp.ne'
        have := ξ0.ne'
        field_simp
      rw [e]
      refine ⟨one_le_inv_iff₀.2 ⟨bp, b1⟩, ?_⟩
      rw [inv_le_iff_one_le_mul₀ bp]
      have h1 := mul_le_mul_of_nonneg_left low (show (0:ℝ) ≤ 1 + 2 / (B.w:ℝ) by linarith)
      refine le_trans ?_ h1
      have e2 : (1 + 2 / (B.w:ℝ)) * (1 - 1 / B.w) = 1 + (B.w - 2) / B.w^2 := by
        have := w0.ne'
        field_simp
        ring
      rw [e2]
      have : (0:ℝ) ≤ (B.w - 2) / B.w^2 := div_nonneg (by linarith) (sq_nonneg _)
      linarith

/-- a product of at most four ratios -/
theorem ratio_prod (S : Setup B G0 P) (F : Finset Elem) (c4 : F.card ≤ 4)
    (h : ∀ el ∈ F, el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2)) :
    |(∏ el ∈ F, (A0 B el)⁻¹ * B.pe el) - 1| ≤ 32 / (B.w:ℝ) := by
  have w8 := S.w8
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by omega)
  have w8' : (8:ℝ) ≤ B.w := by exact_mod_cast w8
  set a : ℝ := 2 / (B.w:ℝ) with ha
  have a0 : 0 ≤ a := by positivity
  have a1 : a ≤ 1/4 := by rw [ha, div_le_iff₀ w0]; linarith
  have lo : 1 ≤ ∏ el ∈ F, (A0 B el)⁻¹ * B.pe el := by
    have := prod_le_prod₀ (s := F) (f := fun _ => (1:ℝ)) (g := fun el => (A0 B el)⁻¹ * B.pe el)
      (fun _ _ => zero_le_one) (fun el he => (elem_facts S el (h el he).1 (h el he).2).2.2.1)
    simpa using this
  have hi : ∏ el ∈ F, (A0 B el)⁻¹ * B.pe el ≤ (1 + a) ^ 4 := by
    have := prod_le_prod₀ (s := F) (f := fun el => (A0 B el)⁻¹ * B.pe el) (g := fun _ => 1 + a)
      (fun el he => le_trans zero_le_one (elem_facts S el (h el he).1 (h el he).2).2.2.1)
      (fun el he => (elem_facts S el (h el he).1 (h el he).2).2.2.2)
    rw [prod_const] at this
    exact this.trans (pow_le_pow_right₀ (by linarith) c4)
  have p4 : (1 + a) ^ 4 ≤ 1 + 16 * a := by
    have a2 : a^2 ≤ a * (1/4) := by rw [sq]; exact mul_le_mul_of_nonneg_left a1 a0
    have a3 : a^3 ≤ a * (1/16) := by
      have := mul_le_mul_of_nonneg_right a2 a0
      nlinarith
    have a4 : a^4 ≤ a * (1/64) := by
      have := mul_le_mul_of_nonneg_right a3 a0
      nlinarith
    have e : (1 + a) ^ 4 = 1 + 4*a + 6*a^2 + 4*a^3 + a^4 := by ring
    rw [e]; linarith
  have e : 16 * a = 32 / (B.w:ℝ) := by rw [ha]; ring
  rw [abs_of_nonneg (by linarith)]
  linarith

/-- the event form of Lemma 4 for one test -/
def Near0 {I : Type} (B : Start) (n' : ℝ) (q : ℕ) (Φ : CTest I) (φ t W P e : ℝ) : Prop :=
  ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
    ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0)
      ≤ 2 * Real.exp (-(t^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (W * P^4)))))
    ∧ ∀ ω, ¬ Bd ω → |Φ.ev (state0 B ω n' q ∅ ∅) - φ| ≤ e

theorem state_ι_bounds (S : Setup B G0 P) (ω : B.Ω) (n' : ℝ) (q : ℕ) (el : Elem) :
    0 ≤ (state0 B ω n' q ∅ ∅).ι el ∧ (state0 B ω n' q ∅ ∅).ι el ≤ P := by
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one S.P1
  have key : ∀ el : Elem, el.2 ∈ B.Xn → (el.1 = true → B.z < B.M - el.2) → 0 ≤ (A0 B el)⁻¹ ∧ (A0 B el)⁻¹ ≤ P := by
    intro el x f
    have := elem_facts S el x f
    exact ⟨(inv_pos.2 this.1).le, this.2.1⟩
  obtain ⟨c, u⟩ := el
  unfold State.ι
  cases c
  · change 0 ≤ (if u ∈ B.Xn.filter (fun x => B.avail ω (false, x) ∧ x ∉ (∅ : Finset ℤ)) then (A0 B (false, u))⁻¹ else 0)
      ∧ (if u ∈ B.Xn.filter (fun x => B.avail ω (false, x) ∧ x ∉ (∅ : Finset ℤ)) then (A0 B (false, u))⁻¹ else 0) ≤ P
    split
    · next m => exact key (false, u) (mem_filter.1 m).1 (fun h => Bool.noConfusion h)
    · exact ⟨le_rfl, P0⟩
  · change 0 ≤ (if u ∈ B.Xn.filter (fun l => B.avail ω (true, l) ∧ B.z < B.M - l ∧ l ∉ (∅ : Finset ℤ))
        then (A0 B (true, u))⁻¹ else 0)
      ∧ (if u ∈ B.Xn.filter (fun l => B.avail ω (true, l) ∧ B.z < B.M - l ∧ l ∉ (∅ : Finset ℤ))
        then (A0 B (true, u))⁻¹ else 0) ≤ P
    split
    · next m => exact key (true, u) (mem_filter.1 m).1 (fun _ => (mem_filter.1 m).2.2.1)
    · exact ⟨le_rfl, P0⟩

/-- two values in `(0, M)` with the same fold pair are equal or add to `M` -/
theorem fold_eq {u v : ℤ} (h : B.fold u = B.fold v) : u = v ∨ u + v = B.M := by
  unfold Start.fold at h
  omega

/-- the facts about the lengths from a number to the numbers `cs`, away from the bad values -/
theorem good_R (S : Setup B G0 P) (gs : List ℤ) (grng : ∀ g ∈ gs, 0 < g ∧ g < B.M) (y : ℤ)
    (y0 : 0 < y) (yM : y < B.M) (far : ∀ g ∈ gs, B.z < B.M - |y - g|) (nb : y ∉ Bad B.M (Vb B) gs.toFinset) :
    (∀ el ∈ insert ((false, y) : Elem) (lenEls gs y), el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2))
      ∧ (∀ el ∈ insert ((false, y) : Elem) (lenEls gs y), ∀ el' ∈ insert ((false, y) : Elem) (lenEls gs y),
          B.fold el.2 = B.fold el'.2 → el = el') := by
  have rng : ∀ c ∈ gs.toFinset, 0 < c ∧ c < B.M := fun c hc => grng c (List.mem_toFinset.1 hc)
  obtain ⟨yV, one, two⟩ := not_Bad B.M nb rng y0 yM
  have yXn := (in_Xn S y0.le yM yV).1
  have len : ∀ el ∈ lenEls gs y, el.1 = true ∧ ∃ g ∈ gs, el.2 = |y - g| := by
    intro el h
    unfold lenEls at h
    obtain ⟨g, hg, rfl⟩ := List.mem_map.1 (List.mem_toFinset.1 h)
    exact ⟨rfl, g, hg, rfl⟩
  have lenX : ∀ g ∈ gs, |y - g| ∈ B.Xn ∧ B.z < B.M - |y - g| := by
    intro g hg
    have gt := List.mem_toFinset.2 hg
    have c := rng g gt
    have l0 := abs_nonneg (y - g)
    have lM : |y - g| < B.M := by rw [abs_lt]; omega
    exact ⟨(in_Xn S l0 lM (one g gt).1).1, far g hg⟩
  refine ⟨fun el h => ?_, fun el h el' h' e => ?_⟩
  · rcases mem_insert.1 h with h | h
    · subst h; exact ⟨yXn, fun c => Bool.noConfusion c⟩
    · obtain ⟨c, g, hg, v⟩ := len el h
      rw [v]; exact ⟨(lenX g hg).1, fun _ => (lenX g hg).2⟩
  · have ee := fold_eq e
    rcases mem_insert.1 h with h | h <;> rcases mem_insert.1 h' with h' | h'
    · rw [h, h']
    · obtain ⟨_, g, hg, v⟩ := len el' h'
      have o := one g (List.mem_toFinset.2 hg)
      rw [h, v] at ee
      simp only at ee
      rcases ee with a | a
      · exact absurd a o.2.1
      · exact absurd a o.2.2
    · obtain ⟨_, g, hg, v⟩ := len el h
      have o := one g (List.mem_toFinset.2 hg)
      rw [h', v] at ee
      simp only at ee
      rcases ee with a | a
      · exact absurd a.symm o.2.1
      · exact absurd ((add_comm _ _).trans a) o.2.2
    · obtain ⟨c1, g, hg, v⟩ := len el h
      obtain ⟨c2, g', hg', v'⟩ := len el' h'
      rw [v, v'] at ee
      by_cases gg : g = g'
      · exact Prod.ext (c1.trans c2.symm) (by rw [v, v', gg])
      have t := two g (List.mem_toFinset.2 hg) g' (List.mem_toFinset.2 hg') gg
      rcases ee with a | a
      · exact absurd a t.1
      · exact absurd a t.2

/-! ## `R` and `F_x` at the start -/

theorem card_Bad_le (h : B.out.card ≤ 4) (cs : Finset ℤ) (c3 : cs.card ≤ 3) : (Bad B.M (Vb B) cs).card ≤ 103 := by
  refine (card_Bad B.M (Vb B) cs).trans ?_
  have v := card_Vb B h
  have a : cs.card * (2 + 2 * (Vb B).card) ≤ 3 * 22 := Nat.mul_le_mul c3 (by omega)
  have b : cs.card * cs.card * 3 ≤ 3 * 3 * 3 := Nat.mul_le_mul_right _ (Nat.mul_le_mul c3 c3)
  omega

theorem G_rng (S : Setup B G0 P) {g : ℤ} (h : g ∈ G0) : 0 < g ∧ g < B.M := by
  have := S.G g h
  have := S.big
  have := S.w8
  omega

theorem G_far (S : Setup B G0 P) {g y : ℤ} (h : g ∈ G0) (y0 : 0 < y) (yM : y < B.M) : B.z < B.M - |y - g| := by
  have G := S.G g h
  have : |y - g| ≤ 3 * B.M / 4 := by rw [abs_le]; omega
  have := S.big; have := S.wz; have := S.z1; have := S.w8
  omega

/-- the error allowed for one core test at the start -/
noncomputable def e0 (B : Start) (P t : ℝ) : ℝ := t + 96 / (B.w:ℝ) + 103 * ((1 / (B.z:ℝ)) * (P^4 + 1)) + 103 * (1 / (B.z:ℝ))

theorem start_R (S : Setup B G0 P) (n' : ℝ) (q : ℕ) (ω0 : B.Ω) (zn : (B.z:ℝ) ≤ n')
    (total : n' = ∑ x ∈ X B.M, h B.M B.w B.z x) (gs : {gs // gs ∈ opts G0}) (t : ℝ) (t0 : 0 ≤ t) :
    Near0 B n' q (testR (state0 B ω0 n' q ∅ ∅) gs.1) 1 t 3 P (e0 B P t) := by
  classical
  set S0 := state0 B ω0 n' q ∅ ∅ with hS0
  have R : Room S0.M S0.w S0.z := S.ok.room
  have z1 : 1 ≤ S0.z := S.z1
  have zr : (0:ℝ) < B.z := by exact_mod_cast (show 0 < B.z by have := S.z1; omega)
  have n0 : 0 < n' := lt_of_lt_of_le zr zn
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by have := S.w8; omega)
  obtain ⟨lg, gnd, gG⟩ := opts_len G0 gs.2
  have H : Shape (testR S0 gs.1) (1 / (B.z:ℝ)) := coreShape S0 G0 R z1 zn (gs, .inl ())
  set Φ := testR S0 gs.1 with hΦ
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one S.P1
  have β0 : (0:ℝ) < 1 / (B.z:ℝ) := by positivity
  have yr : ∀ y ∈ Φ.J, 0 < y ∧ y < B.M := by
    intro y hy
    have : y ∈ X B.M := (mem_filter.1 hy).1
    unfold X at this
    exact mem_Ioo.1 this
  set good := Φ.J.filter (fun y => y ∉ Bad B.M (Vb B) gs.1.toFinset) with hgood
  have cb := card_Bad_le S.outc gs.1.toFinset ((List.toFinset_card_le _).trans (by omega))
  have el : ∀ y ∈ good, (∀ el ∈ Φ.F y, el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2))
      ∧ (∀ el ∈ Φ.F y, ∀ el' ∈ Φ.F y, B.fold el.2 = B.fold el'.2 → el = el') := by
    intro y hy
    obtain ⟨yJ, nb⟩ := mem_filter.1 hy
    have r := yr y yJ
    exact good_R S gs.1 (fun g hg => G_rng S (gG g hg)) y r.1 r.2 (fun g hg => G_far S (gG g hg) r.1 r.2) nb
  have total1 : ∑ y ∈ X B.M, h B.M B.w B.z y / n' = 1 := by
    rw [← sum_div, ← total, div_self n0.ne']
  have κval : ∀ y, Φ.κ y = h B.M B.w B.z y / n' := fun _ => rfl
  have κnn : ∀ y ∈ X B.M, 0 ≤ h B.M B.w B.z y / n' := by
    intro y _
    refine div_nonneg (mul_nonneg (by norm_num) (sum_nonneg fun x _ => ?_)) n0.le
    unfold k; split
    · exact div_nonneg zero_le_one w0.le
    · exact le_rfl
  have JX : Φ.J ⊆ X B.M := filter_subset _ _
  have κle : ∑ y ∈ Φ.J, Φ.κ y ≤ 3 := by
    have := sum_le_sum_of_subset_of_nonneg JX (f := fun y => h B.M B.w B.z y / n') fun y hy _ => κnn y hy
    rw [total1] at this
    exact this.trans (by norm_num)
  have κnear : |∑ y ∈ Φ.J, Φ.κ y - 1| ≤ 103 * (1 / (B.z:ℝ)) := by
    have split : ∑ y ∈ Φ.J, Φ.κ y + ∑ y ∈ X B.M \ Φ.J, h B.M B.w B.z y / n' = 1 := by
      rw [← total1, add_comm]
      exact sum_sdiff JX
    have sub : X B.M \ Φ.J ⊆ Bad B.M (Vb B) gs.1.toFinset := by
      intro y hy
      obtain ⟨yX, nJ⟩ := mem_sdiff.1 hy
      by_contra nb
      have r : 0 < y ∧ y < B.M := by unfold X at yX; exact mem_Ioo.1 yX
      obtain ⟨_, _, two⟩ := not_Bad B.M nb (fun c hc => G_rng S (gG c (List.mem_toFinset.1 hc))) r.1 r.2
      refine nJ (mem_filter.2 ⟨yX, ?_⟩)
      refine (List.nodup_map_iff_inj_on gnd).2 fun g hg g' hg' e => ?_
      by_contra ne
      exact (two g (List.mem_toFinset.2 hg) g' (List.mem_toFinset.2 hg') ne).1 e
    have le : ∑ y ∈ X B.M \ Φ.J, h B.M B.w B.z y / n' ≤ 103 * (1 / (B.z:ℝ)) := by
      have : ∀ y ∈ X B.M \ Φ.J, h B.M B.w B.z y / n' ≤ 1 / (B.z:ℝ) := by
        intro y hy
        have yX := (mem_sdiff.1 hy).1
        unfold X at yX
        have h1 := h_le_one S.ok.room (mem_Ioo.1 yX).1 (mem_Ioo.1 yX).2
        exact (div_le_div_of_nonneg_right h1 n0.le).trans (one_div_le_one_div_of_le zr zn)
      refine (sum_le_card_nsmul _ _ _ this).trans ?_
      rw [nsmul_eq_mul]
      refine mul_le_mul_of_nonneg_right ?_ β0.le
      exact_mod_cast (card_le_card sub).trans cb
    have nn : 0 ≤ ∑ y ∈ X B.M \ Φ.J, h B.M B.w B.z y / n' :=
      sum_nonneg fun y hy => κnn y (mem_sdiff.1 hy).1
    rw [abs_le]; constructor <;> linarith
  obtain ⟨Bd, inst, pr, near⟩ := start_close B S.ok n' q Φ good (filter_subset _ _) 103
    ⟨Bad B.M (Vb B) gs.1.toFinset, cb, fun j jJ ng _ => by
      by_contra c
      exact ng (mem_filter.2 ⟨jJ, c⟩)⟩
    (1 / (B.z:ℝ)) P (32 / (B.w:ℝ)) β0.le S.P1 (by positivity) H
    (fun j hj e he => by
      have := (el j hj).1 e he
      have f := elem_facts S e this.1 this.2
      exact ⟨f.1, f.2.1⟩)
    (fun j hj e he => (el j hj).1 e he)
    (fun j hj => (el j hj).2)
    (fun j hj => ratio_prod S _ (H.c4 j (mem_filter.1 hj).1) (el j hj).1)
    (fun ω e => (state_ι_bounds S ω n' q e).2) (fun ω e => (state_ι_bounds S ω n' q e).1)
    3 (by norm_num) κle t t0 β0
  refine ⟨Bd, inst, pr, fun ω hω => ?_⟩
  have a := near ω hω
  have e : 32 / (B.w:ℝ) * 3 = 96 / B.w := by ring
  rw [e] at a
  have tri := abs_sub_le (Φ.ev (state0 B ω n' q ∅ ∅)) (∑ y ∈ Φ.J, Φ.κ y) 1
  unfold e0
  push_cast at a
  linarith

theorem start_F (S : Setup B G0 P) (n' : ℝ) (q : ℕ) (ω0 : B.Ω) (zn : (B.z:ℝ) ≤ n')
    (gs : {gs // gs ∈ opts G0}) (x : ℤ) (xX : x ∈ X B.M) (xg : x ∉ gs.1) (t : ℝ) (t0 : 0 ≤ t) :
    Near0 B n' q (testF (state0 B ω0 n' q ∅ ∅) x gs.1) (2 * h B.M B.w B.z x) t 3 P (e0 B P t) := by
  classical
  set S0 := state0 B ω0 n' q ∅ ∅ with hS0
  have R : Room S0.M S0.w S0.z := S.ok.room
  have z1 : 1 ≤ S0.z := S.z1
  have zr : (0:ℝ) < B.z := by exact_mod_cast (show 0 < B.z by have := S.z1; omega)
  have w0 : (0:ℝ) < B.w := by exact_mod_cast (show 0 < B.w by have := S.w8; omega)
  obtain ⟨lg, gnd, gG⟩ := opts_len G0 gs.2
  have H : Shape (testF S0 x gs.1) (1 / (B.z:ℝ)) := by
    have := coreShape S0 G0 R z1 zn (gs, .inr (.inl ⟨x, xX⟩))
    have e : coreT S0 G0 (gs, .inr (.inl ⟨x, xX⟩)) = testF S0 x gs.1 := if_neg xg
    rwa [e] at this
  set Φ := testF S0 x gs.1 with hΦ
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one S.P1
  have β0 : (0:ℝ) < 1 / (B.z:ℝ) := by positivity
  have xr : 0 < x ∧ x < B.M := by unfold X at xX; exact mem_Ioo.1 xX
  have yr : ∀ y ∈ Φ.J, 0 < y ∧ y < B.M := by
    intro y hy
    have : y ∈ X B.M := (mem_filter.1 hy).1
    unfold X at this
    exact mem_Ioo.1 this
  have κval : ∀ y, Φ.κ y = k B.M B.w B.z x y := fun _ => rfl
  have crng : ∀ c ∈ x :: gs.1, 0 < c ∧ c < B.M := by
    intro c hc
    rcases List.mem_cons.1 hc with h | h
    · exact h ▸ xr
    · exact G_rng S (gG c h)
  set cs := (x :: gs.1).toFinset with hcs
  have cb := card_Bad_le S.outc cs ((List.toFinset_card_le _).trans (by simp; omega))
  set good := Φ.J.filter (fun y => Φ.κ y ≠ 0 ∧ y ∉ Bad B.M (Vb B) cs) with hgood
  have Feq : ∀ y, Φ.F y = insert (false, y) (lenEls (x :: gs.1) y) := by
    intro y
    show insert ((false, y) : Elem) (insert (true, |x - y|) (lenEls gs.1 y))
      = insert (false, y) (lenEls (x :: gs.1) y)
    unfold lenEls
    rw [List.map_cons, List.toFinset_cons, abs_sub_comm]
  have el : ∀ y ∈ good, (∀ el ∈ Φ.F y, el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2))
      ∧ (∀ el ∈ Φ.F y, ∀ el' ∈ Φ.F y, B.fold el.2 = B.fold el'.2 → el = el') := by
    intro y hy
    obtain ⟨yJ, κ0, nb⟩ := mem_filter.1 hy
    have r := yr y yJ
    have adj : Adj B.M B.w B.z x y := by
      by_contra c
      exact κ0 (by rw [κval]; exact if_neg c)
    have far : ∀ g ∈ x :: gs.1, B.z < B.M - |y - g| := by
      intro g hg
      rcases List.mem_cons.1 hg with h | h
      · rw [h, abs_sub_comm]; exact adj.2.2
      · exact G_far S (gG g h) r.1 r.2
    rw [Feq]
    exact good_R S (x :: gs.1) crng y r.1 r.2 far nb
  have JX : Φ.J ⊆ X B.M := filter_subset _ _
  have kn : ∀ y, 0 ≤ k B.M B.w B.z x y := fun y => by
    unfold k; split
    · exact div_nonneg zero_le_one w0.le
    · exact le_rfl
  have total2 : ∑ y ∈ X B.M, k B.M B.w B.z x y = 2 * h B.M B.w B.z x := by unfold h; ring
  have h1 := h_le_one S.ok.room xr.1 xr.2
  have κle : ∑ y ∈ Φ.J, Φ.κ y ≤ 3 := by
    have := sum_le_sum_of_subset_of_nonneg JX (f := fun y => k B.M B.w B.z x y) fun y _ _ => kn y
    rw [total2] at this
    exact this.trans (by linarith)
  have κnear : |∑ y ∈ Φ.J, Φ.κ y - 2 * h B.M B.w B.z x| ≤ 103 * (1 / (B.z:ℝ)) := by
    have split : ∑ y ∈ Φ.J, Φ.κ y + ∑ y ∈ X B.M \ Φ.J, k B.M B.w B.z x y = 2 * h B.M B.w B.z x := by
      rw [← total2, add_comm]
      exact sum_sdiff JX
    have sub : X B.M \ Φ.J ⊆ Bad B.M (Vb B) cs := by
      intro y hy
      obtain ⟨yX, nJ⟩ := mem_sdiff.1 hy
      by_contra nb
      have r : 0 < y ∧ y < B.M := by unfold X at yX; exact mem_Ioo.1 yX
      obtain ⟨_, _, two⟩ := not_Bad B.M nb (fun c hc => crng c (List.mem_toFinset.1 hc)) r.1 r.2
      refine nJ (mem_filter.2 ⟨yX, ?_⟩)
      have nd : (x :: gs.1).Nodup := List.nodup_cons.2 ⟨xg, gnd⟩
      have e : |x - y| :: Env.lens gs.1 y = (x :: gs.1).map fun g => |y - g| := by
        rw [List.map_cons, abs_sub_comm]; rfl
      rw [e]
      refine (List.nodup_map_iff_inj_on nd).2 fun g hg g' hg' e => ?_
      by_contra ne
      exact (two g (List.mem_toFinset.2 hg) g' (List.mem_toFinset.2 hg') ne).1 e
    have le : ∑ y ∈ X B.M \ Φ.J, k B.M B.w B.z x y ≤ 103 * (1 / (B.z:ℝ)) := by
      have zw : (B.z:ℝ) ≤ B.w := by exact_mod_cast S.ok.room.zw.le
      have : ∀ y ∈ X B.M \ Φ.J, k B.M B.w B.z x y ≤ 1 / (B.z:ℝ) := by
        intro y _
        refine le_trans ?_ (one_div_le_one_div_of_le zr zw)
        unfold k; split
        · exact le_rfl
        · exact div_nonneg zero_le_one w0.le
      refine (sum_le_card_nsmul _ _ _ this).trans ?_
      rw [nsmul_eq_mul]
      refine mul_le_mul_of_nonneg_right ?_ β0.le
      exact_mod_cast (card_le_card sub).trans cb
    have nn : 0 ≤ ∑ y ∈ X B.M \ Φ.J, k B.M B.w B.z x y := sum_nonneg fun y _ => kn y
    rw [abs_le]; constructor <;> linarith
  obtain ⟨Bd, inst, pr, near⟩ := start_close B S.ok n' q Φ good (filter_subset _ _) 103
    ⟨Bad B.M (Vb B) cs, cb, fun j jJ ng k0 => by
      by_contra c
      exact ng (mem_filter.2 ⟨jJ, k0, c⟩)⟩
    (1 / (B.z:ℝ)) P (32 / (B.w:ℝ)) β0.le S.P1 (by positivity) H
    (fun j hj e he => by
      have := (el j hj).1 e he
      have f := elem_facts S e this.1 this.2
      exact ⟨f.1, f.2.1⟩)
    (fun j hj e he => (el j hj).1 e he)
    (fun j hj => (el j hj).2)
    (fun j hj => ratio_prod S _ (H.c4 j (mem_filter.1 hj).1) (el j hj).1)
    (fun ω e => (state_ι_bounds S ω n' q e).2) (fun ω e => (state_ι_bounds S ω n' q e).1)
    3 (by norm_num) κle t t0 β0
  refine ⟨Bd, inst, pr, fun ω hω => ?_⟩
  have a := near ω hω
  have e : 32 / (B.w:ℝ) * 3 = 96 / B.w := by ring
  rw [e] at a
  have tri := abs_sub_le (Φ.ev (state0 B ω n' q ∅ ∅)) (∑ y ∈ Φ.J, Φ.κ y) (2 * h B.M B.w B.z x)
  unfold e0
  push_cast at a
  linarith

end TwoStars
