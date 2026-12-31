import TwoStars.Follow
import TwoStars.Stop

/-!
# §6.5 for the actual pieces: Lemma 5

`Facts` is what the closeness of the tests at a time has to give; §3 to §5 supply it.
-/

open Finset

namespace TwoStars

open Env State

/-- the mean over the draws as a sum over all outcomes -/
theorem ex_eq_sum {α : Type} [Fintype α] [DecidableEq α] (Q : (j : ℕ) → (Fin j → α) → α → ℝ) :
    ∀ (k : ℕ) (f : (Fin k → α) → ℝ),
      ex Q k f = ∑ u : Fin k → α, (∏ j : Fin k, Q j (upto u j.1 j.2.le) (u j)) * f u := by
  intro k
  induction k with
  | zero =>
    intro f
    rw [Fintype.sum_unique]
    simp only [univ_eq_empty, prod_empty, one_mul]
    exact congrArg f (Subsingleton.elim _ _)
  | succ k ih =>
    intro f
    show ex Q k (fun y => ∑ z, Q k y z * f (Fin.snoc y z)) = _
    rw [ih, ← Equiv.sum_comp (Fin.snocEquiv fun _ => α), Fintype.sum_prod_type, sum_comm]
    refine sum_congr rfl fun y _ => ?_
    rw [mul_sum]
    refine sum_congr rfl fun z _ => ?_
    have e : (Fin.snocEquiv fun _ => α) (z, y) = Fin.snoc y z := rfl
    rw [e, Fin.prod_univ_castSucc, mul_assoc]
    have pre : ∀ (j : ℕ) (h : j ≤ k), upto (Fin.snoc y z : Fin (k+1) → α) j (h.trans (Nat.le_succ k)) = upto y j h := by
      intro j h
      funext i
      unfold upto
      exact Fin.snoc_castSucc (α := fun _ => α) z y ⟨i.1, lt_of_lt_of_le i.2 h⟩
    congr 1
    · refine prod_congr rfl fun j _ => ?_
      rw [Fin.snoc_castSucc]
      exact congrArg (fun w => Q j.1 w (y j)) (pre j.1 j.2.le).symm
    · rw [Fin.snoc_last]
      exact congrArg (fun w => Q k w z * f (Fin.snoc y z)) (pre k le_rfl).symm

section

variable (M : ℤ) (C : ℕ → Piece) (Kc : (i : ℕ) → Finset (Fin (C i).size))

/-- the outcomes of piece `i` -/
abbrev Out (i : ℕ) : Type := Fin (C i).size → {x : ℤ // x ∈ X M}

/-- the state with its `M` pinned, so that the outcomes have the right type -/
abbrev pin (s : State) : State := { s with M := M }

variable [Nonempty {x : ℤ // x ∈ X M}]

instance (s : State) : Nonempty (Env.Num (pin M s).env) := inferInstanceAs (Nonempty {x : ℤ // x ∈ X M})

set_option allowUnsafeReducibility true in
attribute [local reducible] State.env

/-- the draw of piece `i`, conditioned on no collision -/
noncomputable def lawR (i : ℕ) (s : State) (o : Out M C i) : ℝ :=
  if Good6 (E := (pin M s).env) (C i) (o : Fin (C i).size → Env.Num (pin M s).env) then
    (∏ j : Fin (C i).size, (pin M s).env.Q (C i) j (upto o j.1 j.2.le) (o j))
      / (pin M s).env.Pr (C i) (fun u => Good6 (C i) u)
  else 0

noncomputable def nextR (i : ℕ) (s : State) (o : Out M C i) : State := (pin M s).after (C i) o (Kc i)

theorem sum_lawR (i : ℕ) (s : State) (f : Out M C i → ℝ) :
    ∑ o, lawR M C i s o * f o = cond (pin M s) (C i) f := by
  have h : ex ((pin M s).env.Q (C i)) (C i).size (fun u => if Good6 (C i) u then f u else 0)
      = ∑ u : Out M C i, (∏ j : Fin (C i).size, (pin M s).env.Q (C i) j (upto u j.1 j.2.le) (u j))
          * (if Good6 (E := (pin M s).env) (C i) (u : Fin (C i).size → Env.Num (pin M s).env) then f u else 0) :=
    ex_eq_sum _ _ _
  unfold cond lawR
  rw [h, sum_div]
  refine sum_congr rfl fun o _ => ?_
  split <;> ring

theorem pin_eq {s : State} (h : s.M = M) : pin M s = s := by cases s; cases h; rfl

variable {T₁ T₂ : Type} [Fintype T₁] [Fintype T₂] {I : T₁ → Type}

/-- what every piece needs, including one that touches a special node: the floors and the sizes -/
structure Crude (s : State) (i : ℕ) (core : (t : T₁) → CTest (I t)) (fol : T₂ → Tst)
    (P Q σ Wm p : ℝ) (r : ℕ) : Prop where
  floor : (pin M s).env.Floor (C i) P r
  step : StepOk (pin M s) (C i)
  nd : ((C i).tch 0).Nodup
  p : 32 * ((C i).size:ℝ)^2 * (pin M s).env.mu P ≤ p
  coreOk : ∀ t, (core t).Ok (pin M s)
  coreAt : ∀ t el, (core t).at (pin M s) el ≤ σ
  folOk : ∀ t, (fol t).Ok (pin M s) Q
  folAt : ∀ t el, (fol t).at el ≤ σ
  folW : ∀ t, (fol t).W ≤ Wm
  cher : (Kc i).card ≤ s.ρ

/-- what has to hold at a good time for a piece that is not special -/
structure Facts (s : State) (i : ℕ) (core : (t : T₁) → CTest (I t)) (fol : T₂ → Tst)
    (e P Q σ : ℝ) (r : ℕ) (Xc : Finset ℤ) (bads : Finset Elem) (nb : ℕ) : Prop where
  good : Good5 (pin M s) (C i) e P r Xc
  coreBad : ∀ t, ∀ j ∈ (core t).J, term (pin M s) ((core t).F j) ≠ 0 →
    (∀ el ∈ (core t).F j, el ∉ bads) → ∀ el ∈ (core t).F j, ok Xc (pin M s) el
  folBad : ∀ t, ∀ j ∈ (fol t).J, ∀ f ∈ (fol t).F j, f.1 ∉ bads → f.2 = false → (pin M s).val f ≠ 0 →
    ok Xc (pin M s) f.1
  bads : bads.card ≤ nb

/-- the constants of a run -/
structure Const where
  n' : ℝ
  s0 : ℝ
  P : ℝ
  w : ℤ
  Q : ℝ
  σ : ℝ
  Wm : ℝ
  nb : ℕ
  p : ℝ

namespace Const

variable (K : Const)

noncomputable def sS (i : ℕ) : ℝ := K.s0 - ∑ l ∈ range i, (C l).size / K.n'
noncomputable def τ (i : ℕ) : ℝ := 2 * (C i).size / (K.n' * K.sS C i)
noncomputable def μ : ℝ := 8 * K.P ^ 4 / K.w
noncomputable def om (i : ℕ) : ℝ := 40 * K.μ + 128 * ((C i).size:ℝ)^2 * K.μ^2
noncomputable def om2 (i : ℕ) : ℝ :=
  64 * ((C i).size:ℝ)^2 * K.μ^2 + 24 * K.μ + 32 * (C i).size * K.μ * K.τ C i + 4 * K.τ C i ^ 2
noncomputable def D1 (i : ℕ) : ℝ := 128 * (C i).size * K.σ + 384 * K.τ C i
noncomputable def D2 (i : ℕ) : ℝ := big K.Q * (1 + K.Q) * (32 * (C i).size * K.σ + 16 * K.τ C i * K.Wm)
noncomputable def c (i : ℕ) : ℝ := max (K.D1 C i) (K.D2 C i)
/-- the growth factor of one piece -/
noncomputable def a (i : ℕ) : ℝ := 19200 * K.τ C i
noncomputable def rem1 (i : ℕ) : ℝ :=
  24 * K.om C i + 576 * K.om2 C i + K.nb * K.σ * (128 * (4 * (C i).size * K.μ + K.τ C i)) + 4 * K.p * K.D1 C i
noncomputable def rem2 (i : ℕ) (E1 : ℝ) : ℝ :=
  big K.Q * (K.Wm * (19200 * K.Q * E1 * K.τ C i + 24 * K.Q * K.om C i + 56 * (1+K.Q)^2 * K.om2 C i)
    + 8 * K.nb * K.σ * ((1+K.Q) * (8 * (C i).size * K.μ + 2 * K.τ C i))) + 4 * K.p * K.D2 C i

/-- the small errors of piece `i`; a special piece only has its largest step -/
noncomputable def R1 (sp : Finset ℕ) (i : ℕ) : ℝ := if i ∈ sp then K.c C i else K.rem1 C i
noncomputable def R2 (sp : Finset ℕ) (E1 : ℝ) (i : ℕ) : ℝ := if i ∈ sp then K.c C i else K.rem2 C i E1

end Const

/-- the numbers have to be in the right ranges -/
structure Sane (K : Const) (N : ℕ) : Prop where
  n' : 0 < K.n'
  P : 0 ≤ K.P
  w : 0 < K.w
  Q : 1 ≤ K.Q
  σ : 0 ≤ K.σ
  Wm : 0 ≤ K.Wm
  p : 0 ≤ K.p
  p2 : K.p ≤ 1/2
  sS : ∀ i ≤ N, 0 < K.sS C i

/-- **Lemma 5**: the pieces can be drawn so that all tests stay near their ideal values -/
theorem lemma5 (K : Const) (N : ℕ) (V : Sane C K N) (s0 : State) (s0M : s0.M = M) (s0n : s0.n' = K.n')
    (s0s : s0.s = K.s0) (s0w : s0.w = K.w)
    (core : (t : T₁) → CTest (I t)) (fol : T₂ → Tst) (φ1 : T₁ → ℝ) (φ2 : T₂ → ℝ)
    (η0 E1 E2 δ0 x l : ℝ) (η00 : 0 < η0) (x0 : 0 ≤ x) (l0 : 0 < l) (δ00 : 0 ≤ δ0)
    (start1 : ∀ t, |(core t).ev s0 - φ1 t| ≤ δ0) (start2 : ∀ t, |(fol t).ev s0 - φ2 t| ≤ δ0)
    (r : ℕ → ℕ) (Xc : ℕ → Finset ℤ) (bads : ℕ → Finset Elem) (sp : Finset ℕ)
    (Inv : ℕ → State → Prop) (inv0 : Inv 0 s0)
    (invStep : ∀ i < N, ∀ s, Inv i s → ∀ o, 0 < lawR M C i s o → Inv (i+1) (nextR M C Kc i s o))
    (facts : ∀ i < N, ∀ s : State, Inv i s → s.M = M → s.w = K.w → s.n' = K.n' → s.s = K.sS C i →
      s.ρ = s0.ρ - ∑ l ∈ range i, (Kc l).card → ∀ e, η0 ≤ e → e ≤ E1 →
      (∀ t, |(core t).ev s - φ1 t| ≤ e) → (∀ t, |(fol t).ev s - φ2 t| ≤ E2) →
      Crude M C Kc s i core fol K.P K.Q K.σ K.Wm K.p (r i)
        ∧ (i ∉ sp → Facts M C s i core fol (4 * e) K.P K.Q K.σ (r i) (Xc i) (bads i) K.nb))
    (room : Real.log (2 * Fintype.card (T₁ ⊕ T₂)) / l + l * (∑ j ∈ range N, 4 * K.c C j ^ 2) / 2 ≤ x)
    (end1 : (η0 + δ0 + x + ∑ i ∈ range N, K.R1 C sp i)
      * Real.exp (19200 * 2 * Real.log (K.sS C 0 / K.sS C N)) ≤ E1)
    (end2 : δ0 + x + ∑ i ∈ range N, K.R2 C sp E1 i ≤ E2) :
    ∃ p : ℕ → State, Path (nextR M C Kc) (lawR M C) s0 p N ∧
      ∀ j ≤ N, (∀ t, |(core t).ev (p j) - φ1 t| ≤ E1) ∧ (∀ t, |(fol t).ev (p j) - φ2 t| ≤ E2) := by
  classical
  set val : T₁ ⊕ T₂ → State → ℝ := Sum.elim (fun t s => (core t).ev s) (fun t s => (fol t).ev s) with hval
  have n0 := V.n'
  have μ0 : 0 ≤ K.μ := by
    have : (0:ℝ) < K.w := by exact_mod_cast V.w
    have := V.P
    unfold Const.μ; positivity
  have τ0 : ∀ i < N, 0 ≤ K.τ C i := fun i iN => by
    have := V.sS i iN.le
    unfold Const.τ; positivity
  have om0 : ∀ i, 0 ≤ K.om C i := fun i => by unfold Const.om; positivity
  have om20 : ∀ i < N, 0 ≤ K.om2 C i := fun i iN => by
    have := τ0 i iN
    unfold Const.om2; positivity
  have B0 := big_nn V.Q
  have Q0 : 0 ≤ K.Q := le_trans zero_le_one V.Q
  have D10 : ∀ i < N, 0 ≤ K.D1 C i := fun i iN => by
    have := τ0 i iN
    have := V.σ
    unfold Const.D1; positivity
  have D20 : ∀ i < N, 0 ≤ K.D2 C i := fun i iN => by
    have := τ0 i iN
    have := V.σ
    have := V.Wm
    unfold Const.D2; positivity
  have rem10 : ∀ i < N, 0 ≤ K.rem1 C i := fun i iN => by
    have := om0 i
    have := om20 i iN
    have := τ0 i iN
    have := V.σ
    have := V.p
    have := D10 i iN
    unfold Const.rem1; positivity
  have a0 : ∀ i < N, 0 ≤ K.a C i := fun i iN => by
    have := τ0 i iN
    unfold Const.a; positivity
  -- what stays the same along a path
  have inv : ∀ i ≤ N, ∀ p, Path (nextR M C Kc) (lawR M C) s0 p i → ∀ j ≤ i,
      (p j).M = M ∧ (p j).w = K.w ∧ (p j).n' = K.n' ∧ (p j).s = K.sS C j
        ∧ (p j).ρ = s0.ρ - ∑ l ∈ range j, (Kc l).card := by
    intro i _ p path j
    induction j with
    | zero =>
      intro _
      rw [path.1]
      exact ⟨s0M, s0w, s0n, by simp [Const.sS, s0s], by simp⟩
    | succ j ih =>
      intro ji
      obtain ⟨h1, h2, h3, h4, h5⟩ := ih (Nat.le_of_succ_le ji)
      obtain ⟨o, _, e⟩ := path.2 j ji
      rw [e]
      refine ⟨rfl, h2, h3, ?_, ?_⟩
      · show (p j).s - (C j).size / (p j).n' = K.sS C (j+1)
        rw [h4, h3]
        unfold Const.sS
        rw [sum_range_succ]
        ring
      · show (p j).ρ - (Kc j).card = _
        rw [h5, sum_range_succ, Nat.sub_sub]
  have invAll : ∀ i ≤ N, ∀ p, Path (nextR M C Kc) (lawR M C) s0 p i → ∀ j ≤ i, Inv j (p j) := by
    intro i iN p path j
    induction j with
    | zero => intro _; rw [path.1]; exact inv0
    | succ j ih =>
      intro ji
      obtain ⟨o, pos, e⟩ := path.2 j ji
      rw [e]
      exact invStep j (lt_of_lt_of_le ji iN) _ (ih (Nat.le_of_succ_le ji)) o pos
  -- the facts give the law, the step bound and the mean
  have at_time : ∀ i < N, ∀ s : State, s.M = M → ∀ e, 0 ≤ e →
      Crude M C Kc s i core fol K.P K.Q K.σ K.Wm K.p (r i) →
      (i ∉ sp → Facts M C s i core fol (4 * e) K.P K.Q K.σ (r i) (Xc i) (bads i) K.nb) →
      s.w = K.w → s.n' = K.n' → s.s = K.sS C i →
      (∀ o, 0 ≤ lawR M C i s o) ∧ ∑ o, lawR M C i s o = 1
      ∧ (∀ o t, |val t (nextR M C Kc i s o) - val t s| ≤ K.c C i)
      ∧ (∀ t, |mean (nextR M C Kc) (lawR M C) val i s (Sum.inl t)| ≤ K.a C i * e + K.R1 C sp i)
      ∧ (E1 ≥ e → ∀ t, |mean (nextR M C Kc) (lawR M C) val i s (Sum.inr t)| ≤ K.R2 C sp E1 i) := by
    intro i iN s sM e e0 F G' sw sn ss
    have pe : pin M s = s := pin_eq M sM
    have Tm := F.floor
    have μe : (pin M s).env.mu K.P = K.μ := by
      show 8 * K.P ^ 4 / ((pin M s).w:ℝ) = _
      rw [show (pin M s).w = K.w from sw]; rfl
    have τe : τ (pin M s) (C i) = K.τ C i := by
      unfold TwoStars.τ Const.τ
      rw [show (pin M s).n' = K.n' from sn, show (pin M s).s = K.sS C i from ss]
    have ωe : ω (pin M s) (C i) K.P = K.om C i := by unfold ω Const.om; rw [μe]
    have ω2e : ω2 (pin M s) (C i) K.P = K.om2 C i := by unfold ω2 Const.om2; rw [μe, τe]
    have col : (pin M s).env.Pr (C i) (fun u => ¬ Good6 (C i) u) ≤ K.p := by
      refine (collide Tm F.nd).trans ?_
      exact F.p
    have G1 : 0 < (pin M s).env.Pr (C i) (fun u => Good6 (C i) u) := by
      have : (pin M s).env.Pr (C i) (fun u => Good6 (C i) u)
          + (pin M s).env.Pr (C i) (fun u => ¬ Good6 (C i) u) = 1 := by
        unfold Env.Pr
        rw [← ex_add]
        conv_rhs => rw [← ex_const (isLaw (C i) Tm.pos (C i).size) (1:ℝ)]
        congr 1
        funext u
        by_cases g : Good6 (C i) u <;> simp [g]
      linarith [V.p2]
    have nn : ∀ o, 0 ≤ lawR M C i s o := by
      intro o
      unfold lawR
      split
      · refine div_nonneg (prod_nonneg fun j _ => ?_) G1.le
        exact (isLaw (C i) Tm.pos (C i).size).nonneg j.1 j.2 _ _
      · exact le_rfl
    have one : ∑ o, lawR M C i s o = 1 := by
      have := sum_lawR M C i s (fun _ => 1)
      simp only [mul_one] at this
      rw [this]
      unfold cond
      exact div_self G1.ne'
    have s1 : ∀ t o, |(core t).ev (nextR M C Kc i s o) - (core t).ev (pin M s)| ≤ K.D1 C i := by
      intro t o
      have := core_step F.step (core t) (F.coreOk t) K.σ V.σ (F.coreAt t) (Kc i) o
      rw [τe] at this
      exact this
    have s2 : ∀ t o, |(fol t).ev (nextR M C Kc i s o) - (fol t).ev (pin M s)| ≤ K.D2 C i := by
      intro t o
      have kρ : (Kc i).card ≤ (pin M s).ρ := F.cher
      have := tst_step F.step V.Q (fol t) (F.folOk t) K.σ V.σ (F.folAt t) kρ o
      rw [τe] at this
      refine this.trans ?_
      unfold Const.D2
      have := mul_le_mul_of_nonneg_left (F.folW t) (show 0 ≤ 16 * K.τ C i by linarith [τ0 i iN])
      exact mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg B0 (by linarith))
    have step : ∀ o t, |val t (nextR M C Kc i s o) - val t s| ≤ K.c C i := by
      intro o t
      rcases t with t | t
      · have h := s1 t o
        rw [pe] at h
        exact h.trans (le_max_left _ _)
      · have h := s2 t o
        rw [pe] at h
        exact h.trans (le_max_right _ _)
    have cm : ∀ (f : State → ℝ), ∑ o, lawR M C i s o * (f (nextR M C Kc i s o) - f s)
        = cond (pin M s) (C i) (fun u => f ((pin M s).after (C i) u (Kc i)) - f (pin M s)) := by
      intro f
      rw [← sum_lawR M C i s]
      refine sum_congr rfl fun o _ => ?_
      exact congrArg (fun t => lawR M C i s o * (f (nextR M C Kc i s o) - f t)) pe.symm
    have crude : ∀ t, |mean (nextR M C Kc) (lawR M C) val i s t| ≤ K.c C i := by
      intro t
      show |∑ o, lawR M C i s o * (val t (nextR M C Kc i s o) - val t s)| ≤ _
      refine (abs_sum_le_sum_abs _ _).trans ?_
      have : ∀ o ∈ univ, |lawR M C i s o * (val t (nextR M C Kc i s o) - val t s)|
          ≤ lawR M C i s o * K.c C i := fun o _ => by
        rw [abs_mul, abs_of_nonneg (nn o)]
        exact mul_le_mul_of_nonneg_left (step o t) (nn o)
      refine (sum_le_sum this).trans ?_
      rw [← sum_mul, one, one_mul]
    by_cases isp : i ∈ sp
    · refine ⟨nn, one, step, fun t => ?_, fun _ t => ?_⟩
      · unfold Const.R1; rw [if_pos isp]
        have := crude (Sum.inl t)
        have : 0 ≤ K.a C i * e := mul_nonneg (a0 i iN) e0
        linarith
      · unfold Const.R2; rw [if_pos isp]
        exact crude _
    have F' := G' isp
    have G := F'.good
    unfold Const.R1 Const.R2
    rw [if_neg isp, if_neg isp]
    refine ⟨nn, one, step, fun t => ?_, fun eE t => ?_⟩
    · show |∑ o, lawR M C i s o * ((core t).ev (nextR M C Kc i s o) - (core t).ev s)| ≤ _
      rw [cm fun s => (core t).ev s]
      have h1 := cond_near Tm.pos (fun u => (core t).ev ((pin M s).after (C i) u (Kc i)) - (core t).ev (pin M s))
        (K.D1 C i) (fun u => s1 t u) K.p col V.p2
      have h2 := core_free G (core t) (F.coreOk t) K.σ V.σ (F.coreAt t) (Kc i) (bads i) (F'.coreBad t)
      rw [τe, ωe, ω2e, μe] at h2
      have nbR : ((bads i).card:ℝ) ≤ K.nb := by exact_mod_cast F'.bads
      have z : 0 ≤ K.σ * (128 * (4 * (C i).size * K.μ + K.τ C i)) := by
        have := τ0 i iN
        have := V.σ
        positivity
      have h3 := mul_le_mul_of_nonneg_right nbR z
      have tri := abs_sub_abs_le_abs_sub (cond (pin M s) (C i)
          (fun u => (core t).ev ((pin M s).after (C i) u (Kc i)) - (core t).ev (pin M s)))
        (ex ((pin M s).env.Q (C i)) (C i).size
          (fun u => (core t).ev ((pin M s).after (C i) u (Kc i)) - (core t).ev (pin M s)))
      unfold Const.a Const.rem1
      linarith
    · show |∑ o, lawR M C i s o * ((fol t).ev (nextR M C Kc i s o) - (fol t).ev s)| ≤ _
      rw [cm fun s => (fol t).ev s]
      have kρ : (Kc i).card ≤ (pin M s).ρ := F.cher
      have h1 := cond_near Tm.pos (fun u => (fol t).ev ((pin M s).after (C i) u (Kc i)) - (fol t).ev (pin M s))
        (K.D2 C i) (fun u => s2 t u) K.p col V.p2
      have h2 := tst_free G V.Q (fol t) (F.folOk t) K.σ (F.folAt t) kρ (bads i) (F'.folBad t)
      rw [τe, ωe, ω2e, μe] at h2
      have nbR : ((bads i).card:ℝ) ≤ K.nb := by exact_mod_cast F'.bads
      have τi := τ0 i iN
      have om0i := om0 i
      have om2i := om20 i iN
      have z : 0 ≤ 8 * K.σ * ((1+K.Q) * (8 * (C i).size * K.μ + 2 * K.τ C i)) := by
        have := V.σ
        positivity
      have h3 := mul_le_mul_of_nonneg_right nbR z
      have eT : 4800 * K.Q * (4 * e) * K.τ C i ≤ 19200 * K.Q * E1 * K.τ C i := by
        have := mul_le_mul_of_nonneg_left eE (show 0 ≤ 19200 * K.Q by positivity)
        have : 4800 * K.Q * (4 * e) ≤ 19200 * K.Q * E1 := by linarith
        exact mul_le_mul_of_nonneg_right this τi
      have X0 : 0 ≤ 8 * (600 * K.Q * (4 * e) * K.τ C i + 3 * K.Q * K.om C i) + 56 * (1+K.Q)^2 * K.om2 C i := by
        have := mul_nonneg (mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 600) Q0) (show (0:ℝ) ≤ 4 * e by linarith)) τi
        positivity
      have h4 := mul_le_mul_of_nonneg_right (F.folW t) X0
      have h5 := mul_le_mul_of_nonneg_left eT V.Wm
      have h6 : big K.Q * ((fol t).W * (8 * (600 * K.Q * (4 * e) * K.τ C i + 3 * K.Q * K.om C i)
            + 56 * (1+K.Q)^2 * K.om2 C i)
            + 8 * (bads i).card * K.σ * ((1+K.Q) * (8 * (C i).size * K.μ + 2 * K.τ C i)))
          ≤ big K.Q * (K.Wm * (19200 * K.Q * E1 * K.τ C i + 24 * K.Q * K.om C i + 56 * (1+K.Q)^2 * K.om2 C i)
            + 8 * K.nb * K.σ * ((1+K.Q) * (8 * (C i).size * K.μ + 2 * K.τ C i))) := by
        refine mul_le_mul_of_nonneg_left ?_ B0
        linarith
      have tri := abs_sub_abs_le_abs_sub (cond (pin M s) (C i)
          (fun u => (fol t).ev ((pin M s).after (C i) u (Kc i)) - (fol t).ev (pin M s)))
        (ex ((pin M s).env.Q (C i)) (C i).size
          (fun u => (fol t).ev ((pin M s).after (C i) u (Kc i)) - (fol t).ev (pin M s)))
      unfold Const.rem2
      linarith
  -- if every test has stayed near its drift, every time so far is good
  have c0 : ∀ i < N, 0 ≤ K.c C i := fun i iN => (D10 i iN).trans (le_max_left _ _)
  have R10 : ∀ i < N, 0 ≤ K.R1 C sp i := fun i iN => by
    unfold Const.R1; split
    exacts [c0 i iN, rem10 i iN]
  set δ := η0 + δ0 + x + ∑ i ∈ range N, K.R1 C sp i with hδ
  have sumrem : 0 ≤ ∑ i ∈ range N, K.R1 C sp i := sum_nonneg fun i h => R10 i (mem_range.1 h)
  have δ0' : 0 ≤ δ := by rw [hδ]; linarith
  have good : ∀ i ≤ N, ∀ p, Path (nextR M C Kc) (lawR M C) s0 p i →
      (∀ j ≤ i, ∀ t, |dev (nextR M C Kc) (lawR M C) val s0 p t j| ≤ x) → ∀ j ≤ i,
      ∃ e, η0 ≤ e ∧ e ≤ E1 ∧ (∀ t, |(core t).ev (p j) - φ1 t| ≤ e) ∧ (∀ t, |(fol t).ev (p j) - φ2 t| ≤ E2) := by
    intro i iN p path near
    have iv := inv i iN p path
    set vals : ℕ → Finset ℝ := fun j => insert η0 ((range (j+1) ×ˢ (univ : Finset T₁)).image
      fun q => |(core q.2).ev (p q.1) - φ1 q.2|) with hvals
    have ne : ∀ j, (vals j).Nonempty := fun j => ⟨η0, mem_insert_self _ _⟩
    set ee : ℕ → ℝ := fun j => (vals j).max' (ne j) with hee
    have eη : ∀ j, η0 ≤ ee j := fun j => le_max' _ _ (mem_insert_self _ _)
    have ecore : ∀ j, ∀ m ≤ j, ∀ t, |(core t).ev (p m) - φ1 t| ≤ ee j := by
      intro j m mj t
      have mem : |(core t).ev (p m) - φ1 t| ∈ vals j := by
        refine mem_insert_of_mem (mem_image.2 ⟨(m, t), ?_, rfl⟩)
        exact mem_product.2 ⟨mem_range.2 (Nat.lt_succ_of_le mj), mem_univ _⟩
      exact le_max' _ _ mem
    have main : ∀ j, j ≤ i → ee j ≤ E1 ∧ ∀ t, |(fol t).ev (p j) - φ2 t| ≤ E2 := by
      intro j
      induction j using Nat.strong_induction_on with
      | _ j ih =>
        intro ji
        have jN : j ≤ N := ji.trans iN
        have bounds : ∀ m < j,
            (∀ t, |mean (nextR M C Kc) (lawR M C) val m (p m) (Sum.inl t)| ≤ K.a C m * ee m + K.R1 C sp m)
            ∧ (∀ t, |mean (nextR M C Kc) (lawR M C) val m (p m) (Sum.inr t)| ≤ K.R2 C sp E1 m) := by
          intro m mj
          have mi : m ≤ i := mj.le.trans ji
          have mN : m < N := lt_of_lt_of_le mj jN
          obtain ⟨h1, h2, h3, h4, h5⟩ := iv m mi
          obtain ⟨eE, f2⟩ := ih m mj mi
          have F := facts m mN (p m) (invAll i iN p path m mi) h1 h2 h3 h4 h5 (ee m) (eη m) eE (ecore m m le_rfl) f2
          obtain ⟨_, _, _, a, b'⟩ := at_time m mN (p m) h1 (ee m) (η00.le.trans (eη m)) F.1 F.2 h2 h3 h4
          exact ⟨a, b' eE⟩
        have move : ∀ m ≤ j, ∀ t : T₁ ⊕ T₂, |val t (p m) - val t s0|
            ≤ x + ∑ q ∈ range m, |mean (nextR M C Kc) (lawR M C) val q (p q) t| := by
          intro m mj t
          have h := near m (mj.trans ji) t
          unfold dev at h
          have tri := abs_sub_abs_le_abs_sub (val t (p m) - val t s0)
            (∑ q ∈ range m, mean (nextR M C Kc) (lawR M C) val q (p q) t)
          have := abs_sum_le_sum_abs (fun q => mean (nextR M C Kc) (lawR M C) val q (p q) t) (range m)
          linarith
        have near1 : ∀ m ≤ j, ∀ t, |(core t).ev (p m) - φ1 t|
            ≤ δ0 + x + ∑ q ∈ range m, (K.a C q * ee q + K.R1 C sp q) := by
          intro m mj t
          have h1 := move m mj (Sum.inl t)
          have h2 : ∑ q ∈ range m, |mean (nextR M C Kc) (lawR M C) val q (p q) (Sum.inl t)|
              ≤ ∑ q ∈ range m, (K.a C q * ee q + K.R1 C sp q) :=
            sum_le_sum fun q hq => (bounds q (lt_of_lt_of_le (mem_range.1 hq) mj)).1 t
          have h3 := abs_sub_le ((core t).ev (p m)) ((core t).ev s0) (φ1 t)
          have h4 := start1 t
          change |(core t).ev (p m) - (core t).ev s0| ≤ _ at h1
          linarith
        have hrec : ∀ m ≤ j, ee m ≤ δ + ∑ q ∈ range m, K.a C q * ee q := by
          intro m mj
          have S0 : 0 ≤ ∑ q ∈ range m, K.a C q * ee q := sum_nonneg fun q hq =>
            mul_nonneg (a0 q (lt_of_lt_of_le (mem_range.1 hq) (mj.trans jN))) (η00.le.trans (eη q))
          refine max'_le _ _ _ fun y hy => ?_
          rcases mem_insert.1 hy with h | h
          · rw [h, hδ]; linarith
          obtain ⟨⟨m', t⟩, hq, rfl⟩ := mem_image.1 h
          have m'm : m' ≤ m := Nat.lt_succ_iff.1 (mem_range.1 (mem_product.1 hq).1)
          have h1 := near1 m' (m'm.trans mj) t
          rw [sum_add_distrib] at h1
          have h2 : ∑ q ∈ range m', K.a C q * ee q ≤ ∑ q ∈ range m, K.a C q * ee q :=
            sum_le_sum_of_subset_of_nonneg (range_mono m'm) fun q hq _ =>
              mul_nonneg (a0 q (lt_of_lt_of_le (mem_range.1 hq) (mj.trans jN))) (η00.le.trans (eη q))
          have h3 : ∑ q ∈ range m', K.R1 C sp q ≤ ∑ q ∈ range N, K.R1 C sp q :=
            sum_le_sum_of_subset_of_nonneg (range_mono (m'm.trans (mj.trans jN))) fun q hq _ =>
              R10 q (mem_range.1 hq)
          show |(core t).ev (p m') - φ1 t| ≤ _
          rw [hδ]
          linarith
        refine ⟨?_, fun t => ?_⟩
        · have gw := gronwall ee (K.a C) δ j δ0' (fun q hq => a0 q (lt_of_lt_of_le hq jN)) hrec j le_rfl
          have growth : ∑ q ∈ range j, K.a C q ≤ 19200 * 2 * Real.log (K.sS C 0 / K.sS C N) := by
            have e1 : ∀ q ∈ range j, K.a C q = 19200 * 2 * ((K.sS C q - K.sS C (q+1)) / K.sS C q) := by
              intro q _
              have : K.sS C q - K.sS C (q+1) = (C q).size / K.n' := by
                unfold Const.sS; rw [sum_range_succ]; ring
              rw [this]
              unfold Const.a Const.τ
              field_simp
            rw [sum_congr rfl e1, ← mul_sum]
            refine mul_le_mul_of_nonneg_left ?_ (by norm_num)
            refine (sum_drop_le (K.sS C) j fun q hq => V.sS q (hq.trans jN)).trans ?_
            have mono : K.sS C N ≤ K.sS C j := by
              unfold Const.sS
              have : ∑ l ∈ range j, ((C l).size:ℝ) / K.n' ≤ ∑ l ∈ range N, ((C l).size:ℝ) / K.n' :=
                sum_le_sum_of_subset_of_nonneg (range_mono jN) fun _ _ _ => by positivity
              linarith
            have pj := V.sS j jN
            have pN := V.sS N le_rfl
            have p0 := V.sS 0 (Nat.zero_le _)
            exact Real.log_le_log (div_pos p0 pj) (div_le_div_of_nonneg_left p0.le pN mono)
          exact gw.trans ((mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 growth) δ0').trans end1)
        · have h1 := move j le_rfl (Sum.inr t)
          have h2 : ∑ q ∈ range j, |mean (nextR M C Kc) (lawR M C) val q (p q) (Sum.inr t)|
              ≤ ∑ q ∈ range N, K.R2 C sp E1 q := by
            refine (sum_le_sum fun q hq => (bounds q (mem_range.1 hq)).2 t).trans
              (sum_le_sum_of_subset_of_nonneg (range_mono jN) fun q hq _ => ?_)
            have qN := mem_range.1 hq
            have := om0 q
            have := om20 q qN
            have := τ0 q qN
            have := V.σ
            have := V.Wm
            have := V.p
            have := D20 q qN
            have := c0 q qN
            have E10 : 0 ≤ E1 := by
              have : η0 ≤ E1 := by
                have h1 := Real.one_le_exp (show 0 ≤ 19200 * 2 * Real.log (K.sS C 0 / K.sS C N) from by
                  refine mul_nonneg (by norm_num) (Real.log_nonneg ?_)
                  rw [one_le_div (V.sS N le_rfl)]
                  unfold Const.sS
                  have : ∑ l ∈ range 0, ((C l).size:ℝ) / K.n' ≤ ∑ l ∈ range N, ((C l).size:ℝ) / K.n' :=
                    sum_le_sum_of_subset_of_nonneg (range_mono (Nat.zero_le _)) fun _ _ _ => by positivity
                  linarith)
                have h2 := le_mul_of_one_le_right δ0' h1
                have h3 : η0 ≤ δ := by rw [hδ]; linarith
                exact h3.trans (h2.trans end1)
              linarith
            unfold Const.R2 Const.rem2
            split
            · assumption
            positivity
          have h3 := abs_sub_le ((fol t).ev (p j)) ((fol t).ev s0) (φ2 t)
          have h4 := start2 t
          change |(fol t).ev (p j) - (fol t).ev s0| ≤ _ at h1
          linarith
    intro j ji
    exact ⟨ee j, eη j, (main j ji).1, ecore j j le_rfl, (main j ji).2⟩
  obtain ⟨p, path, near⟩ := drive (nextR M C Kc) (lawR M C) val s0 N (K.c C) x l l0 c0 room
    (fun i iN p path near => by
      obtain ⟨h1, h2, h3, h4, h5⟩ := inv i iN.le p path i le_rfl
      obtain ⟨e, eη, eE, f1, f2⟩ := good i iN.le p path near i le_rfl
      have F := facts i iN (p i) (invAll i iN.le p path i le_rfl) h1 h2 h3 h4 h5 e eη eE f1 f2
      obtain ⟨a, b', c, _⟩ := at_time i iN (p i) h1 e (η00.le.trans eη) F.1 F.2 h2 h3 h4
      exact ⟨a, b', fun o _ t => c o t⟩)
  refine ⟨p, path, fun j jN => ?_⟩
  obtain ⟨e, _, eE, f1, f2⟩ := good N le_rfl p path near j jN
  exact ⟨fun t => (f1 t).trans eE, f2⟩

end

end TwoStars
