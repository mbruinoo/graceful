import TwoStars.Spread

/-!
# §6.4: the mean change of a test over one piece

`State` is what is left before a piece; `after` is what is left after it.  A test is a sum of weighted products of
factors `ι(element)` or `V(number)`; indicators of the zone never change and belong to the weight.
-/

open Finset

namespace TwoStars

structure State where
  M : ℤ
  w : ℤ
  z : ℤ
  n' : ℝ
  A : ℤ → ℝ
  s : ℝ
  avN : Finset ℤ
  avL : Finset ℤ
  ρ : ℕ
  cher : Finset ℤ

namespace State

variable (S : State)

noncomputable def env : Env where
  M := S.M
  w := S.w
  z := S.z
  n' := S.n'
  ιN x := if x ∈ S.avN then (S.A x)⁻¹ else 0
  ιL l := if l ∈ S.avL then (b S.M S.w S.z l * S.s)⁻¹ else 0

/-- `ι` of an element -/
noncomputable def ι (el : Env.Elem) : ℝ := if el.1 then S.env.ιL el.2 else S.env.ιN el.2

/-- the relative amount by which `A` or `B` drops over `k` nodes -/
noncomputable def θ (k : ℕ) (el : Env.Elem) : ℝ :=
  if el.1 then (k:ℝ) / (S.n' * S.s) else (k:ℝ) * h S.M S.w S.z el.2 / (S.n' * S.A el.2)

noncomputable def π (x : ℤ) : ℝ := h S.M S.w S.z x * S.env.ιN x / S.n'

/-- a factor: `(element, false)` is `ι`, `((false, x), true)` is `V(x)` -/
noncomputable def val (f : Env.Elem × Bool) : ℝ :=
  if f.2 then (if f.1.2 ∈ S.cher then 1 else 0) + S.ρ * S.π f.1.2 else S.ι f.1

/-- the state after the piece `C` took the values `u`; `Kc` are its cherry nodes -/
noncomputable def after (C : Piece) (u : Fin C.size → Env.Num S.env) (Kc : Finset (Fin C.size)) : State where
  M := S.M
  w := S.w
  z := S.z
  n' := S.n'
  A x := S.A x - C.size * h S.M S.w S.z x / S.n'
  s := S.s - C.size / S.n'
  avN := S.avN.filter fun x => ¬ Env.Uses C u (false, x)
  avL := S.avL.filter fun l => ¬ Env.Uses C u (true, l)
  ρ := S.ρ - Kc.card
  cher := S.cher ∪ Kc.image fun j => (u j).1

end State

/-- a test -/
structure Tst where
  J : Finset ℕ
  κ : ℕ → ℝ
  F : ℕ → Finset (Env.Elem × Bool)

noncomputable def Tst.ev (Φ : Tst) (S : State) : ℝ := ∑ j ∈ Φ.J, Φ.κ j * ∏ f ∈ Φ.F j, S.val f

/-! ## Products -/

theorem prod_first {ι : Type} [DecidableEq ι] (s : Finset ι) (o d : ι → ℝ) {Q : ℝ} (Q1 : 1 ≤ Q)
    (ho : ∀ i ∈ s, |o i| ≤ Q) (hn : ∀ i ∈ s, |o i + d i| ≤ Q) :
    |∏ i ∈ s, (o i + d i) - ∏ i ∈ s, o i - ∑ i ∈ s, d i * ∏ j ∈ s.erase i, o j|
      ≤ (∑ i ∈ s, ∑ j ∈ s.erase i, |d i| * |d j|) * Q ^ s.card := by
  have Q0 : 0 ≤ Q := le_trans zero_le_one Q1
  have bound : ∀ (t : Finset ι) (g : ι → ℝ), (∀ i ∈ t, |g i| ≤ Q) → |∏ i ∈ t, g i| ≤ Q ^ t.card := by
    intro t g hg
    rw [abs_prod]
    exact (prod_le_prod₀ (fun _ _ => abs_nonneg _) hg).trans (le_of_eq (prod_const Q))
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s as ih =>
    have ho' : ∀ i ∈ s, |o i| ≤ Q := fun i hi => ho i (mem_insert_of_mem hi)
    have hn' : ∀ i ∈ s, |o i + d i| ≤ Q := fun i hi => hn i (mem_insert_of_mem hi)
    have IH := ih ho' hn'
    -- the first-order sum of the bigger product
    have split : ∑ i ∈ insert a s, d i * ∏ j ∈ (insert a s).erase i, o j
        = d a * ∏ j ∈ s, o j + o a * ∑ i ∈ s, d i * ∏ j ∈ s.erase i, o j := by
      rw [sum_insert as, erase_insert as, mul_sum]
      congr 1
      refine sum_congr rfl fun i hi => ?_
      have ai : a ≠ i := fun c => as (c ▸ hi)
      rw [erase_insert_of_ne ai, prod_insert (fun c => as (mem_of_mem_erase c))]
      ring
    -- the difference of the products over `s`
    have diff : |∏ i ∈ s, (o i + d i) - ∏ i ∈ s, o i| ≤ (∑ i ∈ s, |d i|) * Q ^ s.card := by
      clear IH split ih
      induction s using Finset.induction_on with
      | empty => simp
      | @insert c t ct ih2 =>
        have h1 := ih2 (fun x => as (mem_insert_of_mem x)) (fun i hi => ho i (by
            rcases mem_insert.1 hi with h | h
            exacts [mem_insert.2 (Or.inl h), mem_insert_of_mem (mem_insert_of_mem h)]))
          (fun i hi => hn i (by
            rcases mem_insert.1 hi with h | h
            exacts [mem_insert.2 (Or.inl h), mem_insert_of_mem (mem_insert_of_mem h)]))
          (fun i hi => ho' i (mem_insert_of_mem hi)) (fun i hi => hn' i (mem_insert_of_mem hi))
        rw [prod_insert ct, prod_insert ct, sum_insert ct, card_insert_of_notMem ct]
        have e : (o c + d c) * ∏ x ∈ t, (o x + d x) - o c * ∏ x ∈ t, o x
            = (o c + d c) * (∏ x ∈ t, (o x + d x) - ∏ x ∈ t, o x) + d c * ∏ x ∈ t, o x := by ring
        rw [e]
        refine (abs_add_le _ _).trans ?_
        rw [abs_mul, abs_mul]
        have b1 := bound t o (fun i hi => ho' i (mem_insert_of_mem hi))
        have S0 : 0 ≤ ∑ i ∈ t, |d i| := sum_nonneg fun _ _ => abs_nonneg _
        have t1 := mul_le_mul (hn' c (mem_insert_self _ _)) h1 (abs_nonneg _) Q0
        have t2 := mul_le_mul_of_nonneg_left b1 (abs_nonneg (d c))
        have t3 : |d c| * Q ^ t.card ≤ |d c| * Q ^ (t.card + 1) :=
          mul_le_mul_of_nonneg_left (pow_le_pow_right₀ Q1 (Nat.le_succ _)) (abs_nonneg _)
        calc _ ≤ Q * ((∑ i ∈ t, |d i|) * Q ^ t.card) + |d c| * Q ^ (t.card + 1) := add_le_add t1 (t2.trans t3)
          _ = _ := by ring
    rw [prod_insert as, prod_insert as, split, card_insert_of_notMem as]
    have e : (o a + d a) * ∏ i ∈ s, (o i + d i) - o a * ∏ i ∈ s, o i
          - (d a * ∏ j ∈ s, o j + o a * ∑ i ∈ s, d i * ∏ j ∈ s.erase i, o j)
        = o a * (∏ i ∈ s, (o i + d i) - ∏ i ∈ s, o i - ∑ i ∈ s, d i * ∏ j ∈ s.erase i, o j)
          + d a * (∏ i ∈ s, (o i + d i) - ∏ i ∈ s, o i) := by ring
    rw [e]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul]
    have pairs : ∑ i ∈ insert a s, ∑ j ∈ (insert a s).erase i, |d i| * |d j|
        = (∑ j ∈ s, |d a| * |d j|) + ∑ i ∈ s, (|d i| * |d a| + ∑ j ∈ s.erase i, |d i| * |d j|) := by
      rw [sum_insert as, erase_insert as]
      congr 1
      refine sum_congr rfl fun i hi => ?_
      have ai : a ≠ i := fun c => as (c ▸ hi)
      rw [erase_insert_of_ne ai, sum_insert (fun c => as (mem_of_mem_erase c))]
    rw [pairs]
    have T0 : 0 ≤ ∑ i ∈ s, ∑ j ∈ s.erase i, |d i| * |d j| :=
      sum_nonneg fun _ _ => sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _) (abs_nonneg _)
    have U0 : 0 ≤ ∑ j ∈ s, |d a| * |d j| := sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _) (abs_nonneg _)
    have t1 := mul_le_mul (ho a (mem_insert_self _ _)) IH (abs_nonneg _) Q0
    have t2 := mul_le_mul_of_nonneg_left diff (abs_nonneg (d a))
    have P1 : Q ^ s.card ≤ Q ^ (s.card + 1) := pow_le_pow_right₀ Q1 (Nat.le_succ _)
    have t3 : |d a| * ((∑ i ∈ s, |d i|) * Q ^ s.card) ≤ (∑ j ∈ s, |d a| * |d j|) * Q ^ (s.card + 1) := by
      rw [← mul_sum, ← mul_assoc]
      exact mul_le_mul_of_nonneg_left P1 (mul_nonneg (abs_nonneg _) (sum_nonneg fun _ _ => abs_nonneg _))
    have more : ∑ i ∈ s, ∑ j ∈ s.erase i, |d i| * |d j|
        ≤ ∑ i ∈ s, (|d i| * |d a| + ∑ j ∈ s.erase i, |d i| * |d j|) :=
      sum_le_sum fun i _ => le_add_of_nonneg_left (mul_nonneg (abs_nonneg _) (abs_nonneg _))
    have t4 := mul_le_mul_of_nonneg_right more (show 0 ≤ Q ^ (s.card + 1) by positivity)
    have t5 : Q * ((∑ i ∈ s, ∑ j ∈ s.erase i, |d i| * |d j|) * Q ^ s.card)
        = (∑ i ∈ s, ∑ j ∈ s.erase i, |d i| * |d j|) * Q ^ (s.card + 1) := by ring
    rw [add_mul]
    linarith

/-- the indicator of a union, from below -/
theorem bonferroni {ι : Type} [DecidableEq ι] (s : Finset ι) (p : ι → Prop) [DecidablePred p] :
    (∑ i ∈ s, if p i then (1:ℝ) else 0) - (∑ q ∈ s.offDiag, if p q.1 ∧ p q.2 then (1:ℝ) else 0)
        ≤ (if ∃ i ∈ s, p i then 1 else 0) ∧
      (if ∃ i ∈ s, p i then (1:ℝ) else 0) ≤ ∑ i ∈ s, if p i then (1:ℝ) else 0 := by
  have e1 : (∑ i ∈ s, if p i then (1:ℝ) else 0) = (s.filter p).card := by
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  have e2 : (∑ q ∈ s.offDiag, if p q.1 ∧ p q.2 then (1:ℝ) else 0) = (s.filter p).offDiag.card := by
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
    congr 2
    ext q
    simp only [mem_filter, mem_offDiag]
    tauto
  rw [e1, e2, offDiag_card]
  by_cases c : ∃ i ∈ s, p i
  · rw [if_pos c]
    obtain ⟨i, hi, pi⟩ := c
    have n1 : 1 ≤ (s.filter p).card := card_pos.2 ⟨i, mem_filter.2 ⟨hi, pi⟩⟩
    set n := (s.filter p).card
    have nn : n ≤ n * n := Nat.le_mul_self n
    have nR : (1:ℝ) ≤ n := by exact_mod_cast n1
    refine ⟨?_, nR⟩
    rw [Nat.cast_sub nn, Nat.cast_mul]
    nlinarith only [sq_nonneg ((n:ℝ) - 1)]
  · rw [if_neg c]
    have : (s.filter p) = ∅ := filter_eq_empty_iff.2 fun i hi h => c ⟨i, hi, h⟩
    simp [this]

namespace Env

variable {E : Env} {C : Piece} {e P : ℝ} {r : ℕ} [Nonempty (Num E)]

theorem Pr_node (T : E.Time C e P r) (j : Fin C.size) (x : Num E) :
    E.Pr C (fun u => u j = x) = E.law C j.1 x := by
  unfold Pr law
  exact ex_upto (show j.1 + 1 ≤ C.size from j.2) (isLaw C T.pos _)
    (fun v : Fin (j.1+1) → Num E => if v (Fin.last _) = x then 1 else 0)

theorem Pr_bon (T : E.Time C e P r) {ι : Type} [DecidableEq ι] (s : Finset ι) (A : ι → (Fin C.size → Num E) → Prop)
    [∀ i, DecidablePred (A i)] (B : (Fin C.size → Num E) → Prop) [DecidablePred B]
    (hB : ∀ u, B u ↔ ∃ i ∈ s, A i u) :
    ∑ i ∈ s, E.Pr C (A i) - ∑ q ∈ s.offDiag, E.Pr C (fun u => A q.1 u ∧ A q.2 u) ≤ E.Pr C B ∧
      E.Pr C B ≤ ∑ i ∈ s, E.Pr C (A i) := by
  unfold Pr
  have iff : ∀ u, (if B u then (1:ℝ) else 0) = if ∃ i ∈ s, A i u then 1 else 0 :=
    fun u => if_congr (hB u) rfl rfl
  refine ⟨?_, ?_⟩
  · rw [← ex_sum, ← ex_sum, sub_eq_add_neg, ← neg_one_mul, ← ex_mul_left, ← ex_add]
    refine ex_le (isLaw C T.pos _) fun u => ?_
    have := (bonferroni s (fun i => A i u)).1
    rw [iff]
    linarith
  · rw [← ex_sum]
    refine ex_le (isLaw C T.pos _) fun u => ?_
    rw [iff]
    exact (bonferroni s (fun i => A i u)).2

end Env

/-! ## The drift -/

theorem mu_env (S : State) (P : ℝ) : S.env.mu P = 8 * P ^ 4 / (S.w:ℝ) := rfl

theorem small_le {P n w : ℝ} (P1 : 1 ≤ P) (n0 : 0 < n) (w0 : 0 < w) (wn : w ≤ 4 * n) :
    P / n ≤ 8 * P ^ 4 / w := by
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one P1
  rw [div_le_div_iff₀ n0 w0]
  have P4 : P ≤ P ^ 4 := le_self_pow₀ P1 (by norm_num)
  have := mul_le_mul_of_nonneg_left wn P0
  have := mul_le_mul_of_nonneg_right P4 n0.le
  have := mul_nonneg (pow_nonneg P0 4) n0.le
  linarith

attribute [local irreducible] h b

open Env

variable {S : State} {C : Piece} {e P : ℝ} {r : ℕ} [Nonempty (Env.Num S.env)]

/-- the hypotheses at a good time, for a piece that is not special -/
structure Good4 (S : State) (C : Piece) [Nonempty (Env.Num S.env)] (e P : ℝ) (r : ℕ) (Xc : Finset ℤ) : Prop where
  time : S.env.Time C e P r
  nd : (C.tch 0).Nodup
  avN : ∀ x ∈ S.avN, x ∈ X S.M
  avL : ∀ l ∈ S.avL, 0 < l ∧ S.z < S.M - l
  A0 : ∀ x ∈ S.avN, 0 < S.A x
  s0 : 0 < S.s
  Xc4 : Xc.card ≤ 4
  H : ∀ l ∈ S.avL, l ∉ Xc → ∀ p < C.size, Near (S.env.Ht l (C.tch p)) 2 e
  cher : ∀ x ∈ S.avN, x ∉ S.cher

/-- the two kinds of small errors -/
noncomputable def ω (S : State) (C : Piece) (P : ℝ) : ℝ := 40 * S.env.mu P + 128 * (C.size:ℝ) ^ 2 * S.env.mu P ^ 2

theorem ω_nn {Xc : Finset ℤ} (G : Good4 S C e P r Xc) : 0 ≤ ω S C P := by
  have : 0 ≤ S.env.mu P := mu_nn G.time.floor
  unfold ω
  positivity

theorem π_le {Xc : Finset ℤ} (G : Good4 S C e P r Xc) (x : ℤ) (hx : x ∈ S.avN) :
    0 ≤ S.π x ∧ S.π x ≤ S.env.mu P := by
  have T := G.time
  have n0 : 0 < S.n' := T.pos.n'
  have xX := G.avN x hx
  unfold X at xX
  have h1 : h S.M S.w S.z x ≤ 1 := h_le_one T.room (mem_Ioo.1 xX).1 (mem_Ioo.1 xX).2
  have h0 : 0 ≤ h S.M S.w S.z x := h_nn T.pos x
  have i0 : 0 ≤ S.env.ιN x := T.pos.ιN x
  refine ⟨div_nonneg (mul_nonneg h0 i0) n0.le, ?_⟩
  have w0 : (0:ℝ) < S.w := by exact_mod_cast T.pos.w
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one T.P1
  have h2 : S.π x ≤ P / S.n' :=
    div_le_div_of_nonneg_right ((mul_le_mul h1 (T.ιN x) i0 zero_le_one).trans_eq (one_mul _)) n0.le
  refine h2.trans ?_
  rw [mu_env]
  exact small_le T.P1 n0 w0 (w_le (E := S.env) T.floor)

/-- **a number** is used with probability `θ`, up to the errors -/
theorem p_nodes {Xc : Finset ℤ} (G : Good4 S C e P r Xc) (x : ℤ) (hx : x ∈ S.avN) (J : Finset (Fin C.size)) :
    |S.env.Pr C (fun u => ∃ j ∈ J, u j = ⟨x, G.avN x hx⟩) - J.card * S.π x|
      ≤ 150 * e * (J.card * S.π x) + ω S C P := by
  have T := G.time
  have m0 : 0 ≤ S.env.mu P := mu_nn T.floor
  obtain ⟨π0, πm⟩ := π_le G x hx
  have xX : x ∈ X S.env.M := G.avN x hx
  set xx : Num S.env := ⟨x, xX⟩ with hxx
  have bon := Pr_bon T J (fun j u => u j = xx) (fun u => ∃ j ∈ J, u j = xx) (fun _ => Iff.rfl)
  have pairs : ∑ q ∈ J.offDiag, S.env.Pr C (fun u => u q.1 = xx ∧ u q.2 = xx)
      ≤ (C.size:ℝ) ^ 2 * (4 * S.env.mu P ^ 2) := by
    have each : ∀ q ∈ J.offDiag,
        S.env.Pr C (fun u => u q.1 = xx ∧ u q.2 = xx) ≤ 4 * S.env.mu P ^ 2 := by
      intro q hq
      have ne := (mem_offDiag.1 hq).2.2
      have key : ∀ a b : Fin C.size, a.1 < b.1 → S.env.Pr C (fun u => u a = xx ∧ u b = xx)
          ≤ 4 * S.env.mu P ^ 2 := by
        intro a b ab
        refine le_trans (Pr_mono T.floor fun u h => ?_) (Pr_two T.floor (a, 0) (b, 0) ab (false, x) (false, x))
        exact ⟨by simp [item, Env.val, h.1, hxx], by simp [item, Env.val, h.2, hxx]⟩
      rcases lt_or_gt_of_ne (fun c => ne (Fin.ext c) : q.1.1 ≠ q.2.1) with c | c
      · exact key _ _ c
      · exact le_trans (Pr_mono T.floor fun u h => ⟨h.2, h.1⟩) (key q.2 q.1 c)
    refine (sum_le_card_nsmul _ _ _ each).trans ?_
    rw [nsmul_eq_mul]
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    rw [offDiag_card, sq]
    have : J.card ≤ C.size := (card_le_univ J).trans_eq (Fintype.card_fin _)
    exact_mod_cast (Nat.sub_le _ _).trans (Nat.mul_le_mul this this)
  -- the laws of the nodes
  set bad := (univ : Finset (Fin C.size)).filter fun j => C.tch j.1 ≠ [] with hbad
  have badc : bad.card ≤ 2 := by
    have : bad.card ≤ ∑ j : Fin C.size, (C.tch j.1).length := by
      rw [card_eq_sum_ones, sum_filter]
      refine sum_le_sum fun j _ => ?_
      split
      · next h => exact List.length_pos_iff.2 h
      · exact Nat.zero_le _
    exact this.trans ((Fin.sum_univ_eq_sum_range (fun j => (C.tch j).length) C.size).trans_le (sum_tch T.floor))
  have each : ∀ j : Fin C.size, |S.env.Pr C (fun u => u j = xx) - S.π x|
      ≤ 150 * e * S.π x + if j ∈ bad then 2 * S.env.mu P else 0 := by
    intro j
    rw [Pr_node T]
    have nl := node_law T j.1 j.2 xx
    have e0 := T.e0
    by_cases t : C.tch j.1 = []
    · have : j ∉ bad := by simp [hbad, t]
      rw [if_neg this, add_zero]
      have l : S.env.lam (C.tch j.1) xx.1 = S.π x := by
        rw [t]; simp [lam, prodS, Env.lens, State.π, hxx]; rfl
      unfold Near at nl
      rwa [l] at nl
    · have : j ∈ bad := mem_filter.2 ⟨mem_univ _, t⟩
      rw [if_pos this]
      have l1 : S.env.law C j.1 xx ≤ S.env.mu P := by
        have := ex_one (isLaw C T.pos (j.1+1)) (Nat.lt_succ_self _) m0
          (spread T.floor j.1 j.2) (fun _ => {xx}) (t := 1) (fun _ => (card_singleton _).le)
        rw [Nat.cast_one, one_mul] at this
        refine le_trans (le_of_eq ?_) this
        unfold law
        congr 1
        funext u
        simp only [mem_singleton]
        rfl
      have l0 := law_nn C T.pos j.1 xx
      have : 0 ≤ 150 * e * S.π x := mul_nonneg (by linarith) π0
      rw [abs_le]
      constructor <;> linarith
  have sum : |∑ j ∈ J, S.env.Pr C (fun u => u j = xx) - J.card * S.π x|
      ≤ 150 * e * (J.card * S.π x) + 4 * S.env.mu P := by
    have : (J.card:ℝ) * S.π x = ∑ _j ∈ J, S.π x := by simp
    rw [this, ← sum_sub_distrib]
    refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum fun j _ => each j).trans ?_)
    rw [sum_add_distrib, ← mul_sum, sum_ite_mem]
    simp only [sum_const, nsmul_eq_mul]
    have : ((J ∩ bad).card:ℝ) ≤ 2 := by exact_mod_cast (card_le_card inter_subset_right).trans badc
    have := mul_le_mul_of_nonneg_right this (show 0 ≤ 2 * S.env.mu P by linarith)
    linarith
  obtain ⟨s1, s2⟩ := abs_le.1 sum
  have k2 : 0 ≤ (C.size:ℝ) ^ 2 * S.env.mu P ^ 2 := by positivity
  unfold ω
  rw [abs_le]
  constructor <;> linarith [bon.1, bon.2]

theorem uses_num {C : Piece} {E : Env} (x : ℤ) (xX : x ∈ X E.M) (u : Fin C.size → Env.Num E) :
    Uses C u (false, x) ↔ ∃ j ∈ (univ : Finset (Fin C.size)), u j = ⟨x, xX⟩ := by
  constructor
  · rintro ⟨⟨j, c⟩, h⟩
    refine ⟨j, mem_univ _, Subtype.ext ?_⟩
    unfold item Env.val at h
    match c, h with
    | 0, h => exact congrArg Prod.snd (Option.some.inj h)
    | 1, h =>
      dsimp only at h
      split at h
      · cases h
      · simp at h
    | 2, h =>
      dsimp only at h
      cases hg : (C.tch j.1)[0]? <;> simp [hg] at h
    | 3, h =>
      dsimp only at h
      cases hg : (C.tch j.1)[1]? <;> simp [hg] at h
  · rintro ⟨j, _, h⟩
    exact ⟨(j, 0), by simp [item, Env.val, h]⟩

/-- **a number** is used with probability `θ`, up to the errors -/
theorem p_num {Xc : Finset ℤ} (G : Good4 S C e P r Xc) (x : ℤ) (hx : x ∈ S.avN) :
    |S.env.Pr C (fun u => Uses C u (false, x)) - C.size * S.π x|
      ≤ 150 * e * (C.size * S.π x) + ω S C P := by
  have h := p_nodes G x hx univ
  rw [card_univ, Fintype.card_fin] at h
  refine le_of_eq_of_le ?_ h
  congr 3
  funext u
  exact propext (uses_num (E := S.env) x (G.avN x hx) u)

/-- **a length** is used with probability `θ`, up to the errors -/
theorem p_len {Xc : Finset ℤ} (G : Good4 S C e P r Xc) (l : ℤ) (hl : l ∈ S.avL) (lx : l ∉ Xc) :
    |S.env.Pr C (fun u => Uses C u (true, l)) - C.size / (S.n' * S.s)|
      ≤ 200 * e * (C.size / (S.n' * S.s)) + ω S C P := by
  have T := G.time
  have m0 : 0 ≤ S.env.mu P := mu_nn T.floor
  have n0 : 0 < S.n' := T.pos.n'
  have s0 := G.s0
  obtain ⟨l0, lM⟩ := G.avL l hl
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one T.P1
  have w0 : (0:ℝ) < S.w := by exact_mod_cast T.pos.w
  have bpos : 0 < b S.M S.w S.z l := by
    have z0 : (0:ℝ) < S.z := by
      have : 1 ≤ S.z := T.z1
      exact_mod_cast (show 0 < S.z by omega)
    exact lt_of_lt_of_le (div_pos z0 w0) (b_ge T.room l0 lM)
  set t : ℝ := 1 / (S.n' * S.s) with ht
  have t0 : 0 ≤ t := by positivity
  have ι1 : S.env.ιL l * b S.M S.w S.z l / S.n' = t := by
    show (if l ∈ S.avL then (b S.M S.w S.z l * S.s)⁻¹ else 0) * _ / _ = _
    rw [if_pos hl, ht]
    have := bpos.ne'
    field_simp
  have tm : t ≤ S.env.mu P := by
    have i1 : S.env.ιL l ≤ P := T.ιL l
    have b1 : b S.M S.w S.z l ≤ 1 := b_le_one T.room l0
    have : t ≤ P / S.n' := by
      rw [← ι1]
      exact div_le_div_of_nonneg_right ((mul_le_mul i1 b1 bpos.le P0).trans_eq (mul_one _)) n0.le
    refine this.trans ?_
    rw [mu_env]
    exact small_le T.P1 n0 w0 (w_le (E := S.env) T.floor)
  set items : Finset (Fin C.size × Fin 4) := univ with hitems
  have iff : ∀ u : Fin C.size → Num S.env, Uses C u (true, l) ↔ ∃ i ∈ items, item C u i = some (true, l) := by
    intro u
    exact ⟨fun ⟨i, h⟩ => ⟨i, mem_univ _, h⟩, fun ⟨i, _, h⟩ => ⟨i, h⟩⟩
  have bon := Pr_bon T items (fun i u => item C u i = some (true, l)) _ iff
  -- the good items: parent edges of untouched nodes
  set good := items.filter fun i => i.2 = 1 ∧ i.1.1 ≠ 0 ∧ C.tch i.1.1 = [] with hgood
  set other := items.filter fun i => isS C i.1.1 i.2 ∨ (i.2 = 1 ∧ i.1.1 ≠ 0 ∧ C.tch i.1.1 ≠ []) with hother
  have vanish : ∀ i ∈ items, i ∉ good ∪ other → S.env.Pr C (fun u => item C u i = some (true, l)) = 0 := by
    intro i _ ni
    have : ∀ u : Fin C.size → Num S.env, ¬ item C u i = some (true, l) := by
      intro u h
      apply ni
      obtain ⟨j, c⟩ := i
      unfold item Env.val at h
      match c, h with
      | 0, h => simp at h
      | 1, h =>
        dsimp only at h
        by_cases j0 : j.1 = 0
        · rw [if_pos j0] at h; cases h
        rw [mem_union, hgood, hother, mem_filter, mem_filter]
        by_cases t : C.tch j.1 = []
        · exact Or.inl ⟨mem_univ _, rfl, j0, t⟩
        · exact Or.inr ⟨mem_univ _, Or.inr ⟨rfl, j0, t⟩⟩
      | 2, h =>
        dsimp only at h
        refine mem_union_right _ (mem_filter.2 ⟨mem_univ _, Or.inl (Or.inl ⟨rfl, ?_⟩)⟩)
        show 0 < (C.tch j.1).length
        by_contra q
        rw [List.getElem?_eq_none (Nat.le_of_not_lt q)] at h
        cases h
      | 3, h =>
        dsimp only at h
        refine mem_union_right _ (mem_filter.2 ⟨mem_univ _, Or.inl (Or.inr ⟨rfl, ?_⟩)⟩)
        show 1 < (C.tch j.1).length
        by_contra q
        rw [List.getElem?_eq_none (Nat.le_of_not_lt q)] at h
        cases h
    unfold Pr
    simp only [this, if_false]
    rw [ex_zero]
  have disj : Disjoint good other := by
    rw [disjoint_left]
    intro i hi ho
    obtain ⟨_, c1, _, t⟩ := mem_filter.1 hi
    rcases (mem_filter.1 ho).2 with (⟨c, _⟩ | ⟨c, _⟩) | ⟨_, _, t'⟩
    · rw [c1] at c; exact absurd c (by decide)
    · rw [c1] at c; exact absurd c (by decide)
    · exact t' t
  have total : ∑ i ∈ items, S.env.Pr C (fun u => item C u i = some (true, l))
      = ∑ i ∈ good, S.env.Pr C (fun u => item C u i = some (true, l))
        + ∑ i ∈ other, S.env.Pr C (fun u => item C u i = some (true, l)) := by
    rw [← sum_union disj]
    exact (sum_subset (subset_univ _) vanish).symm
  -- the parent edge of an untouched node
  have one : ∀ i ∈ good, |S.env.Pr C (fun u => item C u i = some (true, l)) - t| ≤ 200 * e * t := by
    rintro ⟨j, c⟩ hi
    obtain ⟨_, c1, j0, tj⟩ := mem_filter.1 hi
    simp only at c1 j0 tj
    subst c1
    obtain ⟨i, hi'⟩ : ∃ i, j.1 = i + 1 := ⟨j.1 - 1, by omega⟩
    have pj : C.par (i+1) < j.1 := hi' ▸ C.lt i
    have ps : C.par (i+1) < C.size := pj.trans j.2
    have js : i + 1 < C.size := hi' ▸ j.2
    have len : (C.tch (C.par (i+1))).length ≤ 2 := by
      by_cases c : C.par (i+1) = 0
      · rw [c]; exact T.top
      by_cases c' : C.par (i+1) = r
      · rw [c']; exact le_trans (T.second (c' ▸ ps)).2.2 (by norm_num)
      · rw [T.others _ (Nat.pos_of_ne_zero c) ps c']; simp
    have L := length_law T js (hi' ▸ tj) l l0 lM (G.H l hl lx _ ps) len
    rw [show S.env.ιL l * b S.env.M S.env.w S.env.z l / S.env.n' = t from ι1] at L
    have eq : S.env.Pr C (fun u => item C u (j, 1) = some (true, l))
        = ex (S.env.Q C) (i + 2) fun u => if |(u (Fin.last (i + 1))).1
          - (u ⟨C.par (i + 1), (C.lt i).trans (Nat.lt_succ_self _)⟩).1| = l then 1 else 0 := by
      obtain ⟨jv, jlt⟩ := j
      simp only at hi'
      subst hi'
      unfold Pr
      refine Eq.trans ?_ (ex_upto (show i + 2 ≤ C.size from jlt) (isLaw C T.pos _)
        (fun v : Fin (i+2) → Num S.env => if |(v (Fin.last (i + 1))).1
          - (v ⟨C.par (i + 1), (C.lt i).trans (Nat.lt_succ_self _)⟩).1| = l then 1 else 0))
      congr 1
      funext u
      refine if_congr ?_ rfl rfl
      show (if i + 1 = 0 then none else some (true, |(u ⟨i+1, jlt⟩).1
        - (u ⟨C.par (i+1), _⟩).1|)) = some (true, l) ↔ _
      rw [if_neg (Nat.succ_ne_zero i), Option.some.injEq, Prod.mk.injEq]
      exact and_iff_right rfl
    rw [eq]
    exact L
  have others : ∑ i ∈ other, S.env.Pr C (fun u => item C u i = some (true, l)) ≤ 6 * S.env.mu P := by
    have oc : other.card ≤ 3 := by
      have : other ⊆ (univ.filter fun j : Fin C.size => C.tch j.1 ≠ []).biUnion fun j =>
          (univ.filter fun c : Fin 4 => isS C j.1 c ∨ (c = 1 ∧ j.1 ≠ 0)).image fun c => (j, c) := by
        intro i hi
        obtain ⟨_, h⟩ := mem_filter.1 hi
        have t : C.tch i.1.1 ≠ [] := by
          rcases h with (⟨_, q⟩ | ⟨_, q⟩) | ⟨_, _, q⟩
          · exact List.length_pos_iff.1 q
          · exact List.length_pos_iff.1 (by omega)
          · exact q
        refine mem_biUnion.2 ⟨i.1, mem_filter.2 ⟨mem_univ _, t⟩, mem_image.2 ⟨i.2, mem_filter.2 ⟨mem_univ _, ?_⟩, rfl⟩⟩
        rcases h with h | ⟨a, b', _⟩
        exacts [Or.inl h, Or.inr ⟨a, b'⟩]
      refine (card_le_card this).trans (card_biUnion_le.trans ?_)
      have each : ∀ j ∈ univ.filter (fun j : Fin C.size => C.tch j.1 ≠ []),
          ((univ.filter fun c : Fin 4 => isS C j.1 c ∨ (c = 1 ∧ j.1 ≠ 0)).image fun c => (j, c)).card
            ≤ (C.tch j.1).length + (if j.1 = 0 then 0 else 1) := by
        intro j _
        refine card_image_le.trans ?_
        have s1 : (univ.filter fun c : Fin 4 => isS C j.1 c).card ≤ (C.tch j.1).length := by
          unfold isS
          rcases Nat.lt_or_ge 1 (C.tch j.1).length with h | h
          · refine le_trans (card_le_card (show (univ.filter fun c : Fin 4 => c = 2 ∧ 0 < (C.tch j.1).length
                ∨ c = 3 ∧ 1 < (C.tch j.1).length) ⊆ ({2, 3} : Finset (Fin 4)) from fun c hc => ?_))
              (card_le_two.trans h)
            rcases (mem_filter.1 hc).2 with ⟨q, _⟩ | ⟨q, _⟩ <;> simp [q]
          · rcases Nat.eq_zero_or_pos (C.tch j.1).length with h0 | h0
            · refine le_trans (le_of_eq (card_eq_zero.2 (filter_eq_empty_iff.2 fun c _ => ?_))) (Nat.zero_le _)
              simp [h0]
            · refine le_trans (card_le_card (show (univ.filter fun c : Fin 4 => c = 2 ∧ 0 < (C.tch j.1).length
                  ∨ c = 3 ∧ 1 < (C.tch j.1).length) ⊆ ({2} : Finset (Fin 4)) from fun c hc => ?_)) h0
              rcases (mem_filter.1 hc).2 with ⟨q, _⟩ | ⟨_, q⟩
              · simp [q]
              · omega
        rw [filter_or]
        refine (card_union_le _ _).trans (Nat.add_le_add s1 ?_)
        split
        · next j0 =>
          refine le_of_eq (card_eq_zero.2 (filter_eq_empty_iff.2 fun c _ h => h.2 j0))
        · refine le_trans (card_le_card (show _ ⊆ ({1} : Finset (Fin 4)) from fun c hc => ?_)) le_rfl
          exact mem_singleton.2 (mem_filter.1 hc).2.1
      refine (sum_le_sum each).trans ?_
      -- at most two touched nodes, two edges to `S` in all
      have lens2 : ∑ j ∈ univ.filter (fun j : Fin C.size => C.tch j.1 ≠ []), (C.tch j.1).length ≤ 2 :=
        (sum_le_sum_of_subset (filter_subset _ _)).trans
          ((Fin.sum_univ_eq_sum_range (fun j => (C.tch j).length) C.size).trans_le (sum_tch T.floor))
      have below : ∑ j ∈ univ.filter (fun j : Fin C.size => C.tch j.1 ≠ []), (if j.1 = 0 then 0 else 1) ≤ 1 := by
        rw [sum_ite, sum_const_zero, zero_add, sum_const, smul_eq_mul, mul_one]
        refine card_le_one.2 fun a ha c hc => Fin.ext ?_
        have key : ∀ a ∈ (univ.filter fun j : Fin C.size => C.tch j.1 ≠ []).filter (fun j => ¬ j.1 = 0),
            a.1 = r := by
          intro a ha
          obtain ⟨h1, h2⟩ := mem_filter.1 ha
          by_contra q
          exact (mem_filter.1 h1).2 (T.others _ (Nat.pos_of_ne_zero h2) a.2 q)
        rw [key a ha, key c hc]
      rw [sum_add_distrib]
      omega
    have each : ∀ i ∈ other, S.env.Pr C (fun u => item C u i = some (true, l)) ≤ 2 * S.env.mu P :=
      fun i _ => Pr_item T.floor i _
    refine (sum_le_card_nsmul _ _ _ each).trans ?_
    rw [nsmul_eq_mul]
    have : (other.card:ℝ) ≤ 3 := by exact_mod_cast oc
    have := mul_le_mul_of_nonneg_right this (show 0 ≤ 2 * S.env.mu P by linarith)
    linarith
  have others0 : 0 ≤ ∑ i ∈ other, S.env.Pr C (fun u => item C u i = some (true, l)) :=
    sum_nonneg fun i _ => ex_nonneg (isLaw C T.pos _) fun _ => by split <;> norm_num
  -- how many good items
  have gc : good.card ≤ C.size ∧ C.size ≤ good.card + 2 := by
    set J := (univ : Finset (Fin C.size)).filter fun j => j.1 ≠ 0 ∧ C.tch j.1 = [] with hJ
    have e : good = J.image fun j => (j, (1 : Fin 4)) := by
      ext ⟨j, c⟩
      simp only [hgood, hJ, hitems, mem_filter, mem_univ, true_and, mem_image, Prod.mk.injEq]
      constructor
      · rintro ⟨c1, a, b'⟩; exact ⟨j, ⟨a, b'⟩, rfl, c1.symm⟩
      · rintro ⟨j', ⟨a, b'⟩, rfl, c1⟩; exact ⟨c1.symm, a, b'⟩
    have gJ : good.card = J.card := by
      rw [e, card_image_of_injective _ fun a c h => (Prod.mk.inj h).1]
    have sub : (univ : Finset (Fin C.size)) ⊆ J ∪ univ.filter (fun j => j.1 = 0 ∨ j.1 = r) := by
      intro j _
      rw [mem_union, hJ, mem_filter, mem_filter]
      by_cases j0 : j.1 = 0
      · exact Or.inr ⟨mem_univ _, Or.inl j0⟩
      by_cases jr : j.1 = r
      · exact Or.inr ⟨mem_univ _, Or.inr jr⟩
      exact Or.inl ⟨mem_univ _, j0, T.others _ (Nat.pos_of_ne_zero j0) j.2 jr⟩
    have two : (univ.filter fun j : Fin C.size => j.1 = 0 ∨ j.1 = r).card ≤ 2 := by
      have : (univ.filter fun j : Fin C.size => j.1 = 0 ∨ j.1 = r).image Fin.val ⊆ {0, r} := by
        intro x hx
        obtain ⟨j, hj, rfl⟩ := mem_image.1 hx
        simpa using (mem_filter.1 hj).2
      have := card_le_card this
      rw [card_image_of_injective _ Fin.val_injective] at this
      exact this.trans card_le_two
    have h1 := (card_le_card sub).trans (card_union_le _ _)
    rw [card_univ, Fintype.card_fin] at h1
    refine ⟨?_, by omega⟩
    rw [gJ]
    exact (card_le_univ J).trans (by rw [Fintype.card_fin])
  have gsum : |∑ i ∈ good, S.env.Pr C (fun u => item C u i = some (true, l)) - C.size * t|
      ≤ 200 * e * (C.size * t) + 2 * S.env.mu P := by
    have h1 : |∑ i ∈ good, S.env.Pr C (fun u => item C u i = some (true, l)) - good.card * t|
        ≤ good.card * (200 * e * t) := by
      have : (good.card:ℝ) * t = ∑ _i ∈ good, t := by simp
      rw [this, ← sum_sub_distrib]
      refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum one).trans_eq ?_)
      simp
    have c1 : (good.card:ℝ) ≤ C.size := by exact_mod_cast gc.1
    have c2 : (C.size:ℝ) ≤ good.card + 2 := by exact_mod_cast gc.2
    have h2 : |(good.card:ℝ) * t - C.size * t| ≤ 2 * S.env.mu P := by
      rw [← sub_mul, abs_mul, abs_of_nonneg t0]
      have : |(good.card:ℝ) - C.size| ≤ 2 := by rw [abs_le]; constructor <;> linarith
      exact mul_le_mul this tm t0 (by norm_num)
    have h3 : (good.card:ℝ) * (200 * e * t) ≤ 200 * e * (C.size * t) := by
      have e0 := T.e0
      have := mul_le_mul_of_nonneg_right c1 (show 0 ≤ 200 * e * t by positivity)
      linarith
    have := abs_sub_le (∑ i ∈ good, S.env.Pr C (fun u => item C u i = some (true, l))) (good.card * t) (C.size * t)
    linarith
  have pairs : ∑ q ∈ items.offDiag, S.env.Pr C (fun u => item C u q.1 = some (true, l) ∧ item C u q.2 = some (true, l))
      ≤ 64 * (C.size:ℝ) ^ 2 * S.env.mu P ^ 2 + 24 * S.env.mu P :=
    pair_sum T.floor _ (true, l) (true, l) (fun q hq => Or.inl (mem_offDiag.1 hq).2.2)
  have e2 : (C.size:ℝ) / (S.n' * S.s) = C.size * t := by rw [ht]; ring
  rw [e2]
  obtain ⟨g1, g2⟩ := abs_le.1 gsum
  have k2 : 0 ≤ (C.size:ℝ) ^ 2 * S.env.mu P ^ 2 := by positivity
  unfold ω
  rw [abs_le]
  have b1 := bon.1
  have b2 := bon.2
  rw [total] at b1 b2
  constructor <;> linarith

end TwoStars
