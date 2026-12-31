import TwoStars.Params
import TwoStars.TreeData
import TwoStars.PlaceS

/-!
# One tree: the start and the placing of `S`
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- the size of the largest subtree not cut -/
noncomputable def LP (γ : ℝ) (n : ℕ) : ℕ := ⌊(n:ℝ) ^ (1/2 - γ)⌋₊

/-- everything that is fixed by the tree, and what is assumed of it -/
structure Ctx (u v : V) (c γ : ℝ) where
  large : Large c γ (Fintype.card V)
  γ0 : 0 < γ
  tree : G.IsTree
  D : TreeData G u v (LP γ (Fintype.card V)) (qP c (Fintype.card V))
  uv : u ≠ v
  lu : (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G u
  lv : (Fintype.card V : ℝ) ^ (1 - c) ≤ leaves G v
  deg : ∀ w, w ≠ u → w ≠ v → (G.degree w : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ)
  iu : (inner G u : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ)
  iv : (inner G v : ℝ) ≤ (Fintype.card V : ℝ) ^ (1 / 2 - 2 * γ)

namespace Ctx

variable {G} {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)
include X

abbrev nV (_ : Ctx G u v c γ) : ℕ := Fintype.card V
def Sc : Finset V := X.D.R.closure X.D.A
def Kl : Finset V := X.D.Cn.biUnion X.D.two
def Xl : Finset V := lvs G u ∪ lvs G v ∪ X.Kl
def tp : Finset V := X.D.R.tops X.D.cut.S'
def pc (t : V) : Finset V := X.D.R.piece X.D.cut.S' t
/-- the number of non-special nodes of the rest -/
def m : ℕ := ∑ t ∈ X.tp, (X.pc t).card + (X.Sc \ X.D.F.E).card
noncomputable def B : Start := startB X.D.F.M c X.nV X.m (outO X.D.F.O)
noncomputable def n' : ℝ := nP X.D.F.M c X.nV
noncomputable def Gs : Finset ℤ := X.D.F.Sp.image X.D.F.g ∪ midR X.D.F.M
/-- leaves of `u` outside the frame -/
def uc : ℕ := (lvs G u \ X.D.F.Sp).card

theorem S'_eq : X.D.cut.S' = X.Sc ∪ X.Xl := rfl

theorem lvs_disj : Disjoint (lvs G u) (lvs G v) := by
  refine disjoint_left.2 fun x a b => ?_
  obtain ⟨a1, d⟩ := (mem_lvs G).1 a
  obtain ⟨b1, _⟩ := (mem_lvs G).1 b
  exact X.uv (deg_one_only G d a1.symm b1.symm)

theorem n_eq : (X.nV : ℝ) = (Fintype.card V : ℝ) := rfl

theorem rpow_lv : (X.nV:ℝ) ^ (1 - c) = X.nV / Xp c X.nV := by
  have n0 : (0:ℝ) < X.nV := X.large.n0
  unfold Xp
  rw [Real.rpow_sub n0, Real.rpow_one]

/-- the pieces and the rest of `S` do not meet the removed leaves -/
theorem m_le : (X.m : ℝ) ≤ X.nV - 2 * (X.nV / Xp c X.nV) := by
  set U := (X.tp.biUnion X.pc) ∪ (X.Sc \ X.D.F.E) with hU
  have d1 : Disjoint (X.tp.biUnion X.pc) (X.Sc \ X.D.F.E) := by
    refine disjoint_left.2 fun z hz h => ?_
    obtain ⟨t, _, hz⟩ := mem_biUnion.1 hz
    exact X.D.cut.not_mem_of_piece hz (mem_union_left _ (Finset.mem_sdiff.1 h).1)
  have cU : U.card = X.m := by
    rw [hU, card_union_of_disjoint d1, card_biUnion (show (X.tp : Set V).PairwiseDisjoint X.pc from X.D.R.piece_disjoint _)]
    rfl
  have d2 : Disjoint U (lvs G u ∪ lvs G v) := by
    refine disjoint_left.2 fun z hz h => ?_
    have zX : z ∈ X.Xl := mem_union_left _ h
    rcases mem_union.1 hz with hz | hz
    · obtain ⟨t, _, hz⟩ := mem_biUnion.1 hz
      exact X.D.cut.not_mem_of_piece hz (mem_union_right _ zX)
    · exact disjoint_left.1 X.D.cut.dis zX (Finset.mem_sdiff.1 hz).1
  have h := card_le_univ (U ∪ (lvs G u ∪ lvs G v))
  rw [card_union_of_disjoint d2, card_union_of_disjoint X.lvs_disj, cU] at h
  have h' : (X.m:ℝ) + ((leaves G u : ℝ) + leaves G v) ≤ X.nV := by
    unfold nV leaves
    exact_mod_cast h
  have a := X.lu
  have b := X.lv
  change (X.nV:ℝ)^(1-c) ≤ _ at a
  change (X.nV:ℝ)^(1-c) ≤ _ at b
  rw [X.rpow_lv] at a b
  linarith

/-- `n / (L + 1)` is at most about the square root -/
theorem div_L : ((X.nV / (LP γ X.nV + 1) : ℕ) : ℝ) ≤ (X.nV:ℝ) ^ (1/2 + γ) := by
  have n0 : (0:ℝ) < X.nV := X.large.n0
  have h1 : (X.nV:ℝ) ^ (1/2 - γ) ≤ (LP γ X.nV : ℝ) + 1 := by
    unfold LP
    exact (Nat.lt_floor_add_one _).le
  have p : (0:ℝ) < (X.nV:ℝ) ^ (1/2 - γ) := Real.rpow_pos_of_pos n0 _
  refine (Nat.cast_div_le).trans ?_
  push_cast
  refine (div_le_div_of_nonneg_left n0.le p h1).trans (le_of_eq ?_)
  rw [div_eq_iff p.ne', ← Real.rpow_add n0]
  ring_nf
  rw [Real.rpow_one]

/-- a small power of `n` times `n^{1/2+γ}` is still below `n` -/
theorem sqrt_small : Xp c X.nV ^ 1000 * (X.nV:ℝ) ^ (1/2 + γ) ≤ X.nV := by
  have n0 : (0:ℝ) < X.nV := X.large.n0
  have n1 : (1:ℝ) ≤ X.nV := X.large.n1
  have h : Xp c X.nV ^ 1000 ≤ (X.nV:ℝ) ^ (1/10 : ℝ) := by
    refine X.large.Xpow_le 1000 _ ?_
    have := X.large.c1
    push_cast; linarith
  have h2 : (X.nV:ℝ) ^ (1/10:ℝ) * (X.nV:ℝ) ^ (1/2+γ) ≤ (X.nV:ℝ) ^ (1:ℝ) := by
    rw [← Real.rpow_add n0]
    refine Real.rpow_le_rpow_of_exponent_le n1 ?_
    have := X.large.γ1
    linarith
  rw [Real.rpow_one] at h2
  exact (mul_le_mul_of_nonneg_right h (Real.rpow_nonneg n0.le _)).trans h2

/-- `S` is tiny -/
theorem S_small : (X.Sc.card : ℝ) * Xp c X.nV ^ 990 ≤ X.nV := by
  have n0 : (0:ℝ) < X.nV := X.large.n0
  have X0 := X.large.X0
  have h : X.Sc.card ≤ 2 * (X.nV / (LP γ X.nV + 1) + 4) := X.D.cS
  have h' : (X.Sc.card:ℝ) ≤ 2 * (((X.nV / (LP γ X.nV + 1) : ℕ) : ℝ) + 4) := by exact_mod_cast h
  have one : (1:ℝ) ≤ (X.nV:ℝ) ^ (1/2 + γ) := Real.one_le_rpow X.large.n1 (by have := X.γ0; linarith)
  have h2 : (X.Sc.card:ℝ) ≤ 10 * (X.nV:ℝ) ^ (1/2 + γ) := by
    have := X.div_L
    linarith
  have ten : (10:ℝ) ≤ Xp c X.nV ^ 10 :=
    le_trans (by norm_num) (le_trans X.large.X_le (le_trans (le_of_eq (pow_one _).symm)
      (pow_le_pow_right₀ X.large.X1 (by norm_num))))
  refine le_trans ?_ X.sqrt_small
  have e : Xp c X.nV ^ 1000 = Xp c X.nV ^ 10 * Xp c X.nV ^ 990 := by rw [← pow_add]
  rw [e]
  have := mul_le_mul_of_nonneg_right (h2.trans (mul_le_mul_of_nonneg_right ten (by positivity)))
    (pow_nonneg X0.le 990)
  linarith [show Xp c X.nV ^ 10 * (X.nV:ℝ) ^ (1/2+γ) * Xp c X.nV ^ 990
    = Xp c X.nV ^ 10 * Xp c X.nV ^ 990 * (X.nV:ℝ) ^ (1/2+γ) by ring]

theorem frame_g {w : V} (h : w ∈ X.D.F.Sp) : 0 ≤ X.D.F.g w ∧ X.D.F.g w ≤ X.D.F.M + 3 := by
  have m : X.D.F.g w ∈ X.D.F.Sp.image X.D.F.g := mem_image_of_mem _ h
  rw [X.D.F.nums] at m
  have lo := X.D.F.lo
  have hi := X.D.F.hi
  have M0 : 0 ≤ X.D.F.M := by
    have := X.large.n_big
    have : (10:ℤ)^60 ≤ (Fintype.card V : ℤ) := by
      have h : ((10:ℤ)^60 : ℝ) ≤ (Fintype.card V : ℝ) := by push_cast; exact this
      exact_mod_cast h
    have : (100:ℤ) ≤ (10:ℤ)^60 := by norm_num
    omega
  have M100 : 100 ≤ X.D.F.M := by
    have := X.large.n_big
    have : (10:ℤ)^60 ≤ (Fintype.card V : ℤ) := by
      have h : ((10:ℤ)^60 : ℝ) ≤ (Fintype.card V : ℝ) := by push_cast; exact this
      exact_mod_cast h
    have : (200:ℤ) ≤ (10:ℤ)^60 := by norm_num
    omega
  rcases mem_union.1 m with m | m
  · rcases mem_union.1 m with m | m
    · simp only [mem_insert, mem_singleton] at m
      omega
    · obtain ⟨a, b⟩ := mem_Ico.1 m
      omega
  · rcases X.D.F.O2 with e | e <;> rw [e] at m
    · exact absurd m (notMem_empty _)
    · simp only [mem_insert, mem_singleton] at m
      omega

theorem M_big : 10^50 ≤ X.D.F.M := by
  have := X.large.n_big
  have h : (10:ℤ)^60 ≤ (Fintype.card V : ℤ) := by
    have h : ((10:ℤ)^60 : ℝ) ≤ (Fintype.card V : ℝ) := by push_cast; exact this
    exact_mod_cast h
  have lo := X.D.F.lo
  have : (10:ℤ)^50 + 4 ≤ (10:ℤ)^60 := by norm_num
  omega

theorem reg : Reg X.B (PP c X.nV) (sR X.nV) (τR γ X.nV) X.nV X.n' ∧ Setup1 X.B (midR X.D.F.M) (PP c X.nV) :=
  X.large.start (m := X.m) X.D.F.even X.D.F.lo X.D.F.hi _ (card_outO _) X.m_le

/-- what the start gives for this tree -/
def Facts (ω : X.B.Ω) : Prop :=
  StartFacts X.B (midR X.D.F.M) X.Gs (PP c X.nV) (τR γ X.nV) X.nV X.n' (qP c X.nV) ((X.nV / 8 : ℕ) : ℤ) X.uc ω

theorem qn : ((qP c X.nV : ℕ) : ℝ) ≤ X.n' := by
  have h1 := X.large.q_hi
  have h2 := X.reg.1.n'lo
  have h3 := X.large.cmp 0 3 100 (by norm_num) (by norm_num) (by norm_num)
  rw [pow_zero, div_one] at h3
  have h4 := X.large.n_big
  linarith

theorem exists_start : ∃ ω : X.B.Ω, X.Facts ω := by
  refine start_one (Gs := X.Gs) X.reg.1 X.reg.2 _ X.qn _ rfl (fun g hg => ?_) (card_outO _) X.uc
  have M := X.M_big
  have : (100:ℤ) ≤ 10^50 := by norm_num
  rcases mem_union.1 hg with h | h
  · obtain ⟨w, hw, rfl⟩ := mem_image.1 h
    exact X.frame_g hw
  · have := mem_midR h
    change 0 ≤ g ∧ g ≤ X.D.F.M + 3
    omega

/-! ## Placing `S` -/

/-- an edge of the tree goes from a node to its parent -/
theorem inside_card (W : Finset V) : (inside G W).card ≤ W.card := by
  have sub : inside G W ⊆ W.image fun a => s(a, X.D.R.par a) := by
    intro d hd
    obtain ⟨de, dW⟩ := mem_filter.1 hd
    induction d using Sym2.ind with
    | _ a b =>
      have ab : G.Adj a b := by simpa using de
      rcases (X.D.cut.adj a b).1 ab with ⟨_, p⟩ | ⟨_, p⟩
      · exact mem_image.2 ⟨a, dW a (by simp), by rw [p]⟩
      · exact mem_image.2 ⟨b, dW b (by simp), by rw [p, Sym2.eq_swap]⟩
  exact (card_le_card sub).trans card_image_le

/-- the nodes of `S` to be placed, the deepest first -/
noncomputable def lS : List V := (X.Sc \ X.D.F.E).toList.mergeSort (fun a b => decide (X.D.R.d b ≤ X.D.R.d a))

theorem lS_perm : X.lS.Perm (X.Sc \ X.D.F.E).toList := List.mergeSort_perm _ _

theorem mem_lS {x : V} : x ∈ X.lS ↔ x ∈ X.Sc ∧ x ∉ X.D.F.E := by
  rw [X.lS_perm.mem_iff, mem_toList, Finset.mem_sdiff]

theorem lS_nodup : X.lS.Nodup := X.lS_perm.nodup_iff.2 (nodup_toList _)

theorem lS_sorted : X.lS.Pairwise (fun a b => X.D.R.d b ≤ X.D.R.d a) := by
  have := List.pairwise_mergeSort (le := fun a b => decide (X.D.R.d b ≤ X.D.R.d a))
    (fun a b c h h' => by simp only [decide_eq_true_eq] at *; omega)
    (fun a b => by simp only [Bool.or_eq_true, decide_eq_true_eq]; omega) (X.Sc \ X.D.F.E).toList
  exact this.imp (fun h => by simpa using h)

theorem lS_sp {x : V} (h : x ∈ X.lS) : x ∉ X.D.F.Sp := by
  obtain ⟨xS, xE⟩ := X.mem_lS.1 h
  intro sp
  have nx : x ∈ X.Xl := by
    rcases X.D.F.leaf x sp xE with l | l
    · exact mem_union_left _ (mem_union_left _ ((mem_lvs G).2 ⟨l.1, l.2⟩))
    · exact mem_union_left _ (mem_union_right _ ((mem_lvs G).2 ⟨l.1, l.2⟩))
  exact disjoint_left.1 X.D.cut.dis nx xS

theorem few_nbr (x : V) (s : List V) (h : (x :: s) <:+ X.lS) :
    (nbrIn G (X.D.F.Sp ∪ s.toFinset) x).card ≤ 5 := by
  have xl : x ∈ X.lS := h.subset List.mem_cons_self
  obtain ⟨xS, xE⟩ := X.mem_lS.1 xl
  have sorted := X.lS_sorted.sublist h.sublist
  rw [List.pairwise_cons] at sorted
  have sub : nbrIn G (X.D.F.Sp ∪ s.toFinset) x ⊆ insert (X.D.R.par x) X.D.F.E := by
    intro y hy
    obtain ⟨m, a⟩ := mem_filter.1 hy
    rw [mem_insert]
    rcases mem_union.1 m with m | m
    · refine Or.inr (by_contra fun yE => ?_)
      have key : ∀ h, LeafAt G h y → x = h := fun h l => deg_one_only G l.2 a.symm l.1.symm
      rcases X.D.F.leaf y m yE with l | l
      · exact xE (key _ l ▸ X.D.F.uE)
      · exact xE (key _ l ▸ X.D.F.vE)
    · have d := sorted.1 y (List.mem_toFinset.1 m)
      rcases (X.D.cut.adj x y).1 a with ⟨_, p⟩ | ⟨yr, p⟩
      · exact Or.inl p.symm
      · have := X.D.R.d_par y yr
        rw [p] at this
        omega
  refine (card_le_card sub).trans ((card_insert_le _ _).trans ?_)
  have := X.D.F.cE
  omega

set_option maxRecDepth 20000 in
theorem place_S {ω : X.B.Ω} (F : X.Facts ω) :
    ∃ f : V → ℤ, Proper G (X.D.F.Sp ∪ X.Sc) f ∧ (∀ t ∈ X.D.F.Sp, f t = X.D.F.g t)
      ∧ (∀ x ∈ X.Sc, x ∉ X.D.F.E → f x ∈ midR X.D.F.M ∧ X.B.avail ω (false, f x) ∧ f x % 2 = 0)
      ∧ ∀ a ∈ X.D.F.Sp ∪ X.Sc, ∀ b ∈ X.D.F.Sp ∪ X.Sc, G.Adj a b → ¬ (a ∈ X.D.F.Sp ∧ b ∈ X.D.F.Sp)
          → X.B.avail ω (true, |f a - f b|) := by
  set C : V → List ℤ → Finset ℤ := fun _ gs => (room X.B gs 0).filter fun y => X.B.usable gs ω y with hC
  have un : X.D.F.Sp ∪ X.lS.toFinset = X.D.F.Sp ∪ X.Sc := by
    ext x
    rw [mem_union, mem_union, List.mem_toFinset, X.mem_lS]
    constructor
    · rintro (h | ⟨h, _⟩)
      exacts [Or.inl h, Or.inr h]
    · rintro (h | h)
      · exact Or.inl h
      by_cases c : x ∈ X.D.F.E
      exacts [Or.inl (X.D.F.ES c), Or.inr ⟨h, c⟩]
  have big : ∀ x ∈ X.lS, ∀ gs : List ℤ, gs.Nodup → gs.length ≤ 5 → (∀ g ∈ gs, g ∈ X.Gs) →
      X.D.F.Sp.card + X.lS.length + 10 * (inside G (X.D.F.Sp ∪ X.lS.toFinset)).card + 25 < (C x gs).card := by
    intro x _ gs _ len mem
    have h1 : ((C x gs).card : ℝ) = X.B.count gs (room X.B gs 0) ω := by
      unfold Start.count
      rw [hC, sum_boole]
    have h2 := F.room gs len mem 0 (Or.inl rfl)
    rw [← h1] at h2
    have lenS : X.lS.length ≤ X.Sc.card := by
      rw [X.lS_perm.length_eq, length_toList]
      exact card_le_card sdiff_subset
    have ins := X.inside_card (X.D.F.Sp ∪ X.lS.toFinset)
    rw [un] at ins ⊢
    have cu := (card_union_le X.D.F.Sp X.Sc).trans (Nat.add_le_add_right X.D.F.cS _)
    have nat : X.D.F.Sp.card + X.lS.length + 10 * (inside G (X.D.F.Sp ∪ X.Sc)).card + 25 ≤ 11 * X.Sc.card + 113 := by
      have := X.D.F.cS
      omega
    have lt : ((11 * X.Sc.card + 113 : ℕ) : ℝ) < (C x gs).card := by
      refine lt_of_lt_of_le ?_ h2
      have X0 := X.large.X0
      have n0 := X.large.n0
      have ξlo : 1 / Xp c X.nV ^ 12 ≤ X.B.ξ := by
        have n'0 : 0 < X.n' := lt_of_lt_of_le (by positivity) X.reg.1.n'lo
        change _ ≤ ((X.m:ℝ) + eps c X.nV ^ 12 * X.nV) / X.n'
        rw [le_div_iff₀ n'0, X.large.eps_eq, inv_pow, inv_mul_eq_div]
        have h := mul_le_mul_of_nonneg_left X.reg.1.n'hi (show 0 ≤ 1 / Xp c X.nV ^ 12 from div_nonneg zero_le_one (pow_nonneg X0.le _))
        rw [one_div_mul_eq_div (Xp c X.nV ^ 12) (X.nV:ℝ)] at h
        linarith [Nat.cast_nonneg (α := ℝ) X.m]
      have q : (1 / Xp c X.nV ^ 12 / 2)^6 * ((X.nV:ℝ) / 8) / 2 = X.nV / (1024 * Xp c X.nV ^ 72) := by
        rw [div_pow, div_pow, one_pow, ← pow_mul]; norm_num; ring
      have le : X.nV / (1024 * Xp c X.nV ^ 72) ≤ (X.B.ξ/2)^6 * ((X.nV:ℝ) / 8) / 2 := by
        rw [← q]
        have h0 : 0 ≤ 1 / Xp c X.nV ^ 12 / 2 := div_nonneg (div_nonneg zero_le_one (pow_nonneg X0.le _)) (by norm_num)
        have := pow_le_pow_left₀ h0 (div_le_div_of_nonneg_right ξlo (by norm_num : (0:ℝ) ≤ 2)) 6
        exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right this (by positivity)) (by norm_num)
      refine lt_of_lt_of_le ?_ le
      have S := X.S_small
      have big := X.large.nX_big 100 (by norm_num)
      have thousand : (10:ℝ)^6 ≤ Xp c X.nV := le_trans (by norm_num) X.large.X_le
      rw [lt_div_iff₀ (by positivity)]
      push_cast
      have e1 : (X.Sc.card:ℝ) * Xp c X.nV ^ 72 * 10^6 ≤ X.nV := by
        refine le_trans ?_ S
        have h : Xp c X.nV ^ 72 * 10^6 ≤ Xp c X.nV ^ 990 := by
          refine (mul_le_mul_of_nonneg_left thousand (pow_nonneg X0.le _)).trans ?_
          rw [← pow_succ]
          exact pow_le_pow_right₀ X.large.X1 (by norm_num)
        have := mul_le_mul_of_nonneg_left h (Nat.cast_nonneg (α := ℝ) X.Sc.card)
        linarith
      have e2 : Xp c X.nV ^ 72 * 10^6 ≤ X.nV := by
        refine le_trans ?_ (X.large.X_n 73 (by norm_num))
        rw [pow_succ (Xp c X.nV) 72]
        exact mul_le_mul_of_nonneg_left thousand (pow_nonneg X0.le _)
      have p : (0:ℝ) ≤ (X.Sc.card:ℝ) * Xp c X.nV ^ 72 := mul_nonneg (Nat.cast_nonneg _) (pow_nonneg X0.le _)
      have p' : (0:ℝ) < Xp c X.nV ^ 72 := pow_pos X0 _
      nlinarith
    have : 11 * X.Sc.card + 113 < (C x gs).card := by exact_mod_cast lt
    omega
  obtain ⟨f, P, off, got⟩ := place_list G X.D.F.Sp X.D.F.g X.D.F.proper X.lS X.lS_nodup (fun x => X.lS_sp) X.few_nbr
    (fun _ => midR X.D.F.M) X.Gs (fun t ht => mem_union_left _ (mem_image_of_mem _ ht))
    (fun _ _ => subset_union_right) C
    (fun x gs => by
      intro y hy
      obtain ⟨h, _⟩ := mem_filter.1 hy
      exact (mem_filter.1 h).1) big
  rw [un] at P
  have offSp : ∀ t ∈ X.D.F.Sp, f t = X.D.F.g t := fun t ht => off t fun c => X.lS_sp c ht
  have gotS : ∀ x ∈ X.lS, f x ∈ midR X.D.F.M ∧ X.B.avail ω (false, f x) ∧ f x % 2 = 0 := by
    intro x hx
    obtain ⟨gs, _, _, m, _⟩ := got x hx
    obtain ⟨h, us⟩ := mem_filter.1 m
    exact ⟨(mem_filter.1 h).1, us _ (mem_insert_self _ _), (mem_filter.1 h).2.1⟩
  refine ⟨f, P, offSp, fun x xS xE => gotS x (X.mem_lS.2 ⟨xS, xE⟩), ?_⟩
  -- every edge with an end being placed
  have edge : ∀ x ∈ X.lS, ∀ t, G.Adj x t → (t ∈ X.D.F.Sp ∨ ∃ s, (x :: s) <:+ X.lS ∧ t ∈ s) →
      X.B.avail ω (true, |f x - f t|) := by
    intro x hx t a ht
    obtain ⟨gs, _, _, m, hF, s', suf', e⟩ := got x hx
    obtain ⟨_, us⟩ := mem_filter.1 m
    have tg : f t ∈ gs := by
      rcases ht with h | ⟨s, suf, h⟩
      · exact hF t (mem_filter.2 ⟨h, a⟩)
      · have ss : s = s' := by
          have h1 := List.suffix_iff_eq_drop.1 suf
          have h2 := List.suffix_iff_eq_drop.1 suf'
          have key : ∀ s₁ s₂ : List V, (x :: s₁) <:+ X.lS → (x :: s₂) <:+ X.lS → s₁.length ≤ s₂.length →
              s₁ = s₂ := by
            intro s₁ s₂ a b le
            have sub : (x :: s₁) <:+ (x :: s₂) := List.suffix_of_suffix_length_le a b (by simpa using le)
            rcases List.suffix_cons_iff.1 sub with h | h
            · exact (List.cons.inj h).2
            have : x ∈ s₂ := h.subset List.mem_cons_self
            have nd := X.lS_nodup.sublist b.sublist
            exact absurd this (List.nodup_cons.1 nd).1
          rcases le_total s.length s'.length with le | le
          · exact key s s' suf suf' le
          · exact (key s' s suf' suf le).symm
        rw [e]
        refine List.mem_map.2 ⟨t, ?_, rfl⟩
        rw [mem_toList]
        exact mem_filter.2 ⟨mem_union_right _ (List.mem_toFinset.2 (ss ▸ h)), a⟩
    refine us _ (mem_insert_of_mem (List.mem_toFinset.2 (List.mem_map.2 ⟨f t, tg, rfl⟩)))
  -- of two placed nodes one is earlier
  have order : ∀ a b : V, a ∈ X.lS → b ∈ X.lS → a ≠ b →
      (∃ s, (a :: s) <:+ X.lS ∧ b ∈ s) ∨ (∃ s, (b :: s) <:+ X.lS ∧ a ∈ s) := by
    intro a b ha hb ne
    obtain ⟨l1, l2, e⟩ := List.append_of_mem ha
    have sa : (a :: l2) <:+ X.lS := ⟨l1, e.symm⟩
    rw [e, List.mem_append, List.mem_cons] at hb
    rcases hb with h | h | h
    · refine Or.inr ?_
      obtain ⟨l3, l4, e'⟩ := List.append_of_mem h
      refine ⟨l4 ++ a :: l2, ⟨l3, ?_⟩, List.mem_append_right _ List.mem_cons_self⟩
      rw [e, e']; simp
    · exact absurd h.symm ne
    · exact Or.inl ⟨l2, sa, h⟩
  intro a ha b hb ab notF
  have inl : ∀ a ∈ X.D.F.Sp ∪ X.Sc, a ∉ X.D.F.Sp → a ∈ X.lS := by
    intro a ha n
    rcases mem_union.1 ha with h | h
    · exact absurd h n
    · exact X.mem_lS.2 ⟨h, fun c => n (X.D.F.ES c)⟩
  by_cases ca : a ∈ X.D.F.Sp
  · have cb : b ∉ X.D.F.Sp := fun cb => notF ⟨ca, cb⟩
    rw [abs_sub_comm]
    exact edge b (inl b hb cb) a ab.symm (Or.inl ca)
  by_cases cb : b ∈ X.D.F.Sp
  · exact edge a (inl a ha ca) b ab (Or.inl cb)
  rcases order a b (inl a ha ca) (inl b hb cb) ab.ne with h | h
  · exact edge a (inl a ha ca) b ab (Or.inr h)
  · rw [abs_sub_comm]
    exact edge b (inl b hb cb) a ab.symm (Or.inr h)

end Ctx

end TwoStars
