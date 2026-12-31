import TwoStars.Initial

/-!
# §4: what stays true along a run
-/

open Finset

namespace TwoStars

open Env State

variable (B : Start)

/-- the state of a run: `A` has dropped by the share used, and only elements free at the start are free -/
structure RunState (S0 S : State) : Prop where
  M : S.M = S0.M
  w : S.w = S0.w
  z : S.z = S0.z
  n' : S.n' = S0.n'
  A : ∀ x, S.A x = S0.A x - (S0.s - S.s) * h S0.M S0.w S0.z x
  avN : S.avN ⊆ S0.avN
  avL : S.avL ⊆ S0.avL
  cher : ∀ x ∈ S.avN, x ∉ S.cher
  ρ : S.ρ ≤ S0.ρ

/-- what the start gives; `β` is the share left at the end -/
structure Base (S0 : State) (G0 : Finset ℤ) (β P : ℝ) : Prop where
  room : Room S0.M S0.w S0.z
  wz : 4 * S0.z + 8 ≤ S0.w
  z1 : 1 ≤ S0.z
  n0 : 0 < S0.n'
  β0 : 0 < β
  avN : ∀ x ∈ S0.avN, x ∈ X S0.M
  avL : ∀ l ∈ S0.avL, 0 < l ∧ S0.z < S0.M - l
  near : ∀ x ∈ S0.avN, |S0.A x - S0.s * h S0.M S0.w S0.z x| ≤ β / 8
  cher : ∀ x ∈ S0.avN, x ∉ S0.cher
  used : ∀ g ∈ G0, g ∉ S0.avN
  P1 : 1 ≤ P
  PN : 8 ≤ P * β
  PL : (S0.w:ℝ) ≤ P * β * S0.z

variable {B} {S0 S : State} {G0 : Finset ℤ} {β P : ℝ}

theorem runState_refl (b : Base S0 G0 β P) : RunState S0 S0 :=
  ⟨rfl, rfl, rfl, rfl, fun x => by ring, Subset.refl _, Subset.refl _, b.cher, le_rfl⟩

/-- a run state with at least `β` left satisfies the invariant of the tests -/
theorem inv_of (b : Base S0 G0 β P) (R : RunState S0 S) (sβ : β ≤ S.s) : Inv S0 G0 S P := by
  have s0 : 0 < S.s := lt_of_lt_of_le b.β0 sβ
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one b.P1
  have w0 : (0:ℝ) < S0.w := by
    have := b.room.zw
    have := b.z1
    exact_mod_cast (show 0 < S0.w by omega)
  have zr : (0:ℝ) < S0.z := by exact_mod_cast (show 0 < S0.z by have := b.z1; omega)
  have key : ∀ x ∈ S.avN, h S0.M S0.w S0.z x * S.s ≤ 2 * S.A x ∧ β / 8 ≤ S.A x := by
    intro x hx
    have x0 := R.avN hx
    have xX := b.avN x x0
    unfold X at xX
    have hq := h_ge b.room b.wz (mem_Ioo.1 xX).1 (mem_Ioo.1 xX).2
    have n := abs_le.1 (b.near x x0)
    have e : S.A x = S.s * h S0.M S0.w S0.z x + (S0.A x - S0.s * h S0.M S0.w S0.z x) := by
      rw [R.A]; ring
    have prod : β / 4 ≤ S.s * h S0.M S0.w S0.z x := by
      have := mul_le_mul sβ hq (by norm_num) s0.le
      linarith
    rw [mul_comm, e]
    constructor <;> linarith [n.1]
  have Apos : ∀ x ∈ S.avN, 0 < S.A x := fun x hx =>
    lt_of_lt_of_le (div_pos b.β0 (by norm_num)) (key x hx).2
  refine
    { M := R.M, w := R.w, z := R.z, n' := R.n'
      avN := fun x hx => by rw [R.M]; exact b.avN x (R.avN hx)
      avL := fun l hl => by rw [R.M, R.z]; exact b.avL l (R.avL hl)
      A0 := Apos
      s0 := s0
      hs := fun x hx => by rw [R.M, R.w, R.z]; exact (key x hx).1
      cher := R.cher
      ιN := fun x => ?_
      ιL := fun l => ?_
      used := fun g hg c => b.used g hg (R.avN c) }
  · show (if x ∈ S.avN then (S.A x)⁻¹ else 0) ≤ P
    split
    swap
    · exact P0
    next c =>
    rw [inv_le_iff_one_le_mul₀ (Apos x c)]
    have := mul_le_mul_of_nonneg_left (key x c).2 P0
    have := b.PN
    linarith
  · show (if l ∈ S.avL then (TwoStars.b S.M S.w S.z l * S.s)⁻¹ else 0) ≤ P
    split
    swap
    · exact P0
    next c =>
    have a := b.avL l (R.avL c)
    rw [R.M, R.w, R.z]
    have bg := b_ge b.room a.1 a.2
    have bp : 0 < TwoStars.b S0.M S0.w S0.z l := lt_of_lt_of_le (div_pos zr w0) bg
    rw [inv_le_iff_one_le_mul₀ (mul_pos bp s0)]
    have h1 : (S0.z:ℝ) / S0.w * β ≤ TwoStars.b S0.M S0.w S0.z l * S.s := mul_le_mul bg sβ b.β0.le bp.le
    refine le_trans ?_ (mul_le_mul_of_nonneg_left h1 P0)
    rw [show P * ((S0.z:ℝ) / S0.w * β) = P * β * S0.z / S0.w by ring, le_div_iff₀ w0, one_mul]
    exact b.PL

/-- a piece keeps the state a run state -/
theorem runState_after (b : Base S0 G0 β P) (R : RunState S0 S) (C : Piece) [Nonempty (Env.Num S.env)]
    (u : Fin C.size → Env.Num S.env) (Kc : Finset (Fin C.size)) : RunState S0 (S.after C u Kc) := by
  refine
    { M := R.M, w := R.w, z := R.z, n' := R.n'
      A := fun x => ?_
      avN := (filter_subset _ _).trans R.avN
      avL := (filter_subset _ _).trans R.avL
      cher := fun x hx hc => ?_
      ρ := (Nat.sub_le _ _).trans R.ρ }
  · show S.A x - C.size * h S.M S.w S.z x / S.n' = S0.A x - (S0.s - (S.s - C.size / S.n')) * h S0.M S0.w S0.z x
    rw [R.A, R.M, R.w, R.z, R.n']
    ring
  · obtain ⟨m, nu⟩ := mem_filter.1 hx
    rcases mem_union.1 hc with c | c
    · exact R.cher x m c
    · obtain ⟨j, _, e⟩ := mem_image.1 c
      refine nu ⟨(j, 0), ?_⟩
      show some ((false, (u j).1) : Elem) = some (false, x)
      rw [e]

end TwoStars
