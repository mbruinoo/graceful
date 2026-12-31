import TwoStars.Drift

/-!
# §6.4 and 6.1(d): the change of a test over one piece
-/

open Finset

namespace TwoStars

open Env State

variable {S : State} {C : Piece} {e P : ℝ} {r : ℕ} [Nonempty (Env.Num S.env)] {Xc : Finset ℤ}

theorem ex_abs_le (T : S.env.Time C e P r) {f g : (Fin C.size → Num S.env) → ℝ} (h : ∀ u, |f u| ≤ g u) :
    |ex (S.env.Q C) C.size f| ≤ ex (S.env.Q C) C.size g :=
  abs_ex_le (isLaw C T.pos _) h

/-- the free chance that an element is used -/
noncomputable abbrev pu (S : State) (C : Piece) [Nonempty (Env.Num S.env)] (el : Elem) : ℝ :=
  S.env.Pr C (fun u => Uses C u el)

/-- an element whose chance of use we know -/
def ok (Xc : Finset ℤ) (S : State) (el : Elem) : Prop :=
  if el.1 then el.2 ∈ S.avL ∧ el.2 ∉ Xc else el.2 ∈ S.avN

/-- an element still free -/
def free (S : State) (el : Elem) : Prop := if el.1 then el.2 ∈ S.avL else el.2 ∈ S.avN

/-- more that holds at a good time -/
structure Good5 (S : State) (C : Piece) [Nonempty (Env.Num S.env)] (e P : ℝ) (r : ℕ) (Xc : Finset ℤ) : Prop
    extends Good4 S C e P r Xc where
  hs : ∀ x ∈ S.avN, h S.M S.w S.z x * S.s ≤ 2 * S.A x
  small : 4 * (C.size:ℝ) ≤ S.n' * S.s

/-- the little that the step bounds need: no closeness of any test -/
structure MiniT (S : State) : Prop where
  pos : S.env.Pos
  z1 : 1 ≤ S.z
  room : Room S.M S.w S.z

structure StepOk (S : State) (C : Piece) : Prop where
  time : MiniT S
  avN : ∀ x ∈ S.avN, x ∈ X S.M
  avL : ∀ l ∈ S.avL, 0 < l ∧ S.z < S.M - l
  A0 : ∀ x ∈ S.avN, 0 < S.A x
  s0 : 0 < S.s
  cher : ∀ x ∈ S.avN, x ∉ S.cher
  hs : ∀ x ∈ S.avN, h S.M S.w S.z x * S.s ≤ 2 * S.A x
  small : 4 * (C.size:ℝ) ≤ S.n' * S.s

theorem Good5.step {S : State} {C : Piece} [Nonempty (Env.Num S.env)] {e P : ℝ} {r : ℕ} {Xc : Finset ℤ}
    (G : Good5 S C e P r Xc) : StepOk S C :=
  ⟨⟨G.time.pos, G.time.z1, G.time.room⟩, G.avN, G.avL, G.A0, G.s0, G.cher, G.hs, G.small⟩

/-- `2k/(n' s)` -/
noncomputable def τ (S : State) (C : Piece) : ℝ := 2 * C.size / (S.n' * S.s)

theorem θ_le (G : StepOk S C) (el : Elem) (fr : free S el) :
    0 ≤ S.θ C.size el ∧ S.θ C.size el ≤ τ S C ∧ τ S C ≤ 1/2 := by
  have n0 : 0 < S.n' := G.time.pos.n'
  have s0 := G.s0
  have ns : 0 < S.n' * S.s := mul_pos n0 s0
  have k0 : (0:ℝ) ≤ C.size := Nat.cast_nonneg _
  have t2 : τ S C ≤ 1/2 := by
    unfold τ
    rw [div_le_iff₀ ns]
    linarith [G.small]
  obtain ⟨t, x⟩ := el
  unfold free at fr
  unfold State.θ
  cases t
  · simp only [Bool.false_eq_true, if_false] at fr ⊢
    have A0 := G.A0 x fr
    have h0 : 0 ≤ h S.M S.w S.z x := h_nn (E := S.env) G.time.pos x
    refine ⟨by positivity, ?_, t2⟩
    unfold τ
    rw [div_le_div_iff₀ (mul_pos n0 A0) ns]
    have := mul_le_mul_of_nonneg_left (G.hs x fr) (mul_nonneg k0 n0.le)
    linarith
  · simp only [if_true] at fr ⊢
    refine ⟨by positivity, ?_, t2⟩
    unfold τ
    exact div_le_div_of_nonneg_right (by linarith) ns.le

/-- the chance of use is `θ` up to the errors -/
theorem pu_θ (G : Good5 S C e P r Xc) (el : Elem) (o : ok Xc S el) :
    |pu S C el - S.θ C.size el| ≤ 200 * e * S.θ C.size el + ω S C P := by
  have e0 := G.time.e0
  obtain ⟨t, x⟩ := el
  unfold ok at o
  unfold pu State.θ
  cases t
  · simp only [Bool.false_eq_true, if_false] at o ⊢
    have h1 := p_num G.toGood4 x o
    have A0 := G.A0 x o
    have n0 : 0 < S.n' := G.time.pos.n'
    have eq : (C.size:ℝ) * S.π x = (C.size:ℝ) * h S.M S.w S.z x / (S.n' * S.A x) := by
      unfold State.π
      have : S.env.ιN x = (S.A x)⁻¹ := if_pos o
      rw [this]
      field_simp
    rw [eq] at h1
    have h0 : 0 ≤ h S.M S.w S.z x := h_nn (E := S.env) G.time.pos x
    have : 0 ≤ e * ((C.size:ℝ) * h S.M S.w S.z x / (S.n' * S.A x)) := mul_nonneg e0 (by positivity)
    linarith
  · simp only [if_true] at o ⊢
    exact p_len G.toGood4 x o.1 o.2

theorem pu_le (T : S.env.Time C e P r) (el : Elem) : 0 ≤ pu S C el ∧ pu S C el ≤ 8 * C.size * S.env.mu P :=
  ⟨ex_nonneg (isLaw C T.pos _) fun _ => by split <;> norm_num, used_once T.floor el⟩

/-- the error of one term: `μ` and `k² μ²`, and the square of `θ` -/
noncomputable def ω2 (S : State) (C : Piece) (P : ℝ) : ℝ :=
  64 * (C.size:ℝ) ^ 2 * S.env.mu P ^ 2 + 24 * S.env.mu P
    + 32 * C.size * S.env.mu P * τ S C + 4 * τ S C ^ 2

/-! ## The relative change of a factor `ι` -/

/-- `new = old · (1 + δ)` -/
noncomputable def δ (S : State) (C : Piece) [Nonempty (Env.Num S.env)] (el : Elem)
    (u : Fin C.size → Num S.env) : ℝ :=
  if Uses C u el then -1 else S.θ C.size el / (1 - S.θ C.size el)

theorem δ_abs (G : StepOk S C) (el : Elem) (fr : free S el) (u : Fin C.size → Num S.env) :
    |δ S C el u| ≤ (if Uses C u el then 1 else 0) + 2 * S.θ C.size el ∧ |1 + δ S C el u| ≤ 2
      ∧ |(1:ℝ)| ≤ 2 := by
  obtain ⟨t0, t1, t2⟩ := θ_le G el fr
  have d : 0 < 1 - S.θ C.size el := by linarith
  have q0 : 0 ≤ S.θ C.size el / (1 - S.θ C.size el) := div_nonneg t0 d.le
  have q1 : S.θ C.size el / (1 - S.θ C.size el) ≤ 2 * S.θ C.size el := by
    rw [div_le_iff₀ d]
    have := mul_le_mul_of_nonneg_left (show S.θ C.size el ≤ 1/2 by linarith) t0
    linarith
  unfold δ
  refine ⟨?_, ?_, by norm_num⟩
  · split
    · rw [abs_neg, abs_one]; linarith
    · rw [abs_of_nonneg q0]; linarith
  · split
    · norm_num
    · rw [abs_of_nonneg (by linarith)]; linarith

/-- the mean of the relative change -/
theorem δ_mean (G : Good5 S C e P r Xc) (el : Elem) (o : ok Xc S el) (fr : free S el) :
    |ex (S.env.Q C) C.size (δ S C el)| ≤ 400 * e * τ S C + 2 * ω S C P := by
  have T := G.time
  obtain ⟨t0, t1, t2⟩ := θ_le G.step el fr
  set t := S.θ C.size el with ht
  have d : 0 < 1 - t := by linarith
  have eq : ex (S.env.Q C) C.size (δ S C el) = (t - pu S C el) / (1 - t) := by
    have : δ S C el = fun u => t / (1 - t) + (-1 / (1 - t)) * (if Uses C u el then 1 else 0) := by
      funext u
      unfold δ
      rw [← ht]
      split
      · field_simp; ring
      · ring
    rw [this, ex_add, ex_const (isLaw C T.pos _), ex_mul_left]
    show t / (1 - t) + -1 / (1 - t) * pu S C el = _
    ring
  have h1 := pu_θ G el o
  rw [← ht, abs_sub_comm] at h1
  have e0 := T.e0
  have w0 := ω_nn G.toGood4
  rw [eq, abs_div, abs_of_pos d, div_le_iff₀ d]
  have a1 : 200 * e * t ≤ 200 * e * τ S C := mul_le_mul_of_nonneg_left t1 (by linarith)
  have a2 : (400 * e * τ S C + 2 * ω S C P) * (1/2) ≤ (400 * e * τ S C + 2 * ω S C P) * (1 - t) := by
    refine mul_le_mul_of_nonneg_left (by linarith) ?_
    have := mul_nonneg e0 (t0.trans t1)
    linarith
  linarith

/-- the mean of a product of two relative changes -/
theorem δ_two (G : Good5 S C e P r Xc) (el el' : Elem) (ne : el ≠ el') (fr : free S el) (fr' : free S el') :
    ex (S.env.Q C) C.size (fun u => |δ S C el u| * |δ S C el' u|) ≤ ω2 S C P := by
  have T := G.time
  obtain ⟨t0, t1, t2⟩ := θ_le G.step el fr
  obtain ⟨s0, s1, _⟩ := θ_le G.step el' fr'
  set t := S.θ C.size el with ht
  set t' := S.θ C.size el' with ht'
  have bd : ∀ u, |δ S C el u| * |δ S C el' u|
      ≤ (if Uses C u el ∧ Uses C u el' then 1 else 0) + 2 * t' * (if Uses C u el then 1 else 0)
        + 2 * t * (if Uses C u el' then 1 else 0) + 4 * t * t' := by
    intro u
    have a := (δ_abs G.step el fr u).1
    have b' := (δ_abs G.step el' fr' u).1
    rw [← ht] at a
    rw [← ht'] at b'
    refine (mul_le_mul a b' (abs_nonneg _) (le_trans (abs_nonneg _) a)).trans (le_of_eq ?_)
    by_cases x : Uses C u el <;> by_cases y : Uses C u el' <;> simp [x, y] <;> ring
  refine (ex_le (isLaw C T.pos _) bd).trans ?_
  rw [ex_add, ex_add, ex_add, ex_mul_left, ex_mul_left, ex_const (isLaw C T.pos _)]
  have both := used_twice T.floor el el' ne
  have p1 := (pu_le T el).2
  have p2 := (pu_le T el').2
  have m0 : 0 ≤ S.env.mu P := mu_nn T.floor
  have k0 : 0 ≤ 8 * (C.size:ℝ) * S.env.mu P := by positivity
  have a1 := mul_le_mul (show 2 * t' ≤ 2 * τ S C by linarith) p1 (pu_le T el).1 (by linarith)
  have a2 := mul_le_mul (show 2 * t ≤ 2 * τ S C by linarith) p2 (pu_le T el').1 (by linarith)
  have a3 := mul_le_mul t1 s1 s0 (t0.trans t1)
  unfold ω2
  unfold Env.Pr at both
  unfold pu Env.Pr at a1 a2
  linarith

/-! ## CTest tests -/

/-- a core term: a product of at most four factors `ι` -/
noncomputable def term (S : State) (F : Finset Elem) : ℝ := ∏ el ∈ F, S.ι el

theorem ι_nn (T : S.env.Pos) (el : Elem) : 0 ≤ S.ι el := by
  unfold State.ι; split
  exacts [T.ιL _, T.ιN _]

/-- the new value of `ι` -/
theorem ι_after (G : StepOk S C) (el : Elem) (u : Fin C.size → Num S.env)
    (Kc : Finset (Fin C.size)) (i0 : S.ι el ≠ 0) :
    free S el ∧ (S.after C u Kc).ι el = S.ι el * (1 + δ S C el u) := by
  have fr : free S el := by
    by_contra q
    apply i0
    obtain ⟨t, x⟩ := el
    unfold free at q
    cases t
    · simp only [Bool.false_eq_true, if_false] at q
      exact if_neg q
    · simp only [if_true] at q
      exact if_neg q
  refine ⟨fr, ?_⟩
  obtain ⟨t0, t1, t2⟩ := θ_le G el fr
  have d : 0 < 1 - S.θ C.size el := by linarith
  have n0 : 0 < S.n' := G.time.pos.n'
  have s0 := G.s0
  have one : 1 + S.θ C.size el / (1 - S.θ C.size el) = (1 - S.θ C.size el)⁻¹ := by
    have := d.ne'
    field_simp
    ring
  unfold δ
  by_cases use : Uses C u el
  · rw [if_pos use, add_neg_cancel, mul_zero]
    obtain ⟨t, x⟩ := el
    cases t
    · have : x ∉ (S.after C u Kc).avN := fun h => (mem_filter.1 h).2 use
      exact if_neg this
    · have : x ∉ (S.after C u Kc).avL := fun h => (mem_filter.1 h).2 use
      exact if_neg this
  rw [if_neg use, one]
  obtain ⟨t, x⟩ := el
  unfold free at fr
  cases t
  · simp only [Bool.false_eq_true, if_false] at fr
    have mem : x ∈ (S.after C u Kc).avN := mem_filter.2 ⟨fr, use⟩
    have A0 := G.A0 x fr
    show (S.after C u Kc).env.ιN x = S.env.ιN x * _
    have l : (S.after C u Kc).env.ιN x = (S.A x - C.size * h S.M S.w S.z x / S.n')⁻¹ := if_pos mem
    have l' : S.env.ιN x = (S.A x)⁻¹ := if_pos fr
    have th : S.θ C.size (false, x) = (C.size:ℝ) * h S.M S.w S.z x / (S.n' * S.A x) := rfl
    rw [l, l', ← mul_inv, th]
    congr 1
    have := A0.ne'
    have := n0.ne'
    field_simp
  · simp only [if_true] at fr
    have mem : x ∈ (S.after C u Kc).avL := mem_filter.2 ⟨fr, use⟩
    show (S.after C u Kc).env.ιL x = S.env.ιL x * _
    have l : (S.after C u Kc).env.ιL x = (b S.M S.w S.z x * (S.s - C.size / S.n'))⁻¹ := if_pos mem
    have l' : S.env.ιL x = (b S.M S.w S.z x * S.s)⁻¹ := if_pos fr
    have th : S.θ C.size (true, x) = (C.size:ℝ) / (S.n' * S.s) := rfl
    rw [l, l', ← mul_inv, th, mul_assoc]
    congr 2
    have := n0.ne'
    have := s0.ne'
    field_simp

/-- the change of one term -/
noncomputable def change (S : State) (C : Piece) [Nonempty (Env.Num S.env)] (F : Finset Elem)
    (Kc : Finset (Fin C.size)) (u : Fin C.size → Num S.env) : ℝ :=
  term (S.after C u Kc) F - term S F

theorem change_eq (G : StepOk S C) (F : Finset Elem) (Kc) (u : Fin C.size → Num S.env)
    (i0 : term S F ≠ 0) : change S C F Kc u = term S F * (∏ el ∈ F, (1 + δ S C el u) - 1) := by
  unfold change term
  have : ∀ el ∈ F, (S.after C u Kc).ι el = S.ι el * (1 + δ S C el u) := fun el h =>
    (ι_after G el u Kc (prod_ne_zero_iff.1 i0 el h)).2
  rw [prod_congr rfl this, prod_mul_distrib]
  ring

theorem change_zero (G : StepOk S C) (F : Finset Elem) (Kc) (u : Fin C.size → Num S.env)
    (i0 : term S F = 0) : change S C F Kc u = 0 := by
  obtain ⟨el, h, z⟩ := prod_eq_zero_iff.1 i0
  have : (S.after C u Kc).ι el = 0 := by
    obtain ⟨t, x⟩ := el
    cases t
    · have q : x ∈ S.avN → (S.A x)⁻¹ = 0 := fun m => (if_pos m).symm.trans z
      have : x ∉ (S.after C u Kc).avN := fun m => by
        have m' := (mem_filter.1 m).1
        exact (G.A0 x m').ne' (inv_eq_zero.1 (q m'))
      exact if_neg this
    · have : x ∉ (S.after C u Kc).avL := ?_
      exact if_neg this
      intro m
      have m' := (mem_filter.1 m).1
      have z' : (b S.M S.w S.z x * S.s)⁻¹ = 0 := (if_pos m').symm.trans z
      obtain ⟨l0, lM⟩ := G.avL x m'
      have T := G.time
      have w0 : (0:ℝ) < S.w := by exact_mod_cast T.pos.w
      have z0 : (0:ℝ) < S.z := by
        have : 1 ≤ S.z := T.z1
        exact_mod_cast (show 0 < S.z by omega)
      have bp : 0 < b S.M S.w S.z x := lt_of_lt_of_le (div_pos z0 w0) (b_ge (T.room) l0 lM)
      exact (mul_pos bp G.s0).ne' (inv_eq_zero.1 z')
  unfold change
  rw [i0, sub_zero]
  exact prod_eq_zero h this

theorem term_nn (T : S.env.Pos) (F : Finset Elem) : 0 ≤ term S F :=
  prod_nonneg fun _ _ => ι_nn T _

theorem free_of (G : StepOk S C) (F : Finset Elem) (i0 : term S F ≠ 0) : ∀ el ∈ F, free S el :=
  fun el h => (ι_after G el (fun _ => Classical.arbitrary _) ∅ (prod_ne_zero_iff.1 i0 el h)).1

/-- the mean change of one core term -/
theorem term_mean (G : Good5 S C e P r Xc) (F : Finset Elem) (c4 : F.card ≤ 4) (Kc)
    (o : term S F ≠ 0 → ∀ el ∈ F, ok Xc S el) :
    |ex (S.env.Q C) C.size (change S C F Kc)|
      ≤ term S F * (1600 * e * τ S C + 8 * ω S C P + 192 * ω2 S C P) := by
  have T := G.time
  have e0 := T.e0
  have w0 := ω_nn G.toGood4
  have m0 : 0 ≤ S.env.mu P := mu_nn T.floor
  by_cases i0 : term S F = 0
  · have : change S C F Kc = fun _ => 0 := funext fun u => change_zero G.step F Kc u i0
    rw [this, ex_zero, abs_zero, i0, zero_mul]
  have fr := free_of G.step F i0
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  have w2 : 0 ≤ ω2 S C P := by unfold ω2; positivity
  set R : (Fin C.size → Num S.env) → ℝ := fun u =>
    ∏ el ∈ F, (1 + δ S C el u) - 1 - ∑ el ∈ F, δ S C el u with hR
  have eq : change S C F Kc = fun u => term S F * (∑ el ∈ F, δ S C el u + R u) := by
    funext u
    rw [change_eq G.step F Kc u i0, hR]
    ring
  have Rb : ∀ u, |R u| ≤ (∑ i ∈ F, ∑ j ∈ F.erase i, |δ S C i u| * |δ S C j u|) * 16 := by
    intro u
    have h := prod_first F (fun _ => (1:ℝ)) (fun el => δ S C el u) (Q := 2) (by norm_num)
      (fun i hi => (δ_abs G.step i (fr i hi) u).2.2) (fun i hi => (δ_abs G.step i (fr i hi) u).2.1)
    simp only [prod_const_one, mul_one] at h
    refine h.trans (mul_le_mul_of_nonneg_left ?_ ?_)
    · exact (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) c4).trans (by norm_num)
    · exact sum_nonneg fun _ _ => sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _) (abs_nonneg _)
  rw [eq, ex_mul_left, abs_mul, abs_of_nonneg (term_nn T.pos F)]
  refine mul_le_mul_of_nonneg_left ?_ (term_nn T.pos F)
  rw [ex_add, ex_sum]
  have c4R : (F.card:ℝ) ≤ 4 := by exact_mod_cast c4
  have first : |∑ el ∈ F, ex (S.env.Q C) C.size (δ S C el)| ≤ 1600 * e * τ S C + 8 * ω S C P := by
    refine (abs_sum_le_sum_abs _ _).trans
      ((sum_le_card_nsmul _ _ _ fun el h => δ_mean G el (o i0 el h) (fr el h)).trans ?_)
    rw [nsmul_eq_mul]
    have := mul_le_mul_of_nonneg_right c4R
      (show 0 ≤ 400 * e * τ S C + 2 * ω S C P by have := mul_nonneg e0 t0; linarith)
    linarith
  have second : |ex (S.env.Q C) C.size R| ≤ 192 * ω2 S C P := by
    refine (ex_abs_le T Rb).trans ?_
    have : (fun u => (∑ i ∈ F, ∑ j ∈ F.erase i, |δ S C i u| * |δ S C j u|) * 16)
        = fun u => 16 * ∑ i ∈ F, ∑ j ∈ F.erase i, |δ S C i u| * |δ S C j u| := by
      funext u; ring
    rw [this, ex_mul_left, ex_sum]
    have inner : ∀ i ∈ F, ex (S.env.Q C) C.size (fun u => ∑ j ∈ F.erase i, |δ S C i u| * |δ S C j u|)
        ≤ 3 * ω2 S C P := by
      intro i hi
      rw [ex_sum]
      refine (sum_le_card_nsmul _ _ (ω2 S C P) fun j hj => ?_).trans ?_
      · exact δ_two G i j (ne_of_mem_erase hj).symm (fr i hi) (fr j (mem_of_mem_erase hj))
      · rw [nsmul_eq_mul]
        have : (F.erase i).card ≤ 3 := by rw [card_erase_of_mem hi]; omega
        exact mul_le_mul_of_nonneg_right (by exact_mod_cast this) w2
    have := (sum_le_card_nsmul _ _ _ inner)
    rw [nsmul_eq_mul] at this
    have := this.trans (mul_le_mul_of_nonneg_right c4R (by linarith : 0 ≤ 3 * ω2 S C P))
    linarith
  exact (abs_add_le _ _).trans (by linarith)

/-- a core test -/
structure CTest (I : Type) where
  J : Finset I
  κ : I → ℝ
  F : I → Finset Elem

variable {I : Type}

noncomputable def CTest.ev (Φ : CTest I) (S : State) : ℝ := ∑ j ∈ Φ.J, Φ.κ j * term S (Φ.F j)

structure CTest.Ok (Φ : CTest I) (S : State) : Prop where
  κ : ∀ j ∈ Φ.J, 0 ≤ Φ.κ j
  c4 : ∀ j ∈ Φ.J, (Φ.F j).card ≤ 4
  le3 : Φ.ev S ≤ 3

/-- the weight of the terms with a given element -/
noncomputable def CTest.at (Φ : CTest I) (S : State) (el : Elem) : ℝ :=
  ∑ j ∈ Φ.J.filter (fun j => el ∈ Φ.F j), Φ.κ j * term S (Φ.F j)

/-- **6.1(d)**: one piece changes a core test little, whatever the outcome -/
theorem core_step (G : StepOk S C) (Φ : CTest I) (O : Φ.Ok S) (σ : ℝ) (σ0 : 0 ≤ σ)
    (hσ : ∀ el, Φ.at S el ≤ σ) (Kc) (u : Fin C.size → Num S.env) :
    |Φ.ev (S.after C u Kc) - Φ.ev S| ≤ 128 * C.size * σ + 384 * τ S C := by
  have T := G.time
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  set U : Finset Elem := (univ.image fun i : Fin C.size × Fin 4 => item C u i).biUnion Option.toFinset with hU
  have memU : ∀ el, Uses C u el → el ∈ U := by
    rintro el ⟨i, h⟩
    exact mem_biUnion.2 ⟨_, mem_image.2 ⟨i, mem_univ _, rfl⟩, by rw [h]; simp⟩
  have Uc : (U.card:ℝ) ≤ 4 * C.size := by
    have : U.card ≤ 4 * C.size := by
      refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 1 fun o _ => ?_).trans ?_)
      · cases o <;> simp
      · rw [smul_eq_mul, mul_one]
        refine card_image_le.trans (le_of_eq ?_)
        rw [card_univ, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin, mul_comm]
    exact_mod_cast this
  have one : ∀ j ∈ Φ.J, |Φ.κ j * term (S.after C u Kc) (Φ.F j) - Φ.κ j * term S (Φ.F j)|
      ≤ 32 * (Φ.κ j * term S (Φ.F j) * ∑ el ∈ U, if el ∈ Φ.F j then 1 else 0)
        + 128 * τ S C * (Φ.κ j * term S (Φ.F j)) := by
    intro j hj
    have κ0 := O.κ j hj
    have tn := term_nn T.pos (Φ.F j)
    have nU : (0:ℝ) ≤ ∑ el ∈ U, if el ∈ Φ.F j then 1 else 0 :=
      sum_nonneg fun _ _ => by split <;> norm_num
    rw [← mul_sub, abs_mul, abs_of_nonneg κ0]
    change Φ.κ j * |change S C (Φ.F j) Kc u| ≤ _
    by_cases i0 : term S (Φ.F j) = 0
    · rw [change_zero G _ Kc u i0, abs_zero, mul_zero, i0]
      simp
    have fr := free_of G _ i0
    have key : |∏ el ∈ Φ.F j, (1 + δ S C el u) - 1|
        ≤ 32 * (∑ el ∈ U, if el ∈ Φ.F j then 1 else 0) + 128 * τ S C := by
      have gen : ∀ F : Finset Elem, (∀ el ∈ F, free S el) → F.card ≤ 4 →
          |∏ el ∈ F, (1 + δ S C el u) - 1| ≤ (∑ el ∈ F, |δ S C el u|) * 2 ^ F.card := by
        intro F
        induction F using Finset.induction_on with
        | empty => simp
        | @insert a t at' ih =>
          intro fa c
          rw [card_insert_of_notMem at'] at c
          have IH := ih (fun el h => fa el (mem_insert_of_mem h)) (by omega)
          rw [prod_insert at', sum_insert at', card_insert_of_notMem at']
          have e1 : (1 + δ S C a u) * ∏ el ∈ t, (1 + δ S C el u) - 1
              = (1 + δ S C a u) * (∏ el ∈ t, (1 + δ S C el u) - 1) + δ S C a u := by ring
          rw [e1]
          refine (abs_add_le _ _).trans ?_
          rw [abs_mul]
          have a2 := (δ_abs G a (fa a (mem_insert_self _ _)) u).2.1
          have h1 := mul_le_mul a2 IH (abs_nonneg _) (by norm_num : (0:ℝ) ≤ 2)
          have p1 : (1:ℝ) ≤ 2 ^ (t.card + 1) := one_le_pow₀ (by norm_num)
          have h2 := mul_le_mul_of_nonneg_left p1 (abs_nonneg (δ S C a u))
          have e2 : 2 * ((∑ el ∈ t, |δ S C el u|) * 2 ^ t.card) = (∑ el ∈ t, |δ S C el u|) * 2 ^ (t.card+1) := by
            ring
          rw [add_mul]
          linarith
      have c4 := O.c4 j hj
      refine (gen _ fr c4).trans ?_
      have s1 : ∑ el ∈ Φ.F j, |δ S C el u|
          ≤ (∑ el ∈ U, if el ∈ Φ.F j then 1 else 0) + 8 * τ S C := by
        have : ∑ el ∈ Φ.F j, |δ S C el u|
            ≤ ∑ el ∈ Φ.F j, ((if el ∈ U then 1 else 0) + 2 * τ S C) := by
          refine sum_le_sum fun el h => (δ_abs G el (fr el h) u).1.trans (add_le_add ?_ ?_)
          · split
            · next q => rw [if_pos (memU _ q)]
            · split <;> norm_num
          · linarith [(θ_le G el (fr el h)).2.1]
        refine this.trans ?_
        rw [sum_add_distrib, sum_const, nsmul_eq_mul]
        have e3 : (∑ el ∈ Φ.F j, if el ∈ U then (1:ℝ) else 0) = ∑ el ∈ U, if el ∈ Φ.F j then 1 else 0 := by
          rw [sum_ite_mem, sum_ite_mem, inter_comm]
        have : ((Φ.F j).card:ℝ) ≤ 2 * 2 := by
          have : ((Φ.F j).card:ℝ) ≤ 4 := by exact_mod_cast c4
          linarith
        have := mul_le_mul_of_nonneg_right this (show 0 ≤ 2 * τ S C by linarith)
        rw [e3]
        linarith
      have p16 : (2:ℝ) ^ (Φ.F j).card ≤ 16 :=
        (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) c4).trans (by norm_num)
      refine (mul_le_mul s1 p16 (by positivity) (by linarith)).trans ?_
      linarith
    rw [change_eq G _ Kc u i0, abs_mul, abs_of_nonneg tn, ← mul_assoc]
    refine (mul_le_mul_of_nonneg_left key (mul_nonneg κ0 tn)).trans (le_of_eq ?_)
    ring
  unfold CTest.ev
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum one).trans ?_)
  rw [sum_add_distrib, ← mul_sum, ← mul_sum]
  have swap : ∑ j ∈ Φ.J, Φ.κ j * term S (Φ.F j) * (∑ el ∈ U, if el ∈ Φ.F j then 1 else 0)
      = ∑ el ∈ U, Φ.at S el := by
    unfold CTest.at
    simp only [mul_sum, sum_filter, mul_ite, mul_one, mul_zero]
    rw [sum_comm]
  rw [swap]
  have h1 : ∑ el ∈ U, Φ.at S el ≤ U.card * σ := by
    have := sum_le_card_nsmul U _ σ fun el _ => hσ el
    rwa [nsmul_eq_mul] at this
  have h2 := h1.trans (mul_le_mul_of_nonneg_right Uc σ0)
  have h3 := mul_le_mul_of_nonneg_left O.le3 (show 0 ≤ 128 * τ S C by linarith)
  unfold CTest.ev at h3
  linarith

/-- the change of any term, on average, crudely -/
theorem term_crude (G : Good5 S C e P r Xc) (F : Finset Elem) (c4 : F.card ≤ 4) (Kc) :
    |ex (S.env.Q C) C.size (change S C F Kc)| ≤ term S F * (128 * (4 * C.size * S.env.mu P + τ S C)) := by
  have T := G.time
  have m0 : 0 ≤ S.env.mu P := mu_nn T.floor
  by_cases i0 : term S F = 0
  · have : change S C F Kc = fun _ => 0 := funext fun u => change_zero G.step F Kc u i0
    rw [this, ex_zero, abs_zero, i0, zero_mul]
  have fr := free_of G.step F i0
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  have bd : ∀ u, |change S C F Kc u|
      ≤ term S F * (16 * ∑ el ∈ F, ((if Uses C u el then 1 else 0) + 2 * τ S C)) := by
    intro u
    rw [change_eq G.step F Kc u i0, abs_mul, abs_of_nonneg (term_nn T.pos F)]
    refine mul_le_mul_of_nonneg_left ?_ (term_nn T.pos F)
    have h := prod_first F (fun _ => (1:ℝ)) (fun el => δ S C el u) (Q := 2) (by norm_num)
      (fun i hi => (δ_abs G.step i (fr i hi) u).2.2) (fun i hi => (δ_abs G.step i (fr i hi) u).2.1)
    simp only [prod_const_one, mul_one] at h
    have gen : ∀ F : Finset Elem, (∀ el ∈ F, free S el) →
        |∏ el ∈ F, (1 + δ S C el u) - 1| ≤ (∑ el ∈ F, |δ S C el u|) * 2 ^ F.card := by
      intro F
      induction F using Finset.induction_on with
      | empty => simp
      | @insert a t at' ih =>
        intro fa
        have IH := ih (fun el h => fa el (mem_insert_of_mem h))
        rw [prod_insert at', sum_insert at', card_insert_of_notMem at']
        have e1 : (1 + δ S C a u) * ∏ el ∈ t, (1 + δ S C el u) - 1
            = (1 + δ S C a u) * (∏ el ∈ t, (1 + δ S C el u) - 1) + δ S C a u := by ring
        rw [e1]
        refine (abs_add_le _ _).trans ?_
        rw [abs_mul]
        have a2 := (δ_abs G.step a (fa a (mem_insert_self _ _)) u).2.1
        have h1 := mul_le_mul a2 IH (abs_nonneg _) (by norm_num : (0:ℝ) ≤ 2)
        have p1 : (1:ℝ) ≤ 2 ^ (t.card + 1) := one_le_pow₀ (by norm_num)
        have h2 := mul_le_mul_of_nonneg_left p1 (abs_nonneg (δ S C a u))
        have e2 : 2 * ((∑ el ∈ t, |δ S C el u|) * 2 ^ t.card) = (∑ el ∈ t, |δ S C el u|) * 2 ^ (t.card+1) := by
          ring
        rw [add_mul]
        linarith
    refine (gen F fr).trans ?_
    have p16 : (2:ℝ) ^ F.card ≤ 16 := (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) c4).trans (by norm_num)
    rw [mul_comm]
    refine mul_le_mul p16 (sum_le_sum fun el h => (δ_abs G.step el (fr el h) u).1.trans ?_)
      (sum_nonneg fun _ _ => abs_nonneg _) (by norm_num)
    have := (θ_le G.step el (fr el h)).2.1
    linarith
  refine (ex_abs_le T bd).trans ?_
  rw [ex_mul_left]
  refine mul_le_mul_of_nonneg_left ?_ (term_nn T.pos F)
  rw [ex_mul_left, ex_sum]
  have each : ∀ el ∈ F, ex (S.env.Q C) C.size (fun u => (if Uses C u el then 1 else 0) + 2 * τ S C)
      ≤ 8 * C.size * S.env.mu P + 2 * τ S C := by
    intro el _
    rw [ex_add, ex_const (isLaw C T.pos _)]
    have := (pu_le T el).2
    unfold pu Env.Pr at this
    linarith
  have h1 := sum_le_card_nsmul _ _ _ each
  rw [nsmul_eq_mul] at h1
  have c4R : (F.card:ℝ) ≤ 4 := by exact_mod_cast c4
  have k0 : 0 ≤ 8 * (C.size:ℝ) * S.env.mu P := by positivity
  have h2 := h1.trans (mul_le_mul_of_nonneg_right c4R
    (by linarith : 0 ≤ 8 * C.size * S.env.mu P + 2 * τ S C))
  linarith

/-- the mean change of a core test under the free draw: display (G) -/
theorem core_free (G : Good5 S C e P r Xc) (Φ : CTest I) (O : Φ.Ok S) (σ : ℝ) (σ0 : 0 ≤ σ)
    (hσ : ∀ el, Φ.at S el ≤ σ) (Kc) (bads : Finset Elem)
    (hb : ∀ j ∈ Φ.J, term S (Φ.F j) ≠ 0 → (∀ el ∈ Φ.F j, el ∉ bads) → ∀ el ∈ Φ.F j, ok Xc S el) :
    |ex (S.env.Q C) C.size (fun u => Φ.ev (S.after C u Kc) - Φ.ev S)|
      ≤ 3 * (1600 * e * τ S C + 8 * ω S C P + 192 * ω2 S C P)
        + bads.card * σ * (128 * (4 * C.size * S.env.mu P + τ S C)) := by
  have T := G.time
  have e0 := T.e0
  have w0 := ω_nn G.toGood4
  have m0 : 0 ≤ S.env.mu P := mu_nn T.floor
  have t0 : 0 ≤ τ S C := by
    have n0 : 0 < S.n' := T.pos.n'
    have := G.s0
    unfold τ; positivity
  set A := 1600 * e * τ S C + 8 * ω S C P + 192 * ω2 S C P with hA
  set B := 128 * (4 * C.size * S.env.mu P + τ S C) with hB
  have A0 : 0 ≤ A := by
    have w2 : 0 ≤ ω2 S C P := by unfold ω2; positivity
    have := mul_nonneg e0 t0
    rw [hA]; linarith
  have B0 : 0 ≤ B := by
    have : 0 ≤ 8 * (C.size:ℝ) * S.env.mu P := by positivity
    rw [hB]; linarith
  have eq : ex (S.env.Q C) C.size (fun u => Φ.ev (S.after C u Kc) - Φ.ev S)
      = ∑ j ∈ Φ.J, Φ.κ j * ex (S.env.Q C) C.size (change S C (Φ.F j) Kc) := by
    have : (fun u => Φ.ev (S.after C u Kc) - Φ.ev S)
        = fun u => ∑ j ∈ Φ.J, Φ.κ j * change S C (Φ.F j) Kc u := by
      funext u
      unfold CTest.ev change
      rw [← sum_sub_distrib]
      exact sum_congr rfl fun _ _ => by ring
    rw [this, ex_sum]
    exact sum_congr rfl fun j _ => ex_mul_left _ _ _
  have one : ∀ j ∈ Φ.J, |Φ.κ j * ex (S.env.Q C) C.size (change S C (Φ.F j) Kc)|
      ≤ A * (Φ.κ j * term S (Φ.F j))
        + B * (Φ.κ j * term S (Φ.F j) * ∑ el ∈ bads, if el ∈ Φ.F j then 1 else 0) := by
    intro j hj
    have κ0 := O.κ j hj
    have tn := term_nn T.pos (Φ.F j)
    have nU : (0:ℝ) ≤ ∑ el ∈ bads, if el ∈ Φ.F j then 1 else 0 :=
      sum_nonneg fun _ _ => by split <;> norm_num
    have x1 := mul_nonneg A0 (mul_nonneg κ0 tn)
    have x2 := mul_nonneg B0 (mul_nonneg (mul_nonneg κ0 tn) nU)
    rw [abs_mul, abs_of_nonneg κ0]
    by_cases bad : ∃ el ∈ bads, el ∈ Φ.F j
    · have h1 := mul_le_mul_of_nonneg_left (term_crude G _ (O.c4 j hj) Kc) κ0
      rw [← hB] at h1
      have one' : (1:ℝ) ≤ ∑ el ∈ bads, if el ∈ Φ.F j then 1 else 0 := by
        obtain ⟨el, a, b'⟩ := bad
        refine le_trans (by rw [if_pos b']) (single_le_sum (f := fun el => if el ∈ Φ.F j then (1:ℝ) else 0)
          (fun _ _ => by split <;> norm_num) a)
      have := mul_le_mul_of_nonneg_left one' (mul_nonneg B0 (mul_nonneg κ0 tn))
      linarith
    · by_cases i0 : term S (Φ.F j) = 0
      · have : change S C (Φ.F j) Kc = fun _ => 0 := funext fun u => change_zero G.step _ Kc u i0
        rw [this, ex_zero, abs_zero, mul_zero]
        linarith
      have o := hb j hj i0 fun el h q => bad ⟨el, q, h⟩
      have h1 := mul_le_mul_of_nonneg_left (term_mean G _ (O.c4 j hj) Kc fun _ => o) κ0
      rw [← hA] at h1
      linarith
  rw [eq]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum one).trans ?_)
  rw [sum_add_distrib, ← mul_sum, ← mul_sum]
  have swap : ∑ j ∈ Φ.J, Φ.κ j * term S (Φ.F j) * (∑ el ∈ bads, if el ∈ Φ.F j then 1 else 0)
      = ∑ el ∈ bads, Φ.at S el := by
    unfold CTest.at
    simp only [mul_sum, sum_filter, mul_ite, mul_one, mul_zero]
    rw [sum_comm]
  rw [swap]
  have h1 : ∑ el ∈ bads, Φ.at S el ≤ bads.card * σ := by
    have := sum_le_card_nsmul bads _ σ fun el _ => hσ el
    rwa [nsmul_eq_mul] at this
  have h2 := mul_le_mul_of_nonneg_left h1 B0
  have h3 := mul_le_mul_of_nonneg_left O.le3 A0
  unfold CTest.ev at h3
  linarith

end TwoStars
