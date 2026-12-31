import TwoStars.Step
import TwoStars.Run

/-!
# The run of the pieces, from the values of the tests at the start
-/

open Finset

namespace TwoStars

open Env State

variable {B : Start} {S0 : State} {G0 : Finset ℤ} {β P : ℝ}

/-- what the follower tests (special, parity, repair) have to satisfy along a run -/
structure FolH (S0 : State) (β : ℝ) (K : Const) {T₂ : Type} (fol : T₂ → Tst) : Prop where
  shape : ∀ t, (∀ j ∈ (fol t).J, ∀ f ∈ (fol t).F j, f.2 = true) ∨ ∃ Φ : CTest ℤ, fol t = asTst Φ
  ok : ∀ s, RunState S0 s → β ≤ s.s → ∀ t, (fol t).Ok s K.Q
  at_ : ∀ t el, (fol t).at el ≤ K.σ
  W : ∀ t, (fol t).W ≤ K.Wm

/-- **Lemma 5 for the pieces of the page** -/
theorem walk (b : Base S0 G0 β P) [Nonempty {x : ℤ // x ∈ X S0.M}]
    (total : S0.n' = ∑ x ∈ X S0.M, h S0.M S0.w S0.z x)
    (Cs : ℕ → Piece) (Kc : (i : ℕ) → Finset (Fin (Cs i).size)) (r : ℕ → ℕ) (sp : Finset ℕ) (N : ℕ)
    (Sh : ∀ i, Shape2 G0 (Cs i) (r i))
    (Gc : Finset ℤ) (GcG : Gc ⊆ G0) (Shc : ∀ i < N, i ∉ sp → Shape2 Gc (Cs i) (r i))
    (K : Const) (V : Sane Cs K N) (Kn : K.n' = S0.n') (Ks : K.s0 = S0.s) (Kw : K.w = S0.w) (KP : K.P = P)
    (Knb : 4 ≤ K.nb)
    (βN : β ≤ K.sS Cs N) (small : ∀ i < N, 4 * ((Cs i).size:ℝ) ≤ S0.n' * K.sS Cs i)
    (mu : ∀ i < N, 32 * ((Cs i).size:ℝ)^2 * (8 * P^4 / S0.w) ≤ K.p)
    (cher : ∀ i < N, ∑ l ∈ range (i+1), (Kc l).card ≤ S0.ρ)
    (coreAt : ∀ s, RunState S0 s → β ≤ s.s → ∀ t el, (coreT S0 Gc t).at s el ≤ K.σ)
    {T₂ : Type} [Fintype T₂] (fol : T₂ → Tst) (FH : FolH S0 β K fol)
    (η0 E1 E2 δ0 x l : ℝ) (η00 : 0 < η0) (x0 : 0 ≤ x) (l0 : 0 < l) (δ00 : 0 ≤ δ0)
    (excl : 16 * P^4 ≤ (4 * η0) * S0.z) (E1s : E1 ≤ 1/40000)
    (start1 : ∀ t : Tc S0 Gc, |(coreT S0 Gc t).ev S0 - coreφ S0 Gc t| ≤ δ0)
    (floors : ∀ s, RunState S0 s → β ≤ s.s → (∀ t, |(fol t).ev s - (fol t).ev S0| ≤ E2) →
      ∀ i ∈ sp, s.env.Floor (Cs i) P (r i))
    (room : Real.log (2 * Fintype.card (Tc S0 Gc ⊕ T₂)) / l + l * (∑ j ∈ range N, 4 * K.c Cs j ^ 2) / 2 ≤ x)
    (end1 : (η0 + δ0 + x + ∑ i ∈ range N, K.R1 Cs sp i)
      * Real.exp (19200 * 2 * Real.log (K.sS Cs 0 / K.sS Cs N)) ≤ E1)
    (end2 : δ0 + x + ∑ i ∈ range N, K.R2 Cs sp E1 i ≤ E2) :
    ∃ p : ℕ → State, Path (nextR S0.M Cs Kc) (lawR S0.M Cs) S0 p N ∧
      ∀ j ≤ N, (∀ t : Tc S0 Gc, |(coreT S0 Gc t).ev (p j) - coreφ S0 Gc t| ≤ E1)
        ∧ (∀ t, |(fol t).ev (p j) - (fol t).ev S0| ≤ E2) := by
  classical
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one b.P1
  have sβ : ∀ i ≤ N, β ≤ K.sS Cs i := by
    intro i iN
    refine βN.trans ?_
    unfold Const.sS
    have : ∑ l ∈ range i, ((Cs l).size:ℝ) / K.n' ≤ ∑ l ∈ range N, ((Cs l).size:ℝ) / K.n' :=
      sum_le_sum_of_subset_of_nonneg (range_mono iN) fun _ _ _ => div_nonneg (Nat.cast_nonneg _) V.n'.le
    linarith
  refine lemma5 (M := S0.M) (I := Ic S0 Gc) Cs Kc K N V S0 rfl Kn.symm Ks.symm Kw.symm
    (coreT S0 Gc) fol (coreφ S0 Gc) (fun t => (fol t).ev S0) η0 E1 E2 δ0 x l η00 x0 l0 δ00 start1
    (fun t => by simpa using δ00) r (fun i => XcOf S0.M (Cs i) (r i))
    (fun i => (XcOf S0.M (Cs i) (r i)).image (fun l => ((true, l) : Elem))) sp
    (fun _ s => RunState S0 s) (runState_refl b) ?_ ?_ room end1 end2
  · intro i _ s R o _
    have e : pin S0.M s = s := pin_eq S0.M R.M
    have R' : RunState S0 (pin S0.M s) := by rw [e]; exact R
    exact runState_after b R' (Cs i) o (Kc i)
  · intro i iN s R sM sw sn ss sρ e eη eE close1 close2
    have I := inv_of b R (by rw [ss]; exact sβ i iN.le)
    have sb : β ≤ s.s := by rw [ss]; exact sβ i iN.le
    have e0 : 0 ≤ e := η00.le.trans eη
    have e1 : e ≤ 1 / 40000 := eE.trans E1s
    have ex : 16 * P ^ 4 ≤ (4 * e) * S0.z := by
      refine excl.trans (mul_le_mul_of_nonneg_right (by linarith) ?_)
      exact_mod_cast (show 0 ≤ S0.z by have := b.z1; omega)
    have sm : 4 * ((Cs i).size:ℝ) ≤ s.n' * s.s := by rw [R.n', ss]; exact small i iN
    have key : ∀ (M : ℤ) [Nonempty {x : ℤ // x ∈ X M}], s.M = M →
        Crude M Cs Kc s i (coreT S0 Gc) fol K.P K.Q K.σ K.Wm K.p (r i) ∧
        (i ∉ sp → Facts M Cs s i (coreT S0 Gc) fol (4 * e) K.P K.Q K.σ (r i) (XcOf S0.M (Cs i) (r i))
          ((XcOf S0.M (Cs i) (r i)).image (fun l => ((true, l) : Elem))) K.nb) := by
      intro M _ h
      subst h
      haveI : Nonempty (Env.Num s.env) := inferInstanceAs (Nonempty {x : ℤ // x ∈ X s.M})
      have Ic' : Inv S0 Gc s P :=
        { I with used := fun g hg => I.used g (GcG hg) }
      have T : i ∉ sp → Good5 s (Cs i) (4 * e) P (r i) (XcOf s.M (Cs i) (r i)) := fun c =>
        good5_of b.room b.wz b.z1 b.n0 total Ic' e0 e1 b.P1 ex (Shc i iN c) close1 sm
      have fl : s.env.Floor (Cs i) P (r i) := by
        by_cases c : i ∈ sp
        · exact floors s R sb close2 i c
        · exact (T c).time.floor
      have mu' : 32 * ((Cs i).size:ℝ)^2 * s.env.mu P ≤ K.p := by
        show 32 * ((Cs i).size:ℝ)^2 * (8 * P ^ 4 / (s.w:ℝ)) ≤ K.p
        rw [R.w]; exact mu i iN
      have ch : (Kc i).card ≤ s.ρ := by
        have := cher i iN
        rw [sum_range_succ] at this
        omega
      rw [KP, ← sM]
      refine ⟨crude_of s i Cs Kc K.Q K.σ K.Wm K.p (r i) (coreT S0 Gc) fol fl I (opts_len G0 ((Sh i).tch 0)).2.1
        sm mu' (coreOk S0 Gc s P b.room b.z1 b.n0 total Ic' e (e1.trans (by norm_num)) close1)
        (coreAt s R sb) (FH.ok s R sb) FH.at_ FH.W ch, fun c => ?_⟩
      exact facts_of s i Cs K.Q K.σ (4 * e) (coreT S0 Gc) fol (r i) (T c) FH.shape K.nb Knb (Shc i iN c)
    exact key S0.M sM

end TwoStars
