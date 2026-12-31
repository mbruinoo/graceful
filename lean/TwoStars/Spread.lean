import TwoStars.Law

/-!
# §6.1: every choice is spread out, two elements are rarely both used, and the piece rarely collides
-/

open Finset

namespace TwoStars

namespace Env

variable {E : Env} {C : Piece} {e P : ℝ} {r : ℕ} [Nonempty (Num E)]

/-- the chance of one value at one step -/
noncomputable def mu (E : Env) (P : ℝ) : ℝ := 8 * P ^ 4 / E.w

/-- what §6.1 needs: the normalisers only have floors, so this also covers pieces that touch a special node -/
structure Floor (E : Env) (C : Piece) (P : ℝ) (r : ℕ) : Prop where
  pos : E.Pos
  room : Room E.M E.w E.z
  wz : 4 * E.z + 8 ≤ E.w
  z1 : 1 ≤ E.z
  P1 : 1 ≤ P
  ιN : ∀ x, E.ιN x ≤ P
  ιL : ∀ x, E.ιL x ≤ P
  total : E.n' = ∑ x ∈ X E.M, h E.M E.w E.z x
  used : ∀ j, ∀ g ∈ C.tch j, E.ιN g = 0
  top : (C.tch 0).length ≤ 2
  others : ∀ j, 0 < j → j < C.size → j ≠ r → C.tch j = []
  second : r < C.size → 0 < r ∧ (C.tch 0).length ≤ 1 ∧ (C.tch r).length ≤ 1
  F : ∀ j < C.size, ∀ x ∈ X E.M, x ∉ C.tch j → 1 / 4 ≤ E.Ft x (C.tch j)
  R : 1 / 2 ≤ E.Rt (C.tch 0)

theorem prodS_leF (T : E.Floor C P r) (gs : List ℤ) (l : gs.length ≤ 2) (y : ℤ) : E.prodS gs y ≤ P ^ 2 := by
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one T.P1
  match gs, l with
  | [], _ => simp only [prodS, lens, List.map_nil, List.prod_nil]; exact one_le_pow₀ T.P1
  | [a], _ =>
    simp only [prodS, lens, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one]
    exact (T.ιL _).trans (le_self_pow₀ T.P1 (by norm_num))
  | [a, c], _ =>
    simp only [prodS, lens, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one, sq]
    exact mul_le_mul (T.ιL _) (T.ιL _) (T.pos.ιL _) P0

theorem k_leF (T : E.Floor C P r) (x y : ℤ) : k E.M E.w E.z x y ≤ 1 / E.w := by
  unfold k
  have : (0:ℝ) < E.w := by exact_mod_cast T.pos.w
  split
  · exact le_rfl
  · positivity

theorem Time.floor (T : E.Time C e P r) : E.Floor C P r where
  pos := T.pos
  room := T.room
  wz := T.wz
  z1 := T.z1
  P1 := T.P1
  ιN := T.ιN
  ιL := T.ιL
  total := T.total
  used := T.used
  top := T.top
  others := T.others
  second := T.second
  R := by have := (abs_le.1 T.R).1; have := T.e1; linarith
  F := fun j js x hx nx => by
    have F := T.F j js x hx nx
    have h4 := hq T hx
    have f := (abs_le.1 F).1
    have : e * (2 * h E.M E.w E.z x) ≤ (1/10000) * (2 * h E.M E.w E.z x) :=
      mul_le_mul_of_nonneg_right T.e1 (by linarith)
    linarith

theorem mu_nn (T : E.Floor C P r) : 0 ≤ E.mu P := by
  unfold mu
  have : (0:ℝ) < E.w := by exact_mod_cast T.pos.w
  have : (0:ℝ) ≤ P := le_trans zero_le_one T.P1
  positivity

theorem w_le (T : E.Floor C P r) : (E.w:ℝ) ≤ 4 * E.n' := by
  have h1 : ∑ x ∈ X E.M, (1/4 : ℝ) ≤ E.n' := by
    rw [T.total]
    refine sum_le_sum fun x hx => ?_
    unfold X at hx
    exact h_ge T.room T.wz (mem_Ioo.1 hx).1 (mem_Ioo.1 hx).2
  rw [sum_const, nsmul_eq_mul] at h1
  have zw := T.room.zw
  have z1 := T.z1
  have wM := T.room.wM
  have : E.w ≤ ((X E.M).card : ℤ) := by
    unfold X
    rw [Int.card_Ioo]
    omega
  have : (E.w:ℝ) ≤ ((X E.M).card : ℝ) := by exact_mod_cast this
  linarith

/-- **6.1**: each node, given the earlier ones, is on a given number with probability at most `mu` -/
theorem spread (T : E.Floor C P r) (j : ℕ) (js : j < C.size) (y : Fin j → Num E) (z : Num E) :
    E.Q C j y z ≤ E.mu P := by
  have w0 : (0:ℝ) < E.w := by exact_mod_cast T.pos.w
  have P0 : (0:ℝ) ≤ P := le_trans zero_le_one T.P1
  have n0 := T.pos.n'
  have P34 : P ^ 3 ≤ P ^ 4 := pow_le_pow_right₀ T.P1 (by norm_num)
  cases j with
  | zero =>
    have Rs : ∑ u : Num E, E.top (C.tch 0) u.1 = E.Rt (C.tch 0) := by
      unfold Rt; exact sum_coe_sort (X E.M) (fun u => E.top (C.tch 0) u)
    have R2 : 1/2 ≤ E.Rt (C.tch 0) := T.R
    show E.norm (fun u => E.top (C.tch 0) u.1) z ≤ E.mu P
    unfold norm
    rw [Rs, if_neg (by linarith : E.Rt (C.tch 0) ≠ 0), div_le_iff₀ (by linarith)]
    have hz := z.2
    unfold X at hz
    have h1 : h E.M E.w E.z z.1 ≤ 1 := h_le_one T.room (mem_Ioo.1 hz).1 (mem_Ioo.1 hz).2
    have t : E.top (C.tch 0) z.1 ≤ 1 / E.n' * P * P ^ 2 := by
      unfold Env.top
      refine le_trans (mul_le_of_le_one_right ?_ (by split <;> norm_num)) ?_
      · exact mul_nonneg (mul_nonneg (div_nonneg (h_nn T.pos _) n0.le) (T.pos.ιN _)) (prodS_nn T.pos _ _)
      exact mul_le_mul (mul_le_mul (div_le_div_of_nonneg_right h1 n0.le) (T.ιN _) (T.pos.ιN _) (by positivity))
        (prodS_leF T _ T.top _) (prodS_nn T.pos _ _) (by positivity)
    have t2 : 1 / E.n' * P * P ^ 2 ≤ E.mu P * (1/2) := by
      have h3 : 1 / E.n' ≤ 4 / E.w := by
        rw [div_le_div_iff₀ n0 w0]; linarith [w_le T]
      have : 1 / E.n' * P * P ^ 2 = (1 / E.n') * P ^ 3 := by ring
      rw [this]
      refine (mul_le_mul h3 P34 (by positivity) (by positivity)).trans (le_of_eq ?_)
      unfold mu; ring
    exact t.trans (t2.trans (mul_le_mul_of_nonneg_left R2 (mu_nn T)))
  | succ j =>
    set a := y ⟨C.par (j+1), C.lt j⟩ with ha
    show E.norm (fun u => E.child (C.tch (j+1)) a.1 u.1) z ≤ E.mu P
    by_cases ha : a.1 ∈ C.tch (j+1)
    · -- every term has two equal lengths: the fallback law is used
      have zero : ∀ u : Num E, E.child (C.tch (j+1)) a.1 u.1 = 0 := by
        intro u
        have : ¬ (|a.1 - u.1| :: lens (C.tch (j+1)) u.1).Nodup := by
          rw [List.nodup_cons]
          rintro ⟨n, _⟩
          exact n (List.mem_map.2 ⟨a.1, ha, abs_sub_comm _ _⟩)
        simp [child, this]
      have nz : E.norm (fun u => E.child (C.tch (j+1)) a.1 u.1) z = 1 / (Fintype.card (Num E) : ℝ) := by
        unfold Env.norm
        rw [if_pos (sum_eq_zero fun u _ => zero u)]
      have wM : E.w ≤ (Fintype.card (Num E) : ℤ) := by
        have := T.room.z0
        have := T.room.zw
        have := T.room.wM
        rw [Fintype.card_coe, X, Int.card_Ioo]
        omega
      have wc : (E.w:ℝ) ≤ (Fintype.card (Num E) : ℝ) := by exact_mod_cast wM
      have P1 : (1:ℝ) ≤ 8 * P ^ 4 := by
        have := one_le_pow₀ (M₀ := ℝ) T.P1 (n := 4)
        linarith
      rw [nz]
      unfold mu
      exact div_le_div₀ (by linarith) P1 (by exact_mod_cast T.pos.w) wc
    have Fl : 1/4 ≤ E.Ft a.1 (C.tch (j+1)) := T.F (j+1) js a.1 a.2 ha
    have Fpos' : 0 < E.Ft a.1 (C.tch (j+1)) := by linarith
    have ker : E.norm (fun u => E.child (C.tch (j+1)) a.1 u.1) z
        = E.child (C.tch (j+1)) a.1 z.1 / E.Ft a.1 (C.tch (j+1)) := by
      have s : ∑ u : Num E, E.child (C.tch (j+1)) a.1 u.1 = E.Ft a.1 (C.tch (j+1)) := by
        unfold Ft
        exact sum_coe_sort (X E.M) (fun u => E.child (C.tch (j+1)) a.1 u)
      unfold Env.norm
      rw [s, if_neg Fpos'.ne']
    rw [ker, div_le_iff₀ Fpos']
    have len : (C.tch (j+1)).length ≤ 1 := by
      by_cases c : j + 1 = r
      · rw [c]; exact (T.second (c ▸ js)).2.2
      · rw [T.others _ (Nat.succ_pos j) js c]; simp
    have pS : E.prodS (C.tch (j+1)) z.1 ≤ P := by
      match hc : C.tch (j+1), len with
      | [], _ => simp only [prodS, lens, List.map_nil, List.prod_nil]; exact T.P1
      | [g], _ =>
        simp only [prodS, lens, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one]
        exact T.ιL _
    have t : E.child (C.tch (j+1)) a.1 z.1 ≤ 1 / E.w * P * P * P := by
      unfold Env.child
      refine le_trans (mul_le_of_le_one_right ?_ (by split <;> norm_num)) ?_
      · exact mul_nonneg (mul_nonneg (mul_nonneg (k_nn T.pos _ _) (T.pos.ιN _)) (T.pos.ιL _)) (prodS_nn T.pos _ _)
      exact mul_le_mul (mul_le_mul (mul_le_mul (k_leF T _ _) (T.ιN _) (T.pos.ιN _) (by positivity)) (T.ιL _)
        (T.pos.ιL _) (by positivity)) pS (prodS_nn T.pos _ _) (by positivity)
    refine t.trans (le_trans ?_ (mul_le_mul_of_nonneg_left Fl (mu_nn T)))
    have : 1 / E.w * P * P * P = P ^ 3 / E.w := by ring
    rw [this]
    unfold mu
    rw [div_mul_eq_mul_div, div_le_div_iff_of_pos_right w0]
    have := pow_nonneg P0 4
    linarith

/-! ## Elements and the items that use them -/

/-- an element: a number (`false`) or a length (`true`) -/
abbrev Elem := Bool × ℤ

/-- the element used by the item `c` of a node on `z` whose parent is on `a`:
`0` the number, `1` the edge to the parent, `2`, `3` the edges to `S` -/
def val (C : Piece) (j : ℕ) (c : Fin 4) (a z : ℤ) : Option Elem :=
  match c with
  | 0 => some (false, z)
  | 1 => if j = 0 then none else some (true, |z - a|)
  | 2 => (C.tch j)[0]?.map fun g => (true, |z - g|)
  | 3 => (C.tch j)[1]?.map fun g => (true, |z - g|)

/-- the number of the parent of node `j` (anything for the top node) -/
def pa (C : Piece) {n : ℕ} (u : Fin n → Num E) (j : Fin n) : ℤ :=
  match j with
  | ⟨0, _⟩ => 0
  | ⟨i + 1, h⟩ => (u ⟨C.par (i+1), (C.lt i).trans h⟩).1

def item (C : Piece) {n : ℕ} (u : Fin n → Num E) (i : Fin n × Fin 4) : Option Elem :=
  val C i.1 i.2 (pa C u i.1) (u i.1).1

/-- the probability of an event under the free draw on the whole piece -/
noncomputable def Pr (E : Env) (C : Piece) [Nonempty (Num E)] (A : (Fin C.size → Num E) → Prop) [DecidablePred A] : ℝ :=
  ex (E.Q C) C.size fun u => if A u then 1 else 0

theorem Pr_mono (T : E.Floor C P r) {A B : (Fin C.size → Num E) → Prop} [DecidablePred A] [DecidablePred B]
    (h : ∀ u, A u → B u) : E.Pr C A ≤ E.Pr C B := by
  refine ex_le (isLaw C T.pos _) fun u => ?_
  by_cases a : A u
  · rw [if_pos a, if_pos (h u a)]
  · rw [if_neg a]; split <;> norm_num

theorem Pr_union (T : E.Floor C P r) {ι : Type} (s : Finset ι) (A : ι → (Fin C.size → Num E) → Prop)
    [∀ i, DecidablePred (A i)] (B : (Fin C.size → Num E) → Prop) [DecidablePred B]
    (h : ∀ u, B u → ∃ i ∈ s, A i u) : E.Pr C B ≤ ∑ i ∈ s, E.Pr C (A i) := by
  unfold Pr
  rw [← ex_sum]
  refine ex_le (isLaw C T.pos _) fun u => ?_
  have nn : ∀ i ∈ s, (0:ℝ) ≤ if A i u then 1 else 0 := fun i _ => by split <;> norm_num
  by_cases b : B u
  · obtain ⟨i, is', a⟩ := h u b
    rw [if_pos b]
    exact le_trans (by rw [if_pos a]) (single_le_sum nn is')
  · rw [if_neg b]; exact sum_nonneg nn

theorem card_abs (l c : ℤ) : (univ.filter fun z : Num E => |z.1 - c| = l).card ≤ 2 := by
  have : (univ.filter fun z : Num E => |z.1 - c| = l).image Subtype.val ⊆ {c + l, c - l} := by
    intro x hx
    obtain ⟨z, hz, rfl⟩ := mem_image.1 hx
    have h := (mem_filter.1 hz).2
    rw [mem_insert, mem_singleton]
    have l0 : 0 ≤ l := h ▸ abs_nonneg _
    rcases (abs_eq l0).1 h with q | q
    exacts [Or.inl (by omega), Or.inr (by omega)]
  have := card_le_card this
  rw [card_image_of_injective _ Subtype.val_injective] at this
  exact this.trans card_le_two

theorem card_num (x : ℤ) : (univ.filter fun z : Num E => z.1 = x).card ≤ 1 :=
  card_le_one.2 fun _ a _ b => Subtype.ext ((mem_filter.1 a).2.trans (mem_filter.1 b).2.symm)

/-- an item fixes the node up to two values, given its parent -/
theorem card_val (j : ℕ) (c : Fin 4) (a : ℤ) (el : Elem) :
    (univ.filter fun z : Num E => val C j c a z.1 = some el).card ≤ 2 := by
  have len : ∀ g l, (univ.filter fun z : Num E => (some (true, |z.1 - g|) : Option Elem) = some (true, l)).card ≤ 2 := by
    intro g l
    refine le_trans (card_le_card fun z hz => ?_) (card_abs (E := E) l g)
    have := (mem_filter.1 hz).2
    simpa using this
  obtain ⟨t, l⟩ := el
  have other : ∀ g, (univ.filter fun z : Num E => (some (true, |z.1 - g|) : Option Elem) = some (t, l)).card ≤ 2 := by
    intro g
    cases t
    · rw [filter_eq_empty_iff.2, card_empty]
      · omega
      · intro z _; simp
    · exact len g l
  have opt : ∀ o : Option ℤ, (univ.filter fun z : Num E =>
      (o.map fun g => ((true, |z.1 - g|) : Elem)) = some (t, l)).card ≤ 2 := by
    intro o
    cases o with
    | none =>
      rw [filter_eq_empty_iff.2, card_empty]
      · omega
      · intro z _; simp
    | some g => exact other g
  match c with
  | 0 =>
    refine le_trans (card_le_card (fun z hz => ?_)) ((card_num (E := E) l).trans (by norm_num))
    have := (mem_filter.1 hz).2
    simp only [val, Option.some.injEq, Prod.mk.injEq] at this
    exact mem_filter.2 ⟨mem_univ _, this.2⟩
  | 1 =>
    by_cases j0 : j = 0
    · rw [filter_eq_empty_iff.2, card_empty]
      · omega
      · intro z _; simp [val, j0]
    · simp only [val, if_neg j0]
      exact other a
  | 2 => exact opt _
  | 3 => exact opt _

/-- `val` of the items other than the parent edge does not look at the parent -/
theorem val_free (j : ℕ) {c : Fin 4} (c1 : c ≠ 1) (a a' z : ℤ) : val C j c a z = val C j c a' z := by
  match c, c1 with
  | 0, _ => rfl
  | 2, _ => rfl
  | 3, _ => rfl

theorem pa_upto {n : ℕ} (u : Fin n → Num E) (j : Fin n) :
    pa C u j = pa C (upto u (j.1+1) j.2) (Fin.last j.1) := by
  obtain ⟨j, hj⟩ := j
  cases j with
  | zero => rfl
  | succ i => rfl

/-- the parent's value as a function of the nodes before `j` -/
def paOf (C : Piece) {j : ℕ} (v : Fin j → Num E) : ℤ :=
  match j, v with
  | 0, _ => 0
  | i + 1, v => (v ⟨C.par (i+1), C.lt i⟩).1

theorem pa_paOf {n : ℕ} (u : Fin n → Num E) (j : Fin n) : pa C u j = paOf C (upto u j.1 j.2.le) := by
  obtain ⟨j, hj⟩ := j
  cases j with
  | zero => rfl
  | succ i => rfl

/-- one item -/
theorem Pr_item (T : E.Floor C P r) (i : Fin C.size × Fin 4) (el : Elem) :
    E.Pr C (fun u => item C u i = some el) ≤ 2 * E.mu P := by
  have := ex_one (isLaw C T.pos C.size) i.1.2 (mu_nn T) (spread T i.1.1 i.1.2)
    (fun v => univ.filter fun z : Num E => val C i.1.1 i.2 (paOf C v) z.1 = some el) (t := 2)
    (fun v => card_val _ _ _ _)
  refine le_trans (le_of_eq ?_) (this.trans (le_of_eq (by norm_num)))
  unfold Pr
  congr 1
  funext u
  refine if_congr ?_ rfl rfl
  simp [item, pa_paOf]

/-- two items at different nodes -/
theorem Pr_two (T : E.Floor C P r) (i i' : Fin C.size × Fin 4) (lt : i.1.1 < i'.1.1) (el el' : Elem) :
    E.Pr C (fun u => item C u i = some el ∧ item C u i' = some el') ≤ 4 * E.mu P ^ 2 := by
  have := ex_two (isLaw C T.pos C.size) lt i'.1.2 (mu_nn T) (spread T i.1.1 i.1.2) (spread T i'.1.1 i'.1.2)
    (fun v => univ.filter fun z : Num E => val C i.1.1 i.2 (paOf C v) z.1 = some el) (s := 2)
    (fun v => card_val _ _ _ _)
    (fun v => univ.filter fun z : Num E => val C i'.1.1 i'.2 (paOf C v) z.1 = some el') (t := 2)
    (fun v => card_val _ _ _ _)
  refine le_trans (le_of_eq ?_) (this.trans (le_of_eq (by norm_num)))
  unfold Pr
  congr 1
  funext u
  have a : item C u i = val C i.1.1 i.2 (paOf C (upto u i.1.1 i.1.2.le)) (u i.1).1 := by
    unfold item; rw [pa_paOf]
  have b : item C u i' = val C i'.1.1 i'.2 (paOf C (upto u i'.1.1 i'.1.2.le)) (u i'.1).1 := by
    unfold item; rw [pa_paOf]
  simp only [a, b, mem_filter, mem_univ, true_and]
  rw [show (⟨i.1.1, lt.trans i'.1.2⟩ : Fin C.size) = i.1 from rfl,
    show (⟨i'.1.1, i'.1.2⟩ : Fin C.size) = i'.1 from rfl]
  split_ifs <;> simp_all

/-- is item `c` of node `j` an edge to `S`? -/
def isS (C : Piece) (j : ℕ) (c : Fin 4) : Prop := (c = 2 ∧ 0 < (C.tch j).length) ∨ (c = 3 ∧ 1 < (C.tch j).length)

instance (C : Piece) (j : ℕ) (c : Fin 4) : Decidable (isS C j c) := by unfold isS; infer_instance

/-- the pairs where one choice uses both elements -/
def exc (C : Piece) (q : (Fin C.size × Fin 4) × (Fin C.size × Fin 4)) : Prop :=
  q.1.1 = q.2.1 ∧ ((isS C q.1.1 q.1.2 ∧ q.2.2 ≠ 1) ∨ (isS C q.2.1 q.2.2 ∧ q.1.2 ≠ 1))

instance (C : Piece) (q) : Decidable (exc C q) := by unfold exc; infer_instance

theorem sum_tch (T : E.Floor C P r) : ∑ j ∈ range C.size, (C.tch j).length ≤ 2 := by
  by_cases s0 : C.size = 0
  · simp [s0]
  have m0 : 0 ∈ range C.size := mem_range.2 (Nat.pos_of_ne_zero s0)
  by_cases rs : r < C.size
  · obtain ⟨r0, t0, tr⟩ := T.second rs
    have : ∑ j ∈ range C.size, (C.tch j).length = ∑ j ∈ ({0, r} : Finset ℕ), (C.tch j).length := by
      symm
      refine sum_subset (fun j hj => ?_) fun j js nj => ?_
      · rcases mem_insert.1 hj with h | h
        · rw [h]; exact m0
        · rw [mem_singleton.1 h]; exact mem_range.2 rs
      · rw [mem_insert, mem_singleton, not_or] at nj
        rw [T.others j (Nat.pos_of_ne_zero nj.1) (mem_range.1 js) nj.2]; rfl
    rw [this, sum_pair r0.ne]; omega
  · have : ∑ j ∈ range C.size, (C.tch j).length = ∑ j ∈ ({0} : Finset ℕ), (C.tch j).length := by
      symm
      refine sum_subset (by simpa using m0) fun j js nj => ?_
      rw [mem_singleton] at nj
      have := mem_range.1 js
      rw [T.others j (Nat.pos_of_ne_zero nj) this (by omega)]; rfl
    rw [this, sum_singleton]; exact T.top

theorem card_exc (T : E.Floor C P r) : (univ.filter (exc C)).card ≤ 12 := by
  set S := univ.filter fun i : Fin C.size × Fin 4 => isS C i.1 i.2 with hS
  have Sc : S.card ≤ 2 := by
    have : S.card ≤ ∑ j : Fin C.size, (C.tch j).length := by
      have : S ⊆ univ.biUnion fun j : Fin C.size =>
          (univ.filter fun c : Fin 4 => isS C j c).image fun c => (j, c) := by
        intro i hi
        refine mem_biUnion.2 ⟨i.1, mem_univ _, mem_image.2 ⟨i.2, mem_filter.2 ⟨mem_univ _, (mem_filter.1 hi).2⟩, rfl⟩⟩
      refine (card_le_card this).trans (card_biUnion_le.trans (sum_le_sum fun j _ => card_image_le.trans ?_))
      unfold isS
      rcases Nat.lt_or_ge 1 (C.tch j).length with h | h
      · refine le_trans (card_le_card (show (univ.filter fun c : Fin 4 => c = 2 ∧ 0 < (C.tch j).length ∨ c = 3 ∧ 1 < (C.tch j).length)
          ⊆ ({2, 3} : Finset (Fin 4)) from fun c hc => ?_))
          (card_le_two.trans h)
        rcases (mem_filter.1 hc).2 with ⟨q, _⟩ | ⟨q, _⟩ <;> simp [q]
      · rcases Nat.eq_zero_or_pos (C.tch j).length with h0 | h0
        · refine le_trans (le_of_eq (card_eq_zero.2 (filter_eq_empty_iff.2 fun c _ => ?_))) (Nat.zero_le _)
          simp [h0]
        · refine le_trans (card_le_card (show (univ.filter fun c : Fin 4 => c = 2 ∧ 0 < (C.tch j).length ∨ c = 3 ∧ 1 < (C.tch j).length)
            ⊆ ({2} : Finset (Fin 4)) from fun c hc => ?_)) h0
          rcases (mem_filter.1 hc).2 with ⟨q, _⟩ | ⟨_, q⟩
          · simp [q]
          · omega
    refine this.trans (le_trans (le_of_eq ?_) (sum_tch T))
    exact Fin.sum_univ_eq_sum_range (fun j => (C.tch j).length) C.size
  set A := S.biUnion fun i => (({0, 2, 3} : Finset (Fin 4)).image fun c => (i, (i.1, c))) with hA
  set B := S.biUnion fun i => (({0, 2, 3} : Finset (Fin 4)).image fun c => ((i.1, c), i)) with hB
  have sub : univ.filter (exc C) ⊆ A ∪ B := by
    intro q hq
    obtain ⟨⟨j, c⟩, ⟨j', c'⟩⟩ := q
    obtain ⟨_, same, h⟩ := mem_filter.1 hq
    simp only at same h
    subst same
    have mem3 : ∀ c : Fin 4, c ≠ 1 → c ∈ ({0, 2, 3} : Finset (Fin 4)) := by decide
    rcases h with ⟨s, n1⟩ | ⟨s, n1⟩
    · exact mem_union_left _ (mem_biUnion.2 ⟨(j, c), mem_filter.2 ⟨mem_univ _, s⟩,
        mem_image.2 ⟨c', mem3 _ n1, rfl⟩⟩)
    · exact mem_union_right _ (mem_biUnion.2 ⟨(j, c'), mem_filter.2 ⟨mem_univ _, s⟩,
        mem_image.2 ⟨c, mem3 _ n1, rfl⟩⟩)
  have three : ({0, 2, 3} : Finset (Fin 4)).card = 3 := rfl
  have Ac : A.card ≤ 6 := by
    refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 3 fun i _ => card_image_le.trans three.le).trans ?_)
    rw [smul_eq_mul]; omega
  have Bc : B.card ≤ 6 := by
    refine card_biUnion_le.trans ((sum_le_card_nsmul _ _ 3 fun i _ => card_image_le.trans three.le).trans ?_)
    rw [smul_eq_mul]; omega
  have := (card_le_card sub).trans (card_union_le _ _)
  omega

/-- the element `el` is used somewhere in the piece -/
def Uses (C : Piece) (u : Fin C.size → Num E) (el : Elem) : Prop := ∃ i, item C u i = some el

instance (u : Fin C.size → Num E) (el : Elem) : Decidable (Uses C u el) := by unfold Uses; infer_instance

/-- **6.1(a)** -/
theorem used_once (T : E.Floor C P r) (el : Elem) :
    E.Pr C (fun u => Uses C u el) ≤ 8 * C.size * E.mu P := by
  refine (Pr_union T univ (fun i u => item C u i = some el) _ fun u h => ?_).trans ?_
  · obtain ⟨i, h⟩ := h; exact ⟨i, mem_univ _, h⟩
  refine (sum_le_card_nsmul _ _ (2 * E.mu P) fun i _ => Pr_item T i el).trans (le_of_eq ?_)
  rw [card_univ, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin, nsmul_eq_mul]
  push_cast; ring

/-- the chance that two given items use two given elements -/
theorem each_pair (T : E.Floor C P r) (i i' : Fin C.size × Fin 4) (el el' : Elem) (nq : i ≠ i' ∨ el ≠ el') :
    E.Pr C (fun u => item C u i = some el ∧ item C u i' = some el')
      ≤ 4 * E.mu P ^ 2 + if exc C (i, i') then 2 * E.mu P else 0 := by
  have m0 := mu_nn T
  have sq : 0 ≤ 4 * E.mu P ^ 2 := by positivity
  have le4 : E.Pr C (fun u => item C u i = some el ∧ item C u i' = some el') ≤ 4 * E.mu P ^ 2 →
      E.Pr C (fun u => item C u i = some el ∧ item C u i' = some el')
        ≤ 4 * E.mu P ^ 2 + if exc C (i, i') then 2 * E.mu P else 0 := fun h => by
    refine h.trans (le_add_of_nonneg_right ?_)
    split
    exacts [by positivity, le_rfl]
  rcases lt_trichotomy i.1.1 i'.1.1 with lt | eq | gt
  · exact le4 (Pr_two T i i' lt el el')
  swap
  · refine le4 (le_trans (Pr_mono T (B := fun u => item C u i' = some el' ∧ item C u i = some el)
      fun u h => ⟨h.2, h.1⟩) (Pr_two T i' i gt el' el))
  -- the same node
  have same : i.1 = i'.1 := Fin.ext eq
  obtain ⟨j, c⟩ := i
  obtain ⟨j', c'⟩ := i'
  simp only at same
  subst same
  have zero : (∀ u : Fin C.size → Num E, ¬ (item C u (j, c) = some el ∧ item C u (j, c') = some el')) →
      E.Pr C (fun u => item C u (j, c) = some el ∧ item C u (j, c') = some el') ≤ 0 := by
    intro h
    unfold Pr
    simp only [h, if_false]
    rw [ex_zero]
  by_cases cc : c = c'
  · subst cc
    refine le4 ((zero fun u h => (nq.resolve_left fun x => x rfl) ?_).trans sq)
    exact Option.some.inj (h.1.symm.trans h.2)
  -- one of them the parent edge
  have parent : ∀ (c c' : Fin 4) (el el' : Elem), c = 1 → c' ≠ 1 →
      E.Pr C (fun u => item C u (j, c) = some el ∧ item C u (j, c') = some el') ≤ 4 * E.mu P ^ 2 := by
    intro c c' el el' c1 c1'
    subst c1
    by_cases j0 : j.1 = 0
    · have : ∀ u : Fin C.size → Num E, ¬ (item C u (j, 1) = some el ∧ item C u (j, c') = some el') := by
        intro u h
        have := h.1
        simp [item, val, j0] at this
      unfold Pr
      simp only [this, if_false]
      rw [ex_zero]; positivity
    obtain ⟨i, hi⟩ : ∃ i, j.1 = i + 1 := ⟨j.1 - 1, by omega⟩
    have pj : C.par (i+1) < j.1 := hi ▸ C.lt i
    set p : Fin C.size := ⟨C.par (i+1), pj.trans j.2⟩ with hp
    set V := univ.filter fun z : Num E => val C j.1 c' 0 z.1 = some el' with hV
    have Vc : V.card ≤ 2 := card_val _ _ _ _
    refine (Pr_union T V (fun v u => (pa C u j = (u p).1 ∧ val C j.1 1 (u p).1 v.1 = some el) ∧ u j = v) _
      (fun u h => ?_)).trans ?_
    · have pae : pa C u j = (u p).1 := by
        obtain ⟨jv, jlt⟩ := j
        simp only at hi
        subst hi
        rfl
      refine ⟨u j, mem_filter.2 ⟨mem_univ _, ?_⟩, ⟨pae, ?_⟩, rfl⟩
      · rw [val_free j.1 c1' 0 (pa C u j)]; exact h.2
      · rw [← pae]; exact h.1
    have one : ∀ v ∈ V, E.Pr C (fun u => (pa C u j = (u p).1 ∧ val C j.1 1 (u p).1 v.1 = some el) ∧ u j = v)
        ≤ 2 * E.mu P ^ 2 := by
      intro v _
      have := ex_two (isLaw C T.pos C.size) pj j.2 (mu_nn T) (spread T _ (pj.trans j.2)) (spread T j.1 j.2)
        (fun _ => univ.filter fun a : Num E => val C j.1 1 a.1 v.1 = some el) (s := 2)
        (fun _ => by
          rcases el with ⟨t, l⟩
          have : (univ.filter fun a : Num E => val C j.1 1 a.1 v.1 = some (t, l))
              ⊆ univ.filter fun a : Num E => |a.1 - v.1| = l := by
            intro a ha
            have := (mem_filter.1 ha).2
            simp only [val, if_neg j0, Option.some.injEq, Prod.mk.injEq] at this
            exact mem_filter.2 ⟨mem_univ _, by rw [abs_sub_comm]; exact this.2⟩
          exact (card_le_card this).trans (card_abs _ _))
        (fun _ => {v}) (t := 1) (fun _ => (card_singleton v).le)
      refine le_trans (ex_le (isLaw C T.pos _) fun u => ?_) (this.trans (le_of_eq (by norm_num)))
      have u1 : (upto u (C.par (i+1)) (pj.trans j.2).le) = upto u _ (pj.trans j.2).le := rfl
      rw [show (⟨C.par (i+1), pj.trans j.2⟩ : Fin C.size) = p from rfl,
        show (⟨j.1, j.2⟩ : Fin C.size) = j from rfl]
      simp only [mem_filter, mem_univ, true_and, mem_singleton]
      by_cases a : (pa C u j = (u p).1 ∧ val C j.1 1 (u p).1 v.1 = some el) ∧ u j = v
      · rw [if_pos a, if_pos a.1.2, if_pos a.2, mul_one]
      · rw [if_neg a]
        positivity
    refine (sum_le_card_nsmul _ _ _ one).trans ?_
    rw [nsmul_eq_mul]
    have : (V.card : ℝ) ≤ 2 := by exact_mod_cast Vc
    have := mul_le_mul_of_nonneg_right this (show 0 ≤ 2 * E.mu P ^ 2 by positivity)
    linarith
  by_cases c1 : c = 1
  · exact le4 (parent c c' el el' c1 (fun h => cc (c1.trans h.symm)))
  by_cases c1' : c' = 1
  · refine le4 (le_trans (Pr_mono T (B := fun u => item C u (j, c') = some el' ∧ item C u (j, c) = some el)
      fun u h => ⟨h.2, h.1⟩) (parent c' c el' el c1' c1))
  -- neither is the parent edge: one of them is an edge to `S`, or there is nothing
  have exists_item : ∀ (c : Fin 4) (el : Elem) (u : Fin C.size → Num E), c ≠ 1 → c ≠ 0 →
      item C u (j, c) = some el → isS C j.1 c := by
    intro c el u c1 c0 h
    have h23 : ∀ x : Fin 4, x ≠ 1 → x ≠ 0 → x = 2 ∨ x = 3 := by decide
    rcases h23 c c1 c0 with rfl | rfl
    · refine Or.inl ⟨rfl, ?_⟩
      by_contra q
      simp [item, val, List.getElem?_eq_none (Nat.le_of_not_lt q)] at h
    · refine Or.inr ⟨rfl, ?_⟩
      by_contra q
      simp [item, val, List.getElem?_eq_none (Nat.le_of_not_lt q)] at h
  by_cases x : exc C ((j, c), (j, c'))
  · rw [if_pos x]
    have := (Pr_mono T (A := fun u => item C u (j, c) = some el ∧ item C u (j, c') = some el')
      (B := fun u => item C u (j, c) = some el) fun u h => h.1).trans (Pr_item T (j, c) el)
    linarith
  · refine le4 ((zero fun u h => x ⟨rfl, ?_⟩).trans sq)
    by_cases c0 : c = 0
    · refine Or.inr ⟨exists_item c' el' u c1' (fun q => cc (c0.trans q.symm)) h.2, c1⟩
    · exact Or.inl ⟨exists_item c el u c1 c0 h.1, c1'⟩

theorem pair_sum (T : E.Floor C P r) (Q : Finset ((Fin C.size × Fin 4) × (Fin C.size × Fin 4)))
    (el el' : Elem) (nq : ∀ q ∈ Q, q.1 ≠ q.2 ∨ el ≠ el') :
    ∑ q ∈ Q, E.Pr C (fun u => item C u q.1 = some el ∧ item C u q.2 = some el')
      ≤ 64 * (C.size:ℝ) ^ 2 * E.mu P ^ 2 + 24 * E.mu P := by
  have m0 := mu_nn T
  refine (sum_le_sum fun q hq => each_pair T q.1 q.2 el el' (nq q hq)).trans ?_
  rw [sum_add_distrib, sum_const, nsmul_eq_mul]
  have c1 : (Q.card : ℝ) * (4 * E.mu P ^ 2) ≤ 64 * (C.size:ℝ) ^ 2 * E.mu P ^ 2 := by
    have : Q.card ≤ (4 * C.size) ^ 2 := by
      refine (card_le_univ Q).trans (le_of_eq ?_)
      rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin]; ring
    have : (Q.card : ℝ) ≤ (4 * (C.size:ℝ)) ^ 2 := by exact_mod_cast this
    have := mul_le_mul_of_nonneg_right this (show 0 ≤ 4 * E.mu P ^ 2 by positivity)
    linarith
  have c2 : ∑ q ∈ Q, (if exc C (q.1, q.2) then 2 * E.mu P else 0) ≤ 24 * E.mu P := by
    have : ∑ q ∈ Q, (if exc C (q.1, q.2) then 2 * E.mu P else 0)
        ≤ ∑ q, (if exc C q then 2 * E.mu P else 0) :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _) fun q _ _ => by split <;> linarith
    refine this.trans ?_
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    have h1 : ((univ.filter (exc C)).card : ℝ) ≤ 12 := by exact_mod_cast card_exc T
    have := mul_le_mul_of_nonneg_right h1 (show 0 ≤ 2 * E.mu P by positivity)
    linarith
  linarith

/-- **6.1(b)**: two different elements are both used -/
theorem used_twice (T : E.Floor C P r) (el el' : Elem) (ne : el ≠ el') :
    E.Pr C (fun u => Uses C u el ∧ Uses C u el') ≤ 64 * (C.size:ℝ) ^ 2 * E.mu P ^ 2 + 24 * E.mu P := by
  refine (Pr_union T univ (fun (q : (Fin C.size × Fin 4) × (Fin C.size × Fin 4)) u =>
    item C u q.1 = some el ∧ item C u q.2 = some el') _ fun u h => ?_).trans ?_
  · obtain ⟨⟨i, a⟩, ⟨i', b⟩⟩ := h
    exact ⟨(i, i'), mem_univ _, a, b⟩
  exact pair_sum T _ el el' fun _ _ => Or.inr ne

/-! ## 6.1(c): the piece rarely collides -/

/-- `G`: no number and no length is used twice -/
def Good6 (C : Piece) (u : Fin C.size → Num E) : Prop :=
  ∀ i i', item C u i = item C u i' → (item C u i).isSome → i = i'

instance (u : Fin C.size → Num E) : Decidable (Good6 C u) := by unfold Good6; infer_instance

theorem not_on_S (T : E.Floor C P r) (j : ℕ) (js : j < C.size) (g : ℤ) (g0 : E.ιN g = 0) (x : Num E)
    (xg : x.1 = g) : E.law C j x = 0 := by
  have main : ∀ j < C.size, ∀ x : Num E, E.ιN x.1 = 0 → E.law C j x = 0 := by
    intro j
    induction j using Nat.strong_induction_on with
    | _ j ih =>
      intro js x x0
      cases j with
      | zero =>
        have e : E.law C 0 x = E.norm (fun u => E.top (C.tch 0) u.1) x := by
          unfold law
          show ∑ z, E.norm (fun u => E.top (C.tch 0) u.1) z
            * (if (Fin.snoc Fin.elim0 z : Fin 1 → Num E) (Fin.last 0) = x then 1 else 0) = _
          simp only [Fin.snoc_last, mul_ite, mul_one, mul_zero]
          rw [sum_ite_eq' univ x, if_pos (mem_univ _)]
        have Rs : ∑ u : Num E, E.top (C.tch 0) u.1 = E.Rt (C.tch 0) := by
          unfold Rt; exact sum_coe_sort (X E.M) (fun u => E.top (C.tch 0) u)
        have R0 : E.Rt (C.tch 0) ≠ 0 := by have := T.R; intro c; rw [c] at this; norm_num at this
        rw [e]
        unfold Env.norm
        rw [Rs, if_neg R0]
        simp [top, x0]
      | succ i =>
        rw [law_step C T.pos i x]
        refine sum_eq_zero fun a _ => ?_
        by_cases a0 : E.ιN a.1 = 0
        · rw [ih (C.par (i+1)) (C.lt i) (lt_trans (C.lt i) js) a a0, zero_mul]
        have na : a.1 ∉ C.tch (i+1) := fun h => a0 (T.used _ _ h)
        have F := T.F (i+1) js a.1 a.2 na
        have s : ∑ u : Num E, E.child (C.tch (i+1)) a.1 u.1 = E.Ft a.1 (C.tch (i+1)) := by
          unfold Ft
          exact sum_coe_sort (X E.M) (fun u => E.child (C.tch (i+1)) a.1 u)
        have ne : E.Ft a.1 (C.tch (i+1)) ≠ 0 := by intro c; rw [c] at F; norm_num at F
        have : E.norm (fun u => E.child (C.tch (i+1)) a.1 u.1) x = 0 := by
          unfold Env.norm
          rw [s, if_neg ne]
          simp [child, x0]
        rw [this, mul_zero]
  exact main j js x (xg ▸ g0)

theorem collide (T : E.Floor C P r) (nd : (C.tch 0).Nodup) :
    E.Pr C (fun u => ¬ Good6 C u) ≤ 32 * (C.size:ℝ) ^ 2 * E.mu P := by
  have m0 := mu_nn T
  refine (Pr_union T univ (fun (q : (Fin C.size × Fin 4) × (Fin C.size × Fin 4)) u =>
      q.1 ≠ q.2 ∧ item C u q.1 = item C u q.2 ∧ (item C u q.1).isSome) _ fun u h => ?_).trans ?_
  · unfold Good6 at h
    push Not at h
    obtain ⟨i, i', a, b, c⟩ := h
    exact ⟨(i, i'), mem_univ _, c, a, b⟩
  have each : ∀ q ∈ (univ : Finset ((Fin C.size × Fin 4) × (Fin C.size × Fin 4))),
      E.Pr C (fun u => q.1 ≠ q.2 ∧ item C u q.1 = item C u q.2 ∧ (item C u q.1).isSome) ≤ 2 * E.mu P := by
    rintro ⟨i, i'⟩ _
    -- different nodes: the later one is fixed up to two values by the earlier ones
    have diff : ∀ i i' : Fin C.size × Fin 4, i.1.1 < i'.1.1 →
        E.Pr C (fun u => item C u i = item C u i' ∧ (item C u i).isSome) ≤ 2 * E.mu P := by
      intro i i' lt
      set T' : (Fin i'.1.1 → Num E) → Finset (Num E) := fun v => univ.filter fun z =>
        val C i'.1.1 i'.2 (paOf C v) z.1
          = val C i.1.1 i.2 (paOf C (upto v i.1.1 lt.le)) (v ⟨i.1.1, lt⟩).1
        ∧ (val C i.1.1 i.2 (paOf C (upto v i.1.1 lt.le)) (v ⟨i.1.1, lt⟩).1).isSome with hT
      have Tc : ∀ v, (T' v).card ≤ 2 := by
        intro v
        set o := val C i.1.1 i.2 (paOf C (upto v i.1.1 lt.le)) (v ⟨i.1.1, lt⟩).1 with ho
        cases h : o with
        | none =>
          refine le_trans (le_of_eq (card_eq_zero.2 (filter_eq_empty_iff.2 fun z _ => ?_))) (Nat.zero_le _)
          change ¬ (val C i'.1.1 i'.2 (paOf C v) z.1 = o ∧ o.isSome)
          rw [h]; simp
        | some el =>
          refine le_trans (card_le_card fun z hz => ?_) (card_val (C := C) (E := E) i'.1.1 i'.2 (paOf C v) el)
          have h1 : val C i'.1.1 i'.2 (paOf C v) z.1 = o := (mem_filter.1 hz).2.1
          exact mem_filter.2 ⟨mem_univ _, h1.trans h⟩
      have := ex_one (isLaw C T.pos C.size) i'.1.2 m0 (spread T _ i'.1.2) T' Tc
      refine le_trans (ex_le (isLaw C T.pos _) fun u => ?_) (this.trans (le_of_eq (by norm_num)))
      by_cases a : item C u i = item C u i' ∧ (item C u i).isSome
      swap
      · rw [if_neg a]; split <;> norm_num
      rw [if_pos a, if_pos]
      have e1 : item C u i = val C i.1.1 i.2 (paOf C (upto (upto u i'.1.1 i'.1.2.le) i.1.1 lt.le))
          ((upto u i'.1.1 i'.1.2.le) ⟨i.1.1, lt⟩).1 := by
        unfold item; rw [pa_paOf]; rfl
      have e2 : item C u i' = val C i'.1.1 i'.2 (paOf C (upto u i'.1.1 i'.1.2.le)) (u i'.1).1 := by
        unfold item; rw [pa_paOf]
      rw [e1] at a
      rw [e2] at a
      exact mem_filter.2 ⟨mem_univ _, a.1.symm, a.2⟩
    rcases lt_trichotomy i.1.1 i'.1.1 with lt | eq | gt
    · exact (Pr_mono T fun u h => h.2).trans (diff i i' lt)
    swap
    · refine (Pr_mono T (B := fun u => item C u i' = item C u i ∧ (item C u i').isSome) fun u h => ?_).trans
        (diff i' i gt)
      exact ⟨h.2.1.symm, h.2.1 ▸ h.2.2⟩
    have same : i.1 = i'.1 := Fin.ext eq
    obtain ⟨j, c⟩ := i
    obtain ⟨j', c'⟩ := i'
    simp only at same
    subst same
    by_cases cc : c = c'
    · unfold Pr
      subst cc
      simp only [ne_eq, not_true_eq_false, false_and, if_false]
      rw [ex_zero]; positivity
    -- the same node: `|z - a| = |z - g|` or `|z - g| = |z - g'|` fixes `z`
    have key : ∀ (c c' : Fin 4), c ≠ c' → c.1 < c'.1 →
        E.Pr C (fun u => item C u (j, c) = item C u (j, c') ∧ (item C u (j, c)).isSome) ≤ 2 * E.mu P := by
      intro c c' cc lt
      -- the number is never a length
      by_cases c0 : c = 0
      · have : ∀ u : Fin C.size → Num E,
            ¬ (item C u (j, c) = item C u (j, c') ∧ (item C u (j, c)).isSome) := by
          rintro u ⟨h, _⟩
          have c'0 : c' ≠ 0 := fun q => cc (c0.trans q.symm)
          have h123 : ∀ x : Fin 4, x ≠ 0 → x = 1 ∨ x = 2 ∨ x = 3 := by decide
          subst c0
          rcases h123 c' c'0 with rfl | rfl | rfl
          · simp only [item, val] at h
            split at h
            · cases h
            · simp at h
          · simp only [item, val] at h
            cases hg : (C.tch j.1)[0]? <;> simp [hg] at h
          · simp only [item, val] at h
            cases hg : (C.tch j.1)[1]? <;> simp [hg] at h
        unfold Pr
        simp only [this, if_false]
        rw [ex_zero]; positivity
      have c'S : c' = 2 ∨ c' = 3 := by
        have : c.1 ≠ 0 := fun q => c0 (Fin.ext q)
        have := c'.2
        have : c'.1 = 2 ∨ c'.1 = 3 := by omega
        exact this.imp (fun q => Fin.ext q) (fun q => Fin.ext q)
      set idx : ℕ := c'.1 - 2 with hidx
      have val' : ∀ a z : ℤ, val C j.1 c' a z = (C.tch j.1)[idx]?.map fun g => (true, |z - g|) := by
        intro a z
        rcases c'S with rfl | rfl <;> rfl
      cases hg : (C.tch j.1)[idx]? with
      | none =>
        have : ∀ u : Fin C.size → Num E,
            ¬ (item C u (j, c) = item C u (j, c') ∧ (item C u (j, c)).isSome) := by
          rintro u ⟨h, s⟩
          rw [h] at s
          unfold item at s
          rw [val', hg] at s
          cases s
        unfold Pr
        simp only [this, if_false]
        rw [ex_zero]; positivity
      | some g =>
        have gmem : g ∈ C.tch j.1 := List.mem_of_getElem? hg
        have g0 := T.used _ g gmem
        -- the other side: `|z - d|`
        have cl : c = 1 ∨ c = 2 := by
          have : c.1 ≠ 0 := fun q => c0 (Fin.ext q)
          have := c'.2
          have : c.1 = 1 ∨ c.1 = 2 := by omega
          exact this.imp (fun q => Fin.ext q) (fun q => Fin.ext q)
        have unique : ∀ d : ℤ, d ≠ g → (univ.filter fun z : Num E => |z.1 - d| = |z.1 - g|).card ≤ 1 := by
          intro d dg
          refine card_le_one.2 fun a ha b hb => Subtype.ext ?_
          have h1 := (mem_filter.1 ha).2
          have h2 := (mem_filter.1 hb).2
          rcases abs_eq_abs.1 h1 with h1 | h1 <;> rcases abs_eq_abs.1 h2 with h2 | h2 <;> omega
        rcases cl with rfl | rfl
        · -- the edge to the parent and an edge to `S`
          by_cases j0 : j.1 = 0
          · have : ∀ u : Fin C.size → Num E,
                ¬ (item C u (j, 1) = item C u (j, c') ∧ (item C u (j, 1)).isSome) := by
              rintro u ⟨_, s⟩
              simp [item, val, j0] at s
            unfold Pr
            simp only [this, if_false]
            rw [ex_zero]; positivity
          obtain ⟨i, hi⟩ : ∃ i, j.1 = i + 1 := ⟨j.1 - 1, by omega⟩
          have pj : C.par (i+1) < j.1 := hi ▸ C.lt i
          set p : Fin C.size := ⟨C.par (i+1), pj.trans j.2⟩ with hp
          have pae : ∀ u : Fin C.size → Num E, pa C u j = (u p).1 := by
            intro u
            obtain ⟨jv, jlt⟩ := j
            simp only at hi
            subst hi
            rfl
          set T' : (Fin j.1 → Num E) → Finset (Num E) := fun v =>
            if paOf C v = g then ∅ else univ.filter fun z => |z.1 - paOf C v| = |z.1 - g| with hT
          have Tc : ∀ v, (T' v).card ≤ 1 := by
            intro v
            simp only [hT]
            split
            · simp
            · next h => exact unique _ h
          have one := ex_one (isLaw C T.pos C.size) j.2 m0 (spread T _ j.2) T' Tc
          have zero : E.Pr C (fun u => (u p).1 = g) = 0 := by
            have gX : ∀ u : Fin C.size → Num E, (u p).1 = g → g ∈ X E.M := fun u h => h ▸ (u p).2
            by_cases gm : g ∈ X E.M
            swap
            · unfold Pr
              have : ∀ u : Fin C.size → Num E, ¬ (u p).1 = g := fun u h => gm (gX u h)
              rw [show (fun u : Fin C.size → Num E => if (u p).1 = g then (1:ℝ) else 0) = fun _ => 0 from
                  funext fun u => if_neg (this u)]
              exact ex_zero _
            have h0 := not_on_S T p.1 p.2 g g0 ⟨g, gm⟩ rfl
            unfold law at h0
            refine Eq.trans ?_ h0
            unfold Pr
            refine Eq.trans ?_ (ex_upto (show p.1 + 1 ≤ C.size from p.2) (isLaw C T.pos _)
              (fun v : Fin (p.1+1) → Num E => if v (Fin.last _) = ⟨g, gm⟩ then (1:ℝ) else 0))
            congr 1
            funext u
            exact if_congr (by
              constructor
              · intro h; exact Subtype.ext h
              · intro h; exact congrArg Subtype.val h) rfl rfl
          have split : E.Pr C (fun u => item C u (j, 1) = item C u (j, c') ∧ (item C u (j, 1)).isSome)
              ≤ E.Pr C (fun u => u j ∈ T' (upto u j.1 j.2.le)) + E.Pr C (fun u => (u p).1 = g) := by
            unfold Pr
            rw [← ex_add]
            refine ex_le (isLaw C T.pos _) fun u => ?_
            have n1 : (0:ℝ) ≤ if u j ∈ T' (upto u j.1 j.2.le) then 1 else 0 := by split <;> norm_num
            have n2 : (0:ℝ) ≤ if (u p).1 = g then 1 else 0 := by split <;> norm_num
            by_cases a : item C u (j, 1) = item C u (j, c') ∧ (item C u (j, 1)).isSome
            swap
            · rw [if_neg a]; linarith
            rw [if_pos a]
            by_cases pg : (u p).1 = g
            · rw [if_pos pg]; linarith
            have pe : paOf C (upto u j.1 j.2.le) = (u p).1 := by rw [← pa_paOf]; exact pae u
            have : u j ∈ T' (upto u j.1 j.2.le) := by
              simp only [hT, pe, if_neg pg, mem_filter, mem_univ, true_and]
              have h := a.1
              unfold item at h
              rw [val', hg, pae] at h
              simpa [val, j0] using h
            rw [if_pos this]; linarith
          rw [zero, add_zero] at split
          refine split.trans (one.trans ?_)
          push_cast
          linarith
        · -- two edges to `S`
          have idx1 : idx = 1 := by
            rcases c'S with rfl | rfl
            · exact absurd rfl cc
            · rfl
          rw [idx1] at hg
          have len2 : 1 < (C.tch j.1).length := by
            by_contra q
            rw [List.getElem?_eq_none (Nat.le_of_not_lt q)] at hg
            cases hg
          have j0 : j.1 = 0 := by
            by_contra q
            have : (C.tch j.1).length ≤ 1 := by
              by_cases c : j.1 = r
              · rw [c]; exact (T.second (c ▸ j.2)).2.2
              · rw [T.others _ (Nat.pos_of_ne_zero q) j.2 c]; simp
            omega
          obtain ⟨d, d0⟩ : ∃ d, (C.tch j.1)[0]? = some d :=
            ⟨_, List.getElem?_eq_getElem (by omega)⟩
          have dg : d ≠ g := by
            rw [j0] at d0 hg len2
            intro q
            rw [List.getElem?_eq_getElem (by omega), Option.some.injEq] at d0 hg
            have := (List.Nodup.getElem_inj_iff nd).1 (d0.trans (q.trans hg.symm))
            omega
          have one := ex_one (isLaw C T.pos C.size) j.2 m0 (spread T _ j.2)
            (fun _ => univ.filter fun z : Num E => |z.1 - d| = |z.1 - g|) (fun _ => unique d dg)
          refine le_trans (ex_le (isLaw C T.pos _) fun u => ?_) (one.trans (by push_cast; linarith))
          by_cases a : item C u (j, 2) = item C u (j, c') ∧ (item C u (j, 2)).isSome
          swap
          · rw [if_neg a]; split <;> norm_num
          rw [if_pos a, if_pos]
          refine mem_filter.2 ⟨mem_univ _, ?_⟩
          have h := a.1
          unfold item at h
          rw [val', idx1, hg] at h
          simpa [val, d0] using h
    rcases lt_or_gt_of_ne (show c.1 ≠ c'.1 from fun q => cc (Fin.ext q)) with lt | gt
    · exact (Pr_mono T fun u h => h.2).trans (key c c' cc lt)
    · refine (Pr_mono T (B := fun u => item C u (j, c') = item C u (j, c) ∧ (item C u (j, c')).isSome)
        fun u h => ?_).trans (key c' c (Ne.symm cc) gt)
      exact ⟨h.2.1.symm, h.2.1 ▸ h.2.2⟩
  refine (sum_le_card_nsmul _ _ _ each).trans (le_of_eq ?_)
  rw [card_univ, Fintype.card_prod, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin, nsmul_eq_mul]
  push_cast; ring

end Env

end TwoStars
