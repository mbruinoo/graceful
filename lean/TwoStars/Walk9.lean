import TwoStars.Walk8

/-!
# One tree: the whole placement and the tests at its end
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

/-- everything about a finished placement -/
structure Whole (ω : X.B.Ω) (f : V → ℤ) where
  o : (i : ℕ) → Out X.D.F.M (X.Cw f) i
  sf : State
  placed : Placed X.D.F.M (X.Cw f) (X.S0 ω f) X.len o
  avN : ∀ x, x ∈ sf.avN ↔ x ∈ (X.S0 ω f).avN ∧ ∀ i < X.len, ∀ q, itemR X.D.F.M (X.Cw f) o i q ≠ some (false, x)
  avL : ∀ l, l ∈ sf.avL ↔ l ∈ (X.S0 ω f).avL ∧ ∀ i < X.len, ∀ q, itemR X.D.F.M (X.Cw f) o i q ≠ some (true, l)
  M : sf.M = X.D.F.M
  w : sf.w = X.B.w
  z : sf.z = X.B.z
  n' : sf.n' = X.n'
  s : sf.s = ((X.kk:ℝ) + eps c X.nV ^ 12 * X.nV) / X.n'
  A : ∀ x, sf.A x = (X.S0 ω f).A x - ((X.S0 ω f).s - sf.s) * h (X.S0 ω f).M (X.S0 ω f).w (X.S0 ω f).z x
  ρ : sf.ρ = 0
  cher : sf.cher = (range X.len).biUnion fun i => (X.Kc f i).image fun j => (o i j).1
  star : 2 ∣ ∑ i ∈ range X.len, X.par f i (o i)
  core : ∀ t : Tc (X.S0 ω f) (X.Gc f),
    |(coreT (X.S0 ω f) (X.Gc f) t).ev sf - coreφ (X.S0 ω f) (X.Gc f) t| ≤ 2 * (HH γ X.nV)⁻¹
  fol : ∀ t : X.T2 f,
    X.folF f t - (HH γ X.nV ^ 4)⁻¹ - (PP c X.nV ^ 100)⁻¹ - (HH γ X.nV ^ 4)⁻¹ ≤ (X.fol ω f t).ev sf

theorem whole {ω : X.B.Ω} (F : X.Facts ω) {f : V → ℤ} (Gf : X.GoodS ω f) : Nonempty (X.Whole ω f) := by
  have X0 := X.large.X0
  have n'0 := X.n'0
  have S := X.reg.2
  have O := S.ok
  have H1 : (10:ℝ)^100 ≤ HH γ X.nV := X.HH_big
  have H0 : (0:ℝ) < HH γ X.nV := lt_of_lt_of_le (by positivity) H1
  obtain ⟨p, path, rs, core, fols, floor, folFacts⟩ := X.run F Gf
  have lp := X.len_pos
  set N := X.len - 1 with hN
  have len : X.len = N + 1 := by omega
  have steps : ∀ i, ∃ o : Out X.D.F.M (X.Cw f) i,
      i < N → 0 < lawR X.D.F.M (X.Cw f) i (p i) o ∧ p (i+1) = nextR X.D.F.M (X.Cw f) (X.Kw f) i (p i) o := by
    intro i
    by_cases c : i < N
    · obtain ⟨o, h⟩ := path.2 i c
      exact ⟨o, fun _ => h⟩
    · have := X.nonemptyX
      exact ⟨fun _ => Classical.choice this, fun h => absurd h c⟩
  choose o0 ho0 using steps
  -- the step parameter before the last piece
  have ss : ∀ j ≤ N, (p j).s = X.B.ξ - ∑ l ∈ range j, ((X.Cw f l).size:ℝ) / X.n'
      ∧ (p j).n' = X.n' := by
    intro j
    induction j with
    | zero => intro _; rw [path.1, sum_range_zero, sub_zero]; exact ⟨rfl, rfl⟩
    | succ j ih =>
      intro jN
      obtain ⟨a, b'⟩ := ih (by omega)
      rw [(ho0 j (by omega)).2, sum_range_succ]
      refine ⟨?_, b'⟩
      show (p j).s - ((X.Cw f j).size:ℝ) / (p j).n' = _
      rw [a, b']; ring
  set s := p N with hs
  have Rs : RunState (X.S0 ω f) s := rs N le_rfl
  have sN : (Xp c X.nV ^ 12)⁻¹ ≤ s.s := by
    rw [(ss N le_rfl).1]; exact X.left f
  have sb : X.β ≤ s.s := X.beta_le.trans sN
  have b : Base (X.S0 ω f) (X.Gn f) X.β (PP c X.nV) := X.base ω _ _ _ (image_subset_image subset_union_right)
  have I := inv_of b Rs sb
  have low : ∀ t : Fk X.B (X.Gn f), folφ X.B (X.Gn f) t - 3/100 ≤ (folC X.B (X.Gn f) X.Sb t).ev s := by
    intro t
    have h := fols N le_rfl (.inl t)
    change folφ X.B (X.Gn f) t - τR γ X.nV - (HH γ X.nV ^ 4)⁻¹ - (PP c X.nV ^ 100)⁻¹
      ≤ (asTst (folC X.B (X.Gn f) X.Sb t)).ev s at h
    rw [ev_asTst] at h
    have τe : τR γ X.nV = (HH γ X.nV ^ 4)⁻¹ := rfl
    have t4 : (HH γ X.nV ^ 4)⁻¹ ≤ 1/100 := by
      rw [one_div]
      exact inv_anti₀ (by norm_num) (le_trans (by norm_num) (H1.trans (le_self_pow₀
        (le_trans (by norm_num) H1) (by norm_num))))
    have t5 : (PP c X.nV ^ 100)⁻¹ ≤ 1/100 := by
      rw [one_div]
      refine inv_anti₀ (by norm_num) (le_trans ?_ (le_self_pow₀ S.P1 (by norm_num)))
      exact le_trans (by norm_num) X.reg.1.P20
    linarith
  have parsum : (∀ i (hi : i < X.len), ¬ X.D.cut.evenP (X.top ⟨i, hi⟩))
      → 2 ∣ ∑ i ∈ range N, X.par f i (o0 i) := by
    intro all
    refine dvd_sum fun i hi => X.par_even_of_odd f i _ fun h => all i h
  obtain ⟨u, pos, parity⟩ := X.last Gf s Rs sb (floor N le_rfl _) low _ parsum
  set o := Function.update o0 N u with ho
  have oN : o N = u := Function.update_self _ _ _
  have oi : ∀ i < N, o i = o0 i := fun i hi => Function.update_of_ne (by omega) _ _
  set sf := nextR X.D.F.M (X.Cw f) (X.Kw f) N s u with hsf
  set p' : ℕ → State := fun j => if j ≤ N then p j else sf with hp'
  have p'le : ∀ j ≤ N, p' j = p j := fun j hj => if_pos hj
  have p'last : p' (N+1) = sf := if_neg (by omega)
  have ho' : ∀ i < X.len, 0 < lawR X.D.F.M (X.Cw f) i (p' i) (o i)
      ∧ p' (i+1) = nextR X.D.F.M (X.Cw f) (X.Kw f) i (p' i) (o i) := by
    intro i hi
    rcases Nat.lt_succ_iff_lt_or_eq.1 (len ▸ hi) with c | c
    · rw [p'le i c.le, p'le (i+1) c, oi i c]
      exact ho0 i c
    · subst c
      rw [p'le N le_rfl, p'last, oN]
      exact ⟨pos, rfl⟩
  have fl' : ∀ i < X.len, (pin X.D.F.M (p' i)).env.Floor (X.Cw f i) (PP c X.nV) (X.rw' i) := by
    intro i hi
    have iN : i ≤ N := by omega
    have Ri := rs i iN
    have ep : pin X.D.F.M (p i) = p i := pin_eq X.D.F.M Ri.M
    rw [p'le i iN, ep]
    exact floor i iN i
  have S0M : (X.S0 ω f).M = X.D.F.M := rfl
  obtain ⟨placed, inv⟩ := unpack (M := X.D.F.M) (P := PP c X.nV) (X.Cw f) (X.Kw f) (X.S0 ω f) S0M p' X.len o
    ((p'le 0 (Nat.zero_le _)).trans path.1) ho' X.rw' fl'
  have pl : p' X.len = sf := by rw [len]; exact p'last
  obtain ⟨sfM, sN', sL, iffN, iffL⟩ := inv X.len le_rfl
  rw [pl] at sfM sN' sL iffN iffL
  have sfe : sf.s = ((X.kk:ℝ) + eps c X.nV ^ 12 * X.nV) / X.n' := by
    rw [← X.s_end f, len, sum_range_succ]
    show (pin X.D.F.M s).s - ((X.Cw f N).size:ℝ) / (pin X.D.F.M s).n' = _
    show s.s - ((X.Cw f N).size:ℝ) / s.n' = _
    rw [(ss N le_rfl).1, (ss N le_rfl).2]; ring
  have ep : pin X.D.F.M s = s := pin_eq X.D.F.M I.M
  have Rf : RunState (X.S0 ω f) sf := by
    have Rj' : RunState (X.S0 ω f) (pin X.D.F.M s) := by rw [ep]; exact Rs
    have : Nonempty (Env.Num (pin X.D.F.M s).env) := X.nonemptyX
    exact runState_after b Rj' (X.Cw f N) u (X.Kw f N)
  -- ρ and the cherries, step by step
  have rc : ∀ j ≤ X.len, (p' j).ρ = qP c X.nV - ∑ l ∈ range j, (X.Kc f l).card
      ∧ (p' j).cher = (range j).biUnion fun i => (X.Kc f i).image fun k => (o i k).1 := by
    intro j
    induction j with
    | zero =>
      intro _
      rw [p'le 0 (Nat.zero_le _), path.1, sum_range_zero, range_zero, biUnion_empty]
      exact ⟨rfl, rfl⟩
    | succ j ih =>
      intro jl
      obtain ⟨a, b'⟩ := ih (by omega)
      rw [(ho' j (by omega)).2, sum_range_succ, range_add_one, biUnion_insert]
      refine ⟨?_, ?_⟩
      · show (p' j).ρ - (X.Kw f j).card = _
        rw [a, Nat.sub_sub]
      · show (p' j).cher ∪ (X.Kw f j).image (fun k => (o j k).1) = _
        rw [b', union_comm]
  have rcl := rc X.len le_rfl
  rw [pl, X.sum_Kc f, Nat.sub_self] at rcl
  -- the tests after the last piece
  have sz := X.size_le f N
  have ssm := X.step_small s.s sN (X.Cw f N).size (Nat.cast_nonneg _) sz
  have zr : (0:ℝ) < X.B.z := by
    have := S.z1
    exact_mod_cast (show 0 < X.B.z by omega)
  have T : (pin X.D.F.M s).env.Floor (X.Cw f N) (PP c X.nV) (X.rw' N) := by rw [ep]; exact floor N le_rfl _
  have small : 4 * ((X.Cw f N).size:ℝ) ≤ s.n' * s.s := by
    have h1 : s.n' = X.n' := (ss N le_rfl).2
    have h2 := X.reg.1.n'lo
    have h3 : ((X.Cw f N).size:ℝ) ≤ X.nV / Xp c X.nV ^ 14 := by
      refine sz.trans ?_
      rw [le_div_iff₀ (pow_pos X0 _), mul_comm]
      refine (X.pw 14 _ 1 ?_).trans (le_of_eq (Real.rpow_one _))
      have := X.large.c1
      have := X.γ0
      push_cast
      linarith
    have h4 : (X.nV:ℝ) / 2 * (Xp c X.nV ^ 12)⁻¹ ≤ s.n' * s.s := by
      rw [h1]
      exact mul_le_mul h2 sN (inv_nonneg.2 (pow_nonneg X0.le _)) n'0.le
    have h5 := X.large.cmp 12 14 8 (by norm_num) (by norm_num) (by norm_num)
    have e : (X.nV:ℝ) / 2 * (Xp c X.nV ^ 12)⁻¹ = (X.nV / Xp c X.nV ^ 12) / 2 := by ring
    linarith
  have step : StepOk (pin X.D.F.M s) (X.Cw f N) := by
    refine
      { time := ⟨T.pos, T.z1, T.room⟩, avN := ?_, avL := ?_, A0 := ?_, s0 := ?_, cher := ?_, hs := ?_,
        small := small }
    · rw [ep]; exact I.avN
    · rw [ep]; exact I.avL
    · rw [ep]; exact I.A0
    · rw [ep]; exact I.s0
    · rw [ep]; exact I.cher
    · rw [ep]; exact I.hs
  have τe : TwoStars.τ (pin X.D.F.M s) (X.Cw f N) = 2 * ((X.Cw f N).size:ℝ) / (X.n' * s.s) := by
    unfold TwoStars.τ
    rw [ep, (ss N le_rfl).2]
  have Gn1 : X.Gc f ⊆ X.Gn f := image_subset_image sdiff_subset
  have I' : Inv (X.S0 ω f) (X.Gc f) s (PP c X.nV) := { I with used := fun g hg => I.used g (Gn1 hg) }
  have core' : ∀ t : Tc (X.S0 ω f) (X.Gc f),
      |(coreT (X.S0 ω f) (X.Gc f) t).ev sf - coreφ (X.S0 ω f) (X.Gc f) t| ≤ 2 * (HH γ X.nV)⁻¹ := by
    intro t
    have zn : ((X.S0 ω f).z:ℝ) ≤ (X.S0 ω f).n' := X.reg.1.zn'
    have E1 : (HH γ X.nV)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ (le_trans (by norm_num) H1)
    have ok := coreOk (X.S0 ω f) (X.Gc f) s _ O.room S.z1 n'0 rfl I' _ E1 (core N le_rfl) t
    have at' : ∀ el, (coreT (X.S0 ω f) (X.Gc f) t).at (pin X.D.F.M s) el ≤ 1000 * PP c X.nV ^ 4 / X.B.z := by
      intro el
      rw [ep]
      refine (coreAt _ _ s _ S.P1 O.room S.z1 zn I' t el).trans ?_
      show 8 * (1 / (X.B.z:ℝ)) * PP c X.nV ^ 4 ≤ _
      have e : 8 * (1 / (X.B.z:ℝ)) * PP c X.nV ^ 4 = 8 * PP c X.nV ^ 4 / X.B.z := by ring
      rw [e]
      have : (0:ℝ) ≤ PP c X.nV ^ 4 := pow_nonneg (le_trans zero_le_one S.P1) _
      exact div_le_div_of_nonneg_right (by linarith) zr.le
    have ok' : (coreT (X.S0 ω f) (X.Gc f) t).Ok (pin X.D.F.M s) := by rw [ep]; exact ok
    have d := core_step step _ ok' (1000 * PP c X.nV ^ 4 / X.B.z)
      (div_nonneg (mul_nonneg (by norm_num) (pow_nonneg (le_trans zero_le_one S.P1) _)) zr.le) at' (X.Kw f N) u
    rw [τe] at d
    have d' : |(coreT (X.S0 ω f) (X.Gc f) t).ev sf - (coreT (X.S0 ω f) (X.Gc f) t).ev (pin X.D.F.M s)|
        ≤ (HH γ X.nV ^ 4)⁻¹ := d.trans ssm.1
    rw [ep] at d'
    have h4 : (HH γ X.nV ^ 4)⁻¹ ≤ (HH γ X.nV)⁻¹ :=
      inv_anti₀ H0 (le_self_pow₀ (le_trans (by norm_num) H1) (by norm_num))
    have c0 := core N le_rfl t
    have := abs_sub_le ((coreT (X.S0 ω f) (X.Gc f) t).ev sf) ((coreT (X.S0 ω f) (X.Gc f) t).ev s)
      (coreφ (X.S0 ω f) (X.Gc f) t)
    linarith
  have fol' : ∀ t : X.T2 f,
      X.folF f t - (HH γ X.nV ^ 4)⁻¹ - (PP c X.nV ^ 100)⁻¹ - (HH γ X.nV ^ 4)⁻¹ ≤ (X.fol ω f t).ev sf := by
    intro t
    have h := fols N le_rfl t
    obtain ⟨okf, atf, Wf⟩ := folFacts s Rs sb t
    have okf' : (X.fol ω f t).Ok (pin X.D.F.M s) (PP c X.nV) := by rw [ep]; exact okf
    have kρ : (X.Kw f N).card ≤ (pin X.D.F.M s).ρ := by
      have r := (rc N (by omega)).1
      rw [p'le N le_rfl] at r
      rw [ep, r]
      have : ∑ i ∈ range X.len, (X.Kc f i).card = qP c X.nV := X.sum_Kc f
      rw [len, sum_range_succ] at this
      change (X.Kc f N).card ≤ qP c X.nV - ∑ l ∈ range N, (X.Kc f l).card
      omega
    have σ0 : (0:ℝ) ≤ 1000 * PP c X.nV ^ 4 / X.B.z :=
      div_nonneg (mul_nonneg (by norm_num) (pow_nonneg (le_trans zero_le_one S.P1) _)) zr.le
    have d := tst_step step S.P1 _ okf' _ σ0 atf kρ u
    rw [τe] at d
    have bg : 0 ≤ big (PP c X.nV) * (1 + PP c X.nV) := by
      have e : big (PP c X.nV) = (3 * PP c X.nV + 2)^8 := rfl
      have := le_trans zero_le_one S.P1
      rw [e]; positivity
    have τ0 : 0 ≤ 2 * ((X.Cw f N).size:ℝ) / (X.n' * s.s) :=
      div_nonneg (mul_nonneg zero_le_two (Nat.cast_nonneg _))
        (mul_nonneg n'0.le (le_trans (inv_nonneg.2 (pow_nonneg X0.le _)) sN))
    have d' : |(X.fol ω f t).ev sf - (X.fol ω f t).ev (pin X.D.F.M s)| ≤ (HH γ X.nV ^ 4)⁻¹ := by
      refine d.trans (le_trans ?_ ssm.2)
      refine mul_le_mul_of_nonneg_left ?_ bg
      have := mul_le_mul_of_nonneg_left Wf (show 0 ≤ 16 * (2 * ((X.Cw f N).size:ℝ) / (X.n' * s.s)) by linarith)
      linarith
    rw [ep] at d'
    have := (abs_le.1 d').1
    linarith
  refine ⟨{
    o := o, sf := sf, placed := placed
    avN := fun x => ⟨fun h => ⟨sN' h, (iffN x (sN' h)).1 h⟩, fun h => (iffN x h.1).2 h.2⟩
    avL := fun l => ⟨fun h => ⟨sL h, (iffL l (sL h)).1 h⟩, fun h => (iffL l h.1).2 h.2⟩
    M := sfM, w := ?_, z := ?_, n' := ?_, s := sfe, A := Rf.A, ρ := rcl.1, cher := rcl.2
    star := ?_, core := core', fol := fol' }⟩
  · show (pin X.D.F.M s).w = _
    exact I.w
  · show (pin X.D.F.M s).z = _
    exact I.z
  · show (pin X.D.F.M s).n' = _
    exact I.n'
  · rw [len, sum_range_succ, oN]
    have : ∑ i ∈ range N, X.par f i (o i) = ∑ i ∈ range N, X.par f i (o0 i) :=
      sum_congr rfl fun i hi => by rw [oi i (mem_range.1 hi)]
    rw [this]; exact parity

end Ctx

end TwoStars
