import Mathlib
import SmallPower.Regular
import SmallPower.Arrange

/-!
# The sets sorted into families (section 4, Lemma 2)
-/

open Finset

namespace SmallPower

/-! ## The constants: all of them polynomials in `λ` -/

namespace K

variable (D l : ℕ)

def R : ℕ := (D + 1) * (l + 1)
def r : ℕ := (5 * R D l) ^ (2 ^ (D + 1))
def L : ℕ := r D l * 2 ^ (D + 5) * l
def Q : ℕ := 1000 * R D l * r D l ^ 2 * L D l ^ 2 * l
def N0 : ℕ := 4 * Q D l ^ (3 * D + 10)

variable {D l}

theorem R2 (l1 : 1 ≤ l) : 2 ≤ R D l := by
  unfold R
  exact le_trans (by omega : 2 ≤ 1 * (l + 1)) (Nat.mul_le_mul (by omega) le_rfl)

theorem r1 (l1 : 1 ≤ l) : 1 ≤ r D l := Nat.one_le_pow _ _ (by have := R2 (D := D) l1; omega)

theorem L1 (l1 : 1 ≤ l) : 1 ≤ L D l :=
  Nat.one_le_iff_ne_zero.2 (by
    unfold L
    have := r1 (D := D) l1
    exact Nat.mul_ne_zero (Nat.mul_ne_zero (by omega) (by positivity)) (by omega))

theorem Q_big (l1 : 1 ≤ l) : 1000 ≤ Q D l := by
  unfold Q
  have h1 := R2 (D := D) l1
  have h2 := r1 (D := D) l1
  have h3 := L1 (D := D) l1
  calc 1000 = 1000 * 1 * 1 ^ 2 * 1 ^ 2 * 1 := by norm_num
    _ ≤ _ := by
      gcongr
      omega

theorem rQ (l1 : 1 ≤ l) : r D l ≤ Q D l := by
  unfold Q
  have h1 := R2 (D := D) l1
  have h3 := L1 (D := D) l1
  calc r D l = 1 * 1 * r D l * 1 * 1 := by ring
    _ ≤ _ := by
      gcongr
      · omega
      · omega
      · exact Nat.le_self_pow two_ne_zero _
      · exact Nat.one_le_pow _ _ h3

theorem N0_r (l1 : 1 ≤ l) : 4 * r D l ≤ N0 D l := by
  unfold N0
  exact Nat.mul_le_mul le_rfl ((rQ l1).trans (Nat.le_self_pow (by omega) _))

end K

/-! ## One height -/

section Extract

variable {ι : Type} [DecidableEq ι] {d : ℕ} (v : ι → Fin d → ℤ)

/-- no linear function of `v` sits on a few of the sets of `F` -/
def Reg (L : ℝ) (F : Finset ι) : Prop :=
  ∀ a : Fin d → ℝ, ∀ i ∈ F, lin v a i ^ 2 ≤ L / F.card * ∑ w ∈ F, lin v a w ^ 2

/-- families are taken out as long as `N0` sets are left -/
theorem extract (N0 L B n D l : ℕ) (hL : L = K.r D l * 2 ^ (D + 5) * l) (l1 : 1 ≤ l) (dr : d ≤ K.r D l)
    (N0r : 4 * K.r D l ≤ N0) (hn : n ≤ 2 ^ l) (hB : B ≤ n ^ (2 ^ (D + 1))) :
    ∀ k (P : Finset ι), P.card ≤ n → P.card < N0 * 2 ^ k → (∀ i ∈ P, ∀ j, |v i j| ≤ B) →
      ∃ (fs : List (Finset ι)) (Z : Finset ι), Z ⊆ P ∧ Z.card ≤ N0 ∧ fs.length ≤ k ∧
        (∀ F ∈ fs, F ⊆ P ∧ N0 ≤ 2 * F.card ∧ Reg v L F ∧ Disjoint F Z) ∧ fs.Pairwise Disjoint ∧
        ∀ w ∈ P, w ∈ Z ∨ ∃ F ∈ fs, w ∈ F := by
  intro k
  have r1 := K.r1 (D := D) l1
  induction k with
  | zero =>
    intro P _ small _
    rw [pow_zero, mul_one] at small
    exact ⟨[], P, Subset.refl _, small.le, le_rfl, fun F h => absurd h List.not_mem_nil, List.Pairwise.nil,
      fun w hw => Or.inl hw⟩
  | succ k ih =>
    intro P Pn small ent
    by_cases c : P.card < N0
    · exact ⟨[], P, Subset.refl _, c.le, Nat.zero_le _, fun F h => absurd h List.not_mem_nil, List.Pairwise.nil,
        fun w hw => Or.inl hw⟩
    rw [not_lt] at c
    have L0 : (0:ℝ) < L := by
      rw [hL]
      have : 0 < K.r D l * 2 ^ (D + 5) * l :=
        Nat.mul_pos (Nat.mul_pos (by omega) (by positivity)) (by omega)
      exact_mod_cast this
    obtain ⟨F, FP, count, good⟩ := regular v P B ent L L0
    have Pc : 4 * K.r D l ≤ P.card := N0r.trans c
    have P0 : 0 < P.card := by omega
    -- at most half are thrown out
    have lg : Real.log (P.card * (B : ℝ) ^ 2) ≤ 2 ^ (D + 2) * l := by
      rcases Nat.eq_zero_or_pos B with z | z
      · rw [z]; simp
      have h1 : P.card * B ^ 2 ≤ 2 ^ (l * (1 + 2 ^ (D + 2))) := by
        have h2 : P.card * B ^ 2 ≤ n ^ (1 + 2 ^ (D + 2)) := by
          have h3 : B ^ 2 ≤ n ^ (2 ^ (D + 2)) := by
            refine (Nat.pow_le_pow_left hB 2).trans (le_of_eq ?_)
            rw [← pow_mul, ← pow_succ]
          rw [pow_add, pow_one]
          exact Nat.mul_le_mul Pn h3
        rw [pow_mul]
        exact h2.trans (Nat.pow_le_pow_left hn _)
      have h1' : (P.card:ℝ) * (B : ℝ) ^ 2 ≤ 2 ^ (l * (1 + 2 ^ (D + 2))) := by exact_mod_cast h1
      have pos : (0:ℝ) < P.card * (B : ℝ) ^ 2 := by
        have : (0:ℝ) < B := by exact_mod_cast z
        have : (0:ℝ) < P.card := by exact_mod_cast P0
        positivity
      refine (Real.log_le_log pos h1').trans ?_
      rw [Real.log_pow]
      push_cast
      have l2 : Real.log 2 ≤ 7 / 10 := by
        have := Real.log_two_lt_d9
        linarith
      have l20 : 0 ≤ Real.log 2 := Real.log_nonneg one_le_two
      have p4 : (4:ℝ) ≤ 2 ^ (D + 2) := by
        rw [pow_add]
        have : (1:ℝ) ≤ 2 ^ D := one_le_pow₀ one_le_two
        nlinarith
      have l0 : (0:ℝ) ≤ l := Nat.cast_nonneg _
      have key : (1 + (2:ℝ) ^ (D + 2)) * Real.log 2 ≤ 2 ^ (D + 2) := by
        refine (mul_le_mul_of_nonneg_left l2 (by positivity)).trans ?_
        linarith
      rw [mul_assoc, mul_comm ((2:ℝ) ^ (D + 2)) (l:ℝ)]
      exact mul_le_mul_of_nonneg_left key l0
    have out : 2 * (P \ F).card ≤ P.card := by
      have dR : (d:ℝ) ≤ K.r D l := by exact_mod_cast dr
      have d0 : (0:ℝ) ≤ d := Nat.cast_nonneg _
      have rR : (0:ℝ) < K.r D l := by exact_mod_cast r1
      have lR : (1:ℝ) ≤ l := by exact_mod_cast l1
      have PR : (4:ℝ) * K.r D l ≤ P.card := by exact_mod_cast Pc
      have P0R : (0:ℝ) ≤ P.card := Nat.cast_nonneg _
      have LR : (L:ℝ) = K.r D l * 2 ^ (D + 5) * l := by rw [hL]; push_cast; ring
      have b : (d:ℝ) * Real.log (P.card * (B : ℝ) ^ 2) ≤ L / 8 := by
        have e : (L:ℝ) / 8 = K.r D l * (2 ^ (D + 2) * l) := by
          rw [LR, show D + 5 = D + 2 + 3 by omega, pow_add _ (D + 2) 3]; ring
        rw [e]
        have lg0 : 0 ≤ Real.log (P.card * (B : ℝ) ^ 2) := by
          rcases Nat.eq_zero_or_pos B with z | z
          · rw [z]; simp
          have : (1:ℝ) ≤ B := by exact_mod_cast z
          have : (1:ℝ) ≤ P.card := by exact_mod_cast P0
          exact Real.log_nonneg (by nlinarith [one_le_pow₀ (M₀ := ℝ) (n := 2) ‹(1:ℝ) ≤ B›])
        exact mul_le_mul dR lg lg0 rR.le
      have q : (P.card:ℝ) / L * (d * Real.log (P.card * (B : ℝ) ^ 2)) ≤ P.card / 8 := by
        refine (mul_le_mul_of_nonneg_left b (div_nonneg P0R L0.le)).trans (le_of_eq ?_)
        field_simp
      have : (2:ℝ) * (P \ F).card ≤ P.card := by linarith
      exact_mod_cast this
    have FPc := card_sdiff_add_card_eq_card FP
    have small' : (P \ F).card < N0 * 2 ^ k := by
      rw [pow_succ, ← mul_assoc] at small
      omega
    obtain ⟨fs, Z, ZP, Zc, len, each, pw, cover⟩ := ih (P \ F) (by omega) small'
      (fun i hi j => ent i (mem_sdiff.1 hi).1 j)
    have NF : N0 ≤ 2 * F.card := by omega
    refine ⟨F :: fs, Z, ZP.trans sdiff_subset, Zc, by simpa using len, ?_, ?_, ?_⟩
    · intro G hG
      rcases List.mem_cons.1 hG with rfl | hG
      · refine ⟨FP, NF, fun a i hi => (good i hi a).trans ?_,
          disjoint_of_subset_right ZP disjoint_sdiff⟩
        have F0 : (0:ℝ) < G.card := by exact_mod_cast (show 0 < G.card by omega)
        exact mul_le_mul_of_nonneg_right (div_le_div_of_nonneg_left L0.le F0 (by exact_mod_cast card_le_card FP))
          (sum_nonneg fun _ _ => sq_nonneg _)
      · obtain ⟨a, b, c, e⟩ := each G hG
        exact ⟨a.trans sdiff_subset, b, c, e⟩
    · refine List.pairwise_cons.2 ⟨fun G hG => ?_, pw⟩
      exact disjoint_of_subset_right (each G hG).1 disjoint_sdiff
    · intro w hw
      by_cases c : w ∈ F
      · exact Or.inr ⟨F, List.mem_cons_self, c⟩
      · rcases cover w (mem_sdiff.2 ⟨hw, c⟩) with h | ⟨G, hG, h⟩
        · exact Or.inl h
        · exact Or.inr ⟨G, List.mem_cons_of_mem _ hG, h⟩

end Extract

/-! ## All heights -/

variable {V ι : Type} [Fintype V] [DecidableEq V] [Fintype ι] [DecidableEq ι] (A : Arrangement V ι)

/-- a family with its vectors -/
structure Fam (ι : Type) where
  set : Finset ι
  ht : ℕ
  d : ℕ
  V : ι → Fin d → ℤ

/-- number of nodes of one colour in a set -/
def scolor (w : ι) (b : Bool) : ℕ := (univ.filter fun v => A.set v = w ∧ A.col v = b).card

def base (w : ι) : Fin 5 → ℤ := ![1, (scolor A w false : ℤ), (scolor A w true : ℤ), (A.e w : ℤ), (A.c w : ℤ)]

/-- the vector of a family is what Lemma 2 says -/
structure Vec (l D : ℕ) (fs : List (Fam ι)) (F : Fam ι) : Prop where
  dr : F.d ≤ K.r D l
  nonempty : K.N0 D l ≤ 2 * F.set.card
  reg : Reg F.V (K.L D l) F.set
  mem : ∀ w ∈ F.set, w ≠ A.top ∧ A.ht w = F.ht
  base : ∀ t : Fin 5, ∃ k : Fin F.d, ∀ w ∈ F.set, F.V w k = SmallPower.base A w t
  kids : ∀ G ∈ fs, G.ht < F.ht → ∀ i j : Fin G.d, ∃ k : Fin F.d, ∀ v ∈ F.set,
    F.V v k = ∑ w ∈ G.set.filter (fun w => A.par w = v), G.V w i * G.V w j

/-- the sets of heights below `h`, sorted -/
structure Sorted (l D h : ℕ) (fs : List (Fam ι)) (Z : Finset ι) : Prop where
  each : ∀ F ∈ fs, F.ht < h ∧ Vec A l D fs F ∧ Disjoint F.set Z
  disj : fs.Pairwise fun F G => Disjoint F.set G.set
  cover : ∀ w, w ≠ A.top → A.ht w < h → w ∈ Z ∨ ∃ F ∈ fs, w ∈ F.set
  Zok : ∀ z ∈ Z, z ≠ A.top ∧ A.ht z < h
  dims : ∀ F ∈ fs, F.d ≤ (5 * K.R D l) ^ (2 ^ (F.ht + 1) - 1)
  Zc : Z.card ≤ h * K.N0 D l
  len : fs.length ≤ h * (l + 1)
  entries : ∀ F ∈ fs, ∀ w ∈ F.set, ∀ k, |F.V w k| ≤ (Fintype.card V : ℤ) ^ (2 ^ (F.ht + 1) - 1)

theorem sorting (l D : ℕ) (l1 : 1 ≤ l) (ιn : Fintype.card ι ≤ Fintype.card V) (nl : Fintype.card V ≤ 2 ^ l)
    (c2 : ∀ w, w ≠ A.top → A.c w ≤ 2) (es : ∀ w, w ≠ A.top → A.e w ≤ A.s w) (n2 : 2 ≤ Fintype.card V) :
    ∀ h ≤ D, ∃ fs Z, Sorted A l D h fs Z := by
  intro h
  induction h with
  | zero =>
    intro _
    exact ⟨[], ∅, fun F h => absurd h List.not_mem_nil, List.Pairwise.nil, fun w _ h => absurd h (Nat.not_lt_zero _),
      fun z h => absurd h (notMem_empty _),
      fun F h => absurd h List.not_mem_nil, by simp, by simp, fun F h => absurd h List.not_mem_nil⟩
  | succ h ih =>
    intro hD
    obtain ⟨fs, Z, S⟩ := ih (by omega)
    set n := Fintype.card V with hn
    -- the vector of the sets of height `h`
    let J := Fin 5 ⊕ (Σ g : Fin fs.length, Fin (fs.get g).d × Fin (fs.get g).d)
    let Vh : ι → J → ℤ := fun v x => match x with
      | .inl t => base A v t
      | .inr ⟨g, i, j⟩ => ∑ w ∈ (fs.get g).set.filter (fun w => A.par w = v), (fs.get g).V w i * (fs.get g).V w j
    let d := Fintype.card J
    let eq : J ≃ Fin d := Fintype.equivFin J
    let v : ι → Fin d → ℤ := fun w k => Vh w (eq.symm k)
    have R2 := K.R2 (D := D) l1
    -- the length of the vector
    have len_R : fs.length ≤ K.R D l := by
      refine S.len.trans ?_
      unfold K.R
      exact Nat.mul_le_mul (by omega) le_rfl
    have dims : ∀ G ∈ fs, G.d ≤ K.r D l := fun G hG => (S.each G hG).2.1.dr
    have dh : d ≤ (5 * K.R D l) ^ (2 ^ (h + 1) - 1) := by
      have key : ∀ h' ≤ D, ∀ (gs : List (Fam ι)), gs.length ≤ K.R D l →
          (∀ G ∈ gs, G.d ≤ (5 * K.R D l) ^ (2 ^ h' - 1)) →
          Fintype.card (Fin 5 ⊕ (Σ g : Fin gs.length, Fin (gs.get g).d × Fin (gs.get g).d))
            ≤ (5 * K.R D l) ^ (2 ^ (h' + 1) - 1) := by
        intro h' _ gs gl gd
        rw [Fintype.card_sum, Fintype.card_sigma]
        simp only [Fintype.card_prod, Fintype.card_fin]
        set x := (5 * K.R D l) ^ (2 ^ h' - 1) with hx
        have x1 : 1 ≤ x := Nat.one_le_pow _ _ (by omega)
        have s : ∑ g : Fin gs.length, (gs.get g).d * (gs.get g).d ≤ K.R D l * (x * x) := by
          refine (sum_le_sum fun g _ => Nat.mul_le_mul (gd _ (List.get_mem _ _)) (gd _ (List.get_mem _ _))).trans ?_
          rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul]
          exact Nat.mul_le_mul gl le_rfl
        have e : (5 * K.R D l) ^ (2 ^ (h' + 1) - 1) = 5 * K.R D l * (x * x) := by
          have p1 : 1 ≤ 2 ^ h' := Nat.one_le_two_pow
          rw [hx, ← pow_add, ← pow_succ']
          congr 1
          rw [pow_succ]
          omega
        rw [e]
        have h5 : 5 ≤ 4 * K.R D l * (x * x) :=
          le_trans (by omega : 5 ≤ 4 * K.R D l * 1) (Nat.mul_le_mul le_rfl (Nat.mul_le_mul x1 x1))
        have : 5 * K.R D l * (x * x) = 4 * K.R D l * (x * x) + K.R D l * (x * x) := by ring
        omega
      -- the lengths of the earlier vectors
      refine key h (by omega) fs len_R fun G hG => (S.dims G hG).trans (Nat.pow_le_pow_right (by omega) ?_)
      have a := (S.each G hG).1
      have := Nat.pow_le_pow_right (show 0 < 2 by omega) (show G.ht + 1 ≤ h by omega)
      omega
    have dr : d ≤ K.r D l := by
      refine (show d ≤ (5 * K.R D l) ^ (2 ^ (h + 1) - 1) from dh).trans ?_
      unfold K.r
      refine Nat.pow_le_pow_right (by omega) ?_
      exact (Nat.sub_le _ _).trans (Nat.pow_le_pow_right (show 0 < 2 by omega) (show h + 1 ≤ D + 1 by omega))
    -- entries

    have n1 : (1:ℤ) ≤ n := by exact_mod_cast (show 1 ≤ n by omega)
    have ent : ∀ w, w ≠ A.top → A.ht w = h → ∀ k, |v w k| ≤ (n:ℤ) ^ (2 ^ (h + 1) - 1) := by
      intro w wt _ k
      have p1 : 1 ≤ 2 ^ (h + 1) - 1 := by
        have := Nat.pow_le_pow_right (show 0 < 2 by omega) (show 1 ≤ h + 1 by omega)
        omega
      have nle : (n:ℤ) ≤ (n:ℤ) ^ (2 ^ (h + 1) - 1) := le_self_pow₀ n1 (by omega)
      have sn : ∀ w, A.s w ≤ n := fun w => (card_filter_le _ _).trans_eq card_univ
      simp only [v]
      cases eq.symm k with
      | inl t =>
        refine le_trans ?_ nle
        have a : ∀ b, scolor A w b ≤ n := fun b => (card_filter_le _ _).trans_eq card_univ
        have c := c2 w wt
        have e := (es w wt).trans (sn w)
        have a0 := a false
        have a1 := a true
        simp only [Vh, base]
        fin_cases t <;> simp [abs_of_nonneg] <;> omega
      | inr x =>
        obtain ⟨g, i, j⟩ := x
        have hG := List.get_mem fs g
        set G := fs.get g with hGd
        have Gh := (S.each G hG).1
        set y : ℤ := (n:ℤ) ^ (2 ^ h - 1) with hy
        have y0 : 0 ≤ y := pow_nonneg (by omega) _
        have le_y : ∀ w' ∈ G.set, ∀ i, |G.V w' i| ≤ y := fun w' hw i =>
          (S.entries G hG w' hw i).trans (pow_le_pow_right₀ n1 (by
            have := Nat.pow_le_pow_right (show 0 < 2 by omega) (show G.ht + 1 ≤ h by omega)
            omega))
        have cnt : (G.set.filter fun w' => A.par w' = w).card ≤ n :=
          (card_le_univ _).trans ιn
        have e : (n:ℤ) ^ (2 ^ (h + 1) - 1) = n * (y * y) := by
          have p : 1 ≤ 2 ^ h := Nat.one_le_two_pow
          rw [hy, ← pow_add, ← pow_succ']
          congr 1
          rw [pow_succ]
          omega
        simp only [Vh, ← hGd]
        rw [e]
        refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum (g := fun _ => y * y) fun w' hw => ?_).trans ?_)
        · rw [abs_mul]
          exact mul_le_mul (le_y w' (mem_filter.1 hw).1 _) (le_y w' (mem_filter.1 hw).1 _) (abs_nonneg _) y0
        · rw [sum_const, nsmul_eq_mul]
          exact mul_le_mul_of_nonneg_right (by exact_mod_cast cnt) (mul_nonneg y0 y0)
    -- take the families out
    set Pt := univ.filter fun w => w ≠ A.top ∧ A.ht w = h with hPt
    have Pn : Pt.card ≤ n := (card_le_univ _).trans ιn
    have small : Pt.card < K.N0 D l * 2 ^ (l + 1) := by
      have N1 : 1 ≤ K.N0 D l := le_trans (by have := K.r1 (D := D) l1; omega) (K.N0_r l1)
      have : n < 2 ^ (l + 1) := lt_of_le_of_lt nl (Nat.pow_lt_pow_right one_lt_two (Nat.lt_succ_self _))
      exact lt_of_le_of_lt Pn (lt_of_lt_of_le this (Nat.le_mul_of_pos_left _ N1))
    have B : n ^ (2 ^ (h + 1) - 1) ≤ n ^ (2 ^ (D + 1)) := by
      refine Nat.pow_le_pow_right (by omega) ?_
      exact (Nat.sub_le _ _).trans (Nat.pow_le_pow_right (show 0 < 2 by omega) (show h + 1 ≤ D + 1 by omega))
    obtain ⟨sets, Z', ZP, Zc, len, each, pw, cover⟩ := extract v (K.N0 D l) (K.L D l) (n ^ (2 ^ (h + 1) - 1))
      n D l rfl l1 dr (K.N0_r l1) nl B (l + 1) Pt Pn small (fun w hw k => by
        have := ent w (mem_filter.1 hw).2.1 (mem_filter.1 hw).2.2 k
        push_cast
        exact this)
    set new : List (Fam ι) := sets.map fun F => ⟨F, h, d, v⟩ with hnew
    have old_ht : ∀ G ∈ fs, G.ht < h := fun G hG => (S.each G hG).1
    have disjP : ∀ G ∈ fs, Disjoint G.set Pt := by
      intro G hG
      refine disjoint_left.2 fun w a b => ?_
      have := ((S.each G hG).2.1.mem w a).2
      have := old_ht G hG
      have := (mem_filter.1 b).2.2
      omega
    have newmem : ∀ F ∈ new, ∃ s ∈ sets, F = ⟨s, h, d, v⟩ := fun F hF => by
      obtain ⟨s, hs, e⟩ := List.mem_map.1 hF
      exact ⟨s, hs, e.symm⟩
    refine ⟨fs ++ new, Z ∪ Z', ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · -- each family
      intro F hF
      rcases List.mem_append.1 hF with hF | hF
      · obtain ⟨a, vec, dz⟩ := S.each F hF
        refine ⟨by omega, ⟨vec.dr, vec.nonempty, vec.reg, vec.mem, vec.base, fun G hG lt i j => ?_⟩, ?_⟩
        · rcases List.mem_append.1 hG with hG | hG
          · exact vec.kids G hG lt i j
          · obtain ⟨s, _, e⟩ := newmem G hG
            subst e
            simp only at lt
            omega
        · rw [disjoint_union_right]
          exact ⟨dz, disjoint_of_subset_right ZP (disjP F hF)⟩
      · obtain ⟨s, hs, e⟩ := newmem F hF
        subst e
        obtain ⟨sP, big, reg, dz⟩ := each s hs
        refine ⟨Nat.lt_succ_self _, ⟨dr, big, reg, fun w hw => (mem_filter.1 (sP hw)).2, fun t => ?_,
          fun G hG lt i j => ?_⟩, ?_⟩
        · refine ⟨eq (.inl t), fun w _ => ?_⟩
          simp only [v, eq.symm_apply_apply, Vh]
        · have hG' : G ∈ fs := by
            rcases List.mem_append.1 hG with hG | hG
            · exact hG
            · obtain ⟨s', _, e⟩ := newmem G hG
              subst e
              exact absurd lt (lt_irrefl _)
          obtain ⟨g, hg⟩ := List.get_of_mem hG'
          subst hg
          refine ⟨eq (.inr ⟨g, i, j⟩), fun w _ => ?_⟩
          simp only [v, eq.symm_apply_apply, Vh]
        · rw [disjoint_union_right]
          refine ⟨disjoint_left.2 fun w a b => ?_, dz⟩
          have wP := (mem_filter.1 (sP a)).2.2
          have := (S.Zok w b).2
          omega
    · rw [List.pairwise_append]
      refine ⟨S.disj, ?_, fun F hF G hG => ?_⟩
      · rw [hnew, List.pairwise_map]; exact pw
      · obtain ⟨s, hs, e⟩ := newmem G hG
        subst e
        exact disjoint_of_subset_right (each s hs).1 (disjP F hF)
    · intro w wt lt
      rcases Nat.lt_succ_iff_lt_or_eq.1 lt with c | c
      · rcases S.cover w wt c with h' | ⟨F, hF, h'⟩
        · exact Or.inl (mem_union_left _ h')
        · exact Or.inr ⟨F, List.mem_append_left _ hF, h'⟩
      · rcases cover w (mem_filter.2 ⟨mem_univ _, wt, c⟩) with h' | ⟨F, hF, h'⟩
        · exact Or.inl (mem_union_right _ h')
        · exact Or.inr ⟨⟨F, h, d, v⟩, List.mem_append_right _ (List.mem_map.2 ⟨F, hF, rfl⟩), h'⟩
    · intro z hz
      rcases mem_union.1 hz with c | c
      · exact ⟨(S.Zok z c).1, by have := (S.Zok z c).2; omega⟩
      · have := (mem_filter.1 (ZP c)).2
        exact ⟨this.1, by omega⟩
    · intro F hF
      rcases List.mem_append.1 hF with hF | hF
      · exact S.dims F hF
      · obtain ⟨s, _, e⟩ := newmem F hF
        subst e
        exact dh
    · refine (card_union_le _ _).trans ?_
      rw [Nat.succ_mul]
      exact Nat.add_le_add S.Zc Zc
    · rw [List.length_append, hnew, List.length_map, Nat.succ_mul]
      exact Nat.add_le_add S.len len
    · intro F hF w hw k
      rcases List.mem_append.1 hF with hF | hF
      · exact S.entries F hF w hw k
      · obtain ⟨s, hs, e⟩ := newmem F hF
        subst e
        have := (mem_filter.1 ((each s hs).1 hw)).2
        exact ent w this.1 this.2 k

end SmallPower
