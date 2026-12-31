import TwoStars.Tests
import TwoStars.Statement

/-!
# The outside: a good placement gives the theorem

`Good` is what sections 3–6 of the page have to deliver.  `twoStars_of_good` proves the theorem from the one
remaining hypothesis `GoodExists`.
-/

open Finset SimpleGraph Filter

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-! ## The parameters -/

noncomputable def eps (c : ℝ) (n : ℕ) : ℝ := (n:ℝ) ^ (-c)
noncomputable def wP (c : ℝ) (n : ℕ) : ℤ := ⌈eps c n ^ 2 * n⌉
noncomputable def qP (c : ℝ) (n : ℕ) : ℕ := ⌈eps c n ^ 3 * n⌉₊
noncomputable def zP (c : ℝ) (n : ℕ) : ℤ := ⌊eps c n ^ 13 * wP c n⌋

/-- the total weight `n'` -/
noncomputable def nP (M : ℤ) (c : ℝ) (n : ℕ) : ℝ := ∑ x ∈ X M, h M (wP c n) (zP c n) x

/-- the availability of a number at the start; `m` = number of non-special nodes of the rest -/
noncomputable def av (M : ℤ) (c : ℝ) (n m : ℕ) (x : ℤ) : ℝ :=
  ((m:ℝ) + eps c n ^ 12 * n) / nP M c n * ((1 + b M (wP c n) (zP c n) (M - min x (M - x))) / 2)

/-! ## A good placement -/

/-- **What sections 3–6 deliver.**  `W` are the leaves still without a number (those of `u`, of `v`, and the two kept
ones of each cherry node in `Cn`), `p` their neighbour, `f0` the numbers of everything else, `R` the rest.
`Y0`, `D0` are the left-over numbers and lengths, `Z` the zone.  `m` is the number of non-special nodes of the rest and
`k` how many of them are not in pieces. -/
structure Good (u v : V) (γ c : ℝ) where
  M : ℤ
  W : Finset V
  Wu : Finset V
  Wv : Finset V
  K : Finset V
  Cn : Finset V
  R : Finset V
  p : V → V
  f0 : V → ℤ
  Y0 : Finset ℤ
  D0 : Finset ℤ
  D : Finset ℤ
  Z : Finset ℤ
  m : ℕ
  k : ℕ
  Meven : 2 ∣ M
  Mlo : (Fintype.card V : ℤ) ≤ M + 4
  Mhi : M + 1 ≤ Fintype.card V
  part : Partial G W p f0
  split : W = Wu ∪ Wv ∪ K
  uv : Disjoint Wu Wv
  uK : Disjoint Wu K
  vK : Disjoint Wv K
  pu : ∀ w ∈ Wu, p w = u
  pv : ∀ w ∈ Wv, p w = v
  pK : ∀ w ∈ K, p w ∈ Cn
  two : ∀ a ∈ Cn, (K.filter fun w => p w = a).card = 2
  fu : f0 u = 0
  fv : f0 v = M
  -- the corner: few leaves of `u`, `v` are placed
  manyu : (leaves G u : ℝ) - 3 * wP c (Fintype.card V) - 8 ≤ Wu.card
  manyv : (leaves G v : ℝ) - 3 * wP c (Fintype.card V) - 8 ≤ Wv.card
  evenu : Even Wu.card
  cherries : Cn.card = qP c (Fintype.card V)
  CnR : Cn ⊆ R
  RW : Disjoint R W
  out : ∀ l, l ∉ R → l ∉ W → (∀ x, G.Adj l x ↔ x = p l) ∧ p l ∈ R ∧ ((f0 (p l) : ZMod 2) = 0)
  star : ∑ s ∈ R, (1 + (G.degree s : ZMod 2)) * (f0 s : ZMod 2) = 0
  nums : (freeNums W f0).val = Y0.val + Z.val
  lens : (freeLens G W f0).val = D0.val + Z.val
  Yr : ∀ y ∈ Y0, 0 < y ∧ y < M
  Dr : ∀ d ∈ D0, 0 < d ∧ d < M
  Cr : ∀ a ∈ Cn, 0 < f0 a ∧ f0 a < M
  zone : Zone M Z
  far : ∀ d ∈ D0, zP c (Fintype.card V) < M - d
  DD : D ⊆ D0
  D1 : (D0 \ D).card ≤ 1
  km : k ≤ m
  mn : (m:ℝ) ≤ Fintype.card V - 2 * (eps c (Fintype.card V) * Fintype.card V)
  kn : (k:ℝ) ≤ eps c (Fintype.card V) ^ 12 * Fintype.card V
  -- the tests, after all pieces are placed
  testR : |∑ y ∈ Y0, h M (wP c (Fintype.card V)) (zP c (Fintype.card V)) y / nP M c (Fintype.card V)
      / (av M c (Fintype.card V) m y
        - ((m:ℝ) - k) * h M (wP c (Fintype.card V)) (zP c (Fintype.card V)) y / nP M c (Fintype.card V)) - 1|
      ≤ (Fintype.card V : ℝ) ^ (-(γ/2))
  testD : ∀ z : ℤ, 0 ≤ z → ∑ d ∈ D.filter (fun d => M - d ≤ z),
        b M (wP c (Fintype.card V)) (zP c (Fintype.card V)) d / nP M c (Fintype.card V)
          / (b M (wP c (Fintype.card V)) (zP c (Fintype.card V)) d
              * ((eps c (Fintype.card V) ^ 12 * Fintype.card V + k) / nP M c (Fintype.card V)))
      ≤ (∑ l ∈ (X M).filter (fun l => M - l ≤ z),
          b M (wP c (Fintype.card V)) (zP c (Fintype.card V)) l / nP M c (Fintype.card V))
        + (Fintype.card V : ℝ) ^ (-(γ/2))
  -- the repair tests with their floors
  even : ∀ y0 ∈ Y0, ∀ d0 ∈ D0, y0 + d0 ≠ M → 2 ∣ (y0 + d0) →
    eps c (Fintype.card V) ^ 10 * ((M - d0 : ℤ) : ℝ) / 2000 - (Fintype.card V : ℝ) ^ (1 - γ/2)
      ≤ (candEven M (Fintype.card V / 8 : ℕ) Z (Cn.image f0) y0 d0).card
  first : ∀ y0 ∈ Y0, ∀ d0 ∈ D0, y0 + d0 ≠ M → ¬ 2 ∣ (y0 + d0) →
    eps c (Fintype.card V) ^ 10 * ((M - d0 : ℤ) : ℝ) / 2000 - (Fintype.card V : ℝ) ^ (1 - γ/2)
      ≤ (candFirst M (Fintype.card V / 8 : ℕ) Z (Cn.image f0) y0 d0).card
  second : ∀ y0 ∈ Y0, ∀ d0 ∈ D0, y0 + d0 ≠ M → ¬ 2 ∣ (y0 + d0) → ∀ x ∈ Cn.image f0, ¬ 2 ∣ x →
      x ∉ badB M y0 d0 →
    eps c (Fintype.card V) ^ 10 * ((M - d0 : ℤ) : ℝ) / 2000 - (Fintype.card V : ℝ) ^ (1 - γ/2)
      ≤ (candSecond M (Fintype.card V / 8 : ℕ) Z (Cn.image f0) y0 d0 x).card
  cherry : ∀ a ∈ Cn.image f0,
    eps c (Fintype.card V) ^ 2 * Fintype.card V / 5 ≤ (candCherry M Z a).card

/-- **The one open hypothesis**: for trees as in the theorem there is a good placement. -/
def GoodExists : Prop :=
  ∀ γ : ℝ, 0 < γ → γ ≤ 1 / 10 → ∃ c₁ : ℝ, 0 < c₁ ∧ ∀ c : ℝ, 0 < c → c ≤ c₁ → ∃ n₀ : ℕ,
    ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      n₀ ≤ Fintype.card V → ∀ u v : V, u ≠ v →
      (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G u → (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G v →
      (Fintype.card V : ℝ) ^ (1 - c) ≤ ((univ.filter fun w => w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w).card : ℝ) →
      (∀ w, w ≠ u → w ≠ v → (G.degree w : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ)) →
      (inner G u : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ) →
      (inner G v : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ) →
      Nonempty (Good G u v (γ/16) c) ∨ Nonempty (Good G v u (γ/16) c)

/-! ## Counting the free numbers -/

theorem card_free (T : G.IsTree) {W : Finset V} {p : V → V} {f0 : V → ℤ} (P : Partial G W p f0) :
    (freeNums W f0).card = W.card ∧ (freeLens G W f0).card = W.card := by
  have E := T.card_edgeFinset
  have hW := card_compl_add_card W
  have nsub : Wᶜ.image f0 ⊆ Ico 0 (Fintype.card V : ℤ) := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.1 hy
    exact mem_Ico.2 (P.range x (mem_compl.1 hx))
  have ncard : (Wᶜ.image f0).card = Wᶜ.card :=
    card_image_of_injOn fun a ha b hb e => P.inj (by simpa using ha) (by simpa using hb) e
  have hang : G.edgeFinset \ placed G W = W.image fun w => s(w, p w) := by
    ext d
    rw [Finset.mem_sdiff, Finset.mem_image]
    constructor
    · rintro ⟨de, np⟩
      have : ¬ ∀ x ∈ d, x ∉ W := fun c => np (mem_filter.2 ⟨de, c⟩)
      obtain ⟨x, xd, xW⟩ : ∃ x ∈ d, x ∈ W := by
        by_contra c
        exact this fun x hx hw => c ⟨x, hx, hw⟩
      obtain ⟨y, rfl⟩ := Sym2.mem_iff_exists.1 xd
      refine ⟨x, xW, ?_⟩
      rw [(P.leaf x xW y).1 (mem_edgeFinset.1 de)]
    · rintro ⟨w, wW, rfl⟩
      refine ⟨mem_edgeFinset.2 ((P.leaf w wW _).2 rfl), fun c => ?_⟩
      exact (mem_filter.1 c).2 w (Sym2.mem_mk_left _ _) wW
  have hcard : (W.image fun w => s(w, p w)).card = W.card := by
    refine card_image_of_injOn fun a ha b hb e => ?_
    rcases Sym2.eq_iff.1 e with ⟨e, _⟩ | ⟨e, _⟩
    · exact e
    · exact absurd (e ▸ ha) (P.par b hb)
  have pc : (placed G W).card + W.card + 1 = Fintype.card V := by
    have := card_sdiff_add_card_eq_card (show placed G W ⊆ G.edgeFinset from filter_subset _ _)
    rw [hang, hcard] at this
    omega
  have lcard : ((placed G W).image (elen f0)).card = (placed G W).card :=
    card_image_of_injOn fun a ha b hb e => P.lens ha hb e
  have lsub : (placed G W).image (elen f0) ⊆ Ico 1 (Fintype.card V : ℤ) := by
    intro y hy
    obtain ⟨d, hd, rfl⟩ := mem_image.1 hy
    induction d using Sym2.ind with
    | _ a b =>
      obtain ⟨he, nW⟩ := mem_filter.1 hd
      have ne : a ≠ b := (mem_edgeFinset.1 he).ne
      have na := nW a (Sym2.mem_mk_left _ _)
      have nb := nW b (Sym2.mem_mk_right _ _)
      have ra := P.range a na
      have rb := P.range b nb
      have : f0 a ≠ f0 b := fun c => ne (P.inj (by simpa using na) (by simpa using nb) c)
      rw [elen_mk, mem_Ico]
      have := abs_pos.2 (sub_ne_zero.2 this)
      have : |f0 a - f0 b| < Fintype.card V := by rw [abs_lt]; omega
      omega
  refine ⟨?_, ?_⟩
  · unfold freeNums
    rw [card_sdiff_of_subset nsub, ncard, Int.card_Ico]
    omega
  · unfold freeLens
    rw [card_sdiff_of_subset lsub, lcard, Int.card_Ico]
    omega

/-! ## The arithmetic for large `n` -/

/-- every inequality between powers that the outside needs -/
structure Big (γ c : ℝ) (n : ℕ) : Prop where
  n0 : (10:ℝ) ^ 12 ≤ n
  e0 : 0 < eps c n
  e1 : eps c n ≤ 1 / 2000
  half : (10:ℝ) ^ 6 ≤ eps c n * n
  twelve : (10:ℝ) ^ 6 ≤ eps c n ^ 14 * n
  deep : 4000000 * (n:ℝ) ^ (1 - γ/2) ≤ eps c n ^ 25 * n
  small : (n:ℝ) ^ (-(γ/2)) ≤ 1 / 4
  err : (n:ℝ) ^ (1 - γ/2) ≤ eps c n ^ 12 * n
  err1 : (1:ℝ) ≤ (n:ℝ) ^ (1 - γ/2)

theorem big_eventually {γ c : ℝ} (γ0 : 0 < γ) (γ1 : γ ≤ 1/10) (c0 : 0 < c) (c1 : c ≤ γ / 400) :
    ∀ᶠ n : ℕ in atTop, Big γ c n := by
  have grow : ∀ a : ℝ, 0 < a → ∀ K : ℝ, ∀ᶠ n : ℕ in atTop, K ≤ (n:ℝ) ^ a := fun a a0 K =>
    ((tendsto_rpow_atTop a0).comp tendsto_natCast_atTop_atTop).eventually_ge_atTop K
  filter_upwards [grow 1 one_pos ((10:ℝ)^12), grow c c0 2000, grow (γ/4) (by positivity) 4000000] with n h1 h2 h3
  rw [Real.rpow_one] at h1
  have n1 : (1:ℝ) ≤ n := le_trans (by norm_num) h1
  have npos : (0:ℝ) < n := by linarith
  have pw : ∀ i : ℕ, eps c n ^ i = (n:ℝ) ^ (-(c * i)) := fun i => by
    unfold eps
    rw [← Real.rpow_natCast, ← Real.rpow_mul npos.le, neg_mul]
  have pwn : ∀ i : ℕ, eps c n ^ i * n = (n:ℝ) ^ (1 - c * i) := fun i => by
    rw [pw, show (1:ℝ) - c * i = -(c * i) + 1 by ring, Real.rpow_add npos, Real.rpow_one]
  have sq : (10:ℝ)^6 ≤ (n:ℝ) ^ ((1:ℝ)/2) := by
    rw [← Real.sqrt_eq_rpow]
    exact Real.le_sqrt_of_sq_le (le_trans (by norm_num) h1)
  have half : ∀ a : ℝ, 1/2 ≤ a → (10:ℝ)^6 ≤ (n:ℝ) ^ a := fun a ha =>
    sq.trans (Real.rpow_le_rpow_of_exponent_le n1 ha)
  have e0 : 0 < eps c n := Real.rpow_pos_of_pos npos _
  refine ⟨h1, e0, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold eps
    rw [Real.rpow_neg npos.le, one_div]
    exact inv_anti₀ (by norm_num) h2
  · have := pwn 1
    rw [pow_one, Nat.cast_one, mul_one] at this
    rw [this]; exact half _ (by linarith)
  · rw [pwn]; refine half _ ?_; push_cast; linarith
  · rw [pwn]
    refine le_trans (mul_le_mul_of_nonneg_right h3 (Real.rpow_nonneg npos.le _)) ?_
    rw [← Real.rpow_add npos]
    refine Real.rpow_le_rpow_of_exponent_le n1 ?_
    push_cast; linarith
  · rw [Real.rpow_neg npos.le, one_div]
    refine inv_anti₀ (by norm_num) (le_trans (by norm_num) (h3.trans ?_))
    exact Real.rpow_le_rpow_of_exponent_le n1 (by linarith)
  · rw [pwn]; refine Real.rpow_le_rpow_of_exponent_le n1 ?_; push_cast; linarith
  · exact Real.one_le_rpow n1 (by linarith)

/-! ## From a good placement to a graceful labelling -/

theorem graceful_of_good (T : G.IsTree) {u v : V} {γ c : ℝ} (B : Big γ c (Fintype.card V))
    (lu : (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G u) (lv : (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G v)
    (g : Good G u v γ c) : ∃ f : V → ℕ, IsGraceful G f := by
  obtain ⟨M, W, Wu, Wv, K, Cn, R, p, f0, Y0, D0, D, Z, m, k, Meven, Mlo, Mhi, part, split, uvd, uK, vK, pu, pv,
    pK, two, fu, fv, manyu, manyv, evenu, cherries, CnR, RW, out, star0, hn, hl, Yr, Dr, Cr, zone, far, DD, D1,
    km, mn, kn, testR, testD, feven, ffirst, fsecond, fcherry⟩ := g
  obtain ⟨n0, e0, e1, half, twelve, deep, small, err, err1⟩ := B
  set n := Fintype.card V with hncard
  set ε := eps c n with hε
  set w := wP c n with hw
  set z₀ := zP c n with hz
  have nR : (0:ℝ) < n := lt_of_lt_of_le (by norm_num) n0
  have ne1 : ε ≤ 1 := e1.trans (by norm_num)
  have leps : (n:ℝ) ^ (1 - c) = ε * n := by
    rw [hε, eps, show (1:ℝ) - c = -c + 1 by ring, Real.rpow_add nR, Real.rpow_one]
  have pwle : ∀ i j : ℕ, i ≤ j → ε ^ j ≤ ε ^ i := fun i j h => pow_le_pow_of_le_one e0.le ne1 h
  have epos : ∀ i : ℕ, 0 < ε ^ i := fun i => pow_pos e0 i
  have en : ∀ i : ℕ, i ≤ 14 → (10:ℝ)^6 ≤ ε ^ i * n := fun i hi =>
    twelve.trans (mul_le_mul_of_nonneg_right (pwle i 14 hi) nR.le)
  have en25 : ∀ i j : ℕ, i ≤ j → ε ^ j * n ≤ ε ^ i * n := fun i j h =>
    mul_le_mul_of_nonneg_right (pwle i j h) nR.le
  -- w and z₀
  have w_lo : ε ^ 2 * n ≤ (w:ℝ) := Int.le_ceil _
  have w_hi : (w:ℝ) ≤ ε ^ 2 * n + 1 := (Int.ceil_lt_add_one _).le
  have wbig : (10:ℝ)^6 ≤ w := (en 2 (by norm_num)).trans w_lo
  have wpos : (0:ℝ) < w := lt_of_lt_of_le (by norm_num) wbig
  have z_hi : (z₀:ℝ) ≤ ε ^ 13 * w := Int.floor_le _
  have z_lo : ε ^ 13 * w - 1 < z₀ := Int.sub_one_lt_floor _
  have z15 : ε ^ 15 * n ≤ ε ^ 13 * w := by
    have := mul_le_mul_of_nonneg_left w_lo (epos 13).le
    calc ε ^ 15 * n = ε ^ 13 * (ε ^ 2 * n) := by ring
      _ ≤ _ := this
  have z1 : (1:ℤ) ≤ z₀ := by
    have h15 : (10:ℝ)^6 ≤ ε ^ 15 * n := by
      have h25 : (1:ℝ) * 4000000 ≤ ε ^ 25 * n := by
        refine le_trans ?_ deep
        rw [mul_comm]; exact mul_le_mul_of_nonneg_left err1 (by norm_num)
      exact (show (10:ℝ)^6 ≤ 1 * 4000000 by norm_num).trans (h25.trans (en25 15 25 (by norm_num)))
    have : (0:ℝ) < z₀ := by
      have : (10:ℝ)^6 ≤ ε ^ 13 * w := h15.trans z15
      linarith
    exact_mod_cast this
  have small13 : ε ^ 13 ≤ 1 / 2000 := (pow_le_of_le_one e0.le ne1 (by norm_num)).trans e1
  have zw4 : 4 * z₀ + 8 ≤ w := by
    have h1 : (z₀:ℝ) ≤ w / 2000 := by
      refine z_hi.trans ?_
      rw [div_eq_mul_one_div, mul_comm (w:ℝ)]
      exact mul_le_mul_of_nonneg_right small13 wpos.le
    have : (4:ℝ) * z₀ + 8 ≤ w := by linarith
    exact_mod_cast this
  have sq : ε ^ 2 ≤ 1 / 4000000 := (pow_le_pow_left₀ e0.le e1 2).trans (by norm_num)
  have wn : (w:ℝ) ≤ n / 1000 := by
    have : ε ^ 2 * n ≤ n * (1/4000000) := by
      rw [mul_comm]; exact mul_le_mul_of_nonneg_left sq nR.le
    have : (10:ℝ)^12 ≤ n := n0
    linarith
  have MR : (n:ℝ) - 4 ≤ M := by
    have : (n:ℤ) - 4 ≤ M := by omega
    exact_mod_cast this
  have MR' : (M:ℝ) ≤ n - 1 := by
    have : M ≤ (n:ℤ) - 1 := by omega
    exact_mod_cast this
  have Rm : Room M w z₀ := by
    refine ⟨by omega, by omega, ?_⟩
    have : (2:ℝ) * w ≤ M := by linarith [n0]
    exact_mod_cast this
  -- n'
  set n' := nP M c n with hn'
  have n'hi : n' ≤ n := by
    have := sum_h_le Rm
    exact this.trans (by linarith)
  have n'lo : 2 * (n:ℝ) / 3 ≤ n' := by
    have := sum_h_ge Rm (by omega)
    have Mw : (M:ℝ) / w ≤ n / 1000 := by
      rw [div_le_iff₀ wpos]
      have : (n:ℝ) * 1000 ≤ n * w := mul_le_mul_of_nonneg_left (le_trans (by norm_num) wbig) nR.le
      linarith
    have zR : (z₀:ℝ) ≤ w := by exact_mod_cast (show z₀ ≤ w by omega)
    refine le_trans ?_ this
    linarith [n0]
  have n'pos : 0 < n' := lt_of_lt_of_le (by positivity) n'lo
  set σ : ℝ := ε ^ 12 * n + k with hσ
  have σlo : ε ^ 12 * n ≤ σ := le_add_of_nonneg_right (Nat.cast_nonneg _)
  have σhi : σ ≤ 2 * (ε ^ 12 * n) := by linarith
  have σpos : 0 < σ := lt_of_lt_of_le (mul_pos (epos 12) nR) σlo
  set s : ℝ := σ / n' with hs
  have spos : 0 < s := div_pos σpos n'pos
  have ns : n' * s = σ := by rw [hs, mul_div_cancel₀ _ n'pos.ne']
  have s3 : s ≤ 3 * ε ^ 12 := by
    rw [hs, div_le_iff₀ n'pos]
    have : 3 * ε ^ 12 * (2 * n / 3) ≤ 3 * ε ^ 12 * n' := mul_le_mul_of_nonneg_left n'lo (by positivity)
    linarith
  -- the left-over numbers
  have Ylo : 2 ≤ Y0.card := by
    set ρ : ℝ := 2 * ((z₀:ℝ) + 3) / (w * ε ^ 12) with hρ
    have ρhalf : ρ ≤ 1 / 2 := by
      rw [hρ, div_le_iff₀ (mul_pos wpos (epos 12))]
      have h14 : (10:ℝ)^6 ≤ w * ε ^ 12 := by
        have := mul_le_mul_of_nonneg_right w_lo (epos 12).le
        refine (en 14 le_rfl).trans (le_trans (le_of_eq ?_) this)
        ring
      have : (z₀:ℝ) ≤ ε * (w * ε ^ 12) := z_hi.trans (le_of_eq (by ring))
      have : ε * (w * ε ^ 12) ≤ 1/2000 * (w * ε ^ 12) :=
        mul_le_mul_of_nonneg_right e1 (mul_nonneg wpos.le (epos 12).le)
      linarith
    have ρ0 : 0 ≤ ρ := by
      have : (0:ℝ) ≤ z₀ := by exact_mod_cast Rm.z0
      positivity
    have hh : ∀ y ∈ Y0, 1/4 ≤ h M w z₀ y := fun y hy => h_ge Rm zw4 (Yr y hy).1 (Yr y hy).2
    set A : ℤ → ℝ := fun y => av M c n m y - ((m:ℝ) - k) * h M w z₀ y / n' with hA
    have Aval : ∀ y ∈ Y0, |A y - h M w z₀ y * s| ≤ ((z₀:ℝ) + 3) / (2 * w) := by
      intro y hy
      set ξ : ℝ := ((m:ℝ) + ε ^ 12 * n) / n' with hξ
      have ξ0 : 0 ≤ ξ := div_nonneg (add_nonneg (Nat.cast_nonneg _) (mul_nonneg (epos 12).le nR.le)) n'pos.le
      have ξ1 : ξ ≤ 1 := by
        rw [hξ, div_le_one n'pos]
        have h12 : ε ^ 12 * n ≤ ε * n := by simpa using en25 1 12 (by norm_num)
        have h1n : ε * n ≤ 1/2000 * n := mul_le_mul_of_nonneg_right e1 nR.le
        have := sum_h_ge Rm (by omega)
        have Mw : (M:ℝ) / w ≤ ε * n / 1000 + 1000 := by
          rw [div_le_iff₀ wpos]
          have e2n : ε * n * (ε * n) = ε ^ 2 * n * n := by ring
          have h6 : (10:ℝ)^6 ≤ ε * n := half
          have : (n:ℝ) * 1000 ≤ ε * n * w := by
            have h1 : ε * n * (ε ^ 2 * n) ≤ ε * n * w := mul_le_mul_of_nonneg_left w_lo (mul_nonneg e0.le nR.le)
            refine le_trans ?_ h1
            have h3 : (10:ℝ)^6 ≤ ε ^ 3 * n := en 3 (by norm_num)
            have : (10:ℝ)^6 * n ≤ ε ^ 3 * n * n := mul_le_mul_of_nonneg_right h3 nR.le
            calc (n:ℝ) * 1000 ≤ 10^6 * n := by nlinarith only [nR]
              _ ≤ ε ^ 3 * n * n := this
              _ = ε * n * (ε ^ 2 * n) := by ring
          have : (0:ℝ) ≤ 1000 * w := by positivity
          nlinarith only [this, MR', ‹(n:ℝ) * 1000 ≤ ε * n * w›]
        have zR : (z₀:ℝ) ≤ w := by exact_mod_cast (show z₀ ≤ w by omega)
        have e2 : ε ^ 2 * n ≤ ε * n / 2000 := by
          have : ε * (ε * n) ≤ 1/2000 * (ε * n) := mul_le_mul_of_nonneg_right e1 (mul_nonneg e0.le nR.le)
          nlinarith only [this]
        have : (m:ℝ) + ε ^ 12 * n ≤ M - 1 - ((w:ℝ) + z₀ + 1 + M / w) := by linarith
        have hsum : n' = ∑ x ∈ X M, h M w z₀ x := rfl
        linarith
      have key : A y - h M w z₀ y * s
          = ξ * ((1 + b M w z₀ (M - min y (M - y))) / 2 - h M w z₀ y) := by
        have : av M c n m y = ξ * ((1 + b M w z₀ (M - min y (M - y))) / 2) := rfl
        simp only [hA, this, hs, hσ, hξ]
        field_simp
        ring
      rw [key, abs_mul, abs_of_nonneg ξ0, abs_sub_comm]
      exact (mul_le_of_le_one_left (abs_nonneg _) ξ1).trans (h_vs_b Rm (Yr y hy).1 (Yr y hy).2)
    set ee : ℤ → ℝ := fun y => (A y - h M w z₀ y * s) / (h M w z₀ y * s) with hee
    have hpos : ∀ y ∈ Y0, 0 < h M w z₀ y := fun y hy => lt_of_lt_of_le (by norm_num) (hh y hy)
    have Ae : ∀ y ∈ Y0, A y = h M w z₀ y * s * (1 + ee y) := by
      intro y hy
      have := (mul_pos (hpos y hy) spos).ne'
      simp only [hee]
      rw [mul_add, mul_one, mul_div_cancel₀ _ this]
      ring
    have eb : ∀ y ∈ Y0, |ee y| ≤ ρ := by
      intro y hy
      have hs4 : ε ^ 12 / 4 ≤ h M w z₀ y * s := by
        have s12 : ε ^ 12 ≤ s := by
          rw [hs, le_div_iff₀ n'pos]
          exact (mul_le_mul_of_nonneg_left n'hi (epos 12).le).trans σlo
        have := mul_le_mul (hh y hy) s12 (epos 12).le (hpos y hy).le
        linarith
      simp only [hee]
      rw [abs_div, abs_of_pos (mul_pos (hpos y hy) spos), div_le_iff₀ (mul_pos (hpos y hy) spos)]
      refine (Aval y hy).trans ?_
      refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left hs4 ρ0)
      have := (epos 12).ne'
      rw [hρ]
      field_simp
      ring
    have := (left_nums Y0 (h M w z₀) A ee n'pos spos (lt_of_le_of_lt ρhalf (by norm_num)) hpos Ae eb testR ρ0).1
    rw [ns] at this
    have d4 : (3:ℝ)/4 ≤ 1 - (n:ℝ) ^ (-(γ/2)) := by linarith
    have r2 : (1:ℝ)/2 ≤ 1 - ρ := by linarith
    have : (3:ℝ)/4 * (1/2) * σ ≤ (Y0.card : ℝ) :=
      le_trans (mul_le_mul_of_nonneg_right (mul_le_mul d4 r2 (by norm_num) (by linarith)) σpos.le) this
    have : (10:ℝ)^6 ≤ σ := (en 12 (by norm_num)).trans σlo
    have : (2:ℝ) ≤ Y0.card := by linarith
    exact_mod_cast this
  -- the left-over lengths
  have lensb : ∀ d0 ∈ D0, ((D0.filter (d0 ≤ ·)).card : ℝ)
      ≤ 3 * ε ^ 12 * ((M - d0 : ℤ) : ℝ) + (n:ℝ) ^ (1 - γ/2) + 1 := by
    intro d0 hd
    have hz0 : 0 ≤ M - d0 := by have := (Dr d0 hd).2; omega
    have bpos : ∀ d ∈ D.filter (fun d => M - d ≤ M - d0), 0 < b M w z₀ d := by
      intro d hd'
      have dD := DD (mem_filter.1 hd').1
      refine lt_of_lt_of_le (div_pos ?_ wpos) (b_ge Rm (Dr d dD).1 (far d dD))
      exact_mod_cast (show 0 < z₀ by omega)
    have := left_lens Rm (D.filter fun d => M - d ≤ M - d0) hz0 n'pos spos bpos (testD (M - d0) hz0)
    rw [ns] at this
    have sub : D0.filter (d0 ≤ ·) ⊆ D.filter (fun d => M - d ≤ M - d0) ∪ (D0 \ D) := by
      intro d hd'
      obtain ⟨a, b'⟩ := mem_filter.1 hd'
      by_cases c' : d ∈ D
      · exact mem_union_left _ (mem_filter.2 ⟨c', by omega⟩)
      · exact mem_union_right _ (mem_sdiff.2 ⟨a, c'⟩)
    have cnt := (card_le_card sub).trans (card_union_le _ _)
    have cntR : ((D0.filter (d0 ≤ ·)).card : ℝ)
        ≤ (D.filter fun d => M - d ≤ M - d0).card + 1 := by
      exact_mod_cast cnt.trans (Nat.add_le_add_left D1 _)
    have zR : (0:ℝ) ≤ ((M - d0 : ℤ) : ℝ) := by exact_mod_cast hz0
    have t1 : s * ((M - d0 : ℤ) : ℝ) ≤ 3 * ε ^ 12 * ((M - d0 : ℤ) : ℝ) := mul_le_mul_of_nonneg_right s3 zR
    have t2 : σ * (n:ℝ) ^ (-(γ/2)) ≤ (n:ℝ) ^ (1 - γ/2) := by
      have e : (n:ℝ) ^ (1 - γ/2) = n * (n:ℝ) ^ (-(γ/2)) := by
        rw [sub_eq_add_neg, Real.rpow_add nR, Real.rpow_one]
      rw [e]
      refine mul_le_mul_of_nonneg_right ?_ (Real.rpow_nonneg nR.le _)
      have h2 : ε ^ 12 ≤ 1/2000 := (pow_le_of_le_one e0.le ne1 (by norm_num)).trans e1
      have := mul_le_mul_of_nonneg_right h2 nR.le
      linarith
    linarith
  -- the candidates
  have enoughC : ∀ d0 ∈ D0, ∀ G' : ℕ,
      ε ^ 10 * ((M - d0 : ℤ) : ℝ) / 2000 - (n:ℝ) ^ (1 - γ/2) ≤ G' →
      200 * (D0.filter (d0 ≤ ·)).card + 100 < G' := by
    intro d0 hd G' hG
    refine enough D0 M d0 (Dr d0 hd).2 e0 e1 (lensb d0 hd) hG ?_
    have h1 : ε ^ 13 * w < ((M - d0 : ℤ) : ℝ) := by
      have f := far d0 hd
      have : z₀ + 1 ≤ M - d0 := by omega
      have : (z₀:ℝ) + 1 ≤ ((M - d0 : ℤ) : ℝ) := by exact_mod_cast this
      linarith
    have h2 : ε ^ 25 * n ≤ ε ^ 10 * ((M - d0 : ℤ) : ℝ) := by
      have := mul_le_mul_of_nonneg_left (z15.trans h1.le) (epos 10).le
      calc ε ^ 25 * n = ε ^ 10 * (ε ^ 15 * n) := by ring
        _ ≤ _ := this
    linarith
  -- the cherries
  have finj : Set.InjOn f0 Cn := fun a ha b hb e => part.inj
    (by simpa using disjoint_left.1 RW (CnR ha)) (by simpa using disjoint_left.1 RW (CnR hb)) e
  have Cc : (Cn.image f0).card = qP c n := by rw [card_image_of_injOn finj, cherries]
  have q_hi : (qP c n : ℝ) ≤ ε ^ 3 * n + 1 := (Nat.ceil_lt_add_one (mul_nonneg (epos 3).le nR.le)).le
  have αβ : ∀ (l : ℕ) (Wx : Finset V), (n:ℝ) ^ (1 - c) ≤ l → (l:ℝ) - 3 * w - 8 ≤ Wx.card →
      2 * (Cn.image f0).card ≤ Wx.card := by
    intro l Wx a b'
    rw [leps] at a
    have : (2:ℝ) * qP c n ≤ Wx.card := by
      have h3 : ε ^ 3 * n ≤ ε * n / 2000 := by
        have : ε ^ 2 * (ε * n) ≤ 1/2000 * (ε * n) :=
          mul_le_mul_of_nonneg_right (sq.trans (by norm_num)) (mul_nonneg e0.le nR.le)
        nlinarith only [this]
      have h2 : ε ^ 2 * n ≤ ε * n / 2000 := by
        have : ε * (ε * n) ≤ 1/2000 * (ε * n) := mul_le_mul_of_nonneg_right e1 (mul_nonneg e0.le nR.le)
        nlinarith only [this]
      linarith
    rw [Cc]
    exact_mod_cast this
  have αu := αβ _ Wu lu manyu
  have αv := αβ _ Wv lv manyv
  -- the unnumbered
  have Wc := card_free G T part
  have cardK : K.val.map p = Cn.val + Cn.val := by
    refine Multiset.ext.2 fun a => ?_
    have e : (K.val.map p).count a = (K.filter fun w => p w = a).card := by
      rw [Multiset.count_map, card_def, filter_val]
      congr 1
      exact Multiset.filter_congr fun x _ => eq_comm
    rw [e, Multiset.count_add]
    by_cases c' : a ∈ Cn
    · rw [two a c', Multiset.count_eq_one_of_mem Cn.nodup c']
    · rw [Multiset.count_eq_zero_of_notMem (show a ∉ Cn.val from c'), filter_eq_empty_iff.2, card_empty]
      intro w hw e'
      exact c' (e' ▸ pK w hw)
  have Wval : W.val = Wu.val + Wv.val + K.val := by
    have d2 : Disjoint (Wu ∪ Wv) K := disjoint_union_left.2 ⟨uK, vK⟩
    have e1 : (Wu ∪ Wv ∪ K).val = (Wu ∪ Wv).val + K.val := by
      rw [← disjUnion_eq_union _ _ d2]; rfl
    have e2 : (Wu ∪ Wv).val = Wu.val + Wv.val := by
      rw [← disjUnion_eq_union _ _ uvd]; rfl
    have e : (Wu ∪ Wv ∪ K).val = Wu.val + Wv.val + K.val := by rw [e1, e2]
    rw [← e, ← split]
  have Cval : (Cn.image f0).val = Cn.val.map f0 := image_val_of_injOn finj
  have hp : W.val.map (fun x => f0 (p x))
      = Multiset.replicate Wu.card 0 + Multiset.replicate Wv.card M + (Cn.image f0).val + (Cn.image f0).val := by
    have mu : Wu.val.map (fun x => f0 (p x)) = Multiset.replicate Wu.card 0 := by
      rw [card_def, ← Multiset.map_const']
      exact Multiset.map_congr rfl fun x hx => by rw [pu x hx, fu]
    have mv : Wv.val.map (fun x => f0 (p x)) = Multiset.replicate Wv.card M := by
      rw [card_def, ← Multiset.map_const']
      exact Multiset.map_congr rfl fun x hx => by rw [pv x hx, fv]
    have mK : K.val.map (fun x => f0 (p x)) = (Cn.image f0).val + (Cn.image f0).val := by
      rw [show (fun x => f0 (p x)) = f0 ∘ p from rfl, ← Multiset.map_map, cardK, Multiset.map_add, Cval]
    rw [Wval, Multiset.map_add, Multiset.map_add, mu, mv, mK, add_assoc (_ + _)]
  have cY : Y0.card + Z.card = W.card := by
    have := congrArg Multiset.card hn
    rw [Multiset.card_add] at this
    rw [← Wc.1]; exact this.symm
  have cD : D0.card + Z.card = W.card := by
    have := congrArg Multiset.card hl
    rw [Multiset.card_add] at this
    rw [← Wc.2]; exact this.symm
  have cW : W.card = Wu.card + Wv.card + 2 * (Cn.image f0).card := by
    have := congrArg Multiset.card hp
    simp only [Multiset.card_map, Multiset.card_add, Multiset.card_replicate, card_val] at this
    omega
  -- the parity
  have odd : ∀ a ∈ R, (f0 a : ZMod 2) ≠ 0 → Even (W.filter fun x => p x = a).card := by
    intro a _ ha
    have au : a ≠ u := fun c' => ha (by rw [c', fu, Int.cast_zero])
    have av' : a ≠ v := fun c' => ha (by
      rw [c', fv]
      exact (ZMod.intCast_zmod_eq_zero_iff_dvd M 2).2 (by exact_mod_cast Meven))
    have : W.filter (fun x => p x = a) = K.filter (fun x => p x = a) := by
      ext x
      rw [split]
      simp only [mem_filter, mem_union]
      constructor
      · rintro ⟨(c' | c') | c', e⟩
        · exact absurd ((pu x c').symm.trans e) au.symm
        · exact absurd ((pv x c').symm.trans e) av'.symm
        · exact ⟨c', e⟩
      · exact fun c' => ⟨Or.inr c'.1, c'.2⟩
    rw [this]
    by_cases c' : a ∈ Cn
    · rw [two a c']; exact even_two
    · rw [filter_eq_empty_iff.2, card_empty]
      · exact Even.zero
      · intro x hx e
        exact c' (e ▸ pK x hx)
  have par : 2 ∣ (∑ y ∈ Y0, y) + ∑ d ∈ D0, d :=
    parity_of_star G hn hl (by rw [TwoStars.star G part RW out odd, star0])
  -- all together
  have nN : 32 ≤ n := by
    have : (32:ℝ) ≤ n := le_trans (by norm_num) n0
    exact_mod_cast this
  have Ry : Ready M (n / 8 : ℕ) Z (Cn.image f0) Y0 D0 Wu.card Wv.card := by
    refine ⟨Meven, by omega, zone, Yr, Dr, ?_, by omega, by omega, by omega, αu, αv, evenu, par, ?_, ?_, ?_, ?_⟩
    · intro a ha
      obtain ⟨x, hx, rfl⟩ := mem_image.1 ha
      exact Cr x hx
    · exact fun y0 hy d0 hd h1 h2 => enoughC d0 hd _ (feven y0 hy d0 hd h1 h2)
    · exact fun y0 hy d0 hd h1 h2 => enoughC d0 hd _ (ffirst y0 hy d0 hd h1 h2)
    · exact fun y0 hy d0 hd h1 h2 x hx h3 h4 => enoughC d0 hd _ (fsecond y0 hy d0 hd h1 h2 x hx h3 h4)
    · intro a ha
      have := fcherry a ha
      have : (100:ℝ) * qP c n + 100 < ε ^ 2 * n / 5 := by
        have h3 : ε ^ 3 * n ≤ ε ^ 2 * n / 2000 := by
          have : ε * (ε ^ 2 * n) ≤ 1/2000 * (ε ^ 2 * n) :=
            mul_le_mul_of_nonneg_right e1 (mul_nonneg (epos 2).le nR.le)
          nlinarith only [this]
        have := en 2 (by norm_num)
        linarith
      rw [Cc]
      exact_mod_cast (show (100:ℝ) * qP c n + 100 < (candCherry M Z a).card by linarith)
  exact graceful_of_ready G part Ry hn hl hp

/-- **The theorem, from the one open hypothesis.** -/
theorem twoStars_of_good (H : GoodExists) : TwoStarsStatement := by
  intro γ γ0 γ1
  obtain ⟨c₁, c10, H⟩ := H γ γ0 γ1
  set c := min c₁ (γ / 6400) with hc
  have c0 : 0 < c := lt_min c10 (by positivity)
  obtain ⟨n₀, H⟩ := H c c0 (min_le_left _ _)
  obtain ⟨n₁, B⟩ := eventually_atTop.1 (big_eventually (γ := γ/16) (by positivity) (by linarith) c0
    ((min_le_right _ _).trans (by linarith)))
  refine ⟨c, c0, max n₀ n₁, ?_⟩
  intro V _ _ G _ T hn u v uv lu lv two deg iu iv
  rcases H V G T ((le_max_left _ _).trans hn) u v uv lu lv two deg iu iv with ⟨⟨g⟩⟩ | ⟨⟨g⟩⟩
  · exact graceful_of_good G T (B _ ((le_max_right _ _).trans hn)) lu lv g
  · exact graceful_of_good G T (B _ ((le_max_right _ _).trans hn)) lv lu g

end TwoStars
