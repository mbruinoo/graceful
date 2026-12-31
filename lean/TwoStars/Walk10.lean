import TwoStars.Walk9
import TwoStars.Good

/-!
# One tree: the numbers of the finished placement and what is left over
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

/-- every node outside `S` lies in a piece -/
theorem Rooted.in_piece {N : Type} [Fintype N] [DecidableEq N] (T : Rooted N) (S : Finset N) (rS : T.root ∈ S)
    (z : N) (zS : z ∉ S) : ∃ t ∈ T.tops S, z ∈ T.piece S t := by
  classical
  have top : T.par^[T.d z] z = T.root := by
    have h := T.d_iter z (T.d z) le_rfl
    by_contra ne
    have := T.d_par _ ne
    omega
  have ex : ∃ k, T.par^[k] z ∈ S := ⟨T.d z, top ▸ rS⟩
  set k := Nat.find ex with hk
  have kS : T.par^[k] z ∈ S := Nat.find_spec ex
  have k0 : k ≠ 0 := fun c => by rw [c] at kS; exact zS kS
  have kd : k ≤ T.d z := Nat.find_min' ex (top ▸ rS)
  obtain ⟨j, hj⟩ := Nat.exists_eq_succ_of_ne_zero k0
  set t := T.par^[j] z with ht
  have tS : t ∉ S := Nat.find_min ex (show j < k by omega)
  have pt : T.par t ∈ S := by
    have : T.par t = T.par^[k] z := by rw [hj, Function.iterate_succ_apply']
    rw [this]; exact kS
  have dt : T.d t = T.d z - j := T.d_iter z j (by omega)
  refine ⟨t, mem_filter.2 ⟨mem_univ _, tS, pt⟩, mem_filter.2 ⟨mem_univ _, ?_, fun y yS zy yt => ?_⟩⟩
  · refine ⟨by omega, ?_⟩
    rw [show T.d z - T.d t = j by omega]
  · have a := zy.1
    have b' := yt.1
    have m : T.d z - T.d y < k := by omega
    exact Nat.find_min ex m (zy.2.symm ▸ yS)

namespace Ctx

include X

/-- the pairs that put a leaf of `u` (`a = 1`) or of `v` (`a = 2`) -/
noncomputable def cj (ω : X.B.Ω) (a : Fin 4) : Finset (Fin X.B.H) := univ.filter fun j => ω j = a

theorem M_eq : X.B.M = X.D.F.M := rfl

theorem room_c (ω : X.B.Ω) (F : X.Facts ω) (w : V) (lw : (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G w)
    (a : Fin 4) (a12 : a = 1 ∨ a = 2) : (X.cj ω a).card ≤ (lvs G w \ X.D.F.Sp).card := by
  have h1 : ((X.cj ω a).card : ℝ) ≤ TwoStars.corner X.B ω := by
    have e : TwoStars.corner X.B ω = ((univ.filter fun j : Fin X.B.H => ω j = 1 ∨ ω j = 2).card : ℝ) := by
      unfold TwoStars.corner
      rw [sum_boole]
    rw [e]
    refine Nat.cast_le.2 (card_le_card fun j hj => ?_)
    have h := (mem_filter.1 hj).2
    refine mem_filter.2 ⟨mem_univ _, ?_⟩
    rcases a12 with e | e <;> rw [e] at h
    exacts [Or.inl h, Or.inr h]
  have h2 := F.corner
  have h3 : (leaves G w : ℝ) ≤ ((lvs G w \ X.D.F.Sp).card : ℝ) + 8 := by
    have : (lvs G w).card ≤ (lvs G w \ X.D.F.Sp).card + 8 := by
      have h := card_le_card_sdiff_add_card (s := lvs G w) (t := X.D.F.Sp)
      have := X.D.F.cS
      omega
    rw [leaves_eq]
    exact_mod_cast this
  have h4 : (X.nV:ℝ) / Xp c X.nV ≤ leaves G w := by rw [← X.rpow_lv]; exact lw
  have h5 := X.large.w_hi
  have h6 := X.large.cmp 1 2 100 (by norm_num) (by norm_num) (by norm_num)
  have h7 := X.large.cmp 0 2 100 (by norm_num) (by norm_num) (by norm_num)
  have h8 := X.large.n_big
  have h9 := X.large.cmp 0 1 100 (by norm_num) (by norm_num) (by norm_num)
  rw [pow_one] at h6 h9
  rw [pow_zero, div_one] at h7 h9
  change (X.B.w:ℝ) ≤ _ at h5
  have : ((X.cj ω a).card : ℝ) ≤ ((lvs G w \ X.D.F.Sp).card : ℝ) := by
    change (10:ℝ)^60 ≤ (X.nV:ℝ) at h8
    change (100:ℝ) * (X.nV / Xp c X.nV ^ 2) ≤ X.nV / Xp c X.nV at h6
    change (100:ℝ) * (X.nV / Xp c X.nV) ≤ X.nV at h9
    have pos : (0:ℝ) ≤ X.nV / Xp c X.nV ^ 2 := div_nonneg (Nat.cast_nonneg _) (pow_nonneg X.large.X0.le _)
    have big : (1000:ℝ) ≤ X.nV / Xp c X.nV := by
      have := X.large.X_n 2 (by norm_num)
      have t := X.large.X_le
      rw [le_div_iff₀ X.large.X0]
      have X0 := X.large.X0
      have : Xp c X.nV ^ 2 ≤ X.nV := this
      have : 1000 * Xp c X.nV ≤ Xp c X.nV ^ 2 := by
        rw [sq]
        exact mul_le_mul_of_nonneg_right (le_trans (by norm_num) t) X0.le
      linarith
    linarith
  exact_mod_cast this

/-- a finished placement with its corner leaves -/
structure Done (ω : X.B.Ω) (f : V → ℤ) extends X.Whole ω f where
  eu : Fin X.B.H → V
  ev : Fin X.B.H → V
  eu_mem : ∀ j ∈ X.cj ω 1, eu j ∈ lvs G u \ X.D.F.Sp
  ev_mem : ∀ j ∈ X.cj ω 2, ev j ∈ lvs G v \ X.D.F.Sp
  eu_inj : Set.InjOn eu (X.cj ω 1 : Set (Fin X.B.H))
  ev_inj : Set.InjOn ev (X.cj ω 2 : Set (Fin X.B.H))

theorem done {ω : X.B.Ω} (F : X.Facts ω) {f : V → ℤ} (Gf : X.GoodS ω f) : Nonempty (X.Done ω f) := by
  obtain ⟨W⟩ := X.whole F Gf
  have emb : ∀ (w : V), (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G w → ∀ a : Fin 4, a = 1 ∨ a = 2 →
      ∃ e : Fin X.B.H → V, (∀ j ∈ X.cj ω a, e j ∈ lvs G w \ X.D.F.Sp)
        ∧ Set.InjOn e (X.cj ω a : Set (Fin X.B.H)) := by
    intro w lw a a12
    obtain ⟨g⟩ := Function.Embedding.nonempty_of_card_le (α := X.cj ω a) (β := ↥(lvs G w \ X.D.F.Sp))
      (by rw [Fintype.card_coe, Fintype.card_coe]; exact X.room_c ω F w lw a a12)
    classical
    refine ⟨fun j => if h : j ∈ X.cj ω a then (g ⟨j, h⟩).1 else w, fun j hj => ?_, fun i hi j hj e => ?_⟩
    · dsimp only; rw [dif_pos hj]; exact (g ⟨j, hj⟩).2
    · have hi' : i ∈ X.cj ω a := hi
      have hj' : j ∈ X.cj ω a := hj
      dsimp only at e
      rw [dif_pos hi', dif_pos hj'] at e
      have := g.injective (Subtype.ext e)
      exact congrArg Subtype.val this
  obtain ⟨eu, a, b'⟩ := emb u X.lu 1 (Or.inl rfl)
  obtain ⟨ev, c', d⟩ := emb v X.lv 2 (Or.inr rfl)
  exact ⟨{ toWhole := W, eu := eu, ev := ev, eu_mem := a, ev_mem := c', eu_inj := b', ev_inj := d }⟩

variable {ω : X.B.Ω} {f : V → ℤ} (D : X.Done ω f)

/-- the pieces' nodes -/
def PN : Finset V := X.tp.biUnion X.pc

/-- the leaves of `u`, `v` that carry a number from the start -/
noncomputable def cl : Finset V := (X.cj ω 1).image D.eu ∪ (X.cj ω 2).image D.ev

/-- the leaves still without a number -/
noncomputable def Wu : Finset V := (lvs G u \ X.D.F.Sp) \ (X.cj ω 1).image D.eu
noncomputable def Wv : Finset V := (lvs G v \ X.D.F.Sp) \ (X.cj ω 2).image D.ev
noncomputable def WW : Finset V := X.Wu D ∪ X.Wv D ∪ X.Kl

theorem mem_PN {w : V} : w ∈ X.PN ↔ ∃ (i : ℕ) (h : i < X.len) (j : Fin (X.Cs f i).size), X.node f i h j = w := by
  constructor
  · intro hw
    obtain ⟨t, tt, hw⟩ := mem_biUnion.1 hw
    have : t ∈ univ.image X.top := by rw [X.image_top]; exact tt
    obtain ⟨i, _, e⟩ := mem_image.1 this
    rw [← e] at hw
    obtain ⟨j, hj⟩ := ((X.O i).mem w).1 hw
    refine ⟨i.1, i.2, Fin.cast (X.size_eq f i.2).symm j, ?_⟩
    exact hj ▸ rfl
  · rintro ⟨i, h, j, rfl⟩
    exact mem_biUnion.2 ⟨_, X.top_mem _, X.node_mem f i h j⟩

theorem PN_S' {w : V} (h : w ∈ X.PN) : w ∉ X.Sc ∪ X.Xl := by
  obtain ⟨t, _, h⟩ := mem_biUnion.1 h
  exact X.D.cut.not_mem_of_piece h

theorem cover (w : V) : w ∈ X.Sc ∨ w ∈ X.Xl ∨ w ∈ X.PN := by
  by_cases h : w ∈ X.Sc ∪ X.Xl
  · rcases mem_union.1 h with h | h
    exacts [Or.inl h, Or.inr (Or.inl h)]
  refine Or.inr (Or.inr ?_)
  have rS : X.D.R.root ∈ X.D.cut.S' := mem_union_left _ (mem_union_left _ X.D.cut.rA)
  obtain ⟨t, tt, hw⟩ := X.D.R.in_piece X.D.cut.S' rS w h
  exact mem_biUnion.2 ⟨t, tt, hw⟩

end Ctx

end TwoStars
