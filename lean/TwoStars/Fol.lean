import TwoStars.Low

/-!
# The special and parity tests (follower tests), and their floors at the start
-/

open Finset

namespace TwoStars

open Env State

variable (B : Start) (G0 : Finset ℤ)

/-- the numbers a special node may touch -/
def G1 : Finset ℤ := G0 ∪ {0, B.M, B.M + 2, 2}

/-- which special or parity test: the numbers touched, `R` or `F_x`, and the parity allowed -/
abbrev Fk := {gs // gs ∈ opts (G1 B G0)} × (Unit ⊕ {x // x ∈ X B.M}) × Option (Fin 2)

def parOk (o : Option (Fin 2)) (y : ℤ) : Prop := ∀ r ∈ o, y % 2 = ((r : ℕ) : ℤ)

instance (o : Option (Fin 2)) (y : ℤ) : Decidable (parOk o y) := by unfold parOk; infer_instance

noncomputable def folBase (S : State) (gs : List ℤ) : Unit ⊕ {x // x ∈ X B.M} → CTest ℤ
  | .inl _ => testR S gs
  | .inr x => if x.1 ∈ gs then ⟨∅, fun _ => 0, fun _ => ∅⟩ else testF S x.1 gs

/-- the test as a core-shaped test -/
noncomputable def folC (S : State) (t : Fk B G0) : CTest ℤ :=
  ⟨(folBase B S t.1.1 t.2.1).J.filter (parOk t.2.2), (folBase B S t.1.1 t.2.1).κ, (folBase B S t.1.1 t.2.1).F⟩

/-- the floor of the test at the start -/
noncomputable def folφ (t : Fk B G0) : ℝ :=
  match t.2.1, t.2.2 with
  | .inl _, none => 7/8
  | .inl _, some _ => 1/16
  | .inr x, none => if x.1 ∈ t.1.1 then 0 else 3/4
  | .inr x, some _ => if x.1 ∈ t.1.1 then 0 else 1/4

/-- the further largeness needed for the floors -/
structure Setup1 (P : ℝ) : Prop extends Setup B G0 P where
  small : 64 * (2 * B.z + 120) ≤ B.w

/-- the values of `y` to avoid for the numbers `cs` -/
def Ex (cs : Finset ℤ) : Finset ℤ :=
  Vb B ∪ cs.biUnion (fun c => insert c ((Vb B).image (fun v => c + v) ∪ (Vb B).image (fun v => c - v)))
    ∪ (cs ×ˢ cs).image (fun p => (p.1 + p.2) / 2)

theorem card_Ex (h : B.out.card ≤ 4) (cs : Finset ℤ) (c3 : cs.card ≤ 3) : (Ex B cs).card ≤ 100 := by
  have v := card_Vb B h
  unfold Ex
  refine (card_union_le _ _).trans ?_
  refine le_trans (Nat.add_le_add_right (card_union_le _ _) _) ?_
  have a : (cs.biUnion fun c => insert c ((Vb B).image (fun v => c + v) ∪ (Vb B).image (fun v => c - v))).card
      ≤ cs.card * 21 := by
    refine card_biUnion_le.trans ?_
    refine (sum_le_card_nsmul _ _ 21 fun c _ => ?_).trans (by rw [smul_eq_mul])
    refine (card_insert_le _ _).trans ?_
    refine le_trans (Nat.add_le_add_right (card_union_le _ _) _) ?_
    have x := card_image_le (s := Vb B) (f := fun v => c + v)
    have y := card_image_le (s := Vb B) (f := fun v => c - v)
    omega
  have b : ((cs ×ˢ cs).image fun p => (p.1 + p.2) / 2).card ≤ cs.card * cs.card :=
    card_image_le.trans (by rw [card_product])
  have c : cs.card * cs.card ≤ 3 * 3 := Nat.mul_le_mul c3 c3
  omega

theorem not_Ex {cs : Finset ℤ} {y : ℤ} (h : y ∉ Ex B cs) :
    y ∉ Vb B ∧ (∀ c ∈ cs, 0 < |y - c| ∧ |y - c| ∉ Vb B) ∧ ∀ c ∈ cs, ∀ c' ∈ cs, c ≠ c' → |y - c| ≠ |y - c'| := by
  unfold Ex at h
  rw [mem_union, mem_union, not_or, not_or] at h
  obtain ⟨⟨h1, h2⟩, h3⟩ := h
  have near : ∀ c ∈ cs, y ≠ c ∧ ∀ v ∈ Vb B, y ≠ c + v ∧ y ≠ c - v := by
    intro c hc
    refine ⟨fun e => h2 (mem_biUnion.2 ⟨c, hc, by rw [e]; exact mem_insert_self _ _⟩), fun v hv => ⟨?_, ?_⟩⟩
    · exact fun e => h2 (mem_biUnion.2 ⟨c, hc, mem_insert_of_mem (mem_union_left _ (mem_image.2 ⟨v, hv, e.symm⟩))⟩)
    · exact fun e => h2 (mem_biUnion.2 ⟨c, hc, mem_insert_of_mem (mem_union_right _ (mem_image.2 ⟨v, hv, e.symm⟩))⟩)
  refine ⟨h1, fun c hc => ?_, fun c hc c' hc' ne e => ?_⟩
  · obtain ⟨n, f⟩ := near c hc
    refine ⟨abs_pos.2 (sub_ne_zero.2 n), fun m => ?_⟩
    have a := f _ m
    rcases abs_choice (y - c) with q | q
    · exact a.1 (by omega)
    · exact a.2 (by omega)
  · refine h3 (mem_image.2 ⟨(c, c'), mem_product.2 ⟨hc, hc'⟩, ?_⟩)
    rcases abs_eq_abs.1 e with q | q
    · exact absurd (show c = c' by omega) ne
    · show (c + c') / 2 = y
      omega

/-- half of an interval has a given parity -/
theorem card_par (a b : ℤ) (r : Fin 2) :
    b - a - 2 ≤ 2 * (((Ioo a b).filter fun y => y % 2 = ((r:ℕ):ℤ)).card : ℤ) := by
  have r2 : ((r:ℕ):ℤ) = 0 ∨ ((r:ℕ):ℤ) = 1 := by have := r.2; omega
  set f : ℤ := a + 1 + ((((r:ℕ):ℤ) - (a+1)) % 2) with hf
  set n : ℕ := ((b - f + 1) / 2).toNat with hn
  have sub : (range n).image (fun j : ℕ => f + 2 * (j:ℤ)) ⊆ (Ioo a b).filter fun y => y % 2 = ((r:ℕ):ℤ) := by
    intro y hy
    obtain ⟨j, hj, rfl⟩ := mem_image.1 hy
    have := mem_range.1 hj
    refine mem_filter.2 ⟨mem_Ioo.2 ⟨by omega, by omega⟩, by omega⟩
  have c := card_le_card sub
  rw [card_image_of_injective _ (fun i j h => by simpa using h), card_range] at c
  omega

theorem parOk_none (y : ℤ) : parOk none y := fun r h => by simp at h

theorem Shape.filter {I : Type} {Φ : CTest I} {β : ℝ} (H : Shape Φ β) (p : I → Prop) [DecidablePred p] :
    Shape (⟨Φ.J.filter p, Φ.κ, Φ.F⟩ : CTest I) β where
  c4 j hj := H.c4 j (mem_filter.1 hj).1
  κ0 j hj := H.κ0 j (mem_filter.1 hj).1
  κ1 j hj := H.κ1 j (mem_filter.1 hj).1
  few el := by
    obtain ⟨T, c, sub⟩ := H.few el
    exact ⟨T, c, fun j hj h => sub j (mem_filter.1 hj).1 h⟩

variable {B G0} {P : ℝ}

/-- the facts on `y` in the middle and away from the values to avoid -/
theorem mid_facts (S : Setup B G0 P) {cs : Finset ℤ} {y : ℤ} (y1 : B.z + 2 < y) (y2 : y < B.M - B.z - 2)
    (ny : y ∉ Ex B cs) (rng : ∀ c ∈ cs, 0 ≤ c ∧ c ≤ B.M + 2) (el : Elem)
    (he : el = (false, y) ∨ ∃ c ∈ cs, el = (true, |y - c|)) :
    el.2 ∈ B.Xn ∧ (el.1 = true → B.z < B.M - el.2) := by
  have z1 := S.z1
  have big := S.big; have := S.wz; have := S.w8
  obtain ⟨yV, len, _⟩ := not_Ex B ny
  rcases he with h | ⟨c, hc, h⟩
  · subst h
    exact ⟨(in_Xn S (by show 0 ≤ y; omega) (by show y < B.M; omega) yV).1, fun q => Bool.noConfusion q⟩
  · subst h
    obtain ⟨l0, lV⟩ := len c hc
    have c' := rng c hc
    have lM : |y - c| < B.M - B.z := by rw [abs_lt]; omega
    exact ⟨(in_Xn S l0.le (by omega) lV).1, fun _ => by show B.z < B.M - |y - c|; omega⟩

theorem lens_nodup {gs : List ℤ} (nd : gs.Nodup) {cs : Finset ℤ} (sub : ∀ g ∈ gs, g ∈ cs) {y : ℤ}
    (ny : y ∉ Ex B cs) : (Env.lens gs y).Nodup := by
  unfold Env.lens
  refine List.Nodup.map_on (fun g hg g' hg' e => ?_) nd
  by_contra ne
  exact (not_Ex B ny).2.2 g (sub g hg) g' (sub g' hg') ne e

/-- the general floor: a set `Y` of good values whose weight is enough -/
theorem fol_low (S : Setup B G0 P) (n' : ℝ) (q : ℕ) (ω0 : B.Ω) (zn : (B.z:ℝ) ≤ n')
    (Φ : CTest ℤ) (H : Shape Φ (1 / (B.z:ℝ))) (cs : Finset ℤ) (rng : ∀ c ∈ cs, 0 ≤ c ∧ c ≤ B.M + 2)
    (Fel : ∀ y, ∀ el ∈ Φ.F y, el = (false, y) ∨ ∃ c ∈ cs, el = (true, |y - c|))
    (W3 : ∑ j ∈ Φ.J, Φ.κ j ≤ 3) (Y : Finset ℤ) (YJ : Y ⊆ Φ.J)
    (Yg : ∀ y ∈ Y, B.z + 2 < y ∧ y < B.M - B.z - 2 ∧ y ∉ Ex B cs) (φ : ℝ) (φ0 : 0 ≤ φ)
    (floor : φ ≤ (1 - 32 / (B.w:ℝ)) * ∑ y ∈ Y, Φ.κ y) (w32 : 32 ≤ (B.w:ℝ)) (t : ℝ) (t0 : 0 ≤ t) :
    ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
      ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0)
        ≤ 2 * Real.exp (-(t^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (3 * P^4)))))
      ∧ ∀ ω, ¬ Bd ω → φ - t ≤ Φ.ev (state0 B ω n' q ∅ ∅) := by
  classical
  have zr : (0:ℝ) < B.z := by exact_mod_cast (show 0 < B.z by have := S.z1; omega)
  have β0 : (0:ℝ) < 1 / (B.z:ℝ) := by positivity
  have w0 : (0:ℝ) < B.w := by linarith
  set good := Φ.J.filter (fun y => B.z + 2 < y ∧ y < B.M - B.z - 2 ∧ y ∉ Ex B cs) with hgood
  have el : ∀ j ∈ good, ∀ e ∈ Φ.F j, e.2 ∈ B.Xn ∧ (e.1 = true → B.z < B.M - e.2) := by
    intro j hj e he
    obtain ⟨_, a, c, d⟩ := mem_filter.1 hj
    exact mid_facts S a c d rng e (Fel j e he)
  have η1 : 0 ≤ 1 - 32 / (B.w:ℝ) := by
    rw [sub_nonneg, div_le_one w0]; exact w32
  obtain ⟨Bd, inst, pr, low⟩ := low_close B S.ok n' q Φ good (filter_subset _ _)
    (1 / (B.z:ℝ)) P (32 / (B.w:ℝ)) β0.le S.P1 (by positivity) H
    (fun j hj e he => by
      have := el j hj e he
      have f := elem_facts S e this.1 this.2
      exact ⟨f.1, f.2.1⟩)
    el
    (fun j _ e he e' he' n1 n2 _ => by
      rcases Fel j e he with a | ⟨c, _, a⟩
      · rcases Fel j e' he' with b' | ⟨c', _, b'⟩
        · rw [a, b']
        · rw [b'] at n2; exact Bool.noConfusion n2
      · rw [a] at n1; exact Bool.noConfusion n1)
    (fun j hj => by
      have := abs_le.1 (ratio_prod S _ (H.c4 j (mem_filter.1 hj).1) (el j hj))
      linarith [this.1])
    (fun ω e => (state_ι_bounds S ω n' q e).1)
    3 (by norm_num) W3 t t0 β0
  refine ⟨Bd, inst, pr, fun ω hω => ?_⟩
  have a := low ω hω
  have sub : Y ⊆ good := fun y hy => mem_filter.2 ⟨YJ hy, Yg y hy⟩
  have le : ∑ y ∈ Y, Φ.κ y ≤ ∑ y ∈ good, Φ.κ y :=
    sum_le_sum_of_subset_of_nonneg sub fun j hj _ => H.κ0 j (mem_filter.1 hj).1
  have := mul_le_mul_of_nonneg_left le η1
  linarith

theorem Setup1.big1 (S : Setup1 B G0 P) : 64 * 122 ≤ B.w ∧ 8 * B.w ≤ B.M := by
  have := S.small
  have := S.z1
  exact ⟨by omega, S.big⟩

theorem G1_rng (S : Setup B G0 P) {c : ℤ} (h : c ∈ G1 B G0) : 0 ≤ c ∧ c ≤ B.M + 2 := by
  have big := S.big; have := S.w8
  unfold G1 at h
  rcases mem_union.1 h with h | h
  · have := G_rng S h; omega
  · simp only [mem_insert, mem_singleton] at h
    omega

/-- the floor of `R` -/
theorem fol_R (S : Setup1 B G0 P) (n' : ℝ) (q : ℕ) (ω0 : B.Ω) (zn : (B.z:ℝ) ≤ n')
    (total : n' = ∑ x ∈ X B.M, h B.M B.w B.z x) (gs : {gs // gs ∈ opts (G1 B G0)}) (o : Option (Fin 2))
    (t : ℝ) (t0 : 0 ≤ t) :
    ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
      ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0)
        ≤ 2 * Real.exp (-(t^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (3 * P^4)))))
      ∧ ∀ ω, ¬ Bd ω → folφ B G0 (gs, .inl (), o) - t
          ≤ (folC B G0 (state0 B ω0 n' q ∅ ∅) (gs, .inl (), o)).ev (state0 B ω n' q ∅ ∅) := by
  classical
  set S0 := state0 B ω0 n' q ∅ ∅ with hS0
  have R : Room S0.M S0.w S0.z := S.ok.room
  have z1 : 1 ≤ S0.z := S.z1
  have zr : (0:ℝ) < B.z := by exact_mod_cast (show 0 < B.z by have := S.z1; omega)
  have n0 : 0 < n' := lt_of_lt_of_le zr zn
  obtain ⟨w1, big⟩ := S.big1
  have small := S.small
  have zz := S.z1
  have wr : (7808:ℝ) ≤ B.w := by exact_mod_cast w1
  obtain ⟨len2, gnd, gG⟩ := opts_len (G1 B G0) gs.2
  set cs := gs.1.toFinset with hcs
  have rng : ∀ c ∈ cs, 0 ≤ c ∧ c ≤ B.M + 2 := fun c hc => G1_rng S.toSetup (gG c (List.mem_toFinset.1 hc))
  have c3 : cs.card ≤ 3 := (List.toFinset_card_le _).trans (len2.trans (by norm_num))
  have H : Shape (testR S0 gs.1) (1 / (B.z:ℝ)) := coreShape S0 (G1 B G0) R z1 zn (gs, .inl ())
  set Φ := folC B G0 S0 (gs, .inl (), o) with hΦ
  have HΦ : Shape Φ (1 / (B.z:ℝ)) := H.filter (parOk o)
  have hX : ∀ x ∈ X B.M, 1/4 ≤ h B.M B.w B.z x ∧ h B.M B.w B.z x ≤ 1 := fun x hx => by
    unfold X at hx
    exact ⟨h_ge S.ok.room S.wz (mem_Ioo.1 hx).1 (mem_Ioo.1 hx).2,
      h_le_one S.ok.room (mem_Ioo.1 hx).1 (mem_Ioo.1 hx).2⟩
  have hnn : ∀ x ∈ X B.M, 0 ≤ h B.M B.w B.z x / n' := fun x hx =>
    div_nonneg (le_trans (by norm_num) (hX x hx).1) n0.le
  have Xc : ((X B.M).card : ℤ) = B.M - 1 := by unfold X; rw [Int.card_Ioo]; omega
  have Xr : ((X B.M).card : ℝ) = (B.M:ℝ) - 1 := by exact_mod_cast Xc
  have Mr : (62000:ℝ) ≤ B.M := by exact_mod_cast (show (62000:ℤ) ≤ B.M by omega)
  have nlo : ((B.M:ℝ) - 1) / 4 ≤ n' := by
    have := sum_le_sum fun x hx => (hX x hx).1
    rw [sum_const, nsmul_eq_mul, Xr, ← total] at this
    linarith
  have nhi : n' ≤ (B.M:ℝ) - 1 := by
    have := sum_le_sum fun x hx => (hX x hx).2
    rw [sum_const, nsmul_eq_mul, Xr, ← total, mul_one] at this
    exact this
  have W3 : ∑ j ∈ Φ.J, Φ.κ j ≤ 3 := by
    have sub : Φ.J ⊆ X B.M := (filter_subset _ _).trans (filter_subset _ _)
    have all : ∑ x ∈ X B.M, h B.M B.w B.z x / n' = 1 := by rw [← sum_div, ← total, div_self n0.ne']
    change ∑ j ∈ Φ.J, h B.M B.w B.z j / n' ≤ 3
    have := sum_le_sum_of_subset_of_nonneg sub (f := fun x => h B.M B.w B.z x / n') fun x hx _ => hnn x hx
    linarith
  set Y := (Ioo (B.z+2) (B.M - B.z - 2)).filter (fun y => parOk o y ∧ y ∉ Ex B cs) with hY
  have Yg : ∀ y ∈ Y, B.z + 2 < y ∧ y < B.M - B.z - 2 ∧ y ∉ Ex B cs := fun y hy => by
    obtain ⟨a, _, c⟩ := mem_filter.1 hy
    exact ⟨(mem_Ioo.1 a).1, (mem_Ioo.1 a).2, c⟩
  have YX : Y ⊆ X B.M := fun y hy => by
    have := Yg y hy
    unfold X
    exact mem_Ioo.2 ⟨by omega, by omega⟩
  have YJ : Y ⊆ Φ.J := fun y hy => by
    refine mem_filter.2 ⟨mem_filter.2 ⟨YX hy, ?_⟩, (mem_filter.1 hy).2.1⟩
    exact lens_nodup gnd (fun g hg => List.mem_toFinset.2 hg) (Yg y hy).2.2
  have Fel : ∀ y, ∀ el ∈ Φ.F y, el = (false, y) ∨ ∃ c ∈ cs, el = (true, |y - c|) := by
    intro y el he
    change el ∈ insert ((false, y) : Elem) (lenEls gs.1 y) at he
    rcases mem_insert.1 he with a | a
    · exact Or.inl a
    · unfold lenEls at a
      obtain ⟨g, hg, v⟩ := List.mem_map.1 (List.mem_toFinset.1 a)
      exact Or.inr ⟨g, List.mem_toFinset.2 hg, v.symm⟩
  have cE := card_Ex B S.outc cs c3
  have sum4 : ∀ T : Finset ℤ, T ⊆ X B.M → (T.card:ℝ) * (1/4) / n' ≤ ∑ y ∈ T, h B.M B.w B.z y / n' := by
    intro T sub
    rw [← sum_div]
    refine div_le_div_of_nonneg_right ?_ n0.le
    have := sum_le_sum fun x hx => (hX x (sub hx)).1
    rwa [sum_const, nsmul_eq_mul] at this
  have floor : folφ B G0 (gs, .inl (), o) ≤ (1 - 32 / (B.w:ℝ)) * ∑ y ∈ Y, Φ.κ y := by
    change _ ≤ (1 - 32 / (B.w:ℝ)) * ∑ y ∈ Y, h B.M B.w B.z y / n'
    have f99 : (99:ℝ)/100 ≤ 1 - 32 / (B.w:ℝ) := by
      have : 32 / (B.w:ℝ) ≤ 1/100 := by rw [div_le_iff₀ (by linarith)]; linarith
      linarith
    have smallr : 64 * (2 * (B.z:ℝ) + 120) ≤ B.w := by exact_mod_cast small
    have bigr : 8 * (B.w:ℝ) ≤ B.M := by exact_mod_cast big
    have zr1 : (1:ℝ) ≤ B.z := by exact_mod_cast zz
    cases o with
    | none =>
      show (7:ℝ)/8 ≤ _
      have rest : ∑ y ∈ X B.M \ Y, h B.M B.w B.z y / n' ≤ (2 * (B.z:ℝ) + 110) / n' := by
        have sub : X B.M \ Y ⊆ Ioc 0 (B.z+2) ∪ Ico (B.M - B.z - 2) B.M ∪ Ex B cs := by
          intro y hy
          obtain ⟨a, b'⟩ := mem_sdiff.1 hy
          unfold X at a
          have a' := mem_Ioo.1 a
          rw [mem_union, mem_union, mem_Ioc, mem_Ico]
          by_cases c : y ∈ Ex B cs
          · exact Or.inr c
          refine Or.inl ?_
          by_contra d
          exact b' (mem_filter.2 ⟨mem_Ioo.2 ⟨by omega, by omega⟩, parOk_none y, c⟩)
        have card : ((X B.M \ Y).card : ℤ) ≤ 2 * B.z + 110 := by
          have c := card_le_card sub
          have c1 := card_union_le (Ioc 0 (B.z+2) ∪ Ico (B.M - B.z - 2) B.M) (Ex B cs)
          have c2 := card_union_le (Ioc 0 (B.z+2)) (Ico (B.M - B.z - 2) B.M)
          rw [Int.card_Ioc, Int.card_Ico] at c2
          omega
        have cardr : ((X B.M \ Y).card : ℝ) ≤ 2 * (B.z:ℝ) + 110 := by exact_mod_cast card
        rw [← sum_div]
        refine div_le_div_of_nonneg_right ?_ n0.le
        have := sum_le_sum fun x (hx : x ∈ X B.M \ Y) => (hX x (mem_sdiff.1 hx).1).2
        rw [sum_const, nsmul_eq_mul, mul_one] at this
        exact this.trans cardr
      have total1 : ∑ y ∈ X B.M, h B.M B.w B.z y / n' = 1 := by rw [← sum_div, ← total, div_self n0.ne']
      have split := sum_sdiff YX (f := fun y => h B.M B.w B.z y / n')
      have r2 : (2 * (B.z:ℝ) + 110) / n' ≤ 1/16 := by
        rw [div_le_iff₀ n0]
        linarith
      have : (15:ℝ)/16 ≤ ∑ y ∈ Y, h B.M B.w B.z y / n' := by linarith
      have := mul_le_mul f99 this (by norm_num) (by linarith)
      linarith
    | some r =>
      show (1:ℝ)/16 ≤ _
      have cnt : B.M - 2 * B.z - 6 - 200 ≤ 2 * (Y.card : ℤ) := by
        have a := card_par (B.z+2) (B.M - B.z - 2) r
        have sub : (Ioo (B.z+2) (B.M - B.z - 2)).filter (fun y => y % 2 = ((r:ℕ):ℤ)) ⊆ Y ∪ Ex B cs := by
          intro y hy
          obtain ⟨c, d⟩ := mem_filter.1 hy
          rw [mem_union]
          by_cases e : y ∈ Ex B cs
          · exact Or.inr e
          refine Or.inl (mem_filter.2 ⟨c, ?_, e⟩)
          intro r' hr
          obtain rfl : r' = r := by simpa [eq_comm] using hr
          exact d
        have c := card_le_card sub
        have c' := card_union_le Y (Ex B cs)
        omega
      have cntr : (B.M:ℝ) - 2 * (B.z:ℝ) - 206 ≤ 2 * (Y.card : ℝ) := by
        have : ((B.M - 2 * B.z - 6 - 200 : ℤ) : ℝ) ≤ ((2 * (Y.card : ℤ) : ℤ) : ℝ) := by exact_mod_cast cnt
        push_cast at this
        linarith
      have := sum4 Y YX
      have low : (1:ℝ)/10 ≤ (Y.card:ℝ) * (1/4) / n' := by
        rw [le_div_iff₀ n0]
        linarith
      have h1 : (1:ℝ)/10 ≤ ∑ y ∈ Y, h B.M B.w B.z y / n' := low.trans this
      have := mul_le_mul f99 h1 (by norm_num) (by linarith)
      linarith
  have φ0 : 0 ≤ folφ B G0 (gs, .inl (), o) := by cases o <;> (unfold folφ; norm_num)
  exact fol_low S.toSetup n' q ω0 zn Φ HΦ cs rng Fel W3 Y YJ Yg _ φ0 floor (by linarith) t t0

/-- the floor of `F_x` -/
theorem fol_F (S : Setup1 B G0 P) (n' : ℝ) (q : ℕ) (ω0 : B.Ω) (zn : (B.z:ℝ) ≤ n')
    (gs : {gs // gs ∈ opts (G1 B G0)}) (x : {x // x ∈ X B.M}) (o : Option (Fin 2)) (xg : x.1 ∉ gs.1)
    (t : ℝ) (t0 : 0 ≤ t) :
    ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
      ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0)
        ≤ 2 * Real.exp (-(t^2 / (2 * (6 * (32 * (1 / (B.z:ℝ)) * P^4) * (3 * P^4)))))
      ∧ ∀ ω, ¬ Bd ω → folφ B G0 (gs, .inr x, o) - t
          ≤ (folC B G0 (state0 B ω0 n' q ∅ ∅) (gs, .inr x, o)).ev (state0 B ω n' q ∅ ∅) := by
  classical
  set S0 := state0 B ω0 n' q ∅ ∅ with hS0
  have R : Room S0.M S0.w S0.z := S.ok.room
  have z1 : 1 ≤ S0.z := S.z1
  obtain ⟨w1, big⟩ := S.big1
  have small := S.small
  have zz := S.z1
  have wz := S.wz
  have even := S.ok.even
  have wr : (7808:ℝ) ≤ B.w := by exact_mod_cast w1
  have w0 : (0:ℝ) < B.w := by linarith
  obtain ⟨len2, gnd, gG⟩ := opts_len (G1 B G0) gs.2
  have xX : 0 < x.1 ∧ x.1 < B.M := by
    have := x.2
    unfold X at this
    exact mem_Ioo.1 this
  set cs := insert x.1 gs.1.toFinset with hcs
  have rng : ∀ c ∈ cs, 0 ≤ c ∧ c ≤ B.M + 2 := fun c hc => by
    rcases mem_insert.1 hc with a | a
    · subst a; omega
    · exact G1_rng S.toSetup (gG c (List.mem_toFinset.1 a))
  have c3 : cs.card ≤ 3 := (card_insert_le _ _).trans (Nat.succ_le_succ ((List.toFinset_card_le _).trans len2))
  have H : Shape (testF S0 x.1 gs.1) (1 / (B.z:ℝ)) := by
    have zn' : (S0.z:ℝ) ≤ S0.n' := zn
    have := coreShape S0 (G1 B G0) R z1 zn' (gs, .inr (.inl x))
    have e : coreT S0 (G1 B G0) (gs, .inr (.inl x)) = testF S0 x.1 gs.1 := if_neg xg
    rwa [e] at this
  set Φ := folC B G0 S0 (gs, .inr x, o) with hΦ
  have base : folBase B S0 gs.1 (.inr x) = testF S0 x.1 gs.1 := if_neg xg
  have ΦJ : Φ.J = (testF S0 x.1 gs.1).J.filter (parOk o) := by rw [hΦ]; unfold folC; rw [base]
  have Φκ : Φ.κ = fun y => k B.M B.w B.z x.1 y := by rw [hΦ]; unfold folC; rw [base]; rfl
  have ΦF : Φ.F = fun y => insert (false, y) (insert (true, |x.1 - y|) (lenEls gs.1 y)) := by
    rw [hΦ]; unfold folC; rw [base]; rfl
  have HΦ : Shape Φ (1 / (B.z:ℝ)) := by
    have e : Φ = ⟨(testF S0 x.1 gs.1).J.filter (parOk o), (testF S0 x.1 gs.1).κ, (testF S0 x.1 gs.1).F⟩ := by
      rw [hΦ]; unfold folC; rw [base]
    rw [e]; exact H.filter (parOk o)
  have knn : ∀ y, 0 ≤ k B.M B.w B.z x.1 y := fun y => by
    unfold k; split
    exacts [div_nonneg zero_le_one w0.le, le_rfl]
  have W3 : ∑ j ∈ Φ.J, Φ.κ j ≤ 3 := by
    have sub : Φ.J ⊆ X B.M := by rw [ΦJ]; exact (filter_subset _ _).trans (filter_subset _ _)
    rw [Φκ]
    have := sum_le_sum_of_subset_of_nonneg sub (f := fun y => k B.M B.w B.z x.1 y) fun y _ _ => knn y
    have e : ∑ y ∈ X B.M, k B.M B.w B.z x.1 y = 2 * h B.M B.w B.z x.1 := by unfold h; ring
    have := h_le_one S.ok.room xX.1 xX.2
    linarith
  set I : Finset ℤ := if 2 * x.1 ≤ B.M then Ioo (B.M - x.1 - B.w) (B.M - x.1 - B.z - 2)
    else Ioo (B.M - x.1 + B.z + 2) (B.M - x.1 + B.w) with hI
  have Ip : ∀ y ∈ I, B.z + 2 < y ∧ y < B.M - B.z - 2 ∧ |x.1 + y - B.M| < B.w ∧ B.z < B.M - |x.1 - y| := by
    intro y hy
    rw [hI] at hy
    split at hy
    · have a := mem_Ioo.1 hy
      have d : |x.1 - y| < B.M - B.z := by rw [abs_lt]; omega
      refine ⟨by omega, by omega, by rw [abs_lt]; omega, by omega⟩
    · have a := mem_Ioo.1 hy
      have d : |x.1 - y| < B.M - B.z := by rw [abs_lt]; omega
      refine ⟨by omega, by omega, by rw [abs_lt]; omega, by omega⟩
  set Y := I.filter (fun y => parOk o y ∧ y ∉ Ex B cs ∧ y ≠ x.1) with hY
  have Yg : ∀ y ∈ Y, B.z + 2 < y ∧ y < B.M - B.z - 2 ∧ y ∉ Ex B cs := fun y hy => by
    obtain ⟨a, _, c, _⟩ := mem_filter.1 hy
    exact ⟨(Ip y a).1, (Ip y a).2.1, c⟩
  have YJ : Y ⊆ Φ.J := fun y hy => by
    have yg := Yg y hy
    have yX : y ∈ X B.M := by unfold X; exact mem_Ioo.2 ⟨by omega, by omega⟩
    rw [ΦJ]
    refine mem_filter.2 ⟨mem_filter.2 ⟨yX, ?_⟩, (mem_filter.1 hy).2.1⟩
    have nd := lens_nodup (B := B) gnd (cs := cs) (fun g hg => mem_insert_of_mem (List.mem_toFinset.2 hg)) yg.2.2
    refine List.nodup_cons.2 ⟨fun m => ?_, nd⟩
    unfold Env.lens at m
    obtain ⟨g, hg, e⟩ := List.mem_map.1 m
    have ne : g ≠ x.1 := fun c => xg (c ▸ hg)
    refine (not_Ex B yg.2.2).2.2 g (mem_insert_of_mem (List.mem_toFinset.2 hg)) x.1 (mem_insert_self _ _) ne ?_
    rw [abs_sub_comm y x.1]; exact e
  have Fel : ∀ y, ∀ el ∈ Φ.F y, el = (false, y) ∨ ∃ c ∈ cs, el = (true, |y - c|) := by
    intro y el he
    rw [ΦF] at he
    rcases mem_insert.1 he with a | a
    · exact Or.inl a
    rcases mem_insert.1 a with a | a
    · exact Or.inr ⟨x.1, mem_insert_self _ _, by rw [a, abs_sub_comm]⟩
    · unfold lenEls at a
      obtain ⟨g, hg, v⟩ := List.mem_map.1 (List.mem_toFinset.1 a)
      exact Or.inr ⟨g, mem_insert_of_mem (List.mem_toFinset.2 hg), v.symm⟩
  have cE := card_Ex B S.outc cs c3
  have sumk : ∑ y ∈ Y, Φ.κ y = (Y.card : ℝ) / B.w := by
    rw [Φκ]
    have : ∀ y ∈ Y, k B.M B.w B.z x.1 y = 1 / (B.w:ℝ) := fun y hy => by
      obtain ⟨a, _, _, ne⟩ := mem_filter.1 hy
      unfold k
      exact if_pos ⟨ne.symm, (Ip y a).2.2.1, (Ip y a).2.2.2⟩
    rw [sum_congr rfl this, sum_const, nsmul_eq_mul, mul_one_div]
  have f99 : (99:ℝ)/100 ≤ 1 - 32 / (B.w:ℝ) := by
    have : 32 / (B.w:ℝ) ≤ 1/100 := by rw [div_le_iff₀ w0]; linarith
    linarith
  have floor : folφ B G0 (gs, .inr x, o) ≤ (1 - 32 / (B.w:ℝ)) * ∑ y ∈ Y, Φ.κ y := by
    rw [sumk]
    have smallr : 64 * (2 * (B.z:ℝ) + 120) ≤ B.w := by exact_mod_cast small
    have zr1 : (1:ℝ) ≤ B.z := by exact_mod_cast zz
    cases o with
    | none =>
      have e : folφ B G0 (gs, .inr x, none) = 3/4 := by
        show (if x.1 ∈ gs.1 then (0:ℝ) else 3/4) = 3/4
        rw [if_neg xg]
      rw [e]
      have cnt : B.w - B.z - 4 - 101 ≤ (Y.card : ℤ) := by
        have ci : B.w - B.z - 3 ≤ (I.card : ℤ) := by
          rw [hI]; split <;> rw [Int.card_Ioo] <;> omega
        have sub : I ⊆ Y ∪ insert x.1 (Ex B cs) := by
          intro y hy
          rw [mem_union, mem_insert]
          by_cases a : y = x.1
          · exact Or.inr (Or.inl a)
          by_cases c : y ∈ Ex B cs
          · exact Or.inr (Or.inr c)
          exact Or.inl (mem_filter.2 ⟨hy, parOk_none y, c, a⟩)
        have c := card_le_card sub
        have c' := card_union_le Y (insert x.1 (Ex B cs))
        have c'' := card_insert_le x.1 (Ex B cs)
        omega
      have cntr : (B.w:ℝ) - (B.z:ℝ) - 105 ≤ (Y.card : ℝ) := by
        have : ((B.w - B.z - 4 - 101 : ℤ) : ℝ) ≤ (((Y.card : ℤ)) : ℝ) := by exact_mod_cast cnt
        push_cast at this
        linarith
      have h1 : (9:ℝ)/10 ≤ (Y.card:ℝ) / B.w := by rw [le_div_iff₀ w0]; linarith
      have := mul_le_mul f99 h1 (by norm_num) (by linarith)
      linarith
    | some r =>
      have e : folφ B G0 (gs, .inr x, some r) = 1/4 := by
        show (if x.1 ∈ gs.1 then (0:ℝ) else 1/4) = 1/4
        rw [if_neg xg]
      rw [e]
      have cnt : B.w - B.z - 5 - 202 ≤ 2 * (Y.card : ℤ) := by
        have ci : B.w - B.z - 5 ≤ 2 * ((I.filter fun y => y % 2 = ((r:ℕ):ℤ)).card : ℤ) := by
          rw [hI]; split
          · have := card_par (B.M - x.1 - B.w) (B.M - x.1 - B.z - 2) r
            omega
          · have := card_par (B.M - x.1 + B.z + 2) (B.M - x.1 + B.w) r
            omega
        have sub : (I.filter fun y => y % 2 = ((r:ℕ):ℤ)) ⊆ Y ∪ insert x.1 (Ex B cs) := by
          intro y hy
          obtain ⟨hy, d⟩ := mem_filter.1 hy
          rw [mem_union, mem_insert]
          by_cases a : y = x.1
          · exact Or.inr (Or.inl a)
          by_cases c : y ∈ Ex B cs
          · exact Or.inr (Or.inr c)
          refine Or.inl (mem_filter.2 ⟨hy, ?_, c, a⟩)
          intro r' hr
          obtain rfl : r' = r := by simpa [eq_comm] using hr
          exact d
        have c := card_le_card sub
        have c' := card_union_le Y (insert x.1 (Ex B cs))
        have c'' := card_insert_le x.1 (Ex B cs)
        omega
      have cntr : (B.w:ℝ) - (B.z:ℝ) - 207 ≤ 2 * (Y.card : ℝ) := by
        have : ((B.w - B.z - 5 - 202 : ℤ) : ℝ) ≤ ((2 * (Y.card : ℤ) : ℤ) : ℝ) := by exact_mod_cast cnt
        push_cast at this
        linarith
      have h1 : (2:ℝ)/5 ≤ (Y.card:ℝ) / B.w := by rw [le_div_iff₀ w0]; linarith
      have := mul_le_mul f99 h1 (by norm_num) (by linarith)
      linarith
  have φ0 : 0 ≤ folφ B G0 (gs, .inr x, o) := by
    cases o <;> (show (0:ℝ) ≤ (if x.1 ∈ gs.1 then (0:ℝ) else _); rw [if_neg xg]; norm_num)
  exact fol_low S.toSetup n' q ω0 zn Φ HΦ cs rng Fel W3 Y YJ Yg _ φ0 floor (by linarith) t t0

end TwoStars
