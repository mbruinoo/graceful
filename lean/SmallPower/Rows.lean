import Mathlib
import SmallPower.Induct

/-!
# The rows of the choice at any time: (5) and (5'), lane by lane
-/

open Finset

namespace SmallPower.Plan

variable {W : Type} [Fintype W] [DecidableEq W] {X : Data W} {P : Par} {D : ℕ} {Q : ℝ} {r : ℕ} {h : ℕ → ℕ}

/-- the drafted time of a set, in the clock of `base` -/
noncomputable def dtime (X : Data W) (P : Par) (base : St W) (i : ℕ) (ch : W → Opt) (w : W) : ℝ :=
  pos X base (i - 1) P.N w (ch w).2.1 (ch w).2.2

/-- the sets of one lane: family `i`, parents in family `j`, with the orientation of the parent or not -/
def lane (X : Data W) (base : St W) (i j : ℕ) (σ sm : Bool) : Finset W :=
  (X.F i).filter fun w => X.cls w = j ∧ (σ == psig X base w) = sm

theorem ov_clamp (S : St W) (i j a : ℕ) (t : ℝ) (l0 : 0 ≤ Len S i j a) :
    ov S i j a t = max 0 (min (t - Start S i j a) (Len S i j a)) := by
  unfold ov
  rw [start_succ]
  set x := Start S i j a
  set l := Len S i j a
  rcases le_total t x with c1 | c1
  · rw [min_eq_left c1, min_eq_left (c1.trans (by linarith)), sub_self,
      max_eq_left ((min_le_left _ _).trans (by linarith))]
  · rcases le_total t (x + l) with c2 | c2
    · rw [min_eq_left c2, min_eq_right c1, min_eq_left (by linarith : t - x ≤ l),
        max_eq_right (by linarith)]
    · rw [min_eq_right c2, min_eq_right c1, min_eq_right (by linarith : l ≤ t - x),
        max_eq_right l0]
      ring

theorem kid_le_betaP {st : St W} {i : ℕ} (K : ParOK X P st i) {w : W} (hw : w ∈ X.F i) (σ : Bool) (a : ℕ) :
    kid X st w σ a ≤ betaP X st w a := by
  have b0 := betaP_nonneg K hw a
  unfold kid
  cases e : X.p w with
  | none =>
    rw [betaP_none st e]
    dsimp only
    split <;> norm_num
  | some v =>
    rw [betaP_some st e] at b0 ⊢
    dsimp only
    split_ifs <;> linarith

set_option maxHeartbeats 1000000 in
/-- **The rows at any time.** `φ` is one of the counted quantities, scaled to at most one. -/
theorem row_at (H : Hyp X P D Q r h) {i : ℕ} (i1 : 1 ≤ i) (im : i ≤ X.m) (base S : St W) (K : ParOK X P base i)
    (ch : W → Opt) (G : Good X base P.S P.L P.N P.A i ch)
    (lev : Levels S.J S.up i) (c0 : ∀ b < S.J i, 0 < S.c b) (AN : ∀ j < i, S.J j = base.J j)
    (start : ∀ j < i, ∀ a, Start S i j a = Start base (i - 1) j a ∧ Len S i j a = Len base (i - 1) j a)
    (c : Coord (X.d i)) (σ sm : Bool) (j : ℕ) (hj : j < i) (t : ℝ) :
    |(∑ w ∈ (lane X base i j σ sm).filter (fun w => (ch w).1 = σ ∧ dtime X P base i ch w < t),
          chi X P.S P.L (X.d i) w c)
        - ∑ w ∈ lane X base i j σ sm, chi X P.S P.L (X.d i) w c *
            ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a)|
      ≤ chooseErr P.N P.A (X.d i) + 1 := by
  obtain ⟨Ga, Gq, Gk, Gr⟩ := G
  set φ : W → ℝ := fun w => chi X P.S P.L (X.d i) w c with hφ
  set Z := lane X base i j σ sm with hZ
  have ZF : ∀ w ∈ Z, w ∈ X.F i ∧ X.cls w = j ∧ (σ == psig X base w) = sm := fun w hw =>
    ⟨(mem_filter.1 hw).1, (mem_filter.1 hw).2⟩
  have N0 := H.N0
  have Nr : (0:ℝ) < P.N := by exact_mod_cast N0
  have c0' : ∀ b < S.J i, 0 ≤ S.c b := fun b hb => (c0 b hb).le
  have len0 : ∀ a < S.J j, 0 < Len S i j a := by
    intro a ha
    obtain ⟨b, hb, e⟩ := lev.anc_surj i le_rfl j hj.le a ha
    exact sum_pos (fun x hx => c0 x (mem_range.1 (mem_filter.1 hx).1)) ⟨b, mem_filter.2 ⟨mem_range.2 hb, e⟩⟩
  set mid : ℕ → ℝ := fun n => Start S i j (n / P.N) + ((n % P.N : ℕ) + 1 / 2) / P.N * Len S i j (n / P.N)
    with hmid
  have ss : ∀ a, Start S i j (a + 1) = Start S i j a + Len S i j a := fun a => start_succ S i j a
  have half : ∀ q < P.N, (0:ℝ) < ((q:ℕ) + 1 / 2) / P.N ∧ ((q:ℕ) + 1 / 2 : ℝ) / P.N < 1 := by
    intro q hq
    have : (q:ℝ) + 1 ≤ P.N := by exact_mod_cast hq
    have q0 : (0:ℝ) ≤ q := Nat.cast_nonneg _
    exact ⟨div_pos (by linarith) Nr, by rw [div_lt_one Nr]; linarith⟩
  have midmono : ∀ n n', n < n' → n' < S.J j * P.N → mid n < mid n' := by
    intro n n' lt lt'
    have d' : n' / P.N < S.J j := Nat.div_lt_of_lt_mul (by rwa [mul_comm] at lt')
    have dle : n / P.N ≤ n' / P.N := Nat.div_le_div_right lt.le
    have d : n / P.N < S.J j := lt_of_le_of_lt dle d'
    have h1 := half _ (Nat.mod_lt n N0)
    have h2 := half _ (Nat.mod_lt n' N0)
    have l1 := len0 _ d
    have l2 := len0 _ d'
    simp only [hmid]
    rcases lt_or_eq_of_le dle with q | q
    · have up : Start S i j (n / P.N + 1) ≤ Start S i j (n' / P.N) := start_mono S c0' j (by omega)
      rw [ss] at up
      have u1 := mul_lt_mul_of_pos_right h1.2 l1
      have u2 := mul_pos h2.1 l2
      linarith
    · rw [← q]
      have : n % P.N < n' % P.N := by
        have e1 := Nat.div_add_mod n P.N
        have e2 := Nat.div_add_mod n' P.N
        rw [← q] at e2
        omega
      have : ((n % P.N : ℕ) : ℝ) < ((n' % P.N : ℕ) : ℝ) := by exact_mod_cast this
      have := mul_lt_mul_of_pos_right (div_lt_div_of_pos_right (show ((n % P.N : ℕ) : ℝ) + 1 / 2
        < ((n' % P.N : ℕ) : ℝ) + 1 / 2 by linarith) Nr) l1
      linarith
  set T : ℕ := ((range (S.J j * P.N)).filter fun n => mid n < t).card with hT
  have TN : T ≤ S.J j * P.N := (card_filter_le _ _).trans_eq (card_range _)
  have rng : range T = (range (S.J j * P.N)).filter (fun n => mid n < t) := by
    refine (downclosed_eq_range fun x y xy hy => ?_).symm
    obtain ⟨y1, y2⟩ := mem_filter.1 hy
    have y1' := mem_range.1 y1
    refine mem_filter.2 ⟨mem_range.2 (by omega), ?_⟩
    rcases lt_or_eq_of_le xy with q | q
    · exact (midmono x y q y1').trans y2
    · rw [q]; exact y2
  have below : ∀ n < S.J j * P.N, (n < T ↔ mid n < t) := by
    intro n hn
    rw [← mem_range, rng, mem_filter, mem_range]
    exact ⟨fun x => x.2, fun x => ⟨hn, x⟩⟩
  have Jcls : ∀ w ∈ Z, S.J j = base.J (X.cls w) := fun w hw => by rw [(ZF w hw).2.1]; exact AN j hj
  -- drafted before the time means: in a cell before `T`
  have dr : ∀ w ∈ Z, (dtime X P base i ch w < t ↔ cellNo P.N (ch w) < T) := by
    intro w hw
    obtain ⟨wF, wc, _⟩ := ZF w hw
    have oa : (ch w).2.1 < S.J j := by rw [Jcls w hw]; exact kid_lt K wF _ _ (Gk w wF)
    have oq := Gq w wF
    unfold dtime cellNo
    set a := (ch w).2.1
    set q := (ch w).2.2
    have nlt : a * P.N + q < S.J j * P.N := by
      calc a * P.N + q < (a + 1) * P.N := by rw [add_mul, one_mul]; omega
        _ ≤ S.J j * P.N := Nat.mul_le_mul_right _ oa
    have dq : (a * P.N + q) / P.N = a := by
      rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt oq, zero_add]
    have mq : (a * P.N + q) % P.N = q := by rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt oq]
    have pm : pos X base (i - 1) P.N w a q = mid (a * P.N + q) := by
      simp only [pos, hmid, dq, mq, wc]
      obtain ⟨s1, s2⟩ := start j hj a
      rw [s1, s2]
    rw [pm]
    exact (below _ nlt).symm
  -- the drafted sum is one row
  set r : Row i (X.d i) := (⟨j, hj⟩, σ, sm, c) with hr
  have rv : ∀ w ∈ X.F i, ∀ o : Opt, rowVal X base P.S P.L i w o r = if w ∈ Z ∧ o.1 = σ then φ w else 0 := by
    intro w wF o
    unfold rowVal
    refine if_congr ?_ rfl rfl
    constructor
    · rintro ⟨a, b, cc⟩
      change X.cls w = j at a
      change o.1 = σ at b
      change (o.1 == psig X base w) = sm at cc
      exact ⟨mem_filter.2 ⟨wF, a, by rw [← b]; exact cc⟩, b⟩
    · rintro ⟨a, b⟩
      obtain ⟨_, x, y⟩ := ZF w a
      refine ⟨x, b, ?_⟩
      change (o.1 == psig X base w) = sm
      rw [b]; exact y
  have row := Gr r T
  have actual : (∑ w ∈ X.F i, if cellNo P.N (ch w) < T then rowVal X base P.S P.L i w (ch w) r else 0)
      = ∑ w ∈ Z.filter (fun w => (ch w).1 = σ ∧ dtime X P base i ch w < t), φ w := by
    have : ∀ w ∈ X.F i, (if cellNo P.N (ch w) < T then rowVal X base P.S P.L i w (ch w) r else 0)
        = if w ∈ Z then (if (ch w).1 = σ ∧ dtime X P base i ch w < t then φ w else 0) else 0 := by
      intro w wF
      rw [rv w wF]
      by_cases z : w ∈ Z
      · rw [if_pos z]
        by_cases c3 : (ch w).1 = σ
        · by_cases c2 : cellNo P.N (ch w) < T
          · rw [if_pos c2, if_pos ⟨z, c3⟩, if_pos ⟨c3, (dr w z).2 c2⟩]
          · rw [if_neg c2, if_neg (fun x => c2 ((dr w z).1 x.2))]
        · rw [if_neg (show ¬ (w ∈ Z ∧ (ch w).1 = σ) from fun x => c3 x.2),
            if_neg (show ¬ ((ch w).1 = σ ∧ dtime X P base i ch w < t) from fun x => c3 x.1), ite_self]
      · rw [if_neg z, if_neg (show ¬ (w ∈ Z ∧ (ch w).1 = σ) from fun x => z x.1), ite_self]
    rw [sum_congr rfl this, sum_ite_mem, inter_eq_right.2 (show Z ⊆ X.F i from filter_subset _ _), sum_filter]
  -- what is expected of it is a sum over cells
  set G' : ℕ → ℝ := fun a => ∑ w ∈ Z, φ w * kid X base w σ a with hG
  have expected : (∑ w ∈ X.F i, ∑ o : Opts P.A P.N,
        (if cellNo P.N o.val < T then rowVal X base P.S P.L i w o.val r else 0) * (kid X base w o.1 o.2.1 / P.N))
      = ∑ n ∈ range T, G' (n / P.N) / P.N := by
    have : ∀ w ∈ X.F i, (∑ o : Opts P.A P.N,
          (if cellNo P.N o.val < T then rowVal X base P.S P.L i w o.val r else 0) * (kid X base w o.1 o.2.1 / P.N))
        = if w ∈ Z then ∑ o : Opts P.A P.N, (if o.1 = σ then
            (if cellNo P.N o.val < T then φ w * (kid X base w σ o.2.1 / P.N) else 0) else 0) else 0 := by
      intro w wF
      by_cases z : w ∈ Z
      · rw [if_pos z]
        refine sum_congr rfl fun o _ => ?_
        rw [rv w wF]
        have ov1 : o.val.1 = o.1 := rfl
        rw [ov1]
        by_cases c3 : o.1 = σ
        · by_cases c2 : cellNo P.N o.val < T
          · rw [if_pos c2, if_pos ⟨z, c3⟩, if_pos c3, if_pos c2, c3]
          · rw [if_neg c2, if_pos c3, if_neg c2, zero_mul]
        · rw [if_neg (show ¬ (w ∈ Z ∧ o.1 = σ) from fun x => c3 x.2), if_neg c3, ite_self, zero_mul]
      · rw [if_neg z]
        refine sum_eq_zero fun o _ => ?_
        rw [rv w wF, if_neg (show ¬ (w ∈ Z ∧ o.val.1 = σ) from fun x => z x.1), ite_self, zero_mul]
    rw [sum_congr rfl this, sum_ite_mem, inter_eq_right.2 (show Z ⊆ X.F i from filter_subset _ _), sum_comm]
    have e2 : ∀ o : Opts P.A P.N, (∑ w ∈ Z, if o.1 = σ then
          (if cellNo P.N o.val < T then φ w * (kid X base w σ o.2.1 / P.N) else 0) else 0)
        = if o.1 = σ then (if cellNo P.N o.val < T then G' o.2.1 / P.N else 0) else 0 := by
      intro o
      rw [sum_ite_irrel, sum_const_zero, sum_ite_irrel, sum_const_zero]
      simp only [hG, sum_div, mul_div_assoc]
    rw [sum_congr rfl fun o _ => e2 o, Fintype.sum_prod_type]
    simp only [sum_ite_irrel, sum_const_zero]
    rw [sum_ite_eq' univ σ, if_pos (mem_univ _)]
    have TA : T ≤ P.A * P.N := by
      refine TN.trans (Nat.mul_le_mul_right _ ?_)
      rw [AN j hj]
      exact K.JA j hj
    rw [← sum_filter]
    refine sum_bij' (fun (o : Fin P.A × Fin P.N) _ => o.1.val * P.N + o.2.val)
      (fun n hn => (⟨n / P.N, Nat.div_lt_of_lt_mul (by
        have := mem_range.1 hn; rw [mul_comm]; omega)⟩, ⟨n % P.N, Nat.mod_lt _ N0⟩)) ?_ ?_ ?_ ?_ ?_
    · intro o ho
      exact mem_range.2 (mem_filter.1 ho).2
    · intro n hn
      refine mem_filter.2 ⟨mem_univ _, ?_⟩
      change n / P.N * P.N + n % P.N < T
      rw [Nat.div_add_mod']
      exact mem_range.1 hn
    · intro o _
      have q := o.2.2
      refine Prod.ext (Fin.ext ?_) (Fin.ext ?_)
      · change (o.1.val * P.N + o.2.val) / P.N = o.1.val
        rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt q, zero_add]
      · change (o.1.val * P.N + o.2.val) % P.N = o.2.val
        rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt q]
    · intro n _
      exact Nat.div_add_mod' n P.N
    · intro o _
      have q := o.2.2
      have : (o.1.val * P.N + o.2.val) / P.N = o.1.val := by
        rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt q, zero_add]
      rw [this]
  rw [actual, expected] at row
  -- the cells against the exact times
  have cell : |(∑ n ∈ range T, G' (n / P.N) / P.N)
        - ∑ w ∈ Z, φ w * ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a)| ≤ 1 := by
    set cnt' : ℕ → ℕ := fun a => ((range P.N).filter fun q => mid (a * P.N + q) < t).card with hcnt
    have swap : ∑ w ∈ Z, φ w * ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a)
        = ∑ a ∈ range (S.J j), G' a * (ov S i j a t / Len S i j a) := by
      simp only [hG, sum_mul]
      rw [sum_comm]
      refine sum_congr rfl fun w _ => ?_
      rw [mul_sum]
      exact sum_congr rfl fun a _ => by ring
    have regroup : ∑ n ∈ range T, G' (n / P.N) / P.N = ∑ a ∈ range (S.J j), G' a * (cnt' a / P.N) := by
      have blocks : ∀ (g : ℕ → ℝ) (M : ℕ), ∑ n ∈ range (M * P.N), g n
          = ∑ a ∈ range M, ∑ q ∈ range P.N, g (a * P.N + q) := by
        intro g M
        induction M with
        | zero => simp
        | succ M ih => rw [add_mul, one_mul, sum_range_add, ih, sum_range_succ]
      rw [rng, sum_filter, blocks]
      refine sum_congr rfl fun a _ => ?_
      have : ∀ q ∈ range P.N, (if mid (a * P.N + q) < t then G' ((a * P.N + q) / P.N) / P.N else 0)
          = if mid (a * P.N + q) < t then G' a / P.N else 0 := by
        intro q hq
        have : (a * P.N + q) / P.N = a := by
          rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt (mem_range.1 hq), zero_add]
        rw [this]
      rw [sum_congr rfl this, ← sum_filter, sum_const, nsmul_eq_mul]
      simp only [hcnt]
      ring
    have near : ∀ a < S.J j, |(cnt' a : ℝ) / P.N - ov S i j a t / Len S i j a| ≤ 1 / P.N := by
      intro a ha
      have l0 := len0 a ha
      set y := P.N * (t - Start S i j a) / Len S i j a with hy
      have e1 : (range P.N).filter (fun q => mid (a * P.N + q) < t)
          = (range P.N).filter (fun q : ℕ => (q:ℝ) + 1 / 2 < y) := by
        refine filter_congr fun q hq => ?_
        have hq' := mem_range.1 hq
        have d : (a * P.N + q) / P.N = a := by
          rw [add_comm, Nat.add_mul_div_right _ _ N0, Nat.div_eq_of_lt hq', zero_add]
        have m : (a * P.N + q) % P.N = q := by rw [add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hq']
        simp only [hmid, d, m]
        rw [hy, lt_div_iff₀ l0, ← lt_sub_iff_add_lt', div_mul_eq_mul_div, div_lt_iff₀ Nr, mul_comm (t - _)]
      have e2 : ov S i j a t / Len S i j a = max 0 (min y P.N) / P.N := by
        have ovc := ov_clamp S i j a t l0.le
        have k : 0 < (P.N:ℝ) / Len S i j a := div_pos Nr l0
        have ey : y = (P.N / Len S i j a) * (t - Start S i j a) := by rw [hy]; ring
        have eN : (P.N:ℝ) = (P.N / Len S i j a) * Len S i j a := by field_simp
        have : max 0 (min y P.N) = (P.N / Len S i j a) * ov S i j a t := by
          rw [ovc, mul_max_of_nonneg _ _ k.le, mul_zero, mul_min_of_nonneg _ _ k.le, ← ey, ← eN]
        rw [this]
        field_simp
      simp only [hcnt]
      rw [e1, e2, ← sub_div, abs_div, abs_of_pos Nr]
      exact div_le_div_of_nonneg_right (count_mid _ _) Nr.le
    rw [swap, regroup, ← sum_sub_distrib]
    have bound : ∀ a ∈ range (S.J j), |G' a * ((cnt' a : ℝ) / P.N) - G' a * (ov S i j a t / Len S i j a)|
        ≤ (∑ w ∈ Z, betaP X base w a) / P.N := by
      intro a ha
      rw [← mul_sub, abs_mul, ← mul_one_div (∑ w ∈ Z, betaP X base w a)]
      refine mul_le_mul ?_ (near a (mem_range.1 ha)) (abs_nonneg _)
        (sum_nonneg fun w hw => betaP_nonneg K (ZF w hw).1 a)
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun w hw => ?_)
      have wF := (ZF w hw).1
      rw [abs_mul, abs_of_nonneg (kid_nonneg K wF σ a)]
      refine (mul_le_mul (chi_le H i1 im wF c) (kid_le_betaP K wF σ a) (kid_nonneg K wF σ a)
        zero_le_one).trans_eq (one_mul _)
    refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum bound).trans ?_)
    rw [← sum_div, div_le_one Nr, sum_comm]
    have : ∀ w ∈ Z, ∑ a ∈ range (S.J j), betaP X base w a = 1 := by
      intro w hw
      obtain ⟨wF, wc, _⟩ := ZF w hw
      exact sum_betaP K wF _ (Jcls w hw).ge
    rw [sum_congr rfl this, sum_const, nsmul_eq_mul, mul_one]
    refine le_trans ?_ H.NL
    have c1 : (Z.card : ℝ) ≤ Fintype.card W := by exact_mod_cast card_le_univ _
    exact c1.trans (le_mul_of_one_le_right (Nat.cast_nonneg _) H.L1)
  have := abs_sub_le (∑ w ∈ Z.filter (fun w => (ch w).1 = σ ∧ dtime X P base i ch w < t), φ w)
    (∑ n ∈ range T, G' (n / P.N) / P.N)
    (∑ w ∈ Z, φ w * ∑ a ∈ range (S.J j), kid X base w σ a * (ov S i j a t / Len S i j a))
  linarith

end SmallPower.Plan
