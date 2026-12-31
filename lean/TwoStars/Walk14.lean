import TwoStars.Walk13

/-!
# One tree: the good placement
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

theorem Tset_card (M N d0 : ℤ) : (min (M - d0) N - 1) / 2 ≤ (Tset M N d0).card := by
  set L := min (M - d0) N with hL
  set K := ((L - 1) / 2).toNat with hK
  have sub : (range K).image (fun k : ℕ => 2 * (k:ℤ) + 2 - d0 % 2) ⊆ Tset M N d0 := by
    intro t ht
    obtain ⟨k, hk, rfl⟩ := mem_image.1 ht
    have := mem_range.1 hk
    unfold Tset
    rw [mem_filter, mem_Ico, ← hL]
    omega
  have c := card_le_card sub
  rw [card_image_of_injective _ (fun a b h => by simpa using h), card_range] at c
  omega

/-- the unique neighbour of a leaf -/
noncomputable def pnb (G : SimpleGraph V) [DecidableRel G.Adj] (w : V) : V := by
  classical
  exact if h : ∃ x, G.Adj w x then h.choose else w

theorem pnb_leaf {w a : V} (d : G.degree w = 1) (ad : G.Adj w a) : pnb G w = a := by
  have h : ∃ x, G.Adj w x := ⟨a, ad⟩
  unfold pnb
  rw [dif_pos h]
  exact deg_one_only G d h.choose_spec ad

namespace Ctx

include X

variable {ω : X.B.Ω} {f : V → ℤ} (D : X.Done ω f)

/-- `1 - ξ` is at least `ε` -/
theorem one_xi : eps c X.nV ≤ 1 - X.B.ξ := by
  have n'0 := X.n'0
  have n0 : (0:ℝ) < X.nV := X.large.n0
  have X0 := X.large.X0
  have X1 := X.large.X1
  have e := X.large.eps_eq
  have e0 : 0 < eps c X.nV := by rw [e]; exact inv_pos.2 X0
  have e1 : eps c X.nV ≤ 1/1000 := by
    rw [e, one_div]
    exact inv_anti₀ (by norm_num) (le_trans (by norm_num) X.large.X_le)
  have lo := (X.large.nP_bounds X.D.F.even X.D.F.lo X.D.F.hi).1
  have hi := X.reg.1.n'hi
  change (X.nV:ℝ) - 4 * (X.nV / Xp c X.nV ^ 2) ≤ X.n' at lo
  have m := X.m_le
  have en : X.nV / Xp c X.nV = eps c X.nV * X.nV := by rw [e]; ring
  have en2 : X.nV / Xp c X.nV ^ 2 = eps c X.nV ^ 2 * X.nV := by rw [e, inv_pow]; ring
  rw [en] at m
  rw [en2] at lo
  change _ ≤ 1 - ((X.m:ℝ) + eps c X.nV ^ 12 * X.nV) / X.n'
  rw [le_sub_iff_add_le, add_comm, ← le_sub_iff_add_le, div_le_iff₀ n'0]
  set ε := eps c X.nV
  have p12 : ε ^ 12 ≤ ε / 2 := by
    have : ε ^ 11 ≤ (1/1000) ^ 11 := pow_le_pow_left₀ e0.le e1 11
    have : ε ^ 11 ≤ 1/2 := this.trans (by norm_num)
    have := mul_le_mul_of_nonneg_left this e0.le
    rw [← pow_succ'] at this
    linarith
  have h1 := mul_le_mul_of_nonneg_right p12 n0.le
  have h2 : ε * X.n' ≤ ε * X.nV := mul_le_mul_of_nonneg_left hi e0.le
  have h3 : ε ^ 2 * X.nV ≤ (1/1000) * (ε * X.nV) := by
    rw [sq, mul_assoc]
    exact mul_le_mul_of_nonneg_right e1 (mul_nonneg e0.le n0.le)
  have h4 : 0 ≤ ε * X.nV := mul_nonneg e0.le n0.le
  nlinarith

/-- the cherry numbers -/
theorem cher_eq : D.sf.cher = X.D.Cn.image (X.f0 D) := by
  rw [D.cher]
  ext x
  rw [mem_biUnion, mem_image]
  constructor
  · rintro ⟨i, hi, h⟩
    have il := mem_range.1 hi
    obtain ⟨j, hj, rfl⟩ := mem_image.1 h
    exact ⟨_, (X.mem_Kc f il j).1 hj, X.f0_piece D i il j⟩
  · rintro ⟨a, ac, rfl⟩
    obtain ⟨i, hi⟩ := X.cherry_piece ac
    have m : a ∈ X.PN := mem_biUnion.2 ⟨_, X.top_mem i, hi⟩
    obtain ⟨i', hi', j, rfl⟩ := (X.mem_PN (f := f)).1 m
    exact ⟨i', mem_range.2 hi', mem_image.2 ⟨j, (X.mem_Kc f hi' j).2 ac, (X.f0_piece D i' hi' j).symm⟩⟩

theorem cherry_PN {a : V} (ac : a ∈ X.D.Cn) : a ∈ X.PN := by
  obtain ⟨i, hi⟩ := X.cherry_piece ac
  exact mem_biUnion.2 ⟨_, X.top_mem i, hi⟩

theorem cherry_range {x : ℤ} (h : x ∈ X.D.Cn.image (X.f0 D)) : x ∈ X.B.Xn := by
  obtain ⟨a, ac, rfl⟩ := mem_image.1 h
  obtain ⟨i, hi, j, rfl⟩ := (X.mem_PN (f := f)).1 (X.cherry_PN ac)
  rw [X.f0_piece D i hi j]
  exact (X.piece_start D i hi j).1

/-! ## the left-over lengths -/

theorem len_free (Gf : X.GoodS ω f) (l : ℤ) : l ∈ freeLens G (X.WW D) (X.f0 D)
    ↔ (1 ≤ l ∧ l < (Fintype.card V : ℤ)) ∧ ∀ d ∈ placed G (X.WW D), elen (X.f0 D) d ≠ l := by
  unfold freeLens
  rw [Finset.mem_sdiff, mem_Ico, mem_image]
  simp only [not_exists, not_and, ne_eq]

theorem avL_free (F : X.Facts ω) (Gf : X.GoodS ω f) {l : ℤ} (h : l ∈ D.sf.avL) :
    l ∈ freeLens G (X.WW D) (X.f0 D) ∧ l ∉ Zset X.B ω ∧ l ∈ X.B.Xn ∧ X.B.z < X.B.M - l := by
  obtain ⟨h0, no⟩ := (D.avL l).1 h
  have h0' : l ∈ X.B.Xn.filter (fun l => X.B.avail ω (true, l) ∧ X.B.z < X.B.M - l ∧ l ∉ X.UL f) := h0
  obtain ⟨lX, av, far, nU⟩ := mem_filter.1 h0'
  have r := X.Xn_range lX
  have hi := X.D.F.hi
  refine ⟨(X.len_free D Gf l).2 ⟨by omega, fun d hd e => ?_⟩, fun c => X.zero_navail ((X.Zset_iff l).1 c).2 true av,
    lX, far⟩
  rcases X.placed_cases D Gf d hd with h | ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩ | ⟨i, hi', q, l', it, rfl⟩
  · exact nU (e ▸ X.UL_of D d h)
  · rw [(X.cu_placed D Gf hj).2] at e
    exact X.len_navail ω j (Or.inl (mem_filter.1 hj).2) (e ▸ av)
  · rw [(X.cv_placed D Gf hj).2] at e
    exact X.len_navail ω j (Or.inr (mem_filter.1 hj).2) (e ▸ av)
  · rw [(X.item_placed D Gf i hi' q l' it).2] at e
    subst e
    exact no i hi' q it

theorem Z_free_len (F : X.Facts ω) (Gf : X.GoodS ω f) {l : ℤ} (h : l ∈ Zset X.B ω) :
    l ∈ freeLens G (X.WW D) (X.f0 D) := by
  obtain ⟨lX, z⟩ := (X.Zset_iff l).1 h
  have r := X.Xn_range lX
  have hi := X.D.F.hi
  have nav := X.zero_navail z true
  refine (X.len_free D Gf l).2 ⟨by omega, fun d hd e => ?_⟩
  have corner : ∀ j : Fin X.B.H, (ω j = 1 ∨ ω j = 2) → X.D.F.M - ((j:ℤ)+1) = l → False := by
    intro j h e
    have := X.at_pair ω j l (Or.inr e.symm)
    rw [z] at this
    rcases h with h | h <;> rw [h] at this <;> exact absurd this (by decide)
  rcases X.placed_cases D Gf d hd with h | ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩ | ⟨i, hi', q, l', it, rfl⟩
  · have m := X.UL_of D d h
    rw [e] at m
    rcases X.UL_cases Gf m with k | k
    exacts [k lX, nav k]
  · rw [(X.cu_placed D Gf hj).2] at e
    exact corner j (Or.inl (mem_filter.1 hj).2) e
  · rw [(X.cv_placed D Gf hj).2] at e
    exact corner j (Or.inr (mem_filter.1 hj).2) e
  · rw [(X.item_placed D Gf i hi' q l' it).2] at e
    subst e
    exact nav (X.piece_len D i hi' q _ it).2.1

/-- a free length outside the zone is still available, unless it is `2` -/
theorem free_avL (F : X.Facts ω) (Gf : X.GoodS ω f) {l : ℤ} (h : l ∈ freeLens G (X.WW D) (X.f0 D))
    (nZ : l ∉ Zset X.B ω) (l2 : l ≠ 2) : l ∈ D.sf.avL := by
  obtain ⟨⟨l1, ln⟩, np⟩ := (X.len_free D Gf l).1 h
  have M := X.M_big
  have h100 : (100:ℤ) ≤ 10^50 := by norm_num
  have even := X.D.F.even
  -- the lengths of the frame are placed
  have frame : l ∉ (inside G X.D.F.Sp).image (elen X.D.F.g) := by
    intro c
    obtain ⟨d, hd, e⟩ := mem_image.1 c
    obtain ⟨de, ds⟩ := mem_filter.1 hd
    induction d using Sym2.ind with
    | _ a b =>
      have ab : G.Adj a b := by simpa using de
      have ha := ds a (by simp)
      have hb := ds b (by simp)
      refine np s(a, b) ((X.placed_mem D).2 ⟨ab, X.Sp_free D ha, X.Sp_free D hb⟩) ?_
      rw [elen_mk, X.f0_S D (mem_union_left _ ha), X.f0_S D (mem_union_left _ hb), Gf.g a ha, Gf.g b hb, ← elen_mk]
      exact e
  rw [X.D.F.lens, mem_union, mem_union, not_or, not_or] at frame
  obtain ⟨⟨a, b'⟩, o⟩ := frame
  rw [mem_Ico] at a
  rw [mem_singleton] at b'
  have lM : 0 < l ∧ l < X.D.F.M := by omega
  have lX : l ∈ X.B.Xn := by
    refine mem_filter.2 ⟨?_, ?_, ?_⟩
    · change l ∈ Ioo 0 X.D.F.M
      exact mem_Ioo.2 lM
    · intro c
      rw [X.out_eq] at c
      unfold outO at c
      split at c
      · exact notMem_empty _ c
      next ne =>
      have e := X.D.F.O2.resolve_left ne
      rw [mem_singleton] at c
      unfold Start.fold at c
      change min l (X.D.F.M - l) = 2 at c
      refine o (Finset.mem_sdiff.2 ⟨?_, ?_⟩)
      · rw [e, mem_insert, mem_singleton]; omega
      · intro d
        rcases X.D.F.DO with d' | ⟨d', _⟩ <;> rw [d'] at d
        · exact notMem_empty _ d
        · rw [mem_singleton] at d; exact l2 d
    · change 2 * l ≠ X.D.F.M
      omega
  have z : X.B.at' ω l ≠ 0 := fun c => nZ ((X.Zset_iff l).2 ⟨lX, c⟩)
  have fr := Start.fold_range (B := X.B) X.reg.2.ok lX
  have fi := Start.fold_idx (B := X.B) X.reg.2.ok lX
  set j : Fin X.B.H := ⟨(X.B.fold l - 1).toNat, fi.1⟩ with hj
  have jv : (j.1:ℤ) + 1 = X.B.fold l := fi.2
  have aj : X.B.at' ω l = ω j := by
    unfold Start.at'
    rw [dif_pos fi.1]
  -- a corner length is placed
  have nc : X.D.F.M / 2 < l → ω j ≠ 1 ∧ ω j ≠ 2 := by
    intro big
    have le : X.D.F.M - ((j:ℤ)+1) = l := by
      change (j.1:ℤ) + 1 = min l (X.D.F.M - l) at jv
      change X.D.F.M - ((j.1:ℤ)+1) = l
      omega
    constructor
    · intro c
      have jc : j ∈ X.cj ω 1 := mem_filter.2 ⟨mem_univ _, c⟩
      have h := X.cu_placed D Gf jc
      exact np _ h.1 (h.2.trans le)
    · intro c
      have jc : j ∈ X.cj ω 2 := mem_filter.2 ⟨mem_univ _, c⟩
      have h := X.cv_placed D Gf jc
      exact np _ h.1 (h.2.trans le)
  have av : X.B.avail ω (true, l) := by
    refine ⟨lX, ?_⟩
    unfold Start.freeAt
    change (decide (X.B.at' ω l ≠ 0) && !(decide (X.B.M / 2 < l) && (decide (X.B.at' ω l = 1) || decide (X.B.at' ω l = 2)))) = true
    rw [Bool.and_eq_true]
    refine ⟨by simpa using z, ?_⟩
    rw [Bool.not_eq_true', Bool.and_eq_false_iff]
    by_cases big : X.D.F.M / 2 < l
    swap
    · exact Or.inl (decide_eq_false big)
    obtain ⟨n1, n2⟩ := nc big
    refine Or.inr ?_
    rw [aj, decide_eq_false n1, decide_eq_false n2]
    rfl
  have far : X.B.z < X.B.M - l := by
    by_contra cz
    have cz' : X.D.F.M - l ≤ X.B.z := not_lt.1 cz
    have zw := X.reg.2.ok.room.zw
    have wM := X.reg.2.ok.room.wM
    have big : X.D.F.M / 2 < l := by
      have := X.reg.2.ok.room.wM
      have e : X.B.M = X.D.F.M := rfl
      omega
    obtain ⟨n1, n2⟩ := nc big
    have le : X.D.F.M - ((j:ℤ)+1) = l := by
      change (j.1:ℤ) + 1 = min l (X.D.F.M - l) at jv
      change X.D.F.M - ((j.1:ℤ)+1) = l
      omega
    have z0 : ω j ≠ 0 := fun c => z (aj.trans c)
    have three : ω j = 3 := by
      have key : ∀ a : Fin 4, a ≠ 0 → a ≠ 1 → a ≠ 2 → a = 3 := by decide
      exact key _ z0 n1 n2
    have p := F.pos j
    have no : (j:ℤ)+1 ∉ X.B.out := by
      have := (mem_filter.1 lX).2.1
      rwa [← jv] at this
    unfold Start.prob at p
    rw [if_neg no, three, if_neg (by decide), if_pos rfl] at p
    have c0 : X.B.cy ((j:ℤ)+1) = 1 := by
      unfold Start.cy
      have e : X.B.M - ((j:ℤ)+1) = l := le
      rw [e, TwoStars.b_zero (show X.B.M - l ≤ X.B.z from cz') (by omega : 0 < l), sub_zero]
    rw [c0, sub_self, mul_zero] at p
    exact lt_irrefl _ p
  have nU : l ∉ X.UL f := by
    intro c
    obtain ⟨d, hd, e⟩ := mem_image.1 c
    obtain ⟨de, ds⟩ := mem_filter.1 hd
    induction d using Sym2.ind with
    | _ a b =>
      have ab : G.Adj a b := by simpa using de
      have free : ∀ w ∈ X.D.F.Sp ∪ X.Sc, w ∉ X.WW D := fun w hw => (X.not_WW D w).2 (Or.inl hw)
      refine np s(a, b) ((X.placed_mem D).2 ⟨ab, free a (ds a (by simp)), free b (ds b (by simp))⟩) ?_
      rw [X.inside_elen D _ hd]; exact e
  refine (D.avL l).2 ⟨?_, fun i hi q it => ?_⟩
  · change l ∈ X.B.Xn.filter (fun l => X.B.avail ω (true, l) ∧ X.B.z < X.B.M - l ∧ l ∉ X.UL f)
    exact mem_filter.2 ⟨lX, av, far, nU⟩
  · have h := X.item_placed D Gf i hi q l it
    exact np _ h.1 h.2

/-! ## the core tests at the end -/

theorem HH_half : 2 * (HH γ X.nV)⁻¹ ≤ (X.nV:ℝ) ^ (-((γ/16)/2)) := by
  have n0 : (0:ℝ) < X.nV := X.large.n0
  have H := X.HH_big
  set a := (X.nV:ℝ) ^ ((γ/16)/2) with ha
  have a0 : 0 < a := Real.rpow_pos_of_pos n0 _
  have sq : a * a = HH γ X.nV := by
    unfold HH
    rw [ha, ← Real.rpow_add n0]; congr 1; ring
  have a2 : 2 ≤ a := by
    by_contra c
    have c' : a < 2 := not_le.1 c
    have h1 : a * a < 2 * 2 := mul_lt_mul'' c' c' a0.le a0.le
    have h2 : (10:ℝ)^1 ≤ 10^100 := pow_le_pow_right₀ (by norm_num) (by norm_num)
    have h3 := h2.trans (sq ▸ H)
    rw [pow_one] at h3
    linarith
  rw [Real.rpow_neg n0.le, ← ha, ← sq, mul_inv, ← mul_assoc]
  refine mul_le_of_le_one_left (inv_nonneg.2 a0.le) ?_
  rw [← div_eq_mul_inv, div_le_one a0]
  exact a2

theorem test_R (Gf : X.GoodS ω f) : |∑ y ∈ D.sf.avN, h X.D.F.M (wP c X.nV) (zP c X.nV) y / X.n' / D.sf.A y - 1|
    ≤ (X.nV:ℝ) ^ (-((γ/16)/2)) := by
  have nil : ([] : List ℤ) ∈ opts (X.Gc f) := Cut.mem_opts (by simp) List.nodup_nil (by simp)
  have h := (D.core (⟨[], nil⟩, .inl ())).trans X.HH_half
  change |(testR (X.S0 ω f) []).ev D.sf - 1| ≤ _ at h
  have e : (testR (X.S0 ω f) []).ev D.sf
      = ∑ y ∈ D.sf.avN, TwoStars.h X.D.F.M (wP c X.nV) (zP c X.nV) y / X.n' / D.sf.A y := by
    have sub : D.sf.avN ⊆ TwoStars.X X.D.F.M := fun y hy =>
      (mem_filter.1 ((X.avN_iff D y).1 hy).1).1
    have J : (testR (X.S0 ω f) []).J = TwoStars.X X.D.F.M := by
      unfold testR Env.lens
      exact filter_true_of_mem fun _ _ => List.nodup_nil
    have T : ∀ y : ℤ, term D.sf ((testR (X.S0 ω f) []).F y) = if y ∈ D.sf.avN then (D.sf.A y)⁻¹ else 0 := by
      intro y
      have e : (testR (X.S0 ω f) []).F y = {((false, y) : Env.Elem)} := rfl
      rw [e]
      unfold term
      rw [prod_singleton]
      rfl
    unfold CTest.ev
    rw [J, ← sum_subset sub]
    · refine sum_congr rfl fun y hy => ?_
      rw [T, if_pos hy]
      rfl
    · intro y _ hy
      rw [T, if_neg hy, mul_zero]
  rwa [e] at h

end Ctx

end TwoStars
