import TwoStars.Local
import TwoStars.Fol
import TwoStars.Coincide

/-!
# The repair tests

A term asks some numbers to be in the zone and two numbers to hold cherries.  At the start it is a local test.
-/

open Finset

namespace TwoStars

open Env State

variable (B : Start)

/-- the terms of a repair test: the numbers `zs` of the zone and the two cherry numbers `a`, `b` -/
structure RepSpec where
  J : Finset ℤ
  zs : ℤ → List ℤ
  a : ℤ → ℤ
  b : ℤ → ℤ

namespace RepSpec

variable (T : RepSpec)

def zOn (ω : B.Ω) (y : ℤ) : Prop := y ∈ B.Xn ∧ B.at' ω y = 0

instance (ω : B.Ω) (y : ℤ) : Decidable (zOn B ω y) := by unfold zOn; infer_instance

def F (t : ℤ) : Finset (Env.Elem × Bool) := {((false, T.a t), true), ((false, T.b t), true)}

/-- the test, once the start has fixed the zone -/
noncomputable def tst (ω : B.Ω) (n : ℝ) : Tst :=
  ⟨T.J, fun t => if ∀ y ∈ T.zs t, zOn B ω y then 1 / n else 0, T.F⟩

/-- the factors as looks at fold pairs: `(false, y)` is `1[y ∈ Z]`, `(true, a)` is `V(a)` -/
noncomputable def fac (n' : ℝ) (q : ℕ) : Start.Fac (Bool × ℤ) where
  pos x := (B.fold x.2 - 1).toNat
  ok x o := if x.1 then B.freeAt (false, x.2) o else decide (o = 0)
  val x := if x.1 then (q:ℝ) * h B.M B.w B.z x.2 * (A0 B (false, x.2))⁻¹ / n' else 1

def LF (t : ℤ) : Finset (Bool × ℤ) := (T.zs t).toFinset.image (fun y => (false, y)) ∪ {(true, T.a t), (true, T.b t)}

/-- what the terms of a test have to satisfy -/
structure Good (K : ℕ) : Prop where
  zX : ∀ t ∈ T.J, ∀ y ∈ T.zs t, y ∈ B.Xn
  aX : ∀ t ∈ T.J, T.a t ∈ B.Xn
  bX : ∀ t ∈ T.J, T.b t ∈ B.Xn
  nd : ∀ t ∈ T.J, ((T.zs t ++ [T.a t, T.b t]).map B.fold).Nodup
  len : ∀ t ∈ T.J, (T.zs t).length ≤ 4
  few : ∀ i : ℕ, (T.J.filter fun t => ∃ y ∈ T.zs t ++ [T.a t, T.b t], (B.fold y - 1).toNat = i).card ≤ K

variable {T B} {K : ℕ}

theorem mem_LF {t : ℤ} {x : Bool × ℤ} (h : x ∈ T.LF t) :
    x.2 ∈ T.zs t ++ [T.a t, T.b t] ∧ (x.1 = false → x.2 ∈ T.zs t) ∧ (x.1 = true → x.2 = T.a t ∨ x.2 = T.b t) := by
  unfold LF at h
  rcases mem_union.1 h with h | h
  · obtain ⟨y, hy, rfl⟩ := mem_image.1 h
    have := List.mem_toFinset.1 hy
    exact ⟨List.mem_append_left _ this, fun _ => this, fun c => Bool.noConfusion c⟩
  · simp only [mem_insert, mem_singleton] at h
    rcases h with rfl | rfl
    · exact ⟨List.mem_append_right _ List.mem_cons_self, fun c => Bool.noConfusion c, fun _ => Or.inl rfl⟩
    · exact ⟨List.mem_append_right _ (List.mem_cons_of_mem _ List.mem_cons_self), fun c => Bool.noConfusion c,
        fun _ => Or.inr rfl⟩

theorem Xn_of (G : T.Good B K) {t : ℤ} (ht : t ∈ T.J) {y : ℤ} (h : y ∈ T.zs t ++ [T.a t, T.b t]) : y ∈ B.Xn := by
  rcases List.mem_append.1 h with h | h
  · exact G.zX t ht y h
  simp only [List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with rfl | rfl
  exacts [G.aX t ht, G.bX t ht]

theorem at_val {O : B.Ok} {y : ℤ} (hy : y ∈ B.Xn) (ω : B.Ω) :
    ∃ h : (B.fold y - 1).toNat < B.H, B.at' ω y = ω ⟨(B.fold y - 1).toNat, h⟩ := by
  have idx := (Start.fold_idx O hy).1
  exact ⟨idx, by unfold Start.at'; rw [dif_pos idx]⟩

/-- `V` at the start -/
theorem V0 {O : B.Ok} (n' : ℝ) (q : ℕ) {a : ℤ} (ha : a ∈ B.Xn) (ω : B.Ω) :
    (state0 B ω n' q ∅ ∅).val ((false, a), true)
      = Start.fv (fac B n' q) ω (true, a) := by
  obtain ⟨idx, e⟩ := at_val (O := O) ha ω
  change (if a ∈ (state0 B ω n' q ∅ ∅).cher then (1:ℝ) else 0) + (q:ℝ) * (state0 B ω n' q ∅ ∅).π a = _
  have c : a ∉ (state0 B ω n' q ∅ ∅).cher := by
    show a ∉ (∅ : Finset ℤ)
    simp
  rw [if_neg c, zero_add]
  unfold State.π Start.fv
  change (q:ℝ) * (h B.M B.w B.z a * (state0 B ω n' q ∅ ∅).env.ιN a / n') = _
  have pos : (fac B n' q).pos (true, a) < B.H := idx
  rw [dif_pos pos]
  have iota : (state0 B ω n' q ∅ ∅).env.ιN a = Start.ι0 (A0 B) ω (false, a) :=
    ι_state0 B ω n' q (false, a) (fun c => Bool.noConfusion c) (fun h => h.1)
  have av : B.avail ω (false, a) ↔ (fac B n' q).ok (true, a) (ω ⟨(fac B n' q).pos (true, a), pos⟩) = true := by
    change (a ∈ B.Xn ∧ B.freeAt (false, a) (B.at' ω a) = true) ↔ B.freeAt (false, a) (ω ⟨_, idx⟩) = true
    rw [e]
    exact ⟨fun h => h.2, fun h => ⟨ha, h⟩⟩
  rw [iota]
  unfold Start.ι0
  by_cases c : B.avail ω (false, a)
  · rw [if_pos c, if_pos (av.1 c)]
    change _ = (q:ℝ) * h B.M B.w B.z a * (A0 B (false, a))⁻¹ / n'
    ring
  · rw [if_neg c, if_neg fun x => c (av.2 x)]
    ring

/-- the test at the start is the local test -/
theorem ev0 (O : B.Ok) (G : T.Good B K) (n n' : ℝ) (q : ℕ) (ω : B.Ω) :
    (T.tst B ω n).ev (state0 B ω n' q ∅ ∅) = Start.lt_ (fac B n' q) T.J (fun _ => 1 / n) T.LF ω := by
  classical
  unfold Tst.ev Start.lt_
  refine sum_congr rfl fun t ht => ?_
  have nd := G.nd t ht
  have nd' : (T.zs t ++ [T.a t, T.b t]).Nodup := nd.of_map _
  obtain ⟨_, ab, disj⟩ := List.nodup_append.1 nd'
  have neab : T.a t ≠ T.b t := by simpa using ab
  -- the two sides of the product
  have disjL : Disjoint ((T.zs t).toFinset.image (fun y => ((false, y) : Bool × ℤ))) {(true, T.a t), (true, T.b t)} := by
    rw [disjoint_left]
    intro x hx hy
    obtain ⟨y, _, rfl⟩ := mem_image.1 hx
    simp at hy
  have pairne : ((true, T.a t) : Bool × ℤ) ≠ (true, T.b t) := fun e => neab (Prod.mk.inj e).2
  have Vne : (((false, T.a t), true) : Env.Elem × Bool) ≠ ((false, T.b t), true) := fun e =>
    neab (Prod.mk.inj (Prod.mk.inj e).1).2
  show (if ∀ y ∈ T.zs t, zOn B ω y then 1 / n else 0) * ∏ f ∈ T.F t, (state0 B ω n' q ∅ ∅).val f
    = 1 / n * ∏ x ∈ T.LF t, Start.fv (fac B n' q) ω x
  unfold F LF
  rw [prod_union disjL, prod_pair Vne, prod_pair pairne, prod_image fun a _ b _ e => (Prod.mk.inj e).2,
    V0 (O := O) n' q (G.aX t ht) ω, V0 (O := O) n' q (G.bX t ht) ω]
  have zf : ∀ y ∈ (T.zs t).toFinset, Start.fv (fac B n' q) ω (false, y) = if zOn B ω y then 1 else 0 := by
    intro y hy
    have yX := G.zX t ht y (List.mem_toFinset.1 hy)
    obtain ⟨idx, e⟩ := at_val (O := O) yX ω
    unfold Start.fv
    have pos : (fac B n' q).pos (false, y) < B.H := idx
    rw [dif_pos pos]
    refine if_congr ?_ rfl rfl
    change decide (ω ⟨_, idx⟩ = 0) = true ↔ _
    rw [decide_eq_true_iff, ← e]
    exact ⟨fun h => ⟨yX, h⟩, fun h => h.2⟩
  rw [prod_congr rfl zf]
  by_cases c : ∀ y ∈ T.zs t, zOn B ω y
  · rw [if_pos c, prod_eq_one fun y hy => if_pos (c y (List.mem_toFinset.1 hy))]
    ring
  · rw [if_neg c]
    push Not at c
    obtain ⟨y, hy, ny⟩ := c
    rw [prod_eq_zero (List.mem_toFinset.2 hy) (if_neg ny)]
    ring

theorem A0_num (a : ℤ) : A0 B (false, a) = B.pe (false, a) := rfl

/-- **the start**: a repair test is at least its floor, up to the deviation -/
theorem start_rep {G0 : Finset ℤ} {P : ℝ} (S : Setup B G0 P) (G : T.Good B K) (n n' : ℝ) (q : ℕ) (n0 : 0 < n)
    (n'0 : 0 < n') (qn : (q:ℝ) ≤ n') (hn : n' ≤ n) (K0 : 0 < K) (J0 : (T.J.card : ℝ) ≤ n) (t : ℝ) (t0 : 0 ≤ t) :
    ∃ Bd : B.Ω → Prop, ∃ _ : DecidablePred Bd,
      ex (indep B.prob) B.H (fun ω => if Bd ω then 1 else 0)
        ≤ 2 * Real.exp (-(t^2 / (2 * (8 * (K * P^2 / n) * P^2))))
      ∧ ∀ ω, ¬ Bd ω → (T.J.card : ℝ) * ((1 - B.ξ)^4 * ((q:ℝ) / (4 * n'))^2 / n) - t
          ≤ (T.tst B ω n).ev (state0 B ω n' q ∅ ∅) := by
  classical
  have O := S.ok
  have P0 : (0:ℝ) < P := lt_of_lt_of_le one_pos S.P1
  set Φ := fac B n' q with hΦ
  set κ : ℤ → ℝ := fun _ => 1 / n with hκ
  have hX : ∀ a ∈ B.Xn, 1/4 ≤ h B.M B.w B.z a ∧ h B.M B.w B.z a ≤ 1 := fun a ha => by
    have := Xn_X B ha
    unfold X at this
    exact ⟨h_ge O.room S.wz (mem_Ioo.1 this).1 (mem_Ioo.1 this).2,
      h_le_one O.room (mem_Ioo.1 this).1 (mem_Ioo.1 this).2⟩
  have Af : ∀ a ∈ B.Xn, 0 < A0 B (false, a) ∧ (A0 B (false, a))⁻¹ ≤ P := fun a ha => by
    have := elem_facts S (false, a) ha (fun c => Bool.noConfusion c)
    exact ⟨this.1, this.2.1⟩
  have V1 : ∀ a ∈ B.Xn, 0 ≤ Φ.val (true, a) ∧ Φ.val (true, a) ≤ P := fun a ha => by
    have h1 := hX a ha
    have A := Af a ha
    change 0 ≤ (q:ℝ) * h B.M B.w B.z a * (A0 B (false, a))⁻¹ / n'
      ∧ (q:ℝ) * h B.M B.w B.z a * (A0 B (false, a))⁻¹ / n' ≤ P
    have h0 : 0 ≤ h B.M B.w B.z a := le_trans (by norm_num) h1.1
    have i0 := (inv_pos.2 A.1).le
    refine ⟨div_nonneg (mul_nonneg (mul_nonneg (Nat.cast_nonneg _) h0) i0) n'0.le, ?_⟩
    rw [div_le_iff₀ n'0]
    have a1 : (q:ℝ) * h B.M B.w B.z a ≤ n' * 1 := mul_le_mul qn h1.2 h0 n'0.le
    have := mul_le_mul a1 A.2 i0 (by linarith)
    linarith
  have valx : ∀ j ∈ T.J, ∀ x ∈ T.LF j, 0 ≤ Φ.val x ∧ (x.1 = false → Φ.val x = 1) ∧ (x.1 = true → Φ.val x ≤ P) := by
    intro j hj x hx
    obtain ⟨c, y⟩ := x
    cases c
    · exact ⟨by change (0:ℝ) ≤ 1; norm_num, fun _ => rfl, fun c => Bool.noConfusion c⟩
    · have m := mem_LF hx
      have yX : y ∈ B.Xn := Xn_of G hj m.1
      exact ⟨(V1 y yX).1, fun c => Bool.noConfusion c, fun _ => (V1 y yX).2⟩
  have L : Start.LOk B Φ T.J κ T.LF := by
    refine ⟨fun j hj x hx => (valx j hj x hx).1, fun j hj x hx => ?_, fun _ _ => by positivity, fun j hj => ?_⟩
    · exact (Start.fold_idx O (Xn_of G hj (mem_LF hx).1)).1
    · unfold LF
      refine (card_union_le _ _).trans ?_
      have a := card_image_le (s := (T.zs j).toFinset) (f := fun y => ((false, y) : Bool × ℤ))
      have b' := List.toFinset_card_le (T.zs j)
      have c := card_le_two (a := ((true, T.a j) : Bool × ℤ)) (b := (true, T.b j))
      have := G.len j hj
      omega
  -- the size of a term
  have split : ∀ j ∈ T.J, ∏ x ∈ T.LF j, Φ.val x = Φ.val (true, T.a j) * Φ.val (true, T.b j) := by
    intro j hj
    have nd' : (T.zs j ++ [T.a j, T.b j]).Nodup := (G.nd j hj).of_map _
    have ab : T.a j ≠ T.b j := by simpa using (List.nodup_append.1 nd').2.1
    have d : Disjoint ((T.zs j).toFinset.image (fun y => ((false, y) : Bool × ℤ))) {(true, T.a j), (true, T.b j)} := by
      rw [disjoint_left]
      intro x hx hy
      obtain ⟨y, _, rfl⟩ := mem_image.1 hx
      simp at hy
    unfold LF
    rw [prod_union d, prod_pair (show ((true, T.a j) : Bool × ℤ) ≠ (true, T.b j) from fun e => ab (Prod.mk.inj e).2),
      prod_eq_one (s := (T.zs j).toFinset.image (fun y => ((false, y) : Bool × ℤ))) fun x hx => ?_, one_mul]
    obtain ⟨y, _, rfl⟩ := mem_image.1 hx
    rfl
  have top : ∀ j ∈ T.J, Start.ltop Φ κ T.LF j ≤ P^2 / n := by
    intro j hj
    unfold Start.ltop
    rw [split j hj]
    have a := V1 _ (G.aX j hj)
    have b' := V1 _ (G.bX j hj)
    change 1 / n * _ ≤ _
    rw [one_div_mul_eq_div, sq]
    exact div_le_div_of_nonneg_right (mul_le_mul a.2 b'.2 b'.1 P0.le) n0.le
  have top0 : ∀ j ∈ T.J, 0 ≤ Start.ltop Φ κ T.LF j := fun j hj =>
    mul_nonneg (L.κ j hj) (prod_nonneg fun x hx => L.val j hj x hx)
  have Kr : (0:ℝ) < K := by exact_mod_cast K0
  have dev := Start.local_dev Φ T.J κ T.LF O L (K * P^2 / n) (P^2) (by positivity) (by positivity)
    (fun i _ => by
      have sub : T.J.filter (fun j => ∃ x ∈ T.LF j, Φ.pos x = i)
          ⊆ T.J.filter (fun t => ∃ y ∈ T.zs t ++ [T.a t, T.b t], (B.fold y - 1).toNat = i) := by
        intro j hj
        obtain ⟨a, x, hx, e⟩ := mem_filter.1 hj
        exact mem_filter.2 ⟨a, x.2, (mem_LF hx).1, e⟩
      have c := (card_le_card sub).trans (G.few i)
      refine (sum_le_card_nsmul _ _ (P^2 / n) fun j hj => top j (mem_filter.1 hj).1).trans ?_
      rw [nsmul_eq_mul, mul_div_assoc]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast c) (by positivity))
    (by
      refine (sum_le_card_nsmul _ _ (P^2 / n) top).trans ?_
      rw [nsmul_eq_mul, mul_div_assoc', div_le_iff₀ n0, mul_comm (P^2)]
      exact mul_le_mul_of_nonneg_right J0 (sq_nonneg P))
    t t0
  refine ⟨fun ω => t ≤ |Start.lt_ Φ T.J κ T.LF ω - ex (indep B.prob) B.H (Start.lt_ Φ T.J κ T.LF)|,
    fun _ => Real.decidableLE _ _, dev, fun ω hω => ?_⟩
  push Not at hω
  rw [ev0 O G n n' q ω]
  have ξ1 : 0 ≤ 1 - B.ξ := by have := O.ξ1; linarith
  have mean : (T.J.card : ℝ) * ((1 - B.ξ)^4 * ((q:ℝ) / (4 * n'))^2 / n)
      ≤ ex (indep B.prob) B.H (Start.lt_ Φ T.J κ T.LF) := by
    have lin : ex (indep B.prob) B.H (Start.lt_ Φ T.J κ T.LF)
        = ∑ j ∈ T.J, κ j * ex (indep B.prob) B.H (fun ω => ∏ x ∈ T.LF j, Start.fv Φ ω x) := by
      unfold Start.lt_
      rw [ex_sum]
      exact sum_congr rfl fun j _ => ex_mul_left _ _ _
    rw [lin, ← nsmul_eq_mul]
    refine card_nsmul_le_sum _ _ _ fun j hj => ?_
    have nd := G.nd j hj
    have nd' : (T.zs j ++ [T.a j, T.b j]).Nodup := nd.of_map _
    have inj : ∀ x ∈ T.LF j, ∀ y ∈ T.LF j, Φ.pos x = Φ.pos y → x = y := by
      intro x hx y hy e
      have xm := (mem_LF hx).1
      have ym := (mem_LF hy).1
      have fx := Start.fold_range O (Xn_of G hj xm)
      have fy := Start.fold_range O (Xn_of G hj ym)
      have fe : B.fold x.2 = B.fold y.2 := by
        change (B.fold x.2 - 1).toNat = (B.fold y.2 - 1).toNat at e
        omega
      have v : x.2 = y.2 := List.inj_on_of_nodup_map nd xm ym fe
      have d := (List.nodup_append.1 nd').2.2
      obtain ⟨c, u⟩ := x
      obtain ⟨c', u'⟩ := y
      simp only at v
      subst v
      cases c <;> cases c'
      · rfl
      · have h1 := (mem_LF hx).2.1 rfl
        have h2 := (mem_LF hy).2.2 rfl
        exact absurd rfl (d u h1 u (by simpa using h2))
      · have h1 := (mem_LF hy).2.1 rfl
        have h2 := (mem_LF hx).2.2 rfl
        exact absurd rfl (d u h1 u (by simpa using h2))
      · rfl
    rw [Start.term_mean_local Φ T.J κ T.LF L hj inj]
    have ab : T.a j ≠ T.b j := by simpa using (List.nodup_append.1 nd').2.1
    have d : Disjoint ((T.zs j).toFinset.image (fun y => ((false, y) : Bool × ℤ))) {(true, T.a j), (true, T.b j)} := by
      rw [disjoint_left]
      intro x hx hy
      obtain ⟨y, _, rfl⟩ := mem_image.1 hx
      simp at hy
    have zpf : ∀ y ∈ (T.zs j).toFinset, Φ.val (false, y) * Start.pf (B := B) Φ (false, y) = 1 - B.ξ := by
      intro y hy
      have yX := G.zX j hj y (List.mem_toFinset.1 hy)
      have f := Start.fold_range O yX
      have no : B.fold y ∉ B.out := (mem_filter.1 yX).2.1
      change 1 * Start.pf (B := B) Φ (false, y) = _
      rw [one_mul]
      unfold Start.pf
      change ∑ a, B.prob (B.fold y - 1).toNat a * (if decide (a = 0) = true then (1:ℝ) else 0) = _
      simp only [decide_eq_true_eq, mul_ite, mul_one, mul_zero]
      rw [sum_ite_eq' univ (0 : Fin 4), if_pos (mem_univ _)]
      unfold Start.prob
      have e : (((B.fold y - 1).toNat : ℤ) + 1) = B.fold y := by omega
      rw [e, if_neg no, if_pos rfl]
    have vpf : ∀ a ∈ B.Xn, (q:ℝ) / (4 * n') ≤ Φ.val (true, a) * Start.pf (B := B) Φ (true, a) := by
      intro a ha
      have A := Af a ha
      have pf : Start.pf (B := B) Φ (true, a) = B.pe (false, a) := by
        unfold Start.pf
        exact Start.prob_free O (el := (false, a)) ha
      rw [pf, ← A0_num]
      change _ ≤ (q:ℝ) * h B.M B.w B.z a * (A0 B (false, a))⁻¹ / n' * A0 B (false, a)
      have e : (q:ℝ) * h B.M B.w B.z a * (A0 B (false, a))⁻¹ / n' * A0 B (false, a)
          = (q:ℝ) * h B.M B.w B.z a / n' := by
        have := A.1.ne'
        field_simp
      rw [e, div_le_div_iff₀ (by linarith) n'0]
      have := mul_le_mul_of_nonneg_left (hX a ha).1 (mul_nonneg (Nat.cast_nonneg q) n'0.le)
      linarith
    have prodv : (1 - B.ξ)^4 * ((q:ℝ) / (4 * n'))^2 ≤ ∏ x ∈ T.LF j, Φ.val x * Start.pf (B := B) Φ x := by
      unfold LF
      rw [prod_union d, prod_pair (show ((true, T.a j) : Bool × ℤ) ≠ (true, T.b j) from fun e => ab (Prod.mk.inj e).2),
        prod_image fun a _ b _ e => (Prod.mk.inj e).2, prod_congr rfl zpf, prod_const]
      have c4 : (T.zs j).toFinset.card ≤ 4 := (List.toFinset_card_le _).trans (G.len j hj)
      have ξ0 := O.ξ0
      have x1 : (1 - B.ξ)^4 ≤ (1 - B.ξ)^(T.zs j).toFinset.card :=
        pow_le_pow_of_le_one ξ1 (by linarith) c4
      have q4 : (0:ℝ) ≤ (q:ℝ) / (4 * n') := by positivity
      rw [sq]
      refine mul_le_mul x1 (mul_le_mul (vpf _ (G.aX j hj)) (vpf _ (G.bX j hj)) q4
        (le_trans q4 (vpf _ (G.aX j hj)))) (mul_nonneg q4 q4) (pow_nonneg ξ1 _)
    change _ ≤ 1 / n * _
    rw [one_div_mul_eq_div]
    exact div_le_div_of_nonneg_right prodv n0.le
  have a := abs_lt.1 hω
  linarith [a.1]

end RepSpec

end TwoStars
