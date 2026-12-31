import TwoStars.Piece
import TwoStars.Near

/-!
# §6.2 and §6.3: the law of a node and of a length, in a piece that is not special

A good time is described by `Time`: the tests the draw uses are within `e` of their ideal values.  The second
touching node, if there is one, is `r` (`r = size` or more if there is none).
-/

open Finset

namespace TwoStars

namespace Env

variable (E : Env) (C : Piece)

/-- `π`, times the lengths to `S` of a touching node -/
noncomputable def lam (gs : List ℤ) (x : ℤ) : ℝ :=
  h E.M E.w E.z x * E.ιN x / E.n' * E.prodS gs x * (if (lens gs x).Nodup then 1 else 0)

structure Time (e P : ℝ) (r : ℕ) : Prop where
  pos : E.Pos
  room : Room E.M E.w E.z
  wz : 4 * E.z + 8 ≤ E.w
  z1 : 1 ≤ E.z
  e0 : 0 ≤ e
  e1 : e ≤ 1 / 10000
  P1 : 1 ≤ P
  ιN : ∀ x, E.ιN x ≤ P
  ιL : ∀ x, E.ιL x ≤ P
  excl : 16 * P ^ 4 ≤ e * E.z
  total : E.n' = ∑ x ∈ X E.M, h E.M E.w E.z x
  /-- the numbers of `S` are used -/
  used : ∀ j, ∀ g ∈ C.tch j, E.ιN g = 0
  top : (C.tch 0).length ≤ 2
  others : ∀ j, 0 < j → j < C.size → j ≠ r → C.tch j = []
  second : r < C.size → 0 < r ∧ (C.tch 0).length ≤ 1 ∧ (C.tch r).length ≤ 1
  F0 : ∀ x ∈ X E.M, Near (E.Ft x []) (2 * h E.M E.w E.z x) e
  -- at `x ∈ C.tch j` the test vanishes (two equal lengths), so nothing is asked there
  F : ∀ j < C.size, ∀ x ∈ X E.M, x ∉ C.tch j → Near (E.Ft x (C.tch j)) (2 * h E.M E.w E.z x) e
  R0 : |E.Rt [] - 1| ≤ e
  R : |E.Rt (C.tch 0) - 1| ≤ e

variable {E C} {e P : ℝ} {r : ℕ} [Nonempty (Num E)]

theorem hq (T : E.Time C e P r) {x : ℤ} (hx : x ∈ X E.M) : 1 / 4 ≤ h E.M E.w E.z x := by
  unfold X at hx
  exact h_ge T.room T.wz (mem_Ioo.1 hx).1 (mem_Ioo.1 hx).2

theorem Fpos (T : E.Time C e P r) {x : ℤ} (hx : x ∈ X E.M) {gs : List ℤ}
    (F : Near (E.Ft x gs) (2 * h E.M E.w E.z x) e) : 0 < E.Ft x gs ∧
      |E.Ft x gs / (2 * h E.M E.w E.z x) - 1| ≤ e := by
  have h4 := hq T hx
  have h2 : 0 < 2 * h E.M E.w E.z x := by linarith
  have f := abs_le.1 F
  have : e * (2 * h E.M E.w E.z x) ≤ (1/10000) * (2 * h E.M E.w E.z x) := mul_le_mul_of_nonneg_right T.e1 h2.le
  refine ⟨by linarith [f.1], ?_⟩
  rw [div_sub_one h2.ne', abs_div, abs_of_pos h2, div_le_iff₀ h2]
  exact F

/-- the kernel is the child weight over the test -/
theorem kernel (T : E.Time C e P r) (gs : List ℤ) (a y : Num E)
    (F : Near (E.Ft a.1 gs) (2 * h E.M E.w E.z a.1) e) :
    E.norm (fun u => E.child gs a.1 u.1) y = E.child gs a.1 y.1 / E.Ft a.1 gs := by
  have s : ∑ u : Num E, E.child gs a.1 u.1 = E.Ft a.1 gs := by
    unfold Ft
    exact sum_coe_sort (X E.M) (fun u => E.child gs a.1 u)
  unfold norm
  rw [s, if_neg (Fpos T a.2 F).1.ne']

theorem k_le (T : E.Time C e P r) (x y : ℤ) : k E.M E.w E.z x y ≤ 1 / E.w := by
  unfold k
  have : (0:ℝ) < E.w := by exact_mod_cast T.pos.w
  split
  · exact le_rfl
  · positivity

theorem k_symm (x y : ℤ) : k E.M E.w E.z x y = k E.M E.w E.z y x := by
  unfold k
  have : Adj E.M E.w E.z x y ↔ Adj E.M E.w E.z y x := by
    unfold Adj
    rw [ne_comm, add_comm x y, abs_sub_comm x y]
  simp only [this]

theorem prodS_le (T : E.Time C e P r) (gs : List ℤ) (l : gs.length ≤ 2) (y : ℤ) : E.prodS gs y ≤ P ^ 2 := by
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one T.P1
  match gs, l with
  | [], _ => simp only [prodS, lens, List.map_nil, List.prod_nil]; exact one_le_pow₀ T.P1
  | [a], _ =>
    simp only [prodS, lens, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one]
    exact (T.ιL _).trans (le_self_pow₀ T.P1 (by norm_num))
  | [a, c], _ =>
    simp only [prodS, lens, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one, sq]
    exact mul_le_mul (T.ιL _) (T.ιL _) (T.pos.ιL _) P0

/-! ## Reversing a sum -/

/-- the sum over the parent `x` of a child on `y` -/
noncomputable def Gs (E : Env) (y : ℤ) (gs : List ℤ) (c : ℤ → Prop) [DecidablePred c] : ℝ :=
  ∑ x ∈ X E.M, k E.M E.w E.z y x * E.ιN x * E.ιL |x - y| * E.prodS gs x * (if (lens gs x).Nodup then 1 else 0)
    * (if c x then 1 else 0)

theorem card_mid (y g : ℤ) (ne : y ≠ g) (S : Finset ℤ) : (S.filter fun x => |y - x| = |x - g|).card ≤ 1 := by
  refine card_le_one.2 fun a ha b hb => ?_
  have h1 := (mem_filter.1 ha).2
  have h2 := (mem_filter.1 hb).2
  rcases abs_eq_abs.1 h1 with h1 | h1 <;> rcases abs_eq_abs.1 h2 with h2 | h2 <;> omega

theorem Gs_near (T : E.Time C e P r) {y : ℤ} (hy : y ∈ X E.M) {gs : List ℤ} (l : gs.length ≤ 2)
    (ng : y ∉ gs) (F : Near (E.Ft y gs) (2 * h E.M E.w E.z y) e) (c : ℤ → Prop) [DecidablePred c]
    (few : ((X E.M).filter fun x => ¬ c x).card ≤ 2) :
    Near (E.Gs y gs c) (2 * h E.M E.w E.z y) (3 * e) := by
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one T.P1
  have w0 : (0:ℝ) < E.w := by exact_mod_cast T.pos.w
  set bad := ((X E.M).filter fun x => ¬ c x) ∪ (X E.M).filter (fun x => |y - x| ∈ lens gs x) with hbad
  have badc : bad.card ≤ 4 := by
    refine (card_union_le _ _).trans (Nat.add_le_add few (?_ : _ ≤ 2))
    have : (X E.M).filter (fun x => |y - x| ∈ lens gs x)
        ⊆ gs.toFinset.biUnion fun g => (X E.M).filter fun x => |y - x| = |x - g| := by
      intro x hx
      obtain ⟨a, b'⟩ := mem_filter.1 hx
      obtain ⟨g, gg, e'⟩ := List.mem_map.1 b'
      exact mem_biUnion.2 ⟨g, List.mem_toFinset.2 gg, mem_filter.2 ⟨a, e'.symm⟩⟩
    refine (card_le_card this).trans (card_biUnion_le.trans ?_)
    refine (sum_le_card_nsmul _ _ 1 fun g hg => card_mid y g (fun q => ng (q ▸ List.mem_toFinset.1 hg)) _).trans ?_
    rw [smul_eq_mul, mul_one]
    exact (List.toFinset_card_le gs).trans l
  have diff : |E.Gs y gs c - E.Ft y gs| ≤ bad.card * (P ^ 4 / E.w) := by
    unfold Gs Ft
    rw [← sum_sub_distrib]
    refine (abs_sum_le_sum_abs _ _).trans ?_
    have t : ∀ x ∈ X E.M, |k E.M E.w E.z y x * E.ιN x * E.ιL |x - y| * E.prodS gs x
          * (if (lens gs x).Nodup then 1 else 0) * (if c x then 1 else 0) - E.child gs y x|
        ≤ if x ∈ bad then P ^ 4 / E.w else 0 := by
      intro x hx
      set base := k E.M E.w E.z y x * E.ιN x * E.ιL |y - x| * E.prodS gs x with hbase
      have base0 : 0 ≤ base :=
        mul_nonneg (mul_nonneg (mul_nonneg (k_nn T.pos _ _) (T.pos.ιN _)) (T.pos.ιL _)) (prodS_nn T.pos _ _)
      have baseP : base ≤ P ^ 4 / E.w := by
        have : base ≤ 1 / E.w * P * P * P ^ 2 :=
          mul_le_mul (mul_le_mul (mul_le_mul (k_le T _ _) (T.ιN _) (T.pos.ιN _) (by positivity)) (T.ιL _)
            (T.pos.ιL _) (by positivity)) (prodS_le T gs l _) (prodS_nn T.pos _ _) (by positivity)
        refine this.trans (le_of_eq ?_)
        ring
      have ab : |x - y| = |y - x| := abs_sub_comm _ _
      have e1 : k E.M E.w E.z y x * E.ιN x * E.ιL |x - y| * E.prodS gs x
          * (if (lens gs x).Nodup then 1 else 0) * (if c x then 1 else 0)
          = base * (if (lens gs x).Nodup ∧ c x then 1 else 0) := by
        rw [ab, ← hbase]
        by_cases a : (lens gs x).Nodup <;> by_cases b' : c x <;> simp [a, b']
      have e2 : E.child gs y x = base * (if (|y - x| :: lens gs x).Nodup then 1 else 0) := rfl
      rw [e1, e2, ← mul_sub, abs_mul, abs_of_nonneg base0]
      by_cases nb : x ∈ bad
      · rw [if_pos nb]
        refine le_trans (mul_le_of_le_one_right base0 ?_) baseP
        rw [abs_le]
        constructor <;> split <;> split <;> norm_num
      · rw [if_neg nb]
        rw [hbad, mem_union, mem_filter, mem_filter, not_or, not_and, not_and, not_not] at nb
        have cx := nb.1 hx
        have nm := nb.2 hx
        have : (lens gs x).Nodup ∧ c x ↔ (|y - x| :: lens gs x).Nodup := by
          rw [List.nodup_cons]
          exact ⟨fun q => ⟨nm, q.1⟩, fun q => ⟨q.2, cx⟩⟩
        simp only [this, sub_self, abs_zero, mul_zero, le_refl]
    refine (sum_le_sum t).trans ?_
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    exact_mod_cast card_le_card (show (X E.M).filter (· ∈ bad) ⊆ bad from fun x hx => (mem_filter.1 hx).2)
  have small : |E.Gs y gs c - E.Ft y gs| ≤ e := by
    refine diff.trans ?_
    have h1 : (bad.card : ℝ) * (P ^ 4 / E.w) ≤ 4 * (P ^ 4 / E.w) :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast badc) (by positivity)
    refine h1.trans ?_
    rw [mul_div_assoc', div_le_iff₀ w0]
    have zw : (E.z:ℝ) ≤ E.w := by exact_mod_cast T.room.zw.le
    have := mul_le_mul_of_nonneg_left zw T.e0
    have := pow_nonneg P0 4
    linarith [T.excl]
  have h4 := hq T hy
  unfold Near at F ⊢
  have := abs_sub_le (E.Gs y gs c) (E.Ft y gs) (2 * h E.M E.w E.z y)
  have : e * (1/2) ≤ e * (2 * h E.M E.w E.z y) := mul_le_mul_of_nonneg_left (by linarith) T.e0
  linarith

/-! ## One step -/

theorem lam_nn (T : E.Time C e P r) (gs : List ℤ) (x : ℤ) : 0 ≤ E.lam gs x := by
  unfold lam
  have := T.pos.n'
  exact mul_nonneg (mul_nonneg (div_nonneg (mul_nonneg (h_nn T.pos x) (T.pos.ιN x)) this.le) (prodS_nn T.pos _ _))
    (by split <;> norm_num)

/-- if the parent's law is near `λ gs`, the child's is near `λ cs` -/
theorem step (T : E.Time C e P r) (μ : Num E → ℝ) {gs cs : List ℤ} {δ : ℝ} (lg : gs.length ≤ 2)
    (lc : cs.length ≤ 1) (ug : ∀ g ∈ gs, E.ιN g = 0) (uc : ∀ g ∈ cs, E.ιN g = 0)
    (d0 : 0 ≤ δ) (d1 : δ ≤ 150 * e) (μn : ∀ x : Num E, Near (μ x) (E.lam gs x.1) δ)
    (Fg : ∀ x ∈ X E.M, x ∉ gs → Near (E.Ft x gs) (2 * h E.M E.w E.z x) e)
    (Fc : ∀ x ∈ X E.M, x ∉ cs → Near (E.Ft x cs) (2 * h E.M E.w E.z x) e) (y : Num E) :
    Near (∑ a, μ a * E.norm (fun u => E.child cs a.1 u.1) y) (E.lam cs y.1) (δ + 7 * e) := by
  have e1 := T.e1
  have e0 := T.e0
  have n0 := T.pos.n'
  have gone : ∀ a : Num E, a.1 ∈ cs → μ a = 0 ∧ E.lam gs a.1 = 0 := by
    intro a ha
    have l0 : E.lam gs a.1 = 0 := by simp [lam, uc _ ha]
    have := μn a
    unfold Near at this
    rw [l0, mul_zero, sub_zero] at this
    exact ⟨abs_nonpos_iff.1 this, l0⟩
  by_cases y0 : E.ιN y.1 = 0
  · have z1 : ∀ a : Num E, μ a * E.norm (fun u => E.child cs a.1 u.1) y = 0 := fun a => by
      by_cases ha : a.1 ∈ cs
      · rw [(gone a ha).1, zero_mul]
      rw [kernel T cs a y (Fc _ a.2 ha)]
      simp [child, y0]
    have z2 : E.lam cs y.1 = 0 := by simp [lam, y0]
    simp only [z1, sum_const_zero, z2]
    exact Near.refl le_rfl (by linarith)
  have nds : (lens cs y.1).Nodup := by
    match cs, lc with
    | [], _ => exact List.nodup_nil
    | [a], _ => exact List.nodup_singleton _
  have few : ((X E.M).filter fun x => ¬ (|x - y.1| :: lens cs y.1).Nodup).card ≤ 2 := by
    match cs, lc with
    | [], _ =>
      rw [filter_eq_empty_iff.2, card_empty]
      · omega
      · intro x _
        simp [lens]
    | [a], _ =>
      refine le_trans (card_le_card (show ((X E.M).filter fun x => ¬ (|x - y.1| :: lens [a] y.1).Nodup)
          ⊆ {y.1 + |y.1 - a|, y.1 - |y.1 - a|} from fun x hx => ?_))
        card_le_two
      have := (mem_filter.1 hx).2
      simp only [lens, List.map_cons, List.map_nil, List.nodup_cons, List.mem_singleton, List.not_mem_nil,
        not_false_eq_true, List.nodup_nil, and_true, not_not] at this
      rw [mem_insert, mem_singleton]
      have h1 := abs_nonneg (y.1 - a)
      rcases (abs_eq h1).1 this with q | q
      · exact Or.inl (by omega)
      · exact Or.inr (by omega)
  have ng : y.1 ∉ gs := fun q => y0 (ug _ q)
  have G := Gs_near T y.2 lg ng (Fg _ y.2 ng) (fun x => (|x - y.1| :: lens cs y.1).Nodup) few
  -- replace `F x cs` by `2 h x`
  set A : ℤ → ℝ := fun x => E.lam gs x * E.child cs x y.1 / (2 * h E.M E.w E.z x) with hA
  have term : ∀ a ∈ (univ : Finset (Num E)), Near (μ a * E.norm (fun u => E.child cs a.1 u.1) y) (A a.1)
      (δ + 3 * e) := by
    intro a _
    by_cases ha : a.1 ∈ cs
    · have z : A a.1 = 0 := by simp only [hA, (gone a ha).2, zero_mul, zero_div]
      rw [(gone a ha).1, zero_mul, z]
      exact Near.refl le_rfl (by linarith)
    have h4 := hq T a.2
    have h2 : (2 * h E.M E.w E.z a.1) ≠ 0 := by
      have : 0 < 2 * h E.M E.w E.z a.1 := by linarith
      exact this.ne'
    obtain ⟨Fp, Ft⟩ := Fpos T a.2 (Fc _ a.2 ha)
    have ch := child_nn T.pos cs a.1 y.1
    have key : μ a * E.norm (fun u => E.child cs a.1 u.1) y
        = (μ a * (E.child cs a.1 y.1 / (2 * h E.M E.w E.z a.1))) / (E.Ft a.1 cs / (2 * h E.M E.w E.z a.1)) := by
      rw [kernel T cs a y (Fc _ a.2 ha)]
      have := Fp.ne'
      field_simp
    have hh : 0 ≤ E.child cs a.1 y.1 / (2 * h E.M E.w E.z a.1) := div_nonneg ch (by linarith)
    have m := (μn a).const_mul hh
    rw [mul_comm _ (μ a), mul_comm _ (E.lam gs a.1)] at m
    have Ae : E.lam gs a.1 * (E.child cs a.1 y.1 / (2 * h E.M E.w E.z a.1)) = A a.1 := by
      simp only [hA, mul_div_assoc]
    rw [Ae] at m
    rw [key]
    refine m.div_one Ft (by linarith) ?_ (by linarith)
    rw [← Ae]
    exact mul_nonneg (lam_nn T _ _) hh
  have S := Near.sum term
  have val : ∑ a : Num E, A a.1
      = E.ιN y.1 * E.prodS cs y.1 / (2 * E.n') * E.Gs y.1 gs (fun x => (|x - y.1| :: lens cs y.1).Nodup) := by
    rw [show (∑ a : Num E, A a.1) = ∑ x ∈ X E.M, A x from sum_coe_sort (X E.M) A]
    unfold Gs
    rw [mul_sum]
    refine sum_congr rfl fun x hx => ?_
    have h4 := hq T hx
    have h2 : h E.M E.w E.z x ≠ 0 := by
      have : 0 < h E.M E.w E.z x := by linarith
      exact this.ne'
    simp only [hA, lam, child]
    rw [k_symm x y.1]
    field_simp
  have target : E.lam cs y.1 = E.ιN y.1 * E.prodS cs y.1 / (2 * E.n') * (2 * h E.M E.w E.z y.1) := by
    unfold lam
    rw [if_pos nds]
    field_simp
  have cf : 0 ≤ E.ιN y.1 * E.prodS cs y.1 / (2 * E.n') :=
    div_nonneg (mul_nonneg (T.pos.ιN _) (prodS_nn T.pos _ _)) (by linarith)
  have G' := G.const_mul cf
  rw [← target, ← val] at G'
  have d3 : (δ + 3 * e) * 3 * e ≤ 1 := by
    have : (δ + 3 * e) * 3 ≤ 1 := by linarith
    have := mul_le_mul this e1 e0 zero_le_one
    linarith
  by_cases ez : e = 0
  · have δz : δ = 0 := le_antisymm (by linarith) d0
    have S' : ∑ a, μ a * E.norm (fun u => E.child cs a.1 u.1) y = ∑ a : Num E, A a.1 := by
      have := S
      unfold Near at this
      rw [δz, ez] at this
      simp only [mul_zero, add_zero, zero_mul] at this
      exact sub_eq_zero.1 (abs_nonpos_iff.1 this)
    rw [S', δz, ez]
    rw [ez] at G'
    simpa using G'
  have ep : 0 < e := lt_of_le_of_ne e0 (Ne.symm ez)
  have S2 : Near (∑ a, μ a * E.norm (fun u => E.child cs a.1 u.1) y) (∑ a : Num E, A a.1)
      ((δ + 3 * e) / e * e) := by rwa [div_mul_cancel₀ _ ez]
  have i3 : (δ + 3 * e) / e ≤ 153 := by
    rw [div_le_iff₀ ep]; linarith
  have R := Near.trans S2 G' (lam_nn T _ _) e0 (div_nonneg (by linarith) e0) (by
    have h1 : (δ + 3 * e) / e * 3 ≤ 459 := by linarith
    have := mul_le_mul h1 e1 e0 (by norm_num)
    linarith)
  refine R.mono (lam_nn T _ _) (le_of_eq ?_)
  field_simp
  ring

/-! ## §6.2 -/

/-- **§6.2**: node `j` is on `x` with probability `π(x)` times its lengths to `S`, up to `1 ± 150 e` -/
theorem node_law (T : E.Time C e P r) : ∀ j < C.size, ∀ x : Num E,
    Near (E.law C j x) (E.lam (C.tch j) x.1) (150 * e) := by
  have e1 := T.e1
  have e0 := T.e0
  have n0 := T.pos.n'
  -- the two forms: `π*` for untouched nodes, `λ` for the second touching node
  set rr : ℤ → ℝ := fun x => E.ιN x * E.Ft x [] with hrr
  set S : ℝ := ∑ x ∈ X E.M, rr x with hS
  set πs : ℤ → ℝ := fun x => rr x / S with hπ
  have lam0 : ∀ x, E.lam [] x = h E.M E.w E.z x * E.ιN x / E.n' := fun x => by
    simp [lam, prodS, lens]
  have rr0 : ∀ x ∈ X E.M, 0 ≤ rr x := fun x hx =>
    mul_nonneg (T.pos.ιN _) (Fpos T hx (T.F0 x hx)).1.le
  have rnear : ∀ x ∈ X E.M, Near (rr x) (2 * h E.M E.w E.z x * E.ιN x) e := by
    intro x hx
    have := (T.F0 x hx).const_mul (T.pos.ιN x)
    rwa [mul_comm _ (2 * h E.M E.w E.z x)] at this
  have sum2 : ∑ x ∈ X E.M, 2 * h E.M E.w E.z x * E.ιN x = 2 * E.n' * E.Rt [] := by
    unfold Rt
    rw [mul_sum]
    refine sum_congr rfl fun x _ => ?_
    simp only [Env.top, prodS, lens, List.map_nil, List.prod_nil, List.nodup_nil, if_true, mul_one]
    field_simp
  have St : |S / (2 * E.n') - 1| ≤ 3 * e := by
    have h1 := Near.sum rnear
    rw [sum2, ← hS] at h1
    obtain ⟨a, b'⟩ := abs_le.1 T.R0
    have R2 : E.Rt [] ≤ 2 := by linarith
    have h2 : |S - 2 * E.n'| ≤ 3 * e * (2 * E.n') := by
      have h3 : |2 * E.n' * E.Rt [] - 2 * E.n'| ≤ e * (2 * E.n') := by
        rw [show 2 * E.n' * E.Rt [] - 2 * E.n' = (E.Rt [] - 1) * (2 * E.n') by ring, abs_mul,
          abs_of_pos (show 0 < 2 * E.n' by linarith)]
        exact mul_le_mul_of_nonneg_right T.R0 (by linarith)
      have h4 : e * (2 * E.n' * E.Rt []) ≤ e * (2 * E.n' * 2) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left R2 (by linarith)) e0
      have := abs_sub_le S (2 * E.n' * E.Rt []) (2 * E.n')
      unfold Near at h1
      linarith
    have n2 : 0 < 2 * E.n' := by linarith
    rw [div_sub_one n2.ne', abs_div, abs_of_pos n2, div_le_iff₀ n2]
    exact h2
  have Spos : 0 < S := by
    have := (abs_le.1 St).1
    have : 0 < S / (2 * E.n') := by linarith
    exact (div_pos_iff_of_pos_right (by linarith)).1 this
  have πs0 : ∀ x ∈ X E.M, 0 ≤ πs x := fun x hx => div_nonneg (rr0 x hx) Spos.le
  have πnear : ∀ x ∈ X E.M, Near (πs x) (E.lam [] x) (10 * e) := by
    intro x hx
    have h1 : Near (rr x / (2 * E.n')) (E.lam [] x) e := by
      have := (rnear x hx).const_mul (show 0 ≤ (2 * E.n')⁻¹ by positivity)
      rw [lam0]
      convert this using 1
      · rw [div_eq_inv_mul]
      · field_simp
    have h2 := h1.div_one St (by linarith) (lam_nn T _ _) (by linarith)
    have : rr x / (2 * E.n') / (S / (2 * E.n')) = πs x := by
      simp only [hπ]
      have := Spos.ne'
      field_simp
    rw [this, show e + 3 * (3 * e) = 10 * e by ring] at h2
    exact h2
  have πnear' : ∀ x ∈ X E.M, Near (E.lam [] x) (πs x) (20 * e) := fun x hx => by
    have := (πnear x hx).symm (lam_nn T _ _) (by linarith) (by linarith)
    rwa [show 2 * (10 * e) = 20 * e by ring] at this
  have toπs : ∀ (a : ℝ) (i : ℝ), 0 ≤ i → i ≤ 109 → ∀ x ∈ X E.M, Near a (E.lam [] x) (i * e) →
      Near a (πs x) ((i + 21) * e) := by
    intro a i i0 i1 x hx h
    have := Near.trans h (πnear' x hx) (πs0 x hx) e0 i0 (by
      have h1 : i * 20 ≤ 2180 := by linarith
      have := mul_le_mul h1 e1 e0 (by norm_num)
      linarith)
    rwa [show i + 20 + 1 = i + 21 by ring] at this
  have fromπs : ∀ (a : ℝ) (i : ℝ), 0 ≤ i → i ≤ 130 → ∀ x ∈ X E.M, Near a (πs x) (i * e) →
      Near a (E.lam [] x) ((i + 11) * e) := by
    intro a i i0 i1 x hx h
    have := Near.trans h (πnear x hx) (lam_nn T _ _) e0 i0 (by
      have h1 : i * 10 ≤ 1300 := by linarith
      have := mul_le_mul h1 e1 e0 (by norm_num)
      linarith)
    rwa [show i + 10 + 1 = i + 11 by ring] at this
  -- the top node
  have l0 : (C.tch 0).length ≤ 2 := T.top
  have topnear : ∀ x : Num E, 0 < C.size → Near (E.law C 0 x) (E.lam (C.tch 0) x.1) (3 * e) := by
    intro x s0
    have Rs : ∑ u : Num E, E.top (C.tch 0) u.1 = E.Rt (C.tch 0) := by
      unfold Rt; exact sum_coe_sort (X E.M) (fun u => E.top (C.tch 0) u)
    have Rp : 0 < E.Rt (C.tch 0) := by have := (abs_le.1 T.R).1; linarith
    have : E.law C 0 x = E.lam (C.tch 0) x.1 / E.Rt (C.tch 0) := by
      rw [law_top]
      unfold norm
      rw [Rs, if_neg Rp.ne']
      congr 1
      unfold Env.top lam
      ring
    rw [this]
    have h := (Near.refl (lam_nn T (C.tch 0) x.1) (le_refl (0:ℝ))).div_one T.R (by linarith) (lam_nn T _ _)
      zero_le_one
    rwa [zero_add] at h
  -- all the others, by induction
  have main : ∀ j, 0 < j → j < C.size →
      (C.tch j = [] → ∀ x : Num E, Near (E.law C j x) (πs x.1) ((if j < r then 40 else 130) * e)) ∧
      (j = r → ∀ x : Num E, Near (E.law C j x) (E.lam (C.tch j) x.1) (70 * e)) := by
    intro j
    induction j using Nat.strong_induction_on with
    | _ j ih =>
      intro j0 js
      obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
      set p := C.par (i + 1) with hp
      have pj : p < i + 1 := C.lt i
      have ps : p < C.size := lt_trans pj js
      have tchlen : (C.tch (i+1)).length ≤ 1 := by
        by_cases c : i + 1 = r
        · rw [c]; exact (T.second (c ▸ js)).2.2
        · rw [T.others _ j0 js c]; simp
      have usedj := T.used (i+1)
      have stepj : ∀ (gs : List ℤ) (δ : ℝ), gs.length ≤ 2 → (∀ g ∈ gs, E.ιN g = 0) → 0 ≤ δ → δ ≤ 150 * e →
          (∀ x : Num E, Near (E.law C p x) (E.lam gs x.1) δ) →
          (∀ x ∈ X E.M, x ∉ gs → Near (E.Ft x gs) (2 * h E.M E.w E.z x) e) →
          ∀ x : Num E, Near (E.law C (i+1) x) (E.lam (C.tch (i+1)) x.1) (δ + 7 * e) := by
        intro gs δ lg ug d0 d1 μn Fg x
        rw [law_step C T.pos i x]
        exact step T (E.law C p) lg tchlen ug usedj d0 d1 μn Fg (T.F _ js) x
      -- the parent: what it is near, in the form `λ`
      have parent : ∃ gs : List ℤ, ∃ c : ℝ, gs.length ≤ 2 ∧ (∀ g ∈ gs, E.ιN g = 0) ∧
          (∀ x ∈ X E.M, x ∉ gs → Near (E.Ft x gs) (2 * h E.M E.w E.z x) e) ∧ 0 ≤ c ∧
          (∀ x : Num E, Near (E.law C p x) (E.lam gs x.1) (c * e)) ∧
          (p = 0 → c = 3) ∧ (p ≠ 0 → p = r → c = 70) ∧
          (p ≠ 0 → p ≠ r → gs = [] ∧ c = (if p < r then 40 else 130) + 11) := by
        by_cases p0 : p = 0
        · refine ⟨C.tch 0, 3, l0, T.used 0, T.F 0 (by omega), by norm_num, ?_, fun _ => rfl,
            fun h => absurd p0 h, fun h => absurd p0 h⟩
          rw [p0]; exact fun x => topnear x (by omega)
        have ppos : 0 < p := Nat.pos_of_ne_zero p0
        by_cases pr : p = r
        · refine ⟨C.tch p, 70, le_trans (pr ▸ (T.second (pr ▸ ps)).2.2) (by norm_num), T.used p, T.F p ps,
            by norm_num, (ih p pj ppos ps).2 pr, fun h => absurd h p0, fun _ _ => rfl, fun _ h => absurd pr h⟩
        have tp := T.others p ppos ps pr
        set c : ℝ := if p < r then 40 else 130 with hc
        have c40 : 0 ≤ c ∧ c ≤ 130 := by rw [hc]; split <;> norm_num
        refine ⟨[], c + 11, by simp, by simp, fun x hx _ => T.F0 x hx, by linarith [c40.1], fun x => ?_, fun h => absurd h p0,
          fun _ h => absurd h pr, fun _ _ => ⟨rfl, rfl⟩⟩
        exact fromπs _ c c40.1 c40.2 x.1 x.2 ((ih p pj ppos ps).1 tp x)
      obtain ⟨gs, c, lg, ug, Fg, c0, μn, c3, c70, cA⟩ := parent
      refine ⟨fun tj x => ?_, fun jr x => ?_⟩
      · -- an untouched node
        by_cases easy : p ≠ 0 ∧ p ≠ r
        · -- averaging keeps the error
          have tp : C.tch p = [] := T.others p (Nat.pos_of_ne_zero easy.1) ps easy.2
          have μs := (ih p pj (Nat.pos_of_ne_zero easy.1) ps).1 tp
          have mono : (if p < r then (40:ℝ) else 130) ≤ if i + 1 < r then 40 else 130 := by
            by_cases q : i + 1 < r
            · rw [if_pos q, if_pos (lt_trans pj q)]
            · rw [if_neg q]; split <;> norm_num
          have av : Near (E.law C (i+1) x) (πs x.1) ((if p < r then 40 else 130) * e) := by
            rw [law_step C T.pos i x]
            have W : ∀ a ∈ (univ : Finset (Num E)),
                Near (E.law C p a * E.norm (fun u => E.child (C.tch (i+1)) a.1 u.1) x)
                  (πs a.1 * (E.child [] a.1 x.1 / E.Ft a.1 [])) ((if p < r then 40 else 130) * e) := by
              intro a _
              rw [tj, kernel T [] a x (T.F0 _ a.2)]
              have q0 : 0 ≤ E.child [] a.1 x.1 / E.Ft a.1 [] :=
                div_nonneg (child_nn T.pos _ _ _) (Fpos T a.2 (T.F0 _ a.2)).1.le
              have := (μs a).const_mul q0
              rwa [mul_comm _ (E.law C p a), mul_comm _ (πs a.1)] at this
            have h := Near.sum W
            have val : ∑ a : Num E, πs a.1 * (E.child [] a.1 x.1 / E.Ft a.1 []) = πs x.1 := by
              rw [show (∑ a : Num E, πs a.1 * (E.child [] a.1 x.1 / E.Ft a.1 []))
                  = ∑ a ∈ X E.M, πs a * (E.child [] a x.1 / E.Ft a []) from
                sum_coe_sort (X E.M) (fun a => πs a * (E.child [] a x.1 / E.Ft a []))]
              have sym : ∀ a ∈ X E.M, πs a * (E.child [] a x.1 / E.Ft a [])
                  = E.ιN x.1 * E.child [] x.1 a / S := by
                intro a ha
                have Fa := (Fpos T ha (T.F0 _ ha)).1.ne'
                have : E.ιN a * E.child [] a x.1 = E.ιN x.1 * E.child [] x.1 a := by
                  simp only [Env.child, lens, List.map_nil, prodS, List.prod_nil, mul_one, List.nodup_singleton,
                    if_true]
                  rw [k_symm a x.1, abs_sub_comm a x.1]
                  ring
                rw [← this]
                simp only [hπ, hrr]
                field_simp
              rw [sum_congr rfl sym, ← sum_div, ← mul_sum]
              rfl
            rwa [val] at h
          exact av.mono (πs0 _ x.2) (mul_le_mul_of_nonneg_right mono e0)
        · have hc : c ≤ 70 := by
            by_cases p0 : p = 0
            · rw [c3 p0]; norm_num
            · have pr : p = r := by
                by_contra h
                exact easy ⟨p0, h⟩
              rw [c70 p0 pr]
          have := stepj gs (c * e) lg ug (mul_nonneg c0 e0)
            (mul_le_mul_of_nonneg_right (by linarith) e0) μn Fg x
          rw [tj, show c * e + 7 * e = (c + 7) * e by ring] at this
          have := toπs _ (c + 7) (by linarith) (by linarith) x.1 x.2 this
          refine this.mono (πs0 _ x.2) (mul_le_mul_of_nonneg_right ?_ e0)
          split
          · next q =>
            have p0 : p = 0 := by
              by_contra h
              have : p = r := by
                by_contra h'
                exact easy ⟨h, h'⟩
              omega
            rw [c3 p0]; norm_num
          · linarith
      · -- the second touching node
        have pr : p ≠ r := by omega
        have c51 : c ≤ 51 := by
          by_cases p0 : p = 0
          · rw [c3 p0]; norm_num
          · rw [(cA p0 pr).2, if_pos (show p < r by omega)]; norm_num
        have := stepj gs (c * e) lg ug (mul_nonneg c0 e0) (mul_le_mul_of_nonneg_right (by linarith) e0) μn Fg x
        exact this.mono (lam_nn T _ _) (by
          have := mul_le_mul_of_nonneg_right c51 e0
          linarith)
  intro j js x
  by_cases j0 : j = 0
  · subst j0
    exact (topnear x js).mono (lam_nn T _ _) (by linarith)
  have jpos : 0 < j := Nat.pos_of_ne_zero j0
  by_cases jr : j = r
  · exact ((main j jpos js).2 jr x).mono (lam_nn T _ _) (by linarith)
  have tj := T.others j jpos js jr
  have h := (main j jpos js).1 tj x
  have c : (0:ℝ) ≤ (if j < r then 40 else 130) ∧ (if j < r then (40:ℝ) else 130) ≤ 130 := by
    split <;> norm_num
  rw [tj]
  exact (fromπs _ _ c.1 c.2 x.1 x.2 h).mono (lam_nn T _ _) (mul_le_mul_of_nonneg_right (by linarith [c.2]) e0)

/-! ## §6.3 -/

/-- **§6.3**: the edge above an untouched node has length `l` with probability `b(l) ι(l) / n'`, up to `1 ± 200 e` -/
theorem length_law (T : E.Time C e P r) {i : ℕ} (js : i + 1 < C.size) (tj : C.tch (i + 1) = []) (l : ℤ)
    (l0 : 0 < l) (lM : E.z < E.M - l)
    (H : Near (E.Ht l (C.tch (C.par (i + 1)))) 2 e) (lp : (C.tch (C.par (i + 1))).length ≤ 2) :
    Near (ex (E.Q C) (i + 2) fun u => if |(u (Fin.last (i + 1))).1
          - (u ⟨C.par (i + 1), (C.lt i).trans (Nat.lt_succ_self _)⟩).1| = l then 1 else 0)
      (E.ιL l * b E.M E.w E.z l / E.n') (200 * e) := by
  have e1 := T.e1
  have e0 := T.e0
  have n0 := T.pos.n'
  set p := C.par (i + 1) with hp
  set gs := C.tch p with hgs
  have ps : p < C.size := lt_trans (C.lt i) js
  have μn := node_law T p ps
  have w0 : (0:ℝ) < E.w := by exact_mod_cast T.pos.w
  have z0 : (0:ℝ) < E.z := by
    have := T.z1
    exact_mod_cast (show 0 < E.z by omega)
  have bge := b_ge T.room l0 lM
  have bpos : 0 < b E.M E.w E.z l := lt_of_lt_of_le (div_pos z0 w0) bge
  -- the joint law
  have joint : (ex (E.Q C) (i + 2) fun u => if |(u (Fin.last (i + 1))).1
        - (u ⟨p, (C.lt i).trans (Nat.lt_succ_self _)⟩).1| = l then 1 else 0)
      = ∑ a, E.law C p a * ∑ y : Num E, E.norm (fun u => E.child (C.tch (i+1)) a.1 u.1) y
          * (if |y.1 - a.1| = l then 1 else 0) := by
    show ex (E.Q C) (i+1) (fun u => ∑ z, E.Q C (i+1) u z * (if |((Fin.snoc (α := fun _ => Num E) u z)
        (Fin.last (i+1))).1 - ((Fin.snoc (α := fun _ => Num E) u z) (Fin.castSucc ⟨p, C.lt i⟩)).1| = l
        then (1:ℝ) else 0)) = _
    simp only [Fin.snoc_last, Fin.snoc_castSucc]
    exact ex_parent C T.pos i (fun a => ∑ y : Num E, E.norm (fun u => E.child (C.tch (i+1)) a.1 u.1) y
      * (if |y.1 - a.1| = l then 1 else 0))
  rw [joint, tj]
  set A : ℤ → ℝ := fun x => E.lam gs x / (2 * h E.M E.w E.z x)
    * ∑ y ∈ X E.M, E.child [] x y * (if |y - x| = l then 1 else 0) with hA
  have term : ∀ a ∈ (univ : Finset (Num E)),
      Near (E.law C p a * ∑ y : Num E, E.norm (fun u => E.child [] a.1 u.1) y * (if |y.1 - a.1| = l then 1 else 0))
        (A a.1) (153 * e) := by
    intro a _
    have h4 := hq T a.2
    have h2 : 0 < 2 * h E.M E.w E.z a.1 := by linarith
    obtain ⟨Fp, Ft⟩ := Fpos T a.2 (T.F0 _ a.2)
    set V := ∑ y ∈ X E.M, E.child [] a.1 y * (if |y - a.1| = l then 1 else 0) with hV
    have V0 : 0 ≤ V := sum_nonneg fun y _ => mul_nonneg (child_nn T.pos _ _ _) (by split <;> norm_num)
    have inner : ∑ y : Num E, E.norm (fun u => E.child [] a.1 u.1) y * (if |y.1 - a.1| = l then 1 else 0)
        = V / E.Ft a.1 [] := by
      rw [hV, sum_div, ← sum_coe_sort (X E.M)]
      refine sum_congr rfl fun y _ => ?_
      rw [kernel T [] a y (T.F0 _ a.2)]
      ring
    have key : E.law C p a * (V / E.Ft a.1 [])
        = (E.law C p a * (V / (2 * h E.M E.w E.z a.1))) / (E.Ft a.1 [] / (2 * h E.M E.w E.z a.1)) := by
      have := Fp.ne'
      have := h2.ne'
      field_simp
    have m := (μn a).const_mul (div_nonneg V0 h2.le)
    rw [mul_comm _ (E.law C p a), mul_comm _ (E.lam _ a.1)] at m
    have Ae : E.lam gs a.1 * (V / (2 * h E.M E.w E.z a.1)) = A a.1 := by
      simp only [hA, ← hV]; ring
    rw [← hgs, Ae] at m
    rw [inner, key]
    have := m.div_one Ft (by linarith) (by rw [← Ae]; exact mul_nonneg (lam_nn T _ _) (div_nonneg V0 h2.le))
      (by linarith)
    rwa [show 150 * e + 3 * e = 153 * e by ring] at this
  have S := Near.sum term
  -- the sum is `ι(l) b(l) / (2 n')` times `H` without its exclusion
  set H' : ℝ := ∑ x ∈ X E.M, ∑ y ∈ X E.M, if |x - y| = l then
      k E.M E.w E.z x y / b E.M E.w E.z l * E.ιN x * E.ιN y * E.prodS gs x * (if (lens gs x).Nodup then 1 else 0)
    else 0 with hH'
  have val : ∑ a : Num E, A a.1 = E.ιL l * b E.M E.w E.z l / (2 * E.n') * H' := by
    rw [show (∑ a : Num E, A a.1) = ∑ x ∈ X E.M, A x from sum_coe_sort (X E.M) A, hH', mul_sum]
    refine sum_congr rfl fun x hx => ?_
    have h4 := hq T hx
    have h2 : h E.M E.w E.z x ≠ 0 := by
      have : 0 < h E.M E.w E.z x := by linarith
      exact this.ne'
    simp only [hA]
    rw [mul_sum, mul_sum]
    refine sum_congr rfl fun y _ => ?_
    rw [abs_sub_comm y x]
    by_cases c : |x - y| = l
    · rw [if_pos c, if_pos c, mul_one]
      simp only [lam, Env.child, prodS, lens, List.map_nil, List.prod_nil, mul_one, List.nodup_singleton, if_true]
      rw [c]
      have := bpos.ne'
      field_simp
    · rw [if_neg c, if_neg c, mul_zero, mul_zero, mul_zero]
  have close : |H' - E.Ht l gs| ≤ e := by
    have P0 : (0:ℝ) ≤ P := le_trans zero_le_one T.P1
    set bad : Finset (ℤ × ℤ) := gs.toFinset.biUnion fun g =>
      ({g + l, g - l} : Finset ℤ).biUnion fun x => ({x + l, x - l} : Finset ℤ).image fun y => (x, y) with hbad
    have badc : bad.card ≤ 8 := by
      refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 4 fun g _ => ?_).trans ?_)
      · refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 2 fun x _ => card_image_le.trans card_le_two).trans ?_)
        rw [smul_eq_mul]
        exact le_trans (Nat.mul_le_mul_right 2 card_le_two) (by norm_num)
      · rw [smul_eq_mul]
        exact le_trans (Nat.mul_le_mul_right 4 ((List.toFinset_card_le gs).trans lp)) (by norm_num)
    set t : ℝ := P ^ 4 / (E.w * b E.M E.w E.z l) with ht
    have t0 : 0 ≤ t := div_nonneg (pow_nonneg P0 4) (mul_nonneg w0.le bpos.le)
    have diff : |H' - E.Ht l gs| ≤ bad.card * t := by
      rw [hH']
      unfold Ht
      rw [← sum_sub_distrib]
      simp only [← sum_sub_distrib]
      rw [← sum_product']
      refine (abs_sum_le_sum_abs _ _).trans ?_
      have each : ∀ q ∈ X E.M ×ˢ X E.M, |(if |q.1 - q.2| = l then k E.M E.w E.z q.1 q.2 / b E.M E.w E.z l
              * E.ιN q.1 * E.ιN q.2 * E.prodS gs q.1 * (if (lens gs q.1).Nodup then 1 else 0) else 0)
            - (if |q.1 - q.2| = l then k E.M E.w E.z q.1 q.2 / b E.M E.w E.z l
              * E.ιN q.1 * E.ιN q.2 * E.prodS gs q.1 * (if (l :: lens gs q.1).Nodup then 1 else 0) else 0)|
          ≤ if q ∈ bad then t else 0 := by
        rintro ⟨x, y⟩ _
        dsimp only
        by_cases c : |x - y| = l
        swap
        · rw [if_neg c, if_neg c, sub_self, abs_zero]
          split
          exacts [t0, le_rfl]
        rw [if_pos c, if_pos c, ← mul_sub, abs_mul]
        by_cases m : l ∈ lens gs x
        swap
        · have : (l :: lens gs x).Nodup ↔ (lens gs x).Nodup := by
            rw [List.nodup_cons]; exact ⟨fun q => q.2, fun q => ⟨m, q⟩⟩
          simp only [this, sub_self, abs_zero, mul_zero]
          split
          exacts [t0, le_rfl]
        have inb : (x, y) ∈ bad := by
          obtain ⟨g, gg, e'⟩ := List.mem_map.1 m
          rw [hbad, mem_biUnion]
          refine ⟨g, List.mem_toFinset.2 gg, mem_biUnion.2 ⟨x, ?_, mem_image.2 ⟨y, ?_, rfl⟩⟩⟩
          · rw [mem_insert, mem_singleton]
            rcases (abs_eq l0.le).1 e' with q | q
            exacts [Or.inl (by omega), Or.inr (by omega)]
          · rw [mem_insert, mem_singleton]
            rcases (abs_eq l0.le).1 c with q | q
            exacts [Or.inr (by omega), Or.inl (by omega)]
        rw [if_pos inb]
        have base0 : 0 ≤ k E.M E.w E.z x y / b E.M E.w E.z l * E.ιN x * E.ιN y * E.prodS gs x :=
          mul_nonneg (mul_nonneg (mul_nonneg (div_nonneg (k_nn T.pos _ _) bpos.le) (T.pos.ιN _)) (T.pos.ιN _))
            (prodS_nn T.pos _ _)
        rw [abs_of_nonneg base0]
        refine le_trans (mul_le_of_le_one_right base0 ?_) ?_
        · rw [abs_le]; constructor <;> split <;> split <;> norm_num
        have : k E.M E.w E.z x y / b E.M E.w E.z l * E.ιN x * E.ιN y * E.prodS gs x
            ≤ (1 / E.w) / b E.M E.w E.z l * P * P * P ^ 2 := by
          have q0 : (0:ℝ) ≤ 1 / E.w / b E.M E.w E.z l := div_nonneg (by positivity) bpos.le
          exact mul_le_mul (mul_le_mul (mul_le_mul (div_le_div_of_nonneg_right (k_le T _ _) bpos.le) (T.ιN _)
            (T.pos.ιN _) q0) (T.ιN _) (T.pos.ιN _) (mul_nonneg q0 P0)) (prodS_le T gs lp _) (prodS_nn T.pos _ _)
            (mul_nonneg (mul_nonneg q0 P0) P0)
        refine this.trans (le_of_eq ?_)
        rw [ht]
        field_simp
      refine (sum_le_sum each).trans ?_
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      refine mul_le_mul_of_nonneg_right ?_ t0
      exact_mod_cast card_le_card (show (X E.M ×ˢ X E.M).filter (· ∈ bad) ⊆ bad from
        fun x hx => (mem_filter.1 hx).2)
    refine diff.trans ?_
    have h1 : (bad.card : ℝ) * t ≤ 8 * t := mul_le_mul_of_nonneg_right (by exact_mod_cast badc) t0
    refine h1.trans ?_
    have wb : (E.z:ℝ) ≤ E.w * b E.M E.w E.z l := by
      have := (div_le_iff₀ w0).1 bge
      linarith
    rw [ht, mul_div_assoc', div_le_iff₀ (mul_pos w0 bpos)]
    have := mul_le_mul_of_nonneg_left wb e0
    have := pow_nonneg P0 4
    linarith [T.excl]
  have H3 : Near H' 2 (2 * e) := by
    unfold Near at H ⊢
    have := abs_sub_le H' (E.Ht l gs) 2
    linarith
  have cf : 0 ≤ E.ιL l * b E.M E.w E.z l / (2 * E.n') :=
    div_nonneg (mul_nonneg (T.pos.ιL _) bpos.le) (by linarith)
  have G := H3.const_mul cf
  rw [← val] at G
  have target : E.ιL l * b E.M E.w E.z l / (2 * E.n') * 2 = E.ιL l * b E.M E.w E.z l / E.n' := by
    field_simp
  rw [target] at G
  have t0 : 0 ≤ E.ιL l * b E.M E.w E.z l / E.n' := div_nonneg (mul_nonneg (T.pos.ιL _) bpos.le) n0.le
  have := Near.trans (e := e) S G t0 e0 (by norm_num) (by linarith)
  exact this.mono t0 (by linarith)

end Env

end TwoStars
