import Mathlib
import SmallPower.Outer
import SmallPower.Sorting
import SmallPower.Number

/-!
# Theorem 3, and with it every tree

The families of `Sorting` are put in order, the sets in them are given their coordinates, the plan is run, and the
nodes are numbered.
-/

open Finset

namespace SmallPower

/-! ## Polynomials in `λ` -/

def Poly (f : ℕ → ℕ) : Prop := ∃ c e : ℕ, ∀ l, 1 ≤ l → f l ≤ c * l ^ e

namespace Poly

theorem const (a : ℕ) : Poly fun _ => a := ⟨a, 0, fun _ _ => by simp⟩

theorem id : Poly fun l => l := ⟨1, 1, fun _ _ => by simp⟩

theorem add {f g : ℕ → ℕ} (hf : Poly f) (hg : Poly g) : Poly fun l => f l + g l := by
  obtain ⟨a, i, ha⟩ := hf
  obtain ⟨b, j, hb⟩ := hg
  refine ⟨a + b, max i j, fun l l1 => ?_⟩
  rw [Nat.add_mul]
  exact Nat.add_le_add ((ha l l1).trans (Nat.mul_le_mul le_rfl (Nat.pow_le_pow_right l1 (le_max_left _ _))))
    ((hb l l1).trans (Nat.mul_le_mul le_rfl (Nat.pow_le_pow_right l1 (le_max_right _ _))))

theorem mul {f g : ℕ → ℕ} (hf : Poly f) (hg : Poly g) : Poly fun l => f l * g l := by
  obtain ⟨a, i, ha⟩ := hf
  obtain ⟨b, j, hb⟩ := hg
  refine ⟨a * b, i + j, fun l l1 => ?_⟩
  rw [pow_add, mul_mul_mul_comm]
  exact Nat.mul_le_mul (ha l l1) (hb l l1)

theorem pow {f : ℕ → ℕ} (hf : Poly f) (k : ℕ) : Poly fun l => f l ^ k := by
  induction k with
  | zero => simpa using const 1
  | succ k ih => simpa only [pow_succ] using ih.mul hf

end Poly

/-! ## The total -/

namespace K

variable (D l : ℕ)

def ceb : ℕ := 2 * (2 * l + L D l + 1) ^ 2 * (r D l + r D l * r D l + 4)
def Mm : ℕ := Q D l ^ (3 * D + 10)
def Eb : ℕ := (2 * R D l * ceb D l + 1) * L D l
def Phib : ℕ := R D l * (2 * R D l * (ceb D l + 1) + 30 * R D l * Mm D l)
def Db : ℕ := R D l * (2 * (2 * r D l * Eb D l + 8 * Mm D l + 3 * (30 * R D l * Mm D l)))
def Kf : ℕ := 3 * D * N0 D l + 22 * Phib D l + Db D l + 4

theorem poly_Kf : Poly (Kf D) := by
  have pR : Poly (R D) := (Poly.const _).mul (Poly.id.add (Poly.const 1))
  have pr : Poly (r D) := ((Poly.const 5).mul pR).pow _
  have pL : Poly (L D) := (pr.mul (Poly.const _)).mul Poly.id
  have pQ : Poly (Q D) := ((((Poly.const 1000).mul pR).mul (pr.pow 2)).mul (pL.pow 2)).mul Poly.id
  have pN : Poly (N0 D) := (Poly.const 4).mul (pQ.pow _)
  have pM : Poly (Mm D) := pQ.pow _
  have pc : Poly (ceb D) := ((Poly.const 2).mul ((((Poly.const 2).mul Poly.id).add pL |>.add (Poly.const 1)).pow 2)).mul
    ((pr.add (pr.mul pr)).add (Poly.const 4))
  have pE : Poly (Eb D) := ((((Poly.const 2).mul pR).mul pc).add (Poly.const 1)).mul pL
  have p30 : Poly fun l => 30 * R D l * Mm D l := ((Poly.const 30).mul pR).mul pM
  have pP : Poly (Phib D) := pR.mul ((((Poly.const 2).mul pR).mul (pc.add (Poly.const 1))).add p30)
  have pD : Poly (Db D) := pR.mul ((Poly.const 2).mul (((((Poly.const 2).mul pr).mul pE).add
    ((Poly.const 8).mul pM)).add ((Poly.const 3).mul p30)))
  exact ((((Poly.const (3 * D)).mul pN).add ((Poly.const 22).mul pP)).add pD).add (Poly.const 4)

end K

/-! ## The coordinates of a family -/

/-- a basis of the linear functions of `V` on `F` in which the average of `u uᵀ` is one -/
theorem coords {κ : Type} [DecidableEq κ] (F : Finset κ) (ne : F.Nonempty) {d : ℕ} (V : κ → Fin d → ℝ) :
    ∃ (d' : ℕ) (u : κ → ℕ → ℝ), d' ≤ d ∧
      (∀ k < d', ∀ l < d', ∑ w ∈ F, u w k * u w l = if k = l then (F.card : ℝ) else 0) ∧
      (∀ α : ℕ → ℝ, ∃ a : Fin d → ℝ, ∀ w ∈ F, ∑ k ∈ range d', α k * u w k = ∑ i, a i * V w i) ∧
      (∀ a : Fin d → ℝ, ∃ α : ℕ → ℝ, ∀ w ∈ F, ∑ i, a i * V w i = ∑ k ∈ range d', α k * u w k) := by
  classical
  let E := EuclideanSpace ℝ F
  let f : Fin d → E := fun i => WithLp.toLp 2 fun w => V w.1 i
  let K := Submodule.span ℝ (Set.range f)
  let b := stdOrthonormalBasis ℝ K
  set d' := Module.finrank ℝ K with hd'
  have card0 : (0:ℝ) < F.card := by exact_mod_cast card_pos.2 ne
  have sq : Real.sqrt F.card ≠ 0 := (Real.sqrt_pos.2 card0).ne'
  let u : κ → ℕ → ℝ := fun w k =>
    if h : k < d' then (if hw : w ∈ F then Real.sqrt F.card * ((b ⟨k, h⟩ : E)) ⟨w, hw⟩ else 0) else 0
  have uval : ∀ (w : F) (k : Fin d'), u w.1 k.val = Real.sqrt F.card * ((b k : E)) w := fun w k => by
    simp only [u, dif_pos k.isLt, dif_pos w.2, Fin.eta, Subtype.coe_eta]
  have fapp : ∀ (a : Fin d → ℝ) (w : F), (∑ i, a i • f i : E) w = ∑ i, a i * V w.1 i := fun a w => by
    rw [WithLp.ofLp_sum, Finset.sum_apply]
    exact sum_congr rfl fun i _ => rfl
  have sum_range : ∀ (α : ℕ → ℝ) (w : F), ∑ k ∈ range d', α k * u w.1 k
      = ((∑ k : Fin d', (α k.val * Real.sqrt F.card) • (b k : E) : E)) w := by
    intro α w
    rw [WithLp.ofLp_sum, Finset.sum_apply, ← Fin.sum_univ_eq_sum_range (n := d') (f := fun k => α k * u w.1 k)]
    refine sum_congr rfl fun k _ => ?_
    change α k.val * u w.1 k.val = (α k.val * Real.sqrt F.card) * ((b k : E)) w
    rw [uval]; ring
  refine ⟨d', u, ?_, ?_, ?_, ?_⟩
  · exact (finrank_range_le_card (R := ℝ) f).trans (by simp)
  · intro k hk l hl
    have h := (orthonormal_iff_ite.1 b.orthonormal) ⟨k, hk⟩ ⟨l, hl⟩
    rw [Submodule.coe_inner, PiLp.inner_apply] at h
    rw [← sum_coe_sort F (fun w => u w k * u w l)]
    have e : ∀ w : F, u w.1 k * u w.1 l
        = F.card * inner ℝ (((b ⟨k, hk⟩ : E)) w) (((b ⟨l, hl⟩ : E)) w) := by
      intro w
      rw [uval w ⟨k, hk⟩, uval w ⟨l, hl⟩, RCLike.inner_apply, conj_trivial,
        show ∀ x y : ℝ, Real.sqrt F.card * x * (Real.sqrt F.card * y)
          = (Real.sqrt F.card * Real.sqrt F.card) * (y * x) from fun x y => by ring,
        Real.mul_self_sqrt card0.le]
    rw [sum_congr rfl fun w _ => e w, ← mul_sum, h]
    simp only [Fin.mk.injEq]
    split <;> simp
  · intro α
    have mem : (∑ k : Fin d', (α k.val * Real.sqrt F.card) • (b k : E) : E) ∈ K :=
      Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (b k).2
    obtain ⟨a, ha⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).1 mem
    refine ⟨a, fun w hw => ?_⟩
    rw [sum_range α ⟨w, hw⟩, ← ha, fapp]
  · intro a
    have mem : (∑ i, a i • f i : E) ∈ K :=
      Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)
    set y : K := ⟨_, mem⟩ with hy
    refine ⟨fun k => if h : k < d' then b.repr y ⟨k, h⟩ / Real.sqrt F.card else 0, fun w hw => ?_⟩
    rw [sum_range _ ⟨w, hw⟩, ← fapp a ⟨w, hw⟩]
    have e : (∑ k : Fin d', ((if h : k.val < d' then b.repr y ⟨k.val, h⟩ / Real.sqrt F.card else 0)
        * Real.sqrt F.card) • (b k : E) : E) = ∑ i, a i • f i := by
      have h := congrArg (fun z : K => (z : E)) (b.sum_repr y)
      simp only [Submodule.coe_sum, Submodule.coe_smul] at h
      rw [show (∑ i, a i • f i : E) = (y : E) from rfl, ← h]
      refine sum_congr rfl fun k _ => ?_
      rw [dif_pos k.isLt, div_mul_cancel₀ _ sq]
    rw [e]

/-! ## Theorem 3 -/

open Plan in
set_option maxHeartbeats 4000000 in
theorem theorem3 : Theorem3 := by
  intro D
  obtain ⟨C, E, poly⟩ := K.poly_Kf D
  refine ⟨C, E, fun V ι _ _ _ _ A G htD S hS n2 => ?_⟩
  classical
  set n := Fintype.card V with hn
  set l := Nat.clog 2 n with hl
  have l1 : 1 ≤ l := Nat.clog_pos one_lt_two n2
  have nl : n ≤ 2 ^ l := Nat.le_pow_clog one_lt_two n
  have eC : A.edges.card + 1 = n := A.card_edges
  -- nothing to do if the bound is as large as the tree
  by_cases triv : n - 1 ≤ 2 * A.s A.top + S * (C * l ^ E)
  · refine ⟨Fintype.equivFin V, fun t ht => ?_⟩
    have le : (A.edges.filter fun d => Nearly.len (Fintype.equivFin V) d ≤ t).card ≤ n - 1 := by
      have := card_filter_le A.edges (fun d => Nearly.len (Fintype.equivFin V) d ≤ t)
      omega
    omega
  rw [not_le] at triv
  have big : 2 * A.s A.top + S * K.Kf D l < n - 1 :=
    lt_of_le_of_lt (Nat.add_le_add le_rfl (Nat.mul_le_mul le_rfl (poly l l1))) triv
  have sn : ∀ y, 1 ≤ A.s y := fun y => by
    obtain ⟨v, hv⟩ := A.nonempty y
    exact card_pos.2 ⟨v, mem_filter.2 ⟨mem_univ _, hv⟩⟩
  have S1 : 1 ≤ S := by
    by_contra c
    have only : ∀ y : ι, y = A.top := fun y => by
      by_contra ny
      have := hS y ny
      have := sn y
      omega
    have : A.s A.top = n := by
      unfold Arrangement.s
      rw [filter_true_of_mem fun v _ => only (A.set v), card_univ]
    omega
  have ιn : Fintype.card ι ≤ n := Fintype.card_le_of_surjective A.set A.nonempty
  have c2 : ∀ w, w ≠ A.top → A.c w ≤ 2 := fun w hw => by rcases G.c12 w hw with h | h <;> omega
  have es : ∀ w, w ≠ A.top → A.e w ≤ A.s w := fun w hw => by have := G.ident w hw; omega
  obtain ⟨fs, Z, Sd⟩ := sorting A l D l1 ιn nl c2 es n2 D le_rfl
  set U : Finset ι := univ.filter fun w => ∃ F ∈ fs, w ∈ F.set with hU
  have memU : ∀ w, w ∈ U ↔ ∃ F ∈ fs, w ∈ F.set := fun w => by simp [hU]
  have U_nt : ∀ w ∈ U, w ≠ A.top := fun w hw => by
    obtain ⟨F, hF, h⟩ := (memU w).1 hw
    exact ((Sd.each F hF).2.1.mem w h).1
  have U_Z : ∀ w ∈ U, w ∉ Z := fun w hw c => by
    obtain ⟨F, hF, h⟩ := (memU w).1 hw
    exact disjoint_left.1 (Sd.each F hF).2.2 h c
  have nt_cases : ∀ w, w ≠ A.top → w ∈ U ∨ w ∈ Z := fun w hw => by
    rcases Sd.cover w hw (htD w hw) with h | h
    · exact Or.inr h
    · exact Or.inl ((memU w).2 h)
  have notU : ∀ w, w ∉ U ↔ w ∈ insert A.top Z := fun w => by
    rw [mem_insert]
    constructor
    · intro h
      by_cases c : w = A.top
      · exact Or.inl c
      · exact Or.inr ((nt_cases w c).resolve_left h)
    · rintro (h | h) c
      · exact U_nt w c h
      · exact U_Z w c h
  have topZ : A.top ∉ Z := fun c => (Sd.Zok _ c).1 rfl
  -- the nodes above the last cut
  have card_sets : ∀ T : Finset ι, (univ.filter fun v => A.set v ∈ T).card = ∑ y ∈ T, A.s y := by
    intro T
    rw [card_eq_sum_card_fiberwise (f := A.set) (s := univ.filter fun v => A.set v ∈ T) (t := T)
      (fun v hv => (mem_filter.1 (mem_coe.1 hv)).2)]
    refine sum_congr rfl fun y hy => ?_
    unfold Arrangement.s
    rw [filter_filter]
    exact congrArg card (filter_congr fun v _ => ⟨fun h => h.2, fun h => ⟨h ▸ hy, h⟩⟩)
  have uval : (univ.filter fun v => A.set v ∉ U).card = A.s A.top + ∑ z ∈ Z, A.s z := by
    rw [← sum_insert topZ, ← card_sets]
    exact congrArg card (filter_congr fun v _ => notU _)
  have Zs : ∑ z ∈ Z, A.s z ≤ Z.card * S := by
    rw [← smul_eq_mul, ← sum_const]
    exact sum_le_sum fun z hz => hS z (Sd.Zok z hz).1
  have Zc : Z.card ≤ D * K.N0 D l := Sd.Zc
  -- some node is in a family
  have fsne : fs ≠ [] := by
    intro c
    have U0 : U = ∅ := by
      rw [eq_empty_iff_forall_notMem]
      intro w hw
      obtain ⟨F, hF, _⟩ := (memU w).1 hw
      rw [c] at hF
      exact List.not_mem_nil hF
    have all : (univ.filter fun v => A.set v ∉ U).card = n := by
      rw [filter_true_of_mem fun v _ => by rw [U0]; exact notMem_empty _, card_univ]
    have h1 : ∑ z ∈ Z, A.s z ≤ S * (D * K.N0 D l) :=
      Zs.trans (by rw [Nat.mul_comm S]; exact Nat.mul_le_mul Zc le_rfl)
    have h2 : D * K.N0 D l ≤ K.Kf D l := by
      unfold K.Kf
      have : D * K.N0 D l ≤ 3 * D * K.N0 D l := Nat.mul_le_mul (by omega) le_rfl
      omega
    have h3 := Nat.mul_le_mul (le_refl S) h2
    omega
  -- the families in order
  set kk := fs.length with hkk
  have kk0 : 0 < kk := List.length_pos_iff.2 fsne
  set inner : Fam ι → Prop := fun F => ∃ v ∈ F.set, ∃ G ∈ fs, ∃ w ∈ G.set, A.par w = v with hinner
  set total : ℕ := ∑ w ∈ U, A.s w with htotal
  set Qn := K.Q D l with hQn
  have Q1000 : 1000 ≤ Qn := K.Q_big l1
  set tauF : Fam ι → ℝ := fun F => 2 * (Qn:ℝ) ^ (2 * D + 10 + F.ht) * total / F.set.card with htauF
  set key : Fin kk → Bool ×ₗ ℝ := fun i => toLex (decide (¬ inner (fs.get i)), -tauF (fs.get i)) with hkey
  set σ := Tuple.sort key with hσ
  have mono : Monotone (key ∘ σ) := Tuple.monotone_sort key
  set g : Fin kk → Fam ι := fun j => fs.get (σ j) with hg
  have g_mem : ∀ j, g j ∈ fs := fun j => List.get_mem _ _
  have g_surj : ∀ F ∈ fs, ∃ j, g j = F := fun F hF => by
    obtain ⟨i, hi⟩ := List.get_of_mem hF
    exact ⟨σ.symm i, by simp only [hg, Equiv.apply_symm_apply]; exact hi⟩
  have g_disj : ∀ a b, a ≠ b → Disjoint (g a).set (g b).set := by
    intro a b ab
    have ne : σ a ≠ σ b := fun c => ab (σ.injective c)
    have pw := List.pairwise_iff_get.1 Sd.disj
    rcases lt_or_gt_of_ne ne with c | c
    · exact pw _ _ c
    · exact (pw _ _ c).symm
  have g_vec : ∀ j, Vec A l D fs (g j) := fun j => (Sd.each _ (g_mem j)).2.1
  have g_ht : ∀ j, (g j).ht < D := fun j => (Sd.each _ (g_mem j)).1
  have g_card : ∀ j, K.N0 D l ≤ 2 * (g j).set.card := fun j => (g_vec j).nonempty
  have N0pos : 0 < K.N0 D l := by
    have := K.N0_r (D := D) l1
    have := K.r1 (D := D) l1
    omega
  have g_ne : ∀ j, (g j).set.Nonempty := fun j => card_pos.1 (by have := g_card j; omega)
  -- the sets in families
  let W := {w : ι // w ∈ U}
  have idx_ex : ∀ w : W, ∃ j : Fin kk, w.1 ∈ (g j).set := fun w => by
    obtain ⟨F, hF, h⟩ := (memU w.1).1 w.2
    obtain ⟨j, hj⟩ := g_surj F hF
    exact ⟨j, hj ▸ h⟩
  choose idx hidx using idx_ex
  have idx_eq : ∀ (w : W) j, w.1 ∈ (g j).set → idx w = j := fun w j h => by
    by_contra c
    exact disjoint_left.1 (g_disj _ _ c) (hidx w) h
  have inU : ∀ j, ∀ y ∈ (g j).set, y ∈ U := fun j y hy => (memU y).2 ⟨_, g_mem j, hy⟩
  set mi := (univ.filter fun j => inner (g j)).card with hmi
  have inner_down : ∀ a b : Fin kk, a ≤ b → inner (g b) → inner (g a) := by
    intro a b ab ib
    have m := mono ab
    simp only [Function.comp, hkey, Prod.Lex.toLex_le_toLex] at m
    by_contra ia
    rcases m with m | ⟨m, _⟩
    · have : (¬ inner (g a)) ∧ ¬ ¬ inner (g b) := ⟨ia, not_not.2 ib⟩
      simp only [hg] at this
      rw [decide_eq_true this.1, decide_eq_false this.2] at m
      exact absurd m (by decide)
    · have h1 : ¬ inner (fs.get (σ a)) := ia
      have h2 : ¬ ¬ inner (fs.get (σ b)) := not_not.2 ib
      rw [decide_eq_true h1, decide_eq_false h2] at m
      exact absurd m (by decide)
  have mi_iff : ∀ j : Fin kk, inner (g j) ↔ j.val < mi := by
    intro j
    constructor
    · intro ij
      have sub : Iic j ⊆ univ.filter fun j => inner (g j) := fun a ha =>
        mem_filter.2 ⟨mem_univ _, inner_down a j (mem_Iic.1 ha) ij⟩
      have := card_le_card sub
      rw [Fin.card_Iic] at this
      omega
    · intro lt
      by_contra ij
      have sub : (univ.filter fun j => inner (g j)) ⊆ Iio j := fun a ha => by
        rw [mem_Iio]
        by_contra c
        exact ij (inner_down j a (not_lt.1 c) (mem_filter.1 ha).2)
      have := card_le_card sub
      rw [Fin.card_Iio] at this
      omega
  have mi_le : mi ≤ kk := (card_le_univ _).trans_eq (Fintype.card_fin _)
  -- coordinates
  have crd : ∀ j : Fin kk, ∃ (d' : ℕ) (u : ι → ℕ → ℝ), d' ≤ (g j).d ∧
      (∀ k < d', ∀ m < d', ∑ w ∈ (g j).set, u w k * u w m = if k = m then ((g j).set.card : ℝ) else 0) ∧
      (∀ α : ℕ → ℝ, ∃ a : Fin (g j).d → ℝ, ∀ w ∈ (g j).set,
        ∑ k ∈ range d', α k * u w k = ∑ i, a i * ((g j).V w i : ℝ)) ∧
      (∀ a : Fin (g j).d → ℝ, ∃ α : ℕ → ℝ, ∀ w ∈ (g j).set,
        ∑ i, a i * ((g j).V w i : ℝ) = ∑ k ∈ range d', α k * u w k) :=
    fun j => coords (g j).set (g_ne j) (fun w i => ((g j).V w i : ℝ))
  choose dd uu dd_le uortho uto ufrom using crd
  set X : Data W :=
    { m := kk
      mi := mi
      mi_le := mi_le
      fam := fun w => (idx w).val + 1
      p := fun w => if h : A.par w.1 ∈ U then some ⟨A.par w.1, h⟩ else none
      d := fun j => if h : j - 1 < kk then dd ⟨j - 1, h⟩ else 0
      u := fun w k => uu (idx w) w.1 k
      s0 := fun w => scolor A w.1 false
      s1 := fun w => scolor A w.1 true
      e := fun w => A.e w.1
      c := fun w => A.c w.1
      fam_pos := fun w => ⟨by omega, by have := (idx w).isLt; omega⟩
      par_lt := by
        intro w v e
        split at e
        swap
        · cases e
        next h =>
        have ev : v.1 = A.par w.1 := by rw [← Option.some.inj e]
        have wn : w.1 ≠ A.top := U_nt _ w.2
        set a := idx w with ha
        set b := idx v with hb
        have hw : w.1 ∈ (g a).set := hidx w
        have hv : v.1 ∈ (g b).set := hidx v
        have ib : inner (g b) := ⟨v.1, hv, g a, g_mem a, w.1, hw, ev.symm⟩
        have bm := (mi_iff b).1 ib
        refine ⟨?_, by omega⟩
        have hts : (g a).ht < (g b).ht := by
          have h1 := ((g_vec a).mem _ hw).2
          have h2 := ((g_vec b).mem _ hv).2
          have h3 := A.ht_lt _ wn
          rw [← ev] at h3
          omega
        have : b < a := by
          by_cases ia : inner (g a)
          swap
          · have := (mi_iff a).not.1 ia
            exact Fin.lt_def.2 (by omega)
          -- fewer parents than children allows, so the children's time unit is the smaller one
          have lanes : ((g b).set.card : ℝ) ≤ K.L D l * (g a).set.card := by
            obtain ⟨t0, ht0⟩ := (g_vec a).base 0
            obtain ⟨k, hk⟩ := (g_vec b).kids (g a) (g_mem a) hts t0 t0
            set f : ι → ℕ := fun x => ((g a).set.filter fun y => A.par y = x).card with hf
            have val : ∀ x ∈ (g b).set, lin (g b).V (Pi.single k 1) x = f x := by
              intro x hx
              unfold lin
              rw [single_dotProduct, one_mul, hk x hx]
              have : ∀ y ∈ (g a).set.filter (fun y => A.par y = x), (g a).V y t0 * (g a).V y t0 = 1 := by
                intro y hy
                rw [ht0 y (mem_filter.1 hy).1]
                simp [SmallPower.base]
              rw [sum_congr rfl this]
              simp [hf]
            obtain ⟨x0, hx0, mx⟩ := exists_max_image (g b).set f (g_ne b)
            have f0 : 1 ≤ f x0 := by
              refine le_trans (card_pos.2 ⟨w.1, mem_filter.2 ⟨hw, ev.symm⟩⟩) (mx v.1 hv)
            have reg := (g_vec b).reg (Pi.single k 1) x0 hx0
            rw [val x0 hx0, sum_congr rfl fun x hx => by rw [val x hx]] at reg
            have c0 : (0:ℝ) < (g b).set.card := by exact_mod_cast card_pos.2 (g_ne b)
            have M1 : (1:ℝ) ≤ f x0 := by exact_mod_cast f0
            have sq : ∑ x ∈ (g b).set, (f x : ℝ) ^ 2 ≤ f x0 * ∑ x ∈ (g b).set, (f x : ℝ) := by
              rw [mul_sum]
              refine sum_le_sum fun x hx => ?_
              rw [sq]
              exact mul_le_mul_of_nonneg_right (by exact_mod_cast mx x hx) (Nat.cast_nonneg _)
            have tot : ∑ x ∈ (g b).set, (f x : ℝ) ≤ (g a).set.card := by
              have h1 : ∑ x ∈ (g b).set, f x ≤ (g a).set.card := by
                simp only [hf]
                rw [sum_card_fiberwise_eq_card_filter]
                exact card_filter_le _ _
              exact_mod_cast h1
            have L0 : (0:ℝ) ≤ K.L D l := Nat.cast_nonneg _
            have h2 : (f x0 : ℝ) ^ 2 ≤ K.L D l / (g b).set.card * (f x0 * (g a).set.card) :=
              reg.trans (mul_le_mul_of_nonneg_left (sq.trans (mul_le_mul_of_nonneg_left tot (by positivity)))
                (div_nonneg L0 c0.le))
            rw [div_mul_eq_mul_div, le_div_iff₀ c0] at h2
            have h3 : (f x0 : ℝ) * (g b).set.card ≤ K.L D l * (g a).set.card := by
              refine le_of_mul_le_mul_left ?_ (show (0:ℝ) < f x0 by linarith)
              nlinarith [h2]
            exact le_trans (le_mul_of_one_le_left c0.le M1) h3
          have faster : tauF (g a) < tauF (g b) := by
            have ca : (0:ℝ) < (g a).set.card := by exact_mod_cast card_pos.2 (g_ne a)
            have cb : (0:ℝ) < (g b).set.card := by exact_mod_cast card_pos.2 (g_ne b)
            have tot0 : (0:ℝ) < total := by
              have : 0 < total := lt_of_lt_of_le (sn w.1) (single_le_sum (fun _ _ => Nat.zero_le _) w.2)
              exact_mod_cast this
            have Q0 : (0:ℝ) < Qn := by exact_mod_cast (show 0 < Qn by omega)
            have LQ : (K.L D l : ℝ) < Qn := by
              have h1 : K.L D l < Qn := by
                have R2 := K.R2 (D := D) l1
                have r1 := K.r1 (D := D) l1
                have L1 := K.L1 (D := D) l1
                have e : Qn = 1000 * K.R D l * K.r D l ^ 2 * K.L D l ^ 2 * l := rfl
                have : K.L D l * 2 ≤ Qn := by
                  have a : 1 ≤ 500 * K.R D l * K.r D l ^ 2 * K.L D l * l :=
                    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by omega) (Nat.pow_pos r1)) (by omega)) (by omega)
                  have e' : Qn = K.L D l * 2 * (500 * K.R D l * K.r D l ^ 2 * K.L D l * l) := by rw [e]; ring
                  calc K.L D l * 2 = K.L D l * 2 * 1 := by ring
                    _ ≤ K.L D l * 2 * (500 * K.R D l * K.r D l ^ 2 * K.L D l * l) := Nat.mul_le_mul le_rfl a
                    _ = Qn := e'.symm
                omega
              exact_mod_cast h1
            have pw : (Qn:ℝ) ^ (2 * D + 10 + (g a).ht) * K.L D l < (Qn:ℝ) ^ (2 * D + 10 + (g b).ht) := by
              have h1 : (Qn:ℝ) ^ (2 * D + 10 + (g a).ht) * K.L D l < (Qn:ℝ) ^ (2 * D + 10 + (g a).ht + 1) := by
                rw [pow_succ]
                exact mul_lt_mul_of_pos_left LQ (pow_pos Q0 _)
              exact h1.trans_le (pow_le_pow_right₀ (by exact_mod_cast (show 1 ≤ Qn by omega)) (by omega))
            simp only [htauF]
            rw [div_lt_div_iff₀ ca cb]
            have P0 : (0:ℝ) ≤ (Qn:ℝ) ^ (2 * D + 10 + (g a).ht) := (pow_pos Q0 _).le
            have h1 := mul_le_mul_of_nonneg_left lanes P0
            have h2 := mul_lt_mul_of_pos_right pw ca
            have h3 : (Qn:ℝ) ^ (2 * D + 10 + (g a).ht) * (g b).set.card
                < (Qn:ℝ) ^ (2 * D + 10 + (g b).ht) * (g a).set.card := by
              rw [mul_assoc] at h2; exact lt_of_le_of_lt h1 h2
            nlinarith [mul_lt_mul_of_pos_left h3 tot0]
          by_contra c
          have m := mono (not_lt.1 c)
          simp only [Function.comp, hkey, Prod.Lex.toLex_le_toLex] at m
          have e1 : decide (¬ inner (fs.get (σ a))) = false := decide_eq_false (not_not.2 ia)
          have e2 : decide (¬ inner (fs.get (σ b))) = false := decide_eq_false (not_not.2 ib)
          rw [e1, e2] at m
          rcases m with m | ⟨_, m⟩
          · exact absurd m (lt_irrefl _)
          · change -tauF (g a) ≤ -tauF (g b) at m
            linarith
        have := Fin.lt_def.1 this
        omega } with hX
  -- what the fields say
  have Fmem : ∀ (j : Fin kk) (w : W), w ∈ X.F (j.val + 1) ↔ w.1 ∈ (g j).set := by
    intro j w
    change w ∈ univ.filter (fun w => (idx w).val + 1 = j.val + 1) ↔ _
    rw [mem_filter]
    constructor
    · rintro ⟨_, h⟩
      rw [show j = idx w from Fin.ext (by omega)]
      exact hidx w
    · intro h
      exact ⟨mem_univ _, by rw [idx_eq w j h]⟩
  have Fsum : ∀ (j : Fin kk) (φ : ι → ℝ), ∑ w ∈ X.F (j.val + 1), φ w.1 = ∑ y ∈ (g j).set, φ y := by
    intro j φ
    refine sum_bij (fun w _ => w.1) (fun w hw => (Fmem j w).1 hw) (fun a _ b _ e => Subtype.ext e)
      (fun y hy => ⟨⟨y, inU j y hy⟩, (Fmem j _).2 hy, rfl⟩) (fun _ _ => rfl)
  have Fcard : ∀ j : Fin kk, (X.F (j.val + 1)).card = (g j).set.card := by
    intro j
    have := Fsum j (fun _ => 1)
    simp only [sum_const, nsmul_eq_mul, mul_one] at this
    exact_mod_cast this
  have Xd : ∀ j : Fin kk, X.d (j.val + 1) = dd j := by
    intro j
    change (if h : j.val + 1 - 1 < kk then dd ⟨j.val + 1 - 1, h⟩ else 0) = dd j
    rw [dif_pos (show j.val + 1 - 1 < kk by have := j.isLt; omega)]
    congr 1
  have Xu : ∀ (j : Fin kk) (w : W), w.1 ∈ (g j).set → ∀ k, X.u w k = uu j w.1 k := by
    intro j w h k
    change uu (idx w) w.1 k = _
    rw [idx_eq w j h]
  have index : ∀ i, 1 ≤ i → i ≤ kk → ∃ j : Fin kk, i = j.val + 1 := fun i i1 ik =>
    ⟨⟨i - 1, by omega⟩, by change i = i - 1 + 1; omega⟩
  -- linear functions of `V` are linear functions of the coordinates
  have toLin : ∀ (j : Fin kk) (a : Fin (g j).d → ℝ) (f : W → ℝ),
      (∀ w ∈ X.F (j.val + 1), f w = ∑ i, a i * ((g j).V w.1 i : ℝ)) → Lin X (j.val + 1) f := by
    intro j a f hf
    obtain ⟨α, hα⟩ := ufrom j a
    refine ⟨α, fun w hw => ?_⟩
    have m := (Fmem j w).1 hw
    rw [hf w hw, hα w.1 m, Xd]
    exact sum_congr rfl fun k _ => by rw [Xu j w m]
  have Xpar : ∀ (w v : W), X.p w = some v ↔ A.par w.1 = v.1 := by
    intro w v
    change (if h : A.par w.1 ∈ U then some ⟨A.par w.1, h⟩ else none) = some v ↔ _
    constructor
    · intro e
      split at e
      · rw [← Option.some.inj e]
      · cases e
    · intro e
      rw [dif_pos (show A.par w.1 ∈ U by rw [e]; exact v.2)]
      exact congrArg some (Subtype.ext e)
  -- the sum over the children of one family
  have kidsum : ∀ (j : Fin kk) (v : W) (φ : ι → ℝ),
      ∑ w ∈ univ.filter (fun w => X.p w = some v ∧ X.fam w = j.val + 1), φ w.1
        = ∑ y ∈ (g j).set.filter (fun y => A.par y = v.1), φ y := by
    intro j v φ
    have e : univ.filter (fun w => X.p w = some v ∧ X.fam w = j.val + 1)
        = (X.F (j.val + 1)).filter (fun w => A.par w.1 = v.1) := by
      ext w
      unfold Data.F
      simp only [mem_filter, mem_univ, true_and, Xpar]
      exact and_comm
    rw [e, sum_filter, sum_filter]
    exact Fsum j (fun y => if A.par y = v.1 then φ y else 0)
  have childV : ∀ (a b : Fin kk), (g a).ht < (g b).ht → ∀ q : Fin (g a).d → Fin (g a).d → ℝ,
      ∃ c : Fin (g b).d → ℝ, ∀ v : W, v.1 ∈ (g b).set →
        ∑ y ∈ (g a).set.filter (fun y => A.par y = v.1),
            ∑ i, ∑ i', q i i' * ((g a).V y i : ℝ) * ((g a).V y i' : ℝ)
          = ∑ k, c k * ((g b).V v.1 k : ℝ) := by
    intro a b ab q
    choose k hk using fun i i' => (g_vec b).kids (g a) (g_mem a) ab i i'
    refine ⟨fun m => ∑ i, ∑ i', if k i i' = m then q i i' else 0, fun v hv => ?_⟩
    have rhs : ∑ m, (∑ i, ∑ i', if k i i' = m then q i i' else 0) * ((g b).V v.1 m : ℝ)
        = ∑ i, ∑ i', q i i' * ((g b).V v.1 (k i i') : ℝ) := by
      simp only [sum_mul, ite_mul, zero_mul]
      rw [sum_comm]
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm]
      exact sum_congr rfl fun i' _ => by rw [sum_ite_eq, if_pos (mem_univ _)]
    rw [rhs, sum_comm]
    refine sum_congr rfl fun i _ => ?_
    rw [sum_comm]
    refine sum_congr rfl fun i' _ => ?_
    rw [hk i i' v.1 hv]
    push_cast
    rw [mul_sum]
    exact sum_congr rfl fun y _ => mul_assoc _ _ _
  -- the number of nodes below is linear
  have massL : ∀ F ∈ fs, ∃ a : Fin F.d → ℝ, ∀ x : W, x.1 ∈ F.set → (X.mass x : ℝ) = ∑ i, a i * (F.V x.1 i : ℝ) := by
    have main : ∀ h, ∀ b : Fin kk, (g b).ht = h → ∃ a : Fin (g b).d → ℝ, ∀ x : W, x.1 ∈ (g b).set →
        (X.mass x : ℝ) = ∑ i, a i * ((g b).V x.1 i : ℝ) := by
      intro h
      induction h using Nat.strong_induction_on with
      | _ h ih =>
        intro b bh
        have each : ∀ a : Fin kk, ∃ c : Fin (g b).d → ℝ, ∀ x : W, x.1 ∈ (g b).set →
            ∑ y ∈ univ.filter (fun y => X.p y = some x ∧ X.fam y = a.val + 1), ((X.s y : ℝ) + X.mass y)
              = ∑ k, c k * ((g b).V x.1 k : ℝ) := by
          intro a
          by_cases ab : (g a).ht < (g b).ht
          swap
          · refine ⟨0, fun x hx => ?_⟩
            rw [sum_eq_zero, eq_comm]
            · exact sum_eq_zero fun _ _ => zero_mul _
            intro y hy
            obtain ⟨_, py, fy⟩ := mem_filter.1 hy
            have ya : y.1 ∈ (g a).set := (Fmem a y).1 (mem_filter.2 ⟨mem_univ _, fy⟩)
            have h1 := ((g_vec a).mem _ ya).2
            have h2 := ((g_vec b).mem _ hx).2
            have h3 := A.ht_lt _ (U_nt _ y.2)
            rw [(Xpar y x).1 py] at h3
            omega
          obtain ⟨am, ham⟩ := ih (g a).ht (by omega) a rfl
          obtain ⟨one, hone⟩ := (g_vec a).base 0
          obtain ⟨z0, hz0⟩ := (g_vec a).base 1
          obtain ⟨z1, hz1⟩ := (g_vec a).base 2
          set co : Fin (g a).d → ℝ := fun i => am i + (if i = z0 then 1 else 0) + (if i = z1 then 1 else 0) with hco
          obtain ⟨c, hc⟩ := childV a b ab (fun i i' => if i' = one then co i else 0)
          refine ⟨c, fun x hx => ?_⟩
          have val : ∀ y : W, y.1 ∈ (g a).set → (X.s y : ℝ) + X.mass y
              = ∑ i, ∑ i', (if i' = one then co i else 0) * ((g a).V y.1 i : ℝ) * ((g a).V y.1 i' : ℝ) := by
            intro y hy
            have inner1 : ∀ i, ∑ i', (if i' = one then co i else 0) * ((g a).V y.1 i : ℝ) * ((g a).V y.1 i' : ℝ)
                = co i * ((g a).V y.1 i : ℝ) := by
              intro i
              simp only [ite_mul, zero_mul]
              rw [sum_ite_eq', if_pos (mem_univ _), hone _ hy]
              simp [SmallPower.base]
            rw [sum_congr rfl fun i _ => inner1 i]
            simp only [hco, add_mul, sum_add_distrib, ite_mul, one_mul, zero_mul, sum_ite_eq', mem_univ, if_true]
            have e0 : ((g a).V y.1 z0 : ℝ) = scolor A y.1 false := by
              rw [hz0 _ hy]; simp [SmallPower.base]
            have e1 : ((g a).V y.1 z1 : ℝ) = scolor A y.1 true := by
              rw [hz1 _ hy]; simp [SmallPower.base]
            rw [← ham y hy, e0, e1]
            change ((scolor A y.1 false + scolor A y.1 true : ℕ) : ℝ) + _ = _
            push_cast
            ring
          rw [← hc x hx, ← kidsum a x (fun y => ∑ i, ∑ i', (if i' = one then co i else 0)
            * ((g a).V y i : ℝ) * ((g a).V y i' : ℝ))]
          refine sum_congr rfl fun y hy => val y ?_
          exact (Fmem a y).1 (mem_filter.2 ⟨mem_univ _, (mem_filter.1 hy).2.2⟩)
        choose c hc using each
        refine ⟨fun k => ∑ a, c a k, fun x hx => ?_⟩
        rw [X.mass_eq]
        push_cast
        have split : ∑ y ∈ univ.filter (fun y => X.p y = some x), ((X.s y : ℝ) + X.mass y)
            = ∑ a : Fin kk, ∑ y ∈ univ.filter (fun y => X.p y = some x ∧ X.fam y = a.val + 1),
                ((X.s y : ℝ) + X.mass y) := by
          rw [← sum_fiberwise _ idx]
          refine sum_congr rfl fun a _ => sum_congr ?_ fun _ _ => rfl
          rw [filter_filter]
          refine filter_congr fun y _ => and_congr_right fun _ => ?_
          change idx y = a ↔ (idx y).val + 1 = a.val + 1
          rw [Fin.ext_iff]; omega
        rw [split, sum_congr rfl fun a _ => hc a x hx, sum_comm]
        exact sum_congr rfl fun k _ => (sum_mul _ _ _).symm
    intro F hF
    obtain ⟨j, rfl⟩ := g_surj F hF
    exact main _ j rfl
  -- the parameters
  set rr := K.r D l with hrr
  set LL := K.L D l with hLL
  have rr1 : 1 ≤ rr := K.r1 l1
  have LL1 : 1 ≤ LL := K.L1 l1
  set htf : ℕ → ℕ := fun i => if h : i - 1 < kk then (g ⟨i - 1, h⟩).ht else 0 with hhtf
  have htf_at : ∀ j : Fin kk, htf (j.val + 1) = (g j).ht := by
    intro j
    change (if h : j.val + 1 - 1 < kk then (g ⟨j.val + 1 - 1, h⟩).ht else 0) = _
    rw [dif_pos (show j.val + 1 - 1 < kk by have := j.isLt; omega)]
    congr 2
  set P : Par := ⟨n * LL, n, fun i => (Qn:ℝ) ^ (2 * D + 10 + htf i), (S:ℝ), (LL:ℝ)⟩ with hP
  have tot : X.total = total := by
    unfold Data.total
    rw [htotal, ← sum_coe_sort U A.s]
    refine sum_congr rfl fun w _ => ?_
    change scolor A w.1 false + scolor A w.1 true = A.s w.1
    unfold scolor Arrangement.s
    rw [← card_filter_add_card_filter_not (s := univ.filter fun v => A.set v = w.1) (fun v => A.col v = false),
      filter_filter, filter_filter]
    congr 2
    exact filter_congr fun v _ => by simp
  have sX : ∀ w : W, X.s w = A.s w.1 := by
    intro w
    change scolor A w.1 false + scolor A w.1 true = A.s w.1
    unfold scolor Arrangement.s
    rw [← card_filter_add_card_filter_not (s := univ.filter fun v => A.set v = w.1) (fun v => A.col v = false),
      filter_filter, filter_filter]
    congr 2
    exact filter_congr fun v _ => by simp
  have total_le : total ≤ n := by
    rw [htotal, ← card_sets]
    exact (card_le_univ _).trans_eq rfl
  have total0 : 0 < total := by
    obtain ⟨y, hy⟩ := g_ne ⟨0, kk0⟩
    exact lt_of_lt_of_le (sn y) (single_le_sum (fun _ _ => Nat.zero_le _) (inU _ y hy))
  have tau_at : ∀ j : Fin kk, tau X P (j.val + 1) = tauF (g j) := by
    intro j
    unfold tau
    rw [tot, Fcard]
    change 2 * (Qn:ℝ) ^ (2 * D + 10 + htf (j.val + 1)) * total / _ = _
    rw [htf_at]
  have R2 := K.R2 (D := D) l1
  have kkR : kk + 1 ≤ K.R D l := by
    have h1 : kk ≤ D * (l + 1) := Sd.len
    have h2 : K.R D l = D * (l + 1) + (l + 1) := by unfold K.R; ring
    omega
  have QnR : (100:ℝ) ≤ Qn := by exact_mod_cast (show 100 ≤ Qn by omega)
  have Q1 : (1:ℝ) ≤ Qn := by linarith
  have Qdef : Qn = 1000 * K.R D l * rr ^ 2 * LL ^ 2 * l := rfl
  have ceb_le : ∀ d, d ≤ rr → chooseErr P.N P.A d ≤ K.ceb D l := by
    intro d dr
    refine le_trans (chooseErr_mono _ _ dr) ?_
    have c : Nat.clog 2 (P.A * P.N) ≤ 2 * l + LL := by
      refine Nat.clog_le_of_le_pow ?_
      change n * (n * LL) ≤ 2 ^ (2 * l + LL)
      rw [pow_add, two_mul, pow_add, ← mul_assoc]
      exact Nat.mul_le_mul (Nat.mul_le_mul nl nl) (Nat.lt_two_pow_self).le
    unfold chooseErr K.ceb
    push_cast
    have c' : (Nat.clog 2 (P.A * P.N) : ℝ) ≤ 2 * l + LL := by exact_mod_cast c
    rw [← hrr, ← hLL]
    gcongr
  have ce0 : 0 ≤ chooseErr P.N P.A rr := Plan.chooseErr_nonneg _ _ _
  have Hy : Hyp X P D (Qn:ℝ) rr htf := by
    constructor
    · rw [tot]; exact total0
    · exact QnR
    · have h1 : kk + 1 ≤ Qn := by
        refine kkR.trans ?_
        have r2 : 1 ≤ rr ^ 2 := Nat.one_le_pow _ _ rr1
        have L2 : 1 ≤ LL ^ 2 := Nat.one_le_pow _ _ LL1
        rw [Qdef]
        calc K.R D l = 1 * K.R D l * 1 * 1 * 1 := by ring
          _ ≤ _ := by gcongr; omega
      change (kk:ℝ) + 1 ≤ Qn
      exact_mod_cast h1
    · intro i i1 im
      obtain ⟨j, rfl⟩ := index i i1 im
      rw [Xd]
      exact (dd_le j).trans (g_vec j).dr
    · exact rr1
    · change (1:ℝ) ≤ LL; exact_mod_cast LL1
    · change 100 * (rr:ℝ) * (LL:ℝ) * Real.sqrt LL ≤ Qn
      have L1' : (1:ℝ) ≤ LL := by exact_mod_cast LL1
      have sq : Real.sqrt LL ≤ LL := by
        rw [Real.sqrt_le_left (by positivity)]
        exact le_self_pow₀ L1' two_ne_zero
      have h1 : 100 * rr * LL * LL ≤ Qn := by
        rw [Qdef]
        calc 100 * rr * LL * LL = 100 * 1 * rr * LL ^ 2 * 1 := by ring
          _ ≤ _ := by
            gcongr
            · omega
            · omega
            · exact Nat.le_self_pow two_ne_zero _
      have h1' : 100 * (rr:ℝ) * LL * LL ≤ Qn := by exact_mod_cast h1
      exact (mul_le_mul_of_nonneg_left sq (by positivity)).trans h1'
    · have h1 : Fintype.card W * LL ≤ n * LL := by
        refine Nat.mul_le_mul ?_ le_rfl
        rw [Fintype.card_coe]
        exact (card_le_univ _).trans ιn
      change (Fintype.card W : ℝ) * LL ≤ ((n * LL : ℕ) : ℝ)
      exact_mod_cast h1
    · exact Nat.mul_pos (by omega) LL1
    · rw [tot]; exact total_le
    · change (1:ℝ) ≤ S; exact_mod_cast S1
    · intro w
      have nt := U_nt _ w.2
      have sS := hS _ nt
      have sw := sX w
      have e : A.e w.1 ≤ A.s w.1 := es _ nt
      refine ⟨?_, ?_, ?_, c2 _ nt⟩
      · exact (Nat.cast_le (α := ℝ)).2 (show X.s0 w ≤ S by unfold Data.s at sw; omega)
      · exact (Nat.cast_le (α := ℝ)).2 (show X.s1 w ≤ S by unfold Data.s at sw; omega)
      · exact (Nat.cast_le (α := ℝ)).2 (show A.e w.1 ≤ S by omega)
    · intro w; rw [sX]; exact sn _
    · change (2 * (kk:ℝ) * chooseErr P.N P.A rr + 1) * (LL:ℝ) ≤ (Qn:ℝ) ^ 2
      have h1 : (2 * K.R D l * K.ceb D l + 1) * LL ≤ Qn ^ 2 := by
        have lL : l ≤ LL := by
          have : 1 * 1 * l ≤ rr * 2 ^ (D + 5) * l :=
            Nat.mul_le_mul (Nat.mul_le_mul rr1 Nat.one_le_two_pow) le_rfl
          simpa [hLL, K.L, hrr] using this
        have ce : K.ceb D l ≤ 192 * LL ^ 2 * rr ^ 2 := by
          unfold K.ceb
          rw [← hrr, ← hLL]
          have a : 2 * l + LL + 1 ≤ 4 * LL := by omega
          have r2 : rr ≤ rr * rr := Nat.le_mul_self _
          have r3 : 1 ≤ rr * rr := Nat.mul_pos rr1 rr1
          have b : rr + rr * rr + 4 ≤ 6 * rr ^ 2 := by rw [pow_two]; omega
          calc 2 * (2 * l + LL + 1) ^ 2 * (rr + rr * rr + 4)
              ≤ 2 * (4 * LL) ^ 2 * (6 * rr ^ 2) :=
                Nat.mul_le_mul (Nat.mul_le_mul le_rfl (Nat.pow_le_pow_left a 2)) b
            _ = 192 * LL ^ 2 * rr ^ 2 := by ring
        set R := K.R D l with hR
        have big : 1 ≤ R * LL ^ 2 * rr ^ 2 :=
          Nat.mul_pos (Nat.mul_pos (by omega) (Nat.pow_pos LL1)) (Nat.pow_pos rr1)
        have h2 : 2 * R * K.ceb D l + 1 ≤ 385 * R * LL ^ 2 * rr ^ 2 := by
          have h3 : 2 * R * K.ceb D l ≤ 2 * R * (192 * LL ^ 2 * rr ^ 2) := Nat.mul_le_mul le_rfl ce
          have e1 : 2 * R * (192 * LL ^ 2 * rr ^ 2) = 384 * (R * LL ^ 2 * rr ^ 2) := by ring
          have e2 : 385 * R * LL ^ 2 * rr ^ 2 = 385 * (R * LL ^ 2 * rr ^ 2) := by ring
          omega
        refine (Nat.mul_le_mul h2 le_rfl).trans ?_
        have e : Qn ^ 2 = 1000000 * R ^ 2 * rr ^ 4 * LL ^ 4 * l ^ 2 := by
          rw [Qdef]; ring
        rw [e]
        have m : 1 ≤ R * rr ^ 2 * LL * l ^ 2 :=
          Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by omega) (Nat.pow_pos rr1)) (by omega)) (Nat.pow_pos l1)
        calc 385 * R * LL ^ 2 * rr ^ 2 * LL = 385 * (R * rr ^ 2 * LL ^ 3) * 1 := by ring
          _ ≤ 1000000 * (R * rr ^ 2 * LL ^ 3) * (R * rr ^ 2 * LL * l ^ 2) :=
            Nat.mul_le_mul (Nat.mul_le_mul (by omega) le_rfl) m
          _ = 1000000 * R ^ 2 * rr ^ 4 * LL ^ 4 * l ^ 2 := by ring
      have h1' : (2 * (K.R D l : ℝ) * K.ceb D l + 1) * LL ≤ (Qn:ℝ) ^ 2 := by exact_mod_cast h1
      refine le_trans (mul_le_mul_of_nonneg_right ?_ (Nat.cast_nonneg _)) h1'
      refine add_le_add (mul_le_mul (mul_le_mul_of_nonneg_left ?_ zero_le_two) (ceb_le rr le_rfl) ce0
        (by positivity)) le_rfl
      exact_mod_cast (show kk ≤ K.R D l by omega)
    · intro i i1 im
      obtain ⟨j, rfl⟩ := index i i1 im
      exact card_pos.1 (by rw [Fcard]; exact card_pos.2 (g_ne j))
    · intro i i1 im k hk m hm
      obtain ⟨j, rfl⟩ := index i i1 im
      rw [Xd] at hk hm
      have e : ∑ w ∈ X.F (j.val + 1), X.u w k * X.u w m = ∑ y ∈ (g j).set, uu j y k * uu j y m := by
        rw [← Fsum j fun y => uu j y k * uu j y m]
        refine sum_congr rfl fun w hw => ?_
        have h := (Fmem j w).1 hw
        rw [Xu j w h, Xu j w h]
      rw [e, Fcard]
      exact uortho j k hk m hm
    · intro i i1 im α w hw
      obtain ⟨j, rfl⟩ := index i i1 im
      obtain ⟨a, ha⟩ := uto j α
      have val : ∀ w ∈ X.F (j.val + 1), Plan.lin X (j.val + 1) α w = SmallPower.lin (g j).V a w.1 := by
        intro w hw
        have h := (Fmem j w).1 hw
        unfold Plan.lin SmallPower.lin dotProduct
        rw [Xd, ← ha w.1 h]
        exact sum_congr rfl fun k _ => by rw [Xu j w h]
      have r := (g_vec j).reg a w.1 ((Fmem j w).1 hw)
      rw [val w hw, sum_congr rfl fun w hw => by rw [val w hw], Fcard,
        Fsum j fun y => SmallPower.lin (g j).V a y ^ 2]
      exact r
    · intro i i1 im
      obtain ⟨j, rfl⟩ := index i i1 im
      constructor
      · obtain ⟨a, ha⟩ := massL _ (g_mem j)
        exact toLin j a _ fun w hw => ha w ((Fmem j w).1 hw)
      · obtain ⟨one, hone⟩ := (g_vec j).base 0
        refine toLin j (fun i => if i = one then 1 else 0) _ fun w hw => ?_
        simp only [ite_mul, one_mul, zero_mul, sum_ite_eq', mem_univ, if_true]
        rw [hone _ ((Fmem j w).1 hw)]
        simp [SmallPower.base]
    · intro i i' i1 ii im χ hχ
      obtain ⟨a, rfl⟩ := index i (by omega) im
      obtain ⟨b, rfl⟩ := index i' i1 (by change a.val + 1 ≤ kk at im; omega)
      -- `b` is the parents' family, `a` the children's
      by_cases ab : (g a).ht < (g b).ht
      swap
      · have none : ∀ v ∈ X.F (b.val + 1), child X (a.val + 1) χ v = 0 := by
          intro v hv
          refine sum_eq_zero fun y hy => ?_
          obtain ⟨_, py, fy⟩ := mem_filter.1 hy
          have ya : y.1 ∈ (g a).set := (Fmem a y).1 (mem_filter.2 ⟨mem_univ _, fy⟩)
          have h1 := ((g_vec a).mem _ ya).2
          have h2 := ((g_vec b).mem _ ((Fmem b v).1 hv)).2
          have h3 := A.ht_lt _ (U_nt _ y.2)
          rw [(Xpar y v).1 py] at h3
          omega
        exact ⟨0, fun v hv => by rw [none v hv]; simp⟩
      obtain ⟨one, hone⟩ := (g_vec a).base 0
      have linq : ∀ (c : Fin (g a).d → ℝ) (f : W → ℝ), (∀ y ∈ X.F (a.val + 1), f y = ∑ i, c i * ((g a).V y.1 i : ℝ)) →
          ∃ q : Fin (g a).d → Fin (g a).d → ℝ, ∀ y ∈ X.F (a.val + 1),
            f y = ∑ i, ∑ i', q i i' * ((g a).V y.1 i : ℝ) * ((g a).V y.1 i' : ℝ) := by
        intro c f hf
        refine ⟨fun i i' => if i' = one then c i else 0, fun y hy => ?_⟩
        rw [hf y hy]
        refine sum_congr rfl fun i _ => ?_
        simp only [ite_mul, zero_mul]
        rw [sum_ite_eq', if_pos (mem_univ _), hone _ ((Fmem a y).1 hy)]
        simp [SmallPower.base]
      have coordq : ∀ k < dd a, ∃ c : Fin (g a).d → ℝ, ∀ y ∈ X.F (a.val + 1), X.u y k = ∑ i, c i * ((g a).V y.1 i : ℝ) := by
        intro k hk
        obtain ⟨c, hc⟩ := uto a (fun m => if m = k then 1 else 0)
        refine ⟨c, fun y hy => ?_⟩
        have h := (Fmem a y).1 hy
        rw [← hc y.1 h, Xu a y h]
        simp [hk]
      have baseq : ∀ (t : Fin 5) (f : W → ℝ), (∀ y ∈ X.F (a.val + 1), f y = (SmallPower.base A y.1 t : ℝ)) →
          ∃ q : Fin (g a).d → Fin (g a).d → ℝ, ∀ y ∈ X.F (a.val + 1),
            f y = ∑ i, ∑ i', q i i' * ((g a).V y.1 i : ℝ) * ((g a).V y.1 i' : ℝ) := by
        intro t f hf
        obtain ⟨z, hz⟩ := (g_vec a).base t
        refine linq (fun i => if i = z then 1 else 0) f fun y hy => ?_
        simp only [ite_mul, one_mul, zero_mul, sum_ite_eq', mem_univ, if_true]
        rw [hf y hy, hz _ ((Fmem a y).1 hy)]
      have quad : ∃ q : Fin (g a).d → Fin (g a).d → ℝ, ∀ y ∈ X.F (a.val + 1),
          χ y = ∑ i, ∑ i', q i i' * ((g a).V y.1 i : ℝ) * ((g a).V y.1 i' : ℝ) := by
        cases hχ with
        | u k hk =>
          rw [Xd] at hk
          obtain ⟨c, hc⟩ := coordq k hk
          exact linq c _ hc
        | uu k m hk hm =>
          rw [Xd] at hk hm
          obtain ⟨c, hc⟩ := coordq k hk
          obtain ⟨c', hc'⟩ := coordq m hm
          refine ⟨fun i i' => c i * c' i', fun y hy => ?_⟩
          change X.u y k * X.u y m = _
          rw [hc y hy, hc' y hy, sum_mul_sum]
          exact sum_congr rfl fun i _ => sum_congr rfl fun i' _ => by ring
        | one => exact baseq 0 _ fun _ _ => by simp [SmallPower.base]
        | mass =>
          obtain ⟨c, hc⟩ := massL _ (g_mem a)
          exact linq c _ fun y hy => hc y ((Fmem a y).1 hy)
        | s0 => exact baseq 1 _ fun y _ => by change (scolor A y.1 false : ℝ) = _; simp [SmallPower.base]
        | s1 => exact baseq 2 _ fun y _ => by change (scolor A y.1 true : ℝ) = _; simp [SmallPower.base]
        | e => exact baseq 3 _ fun y _ => by change (A.e y.1 : ℝ) = _; simp [SmallPower.base]
        | c => exact baseq 4 _ fun y _ => by change (A.c y.1 : ℝ) = _; simp [SmallPower.base]
      obtain ⟨q, hq⟩ := quad
      obtain ⟨c, hc⟩ := childV a b ab q
      refine toLin b c _ fun v hv => ?_
      rw [← hc v ((Fmem b v).1 hv), ← kidsum a v (fun y => ∑ i, ∑ i', q i i' * ((g a).V y i : ℝ) * ((g a).V y i' : ℝ))]
      exact sum_congr rfl fun y hy => hq y (mem_filter.2 ⟨mem_univ _, (mem_filter.1 hy).2.2⟩)
    · intro i i1 im
      obtain ⟨j, rfl⟩ := index i i1 (le_trans im mi_le)
      have ij : inner (g j) := (mi_iff j).2 (by change j.val + 1 ≤ mi at im; omega)
      obtain ⟨v, hv, F, hF, w, hw, pw⟩ := ij
      have vU := inU j v hv
      have wU : w ∈ U := (memU w).2 ⟨F, hF, hw⟩
      have mv : 0 < X.mass ⟨v, vU⟩ := by
        rw [X.mass_eq]
        refine lt_of_lt_of_le ?_ (single_le_sum (fun _ _ => Nat.zero_le _)
          (show (⟨w, wU⟩ : W) ∈ univ.filter (fun y => X.p y = some ⟨v, vU⟩) from
            mem_filter.2 ⟨mem_univ _, (Xpar _ _).2 pw⟩))
        have := sn w
        rw [sX]
        change 0 < A.s w + _
        omega
      refine lt_of_lt_of_le (show (0:ℝ) < X.mass ⟨v, vU⟩ by exact_mod_cast mv)
        (single_le_sum (f := fun w => (X.mass w : ℝ)) (fun _ _ => Nat.cast_nonneg _) ((Fmem j _).2 hv))
    · intro i i1 im
      obtain ⟨j, rfl⟩ := index i i1 (le_trans im mi_le)
      change (Qn:ℝ) ^ (2 * D + 10) ≤ (Qn:ℝ) ^ (2 * D + 10 + htf (j.val + 1))
        ∧ 2 * (Qn:ℝ) ^ (2 * D + 10 + htf (j.val + 1)) ≤ ((X.F (j.val + 1)).card : ℝ)
      rw [htf_at, Fcard]
      refine ⟨pow_le_pow_right₀ Q1 (by omega), ?_⟩
      have h1 : 2 * Qn ^ (2 * D + 10 + (g j).ht) ≤ (g j).set.card := by
        have a : Qn ^ (2 * D + 10 + (g j).ht) ≤ Qn ^ (3 * D + 10) :=
          Nat.pow_le_pow_right (by omega) (by have := g_ht j; omega)
        have b := g_card j
        unfold K.N0 at b
        rw [← hQn] at b
        omega
      exact_mod_cast h1
    · intro i i1 im
      obtain ⟨j, rfl⟩ := index i i1 im
      rw [htf_at]
      exact g_ht j
    · intro i i1 im
      obtain ⟨j, rfl⟩ := index i i1 (le_trans im mi_le)
      rw [htf_at]
      obtain ⟨v, hv, F, hF, w, hw, pw⟩ := (mi_iff j).2 (by change j.val + 1 ≤ mi at im; omega)
      have h1 := ((Sd.each F hF).2.1.mem w hw)
      have h2 := ((g_vec j).mem v hv).2
      have h3 := A.ht_lt w h1.1
      rw [pw] at h3
      omega
    · intro i i' i1 ii im
      obtain ⟨a, rfl⟩ := index i i1 (le_trans ii (le_trans im mi_le))
      obtain ⟨b, rfl⟩ := index i' (by omega) (le_trans im mi_le)
      change a.val + 1 ≤ b.val + 1 at ii
      change b.val + 1 ≤ mi at im
      rw [tau_at, tau_at]
      have ia : inner (g a) := (mi_iff a).2 (by omega)
      have ib : inner (g b) := (mi_iff b).2 (by omega)
      have m := mono (show a ≤ b from Fin.le_def.2 (by omega))
      simp only [Function.comp, hkey, Prod.Lex.toLex_le_toLex] at m
      have e1 : decide (¬ inner (fs.get (σ a))) = false := decide_eq_false (not_not.2 ia)
      have e2 : decide (¬ inner (fs.get (σ b))) = false := decide_eq_false (not_not.2 ib)
      rw [e1, e2] at m
      rcases m with m | ⟨_, m⟩
      · exact absurd m (lt_irrefl _)
      · change -tauF (g a) ≤ -tauF (g b) at m
        linarith
    · intro w v e
      have h1 := (Xpar w v).1 e
      have e1 : htf (X.fam w) = (g (idx w)).ht := htf_at (idx w)
      have e2 : htf (X.fam v) = (g (idx v)).ht := htf_at (idx v)
      rw [e1, e2]
      have a := ((g_vec (idx w)).mem _ (hidx w)).2
      have b := ((g_vec (idx v)).mem _ (hidx v)).2
      have c := A.ht_lt _ (U_nt _ w.2)
      rw [h1] at c
      omega
  -- the edges
  set u := (univ.filter fun v => A.set v ∉ U).card with hu
  -- children of one set
  have kids_le : ∀ v : W, (∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1))
      = ∑ y ∈ (A.children v.1).filter (fun y => y ∈ U), ((A.c y : ℝ) - 1) := by
    intro v
    refine sum_bij (fun w _ => w.1) (fun w hw => ?_) (fun a _ b _ e => Subtype.ext e) (fun y hy => ?_)
      (fun _ _ => rfl)
    · rw [mem_filter]
      exact ⟨mem_filter.2 ⟨mem_univ _, U_nt _ w.2, (Xpar w v).1 (mem_filter.1 hw).2⟩, w.2⟩
    · obtain ⟨c, yU⟩ := mem_filter.1 hy
      exact ⟨⟨y, yU⟩, mem_filter.2 ⟨mem_univ _, (Xpar _ _).2 (mem_filter.1 c).2.2⟩, rfl⟩
  have child_c : ∀ y v, y ∈ A.children v → (0:ℝ) ≤ (A.c y : ℝ) - 1 ∧ (A.c y : ℝ) - 1 ≤ 1 := by
    intro y v hy
    rcases G.c12 y (mem_filter.1 hy).2.1 with h | h <;> rw [h] <;> norm_num
  have identR : ∀ v, v ≠ A.top → (∑ y ∈ A.children v, ((A.c y : ℝ) - 1)) + A.e v + 1 = A.s v := by
    intro v hv
    have e : ∑ y ∈ A.children v, ((A.c y : ℝ) - 1) = ((∑ y ∈ A.children v, (A.c y - 1) : ℕ) : ℝ) := by
      rw [Nat.cast_sum]
      refine sum_congr rfl fun y hy => ?_
      have : 1 ≤ A.c y := by rcases G.c12 y (mem_filter.1 hy).2.1 with h | h <;> omega
      rw [Nat.cast_sub this, Nat.cast_one]
    rw [e]
    exact_mod_cast G.ident v hv
  have Ed : Edges X (Z.card : ℝ) (u : ℝ) := by
    refine ⟨fun w => ?_, fun v => ?_, ?_, ?_⟩
    · change 1 ≤ A.c w.1
      rcases G.c12 _ (U_nt _ w.2) with h | h <;> omega
    · rw [kids_le, sX]
      change _ + (A.e v.1 : ℝ) + 1 ≤ _
      rw [← identR v.1 (U_nt _ v.2)]
      have := sum_le_sum_of_subset_of_nonneg (f := fun y => (A.c y : ℝ) - 1)
        (filter_subset (fun y => y ∈ U) (A.children v.1)) (fun y hy _ => (child_c y _ hy).1)
      linarith
    · have each : ∀ v : W, (X.s v : ℝ) - 1 - X.e v - (∑ w ∈ univ.filter (fun w => X.p w = some v), ((X.c w : ℝ) - 1))
          ≤ ((Z.filter fun y => A.par y = v.1).card : ℝ) := by
        intro v
        rw [kids_le, sX]
        change _ - (A.e v.1 : ℝ) - _ ≤ _
        rw [← identR v.1 (U_nt _ v.2),
          ← sum_filter_add_sum_filter_not (A.children v.1) (fun y => y ∈ U)]
        have rest : ∑ y ∈ (A.children v.1).filter (fun y => y ∉ U), ((A.c y : ℝ) - 1)
            ≤ ((Z.filter fun y => A.par y = v.1).card : ℝ) := by
          refine (sum_le_sum (g := fun _ => (1:ℝ)) fun y hy => (child_c y _ (mem_filter.1 hy).1).2).trans ?_
          rw [sum_const, nsmul_eq_mul, mul_one]
          refine Nat.cast_le.2 (card_le_card fun y hy => ?_)
          obtain ⟨c, yU⟩ := mem_filter.1 hy
          have c' := (mem_filter.1 c).2
          exact mem_filter.2 ⟨(nt_cases y c'.1).resolve_left yU, c'.2⟩
        linarith
      refine (sum_le_sum fun v _ => each v).trans ?_
      have h1 : ∑ v : W, (Z.filter fun y => A.par y = v.1).card ≤ Z.card := by
        rw [sum_coe_sort U (fun v => (Z.filter fun y => A.par y = v).card), sum_card_fiberwise_eq_card_filter]
        exact card_filter_le _ _
      exact_mod_cast h1
    · -- the children of the nodes above the last cut
      have maps : ∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1)
          ≤ ∑ v ∈ insert A.top Z, ∑ y ∈ A.children v, ((A.c y : ℝ) - 1) := by
        have e : ∑ w ∈ univ.filter (fun w => X.p w = none), ((X.c w : ℝ) - 1)
            = ∑ y ∈ U.filter (fun y => A.par y ∉ U), ((A.c y : ℝ) - 1) := by
          have none : ∀ w : W, X.p w = none ↔ A.par w.1 ∉ U := by
            intro w
            change (if h : A.par w.1 ∈ U then some (⟨A.par w.1, h⟩ : W) else none) = none ↔ _
            split
            · next h => exact ⟨fun c => (by cases c), fun c => absurd h c⟩
            · next h => exact ⟨fun _ => h, fun _ => rfl⟩
          refine sum_bij (fun w _ => w.1) (fun w hw => ?_) (fun a _ b _ e => Subtype.ext e) (fun y hy => ?_)
            (fun _ _ => rfl)
          · exact mem_filter.2 ⟨w.2, (none w).1 (mem_filter.1 hw).2⟩
          · obtain ⟨yU, c⟩ := mem_filter.1 hy
            exact ⟨⟨y, yU⟩, mem_filter.2 ⟨mem_univ _, (none _).2 c⟩, rfl⟩
        rw [e, ← sum_fiberwise_of_maps_to (g := A.par) (t := insert A.top Z)
          (s := U.filter fun y => A.par y ∉ U) (fun y hy => (notU _).1 (mem_filter.1 hy).2)]
        refine sum_le_sum fun v _ => sum_le_sum_of_subset_of_nonneg (fun y hy => ?_)
          fun y hy _ => (child_c y v hy).1
        obtain ⟨c, p⟩ := mem_filter.1 hy
        exact mem_filter.2 ⟨mem_univ _, U_nt _ (mem_filter.1 c).1, p⟩
      refine maps.trans ?_
      have h2 : ∑ v ∈ insert A.top Z, ∑ y ∈ A.children v, ((A.c y : ℝ) - 1) ≤ ∑ v ∈ insert A.top Z, (A.s v : ℝ) := by
        refine sum_le_sum fun v hv => ?_
        rcases mem_insert.1 hv with c | c
        · rw [c]
          have e : ∑ y ∈ A.children A.top, ((A.c y : ℝ) - 1) = ((∑ y ∈ A.children A.top, (A.c y - 1) : ℕ) : ℝ) := by
            rw [Nat.cast_sum]
            refine sum_congr rfl fun y hy => ?_
            have : 1 ≤ A.c y := by rcases G.c12 y (mem_filter.1 hy).2.1 with h | h <;> omega
            rw [Nat.cast_sub this, Nat.cast_one]
          rw [e]
          exact_mod_cast G.topsum
        · have := identR v (Sd.Zok v c).1
          have e0 : (0:ℝ) ≤ A.e v := Nat.cast_nonneg _
          linarith
      refine h2.trans ?_
      have h3 : u = ∑ v ∈ insert A.top Z, A.s v := by rw [uval, sum_insert topZ]
      rw [h3]; push_cast; exact le_rfl
  -- the tree as the numbering sees it
  have wne : Nonempty W := by
    obtain ⟨y, hy⟩ := g_ne ⟨0, kk0⟩
    exact ⟨⟨y, inU _ y hy⟩⟩
  set shape : Sym2 V → W × Bool → Prop := fun d t =>
    d.map A.set = if t.2 then s(t.1.1, A.par t.1.1) else s(t.1.1, t.1.1) with hshape
  have uniq : ∀ d t t', shape d t → shape d t' → t = t' := by
    intro d ⟨a, b⟩ ⟨a', b'⟩ h h'
    simp only [hshape] at h h'
    rw [h] at h'
    have ha := A.ht_lt _ (U_nt _ a.2)
    have ha' := A.ht_lt _ (U_nt _ a'.2)
    have lt_of : ∀ x y : ι, y = A.par x → x ≠ A.top → A.ht x < A.ht y := fun x y e h => e ▸ A.ht_lt x h
    have na := U_nt _ a.2
    have na' := U_nt _ a'.2
    cases b <;> cases b' <;> simp only [Bool.false_eq_true, if_false, if_true, Sym2.eq_iff] at h'
    · have x : a.1 = a'.1 := by rcases h' with ⟨x, _⟩ | ⟨x, _⟩ <;> exact x
      rw [Subtype.ext x]
    · exfalso
      have e : A.par a'.1 = a'.1 := by
        rcases h' with ⟨x, y⟩ | ⟨x, y⟩
        · exact y.symm.trans x
        · exact x.symm.trans y
      have := A.ht_lt _ na'
      rw [e] at this
      exact lt_irrefl _ this
    · exfalso
      have e : A.par a.1 = a.1 := by
        rcases h' with ⟨x, y⟩ | ⟨x, y⟩
        · first | exact x.trans y.symm | exact (x.trans y.symm).symm
        · first | exact y.trans x.symm | exact (y.trans x.symm).symm
      have := A.ht_lt _ na
      rw [e] at this
      exact lt_irrefl _ this
    · rcases h' with ⟨x, _⟩ | ⟨x, y⟩
      · rw [Subtype.ext x]
      · exfalso
        have h1 := A.ht_lt _ na
        have h2 := A.ht_lt _ na'
        rw [y] at h1
        rw [← x] at h2
        omega
  set kept : Finset (Sym2 V) := A.kept.filter fun d => ∃ t, shape d t with hkept
  set tag : Sym2 V → W × Bool := fun d =>
    if h : ∃ t, shape d t then Classical.choose h else (Classical.choice wne, false) with htag
  have tag_iff : ∀ d t, (d ∈ kept ∧ tag d = t) ↔ (d ∈ A.kept ∧ shape d t) := by
    intro d t
    rw [hkept, mem_filter]
    constructor
    · rintro ⟨⟨k, ex⟩, e⟩
      refine ⟨k, ?_⟩
      rw [← e]
      simp only [htag, dif_pos ex]
      exact Classical.choose_spec ex
    · rintro ⟨k, sh⟩
      refine ⟨⟨k, t, sh⟩, ?_⟩
      have ex : ∃ t, shape d t := ⟨t, sh⟩
      simp only [htag, dif_pos ex]
      exact uniq d _ _ (Classical.choose_spec ex) sh
  have count : ∀ t, (kept.filter fun d => tag d = t).card = (A.kept.filter fun d => shape d t).card := by
    intro t
    refine congrArg card (ext fun d => ?_)
    rw [mem_filter, tag_iff d t, mem_filter]
  set T : Nodes X V :=
    { sw := fun v => if h : A.set v ∈ U then some ⟨A.set v, h⟩ else none
      col := A.col
      edges := A.edges
      kept := kept
      tag := tag
      kept_sub := (filter_subset _ _).trans A.kept_sub
      card_edges := A.card_edges
      proper := A.proper
      ends := by
        intro d hd
        obtain ⟨k, sh⟩ := (tag_iff d (tag d)).1 ⟨hd, rfl⟩
        have swU : ∀ (x : V) (w : W), A.set x = w.1 →
            (if h : A.set x ∈ U then some (⟨A.set x, h⟩ : W) else none) = some w := by
          intro x w e
          rw [dif_pos (show A.set x ∈ U by rw [e]; exact w.2)]
          exact congrArg some (Subtype.ext e)
        induction d using Sym2.ind with
        | _ x y =>
          have sh' : s(A.set x, A.set y)
              = if (tag s(x, y)).2 then s((tag s(x, y)).1.1, A.par (tag s(x, y)).1.1)
                else s((tag s(x, y)).1.1, (tag s(x, y)).1.1) := sh
          set w := (tag s(x, y)).1 with hw
          have pw : (if h : A.set y ∈ U then some (⟨A.set y, h⟩ : W) else none) = X.p w
              ∨ A.set y ≠ A.par w.1 := by
            by_cases c : A.set y = A.par w.1
            swap
            · exact Or.inr c
            refine Or.inl ?_
            change _ = (if h : A.par w.1 ∈ U then some (⟨A.par w.1, h⟩ : W) else none)
            simp only [c]
          have px : (if h : A.set x ∈ U then some (⟨A.set x, h⟩ : W) else none) = X.p w
              ∨ A.set x ≠ A.par w.1 := by
            by_cases c : A.set x = A.par w.1
            swap
            · exact Or.inr c
            refine Or.inl ?_
            change _ = (if h : A.par w.1 ∈ U then some (⟨A.par w.1, h⟩ : W) else none)
            simp only [c]
          cases hb : (tag s(x, y)).2
          · rw [hb, if_neg Bool.false_ne_true, Sym2.eq_iff] at sh'
            have e : A.set x = w.1 ∧ A.set y = w.1 := by
              rcases sh' with h | h
              · exact h
              · exact h
            exact ⟨x, y, rfl, swU x w e.1, by rw [if_neg Bool.false_ne_true]; exact swU y w e.2⟩
          · rw [hb, if_pos rfl, Sym2.eq_iff] at sh'
            rcases sh' with ⟨h1, h2⟩ | ⟨h1, h2⟩
            · exact ⟨x, y, rfl, swU x w h1, by
                rw [if_pos rfl]; exact pw.resolve_right (fun c => c h2)⟩
            · exact ⟨y, x, Sym2.eq_swap, swU y w h2, by
                rw [if_pos rfl]; exact px.resolve_right (fun c => c h1)⟩
      s0 := fun w => by
        refine congrArg card (filter_congr fun v _ => and_congr_left fun _ => ?_)
        constructor
        · intro e
          rw [dif_pos (show A.set v ∈ U by rw [e]; exact w.2)]
          exact congrArg some (Subtype.ext e)
        · intro e
          split at e
          · rw [← Option.some.inj e]
          · cases e
      s1 := fun w => by
        refine congrArg card (filter_congr fun v _ => and_congr_left fun _ => ?_)
        constructor
        · intro e
          rw [dif_pos (show A.set v ∈ U by rw [e]; exact w.2)]
          exact congrArg some (Subtype.ext e)
        · intro e
          split at e
          · rw [← Option.some.inj e]
          · cases e
      e := fun w => by
        rw [count]
        rfl
      c := fun w => by
        rw [count]
        rfl } with hT
  have Tu : T.u = u := by
    refine congrArg card (filter_congr fun v _ => ?_)
    change (if h : A.set v ∈ U then some (⟨A.set v, h⟩ : W) else none) = none ↔ _
    split
    · next h => exact ⟨fun c => (by cases c), fun c => absurd h c⟩
    · next h => exact ⟨fun _ => h, fun _ => rfl⟩
  obtain ⟨f, hf⟩ := numbering T Hy Ed (by rw [Tu]) (Nat.cast_nonneg _)
  -- the error
  have slk_le : ∀ i, 1 ≤ i → i ≤ kk → slk X P i ≤ 30 * K.R D l * K.Mm D l ∧ 0 ≤ slk X P i := by
    intro i i1 ik
    unfold slk
    split
    swap
    · exact ⟨by positivity, le_rfl⟩
    obtain ⟨j, rfl⟩ := index i i1 ik
    change 30 * ((j.val + 1 : ℕ) : ℝ) * (Qn:ℝ) ^ (2 * D + 10 + htf (j.val + 1)) ≤ _ ∧
      0 ≤ 30 * ((j.val + 1 : ℕ) : ℝ) * (Qn:ℝ) ^ (2 * D + 10 + htf (j.val + 1))
    rw [htf_at]
    refine ⟨?_, by positivity⟩
    have a : ((j.val + 1 : ℕ) : ℝ) ≤ K.R D l := by exact_mod_cast (show j.val + 1 ≤ K.R D l by omega)
    have b : (Qn:ℝ) ^ (2 * D + 10 + (g j).ht) ≤ K.Mm D l := by
      unfold K.Mm
      push_cast
      rw [← hQn]
      exact pow_le_pow_right₀ Q1 (by have := g_ht j; omega)
    gcongr
  have Mm0 : (0:ℝ) ≤ K.Mm D l := Nat.cast_nonneg _
  have R0 : (0:ℝ) ≤ K.R D l := Nat.cast_nonneg _
  have Phi_le : Phis X P rr ≤ K.Phib D l ∧ 0 ≤ Phis X P rr := by
    have each : ∀ i ∈ Icc 1 X.m, Phi X P rr i ≤ 2 * K.R D l * (K.ceb D l + 1) + 30 * K.R D l * K.Mm D l
        ∧ 0 ≤ Phi X P rr i := by
      intro i hi
      obtain ⟨i1, ik⟩ := mem_Icc.1 hi
      have iR : (i:ℝ) ≤ K.R D l := by
        exact_mod_cast (show i ≤ K.R D l by change i ≤ kk at ik; omega)
      obtain ⟨a, b⟩ := slk_le i i1 ik
      have c := ceb_le rr le_rfl
      unfold Phi
      exact ⟨add_le_add (mul_le_mul (mul_le_mul_of_nonneg_left iR zero_le_two) (add_le_add c le_rfl)
        (by positivity) (by positivity)) a, add_nonneg (mul_nonneg (by positivity) (by positivity)) b⟩
    refine ⟨?_, sum_nonneg fun i hi => (each i hi).2⟩
    refine (sum_le_sum fun i hi => (each i hi).1).trans ?_
    rw [sum_const, Nat.card_Icc, nsmul_eq_mul]
    unfold K.Phib
    push_cast
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    exact_mod_cast (show X.m + 1 - 1 ≤ K.R D l by change kk + 1 - 1 ≤ _; omega)
  have SR : (1:ℝ) ≤ S := by exact_mod_cast S1
  have S0 : (0:ℝ) ≤ S := by linarith
  have Delta_le : Delta X P rr ≤ S * K.Db D l := by
    have E1le : E1 X P rr ≤ K.Eb D l := by
      unfold E1 K.Eb
      push_cast
      rw [← hLL]
      refine mul_le_mul_of_nonneg_right (add_le_add (mul_le_mul (mul_le_mul_of_nonneg_left ?_ zero_le_two)
        (ceb_le rr le_rfl) ce0 (by positivity)) le_rfl) (Nat.cast_nonneg _)
      exact_mod_cast (show X.m ≤ K.R D l by change kk ≤ _; omega)
    have E10 := E1_nonneg Hy
    have sq : Real.sqrt rr ≤ rr := by
      rw [Real.sqrt_le_left (by positivity)]
      exact le_self_pow₀ (by exact_mod_cast rr1) two_ne_zero
    have each : ∀ j ∈ Icc 1 X.mi, 2 * P.S * (2 * Real.sqrt rr * E1 X P rr + 8 * P.M j + 3 * slk X P j)
        ≤ S * (2 * (2 * rr * K.Eb D l + 8 * K.Mm D l + 3 * (30 * K.R D l * K.Mm D l))) := by
      intro j hj
      obtain ⟨j1, jm⟩ := mem_Icc.1 hj
      have jk : j ≤ kk := le_trans jm mi_le
      have M : P.M j ≤ K.Mm D l := by
        obtain ⟨b, rfl⟩ := index j j1 jk
        change (Qn:ℝ) ^ (2 * D + 10 + htf (b.val + 1)) ≤ _
        rw [htf_at]
        unfold K.Mm
        push_cast
        rw [← hQn]
        exact pow_le_pow_right₀ Q1 (by have := g_ht b; omega)
      have h1 : 2 * Real.sqrt rr * E1 X P rr ≤ 2 * rr * K.Eb D l :=
        mul_le_mul (mul_le_mul_of_nonneg_left sq zero_le_two) E1le E10 (by positivity)
      have h2 := (slk_le j j1 jk).1
      change 2 * (S:ℝ) * _ ≤ _
      have := mul_le_mul_of_nonneg_left (show 2 * Real.sqrt rr * E1 X P rr + 8 * P.M j + 3 * slk X P j
        ≤ 2 * rr * K.Eb D l + 8 * K.Mm D l + 3 * (30 * K.R D l * K.Mm D l) by linarith)
        (show (0:ℝ) ≤ 2 * S by linarith)
      linarith
    refine (sum_le_sum each).trans ?_
    rw [sum_const, Nat.card_Icc, nsmul_eq_mul]
    unfold K.Db
    push_cast
    rw [← hrr]
    have mR : ((X.mi + 1 - 1 : ℕ) : ℝ) ≤ K.R D l := by
      exact_mod_cast (show X.mi + 1 - 1 ≤ K.R D l by change mi + 1 - 1 ≤ _; omega)
    refine (mul_le_mul_of_nonneg_right mR (by positivity)).trans (le_of_eq (by ring))
  refine ⟨f, fun t ht => ?_⟩
  obtain ⟨lo, hi⟩ := hf t ht
  have edges : T.edges = A.edges := rfl
  rw [edges, Tu] at lo hi
  set err := 2 * (u:ℝ) + Z.card + 2 * (2 * P.S * Phis X P rr) + delta X P rr + 4 with herr
  have errle : err ≤ ((2 * A.s A.top + S * K.Kf D l : ℕ) : ℝ) := by
    have h1 : (u:ℝ) ≤ A.s A.top + S * (D * K.N0 D l) := by
      have : u ≤ A.s A.top + S * (D * K.N0 D l) := by
        rw [uval]
        refine Nat.add_le_add le_rfl (Zs.trans ?_)
        rw [Nat.mul_comm S]
        exact Nat.mul_le_mul Zc le_rfl
      exact_mod_cast this
    have h2 : (Z.card:ℝ) ≤ S * (D * K.N0 D l) := by
      have : Z.card ≤ S * (D * K.N0 D l) := Zc.trans (Nat.le_mul_of_pos_left _ S1)
      exact_mod_cast this
    have PS : P.S = (S:ℝ) := rfl
    have h3 : (S:ℝ) * Phis X P rr ≤ S * K.Phib D l := mul_le_mul_of_nonneg_left Phi_le.1 S0
    have h4 : delta X P rr ≤ S * K.Db D l + 2 * (S * K.Phib D l) + 16 * (S * K.Phib D l) := by
      unfold delta
      rw [PS]
      have h5 : Phis X P rr ≤ S * K.Phib D l :=
        Phi_le.1.trans (le_mul_of_one_le_left (Nat.cast_nonneg _) SR)
      nlinarith [Delta_le]
    rw [herr, PS]
    unfold K.Kf
    push_cast
    nlinarith
  have goalR : (t:ℝ) ≤ ((A.edges.filter fun d => Nearly.len f d ≤ t).card : ℝ) + ((2 * A.s A.top + S * K.Kf D l : ℕ) : ℝ)
      ∧ ((A.edges.filter fun d => Nearly.len f d ≤ t).card : ℝ) ≤ t + ((2 * A.s A.top + S * K.Kf D l : ℕ) : ℝ) :=
    ⟨by linarith, by linarith⟩
  have mono_b : 2 * A.s A.top + S * K.Kf D l ≤ 2 * A.s A.top + S * (C * l ^ E) :=
    Nat.add_le_add le_rfl (Nat.mul_le_mul le_rfl (poly l l1))
  obtain ⟨g1, g2⟩ := goalR
  have g1' : t ≤ (A.edges.filter fun d => Nearly.len f d ≤ t).card + (2 * A.s A.top + S * K.Kf D l) := by
    exact_mod_cast g1
  have g2' : (A.edges.filter fun d => Nearly.len f d ≤ t).card ≤ t + (2 * A.s A.top + S * K.Kf D l) := by
    exact_mod_cast g2
  exact ⟨g1'.trans (Nat.add_le_add le_rfl mono_b), g2'.trans (Nat.add_le_add le_rfl mono_b)⟩

/-- **Every tree**: the `k`-th shortest edge has length within `n^(1/D)` times a power of `log n` of `k`. -/
theorem small_power_layers : SmallPowerLayers := layers_of_theorem3 theorem3

/-- **Every tree**: every length right up to an arbitrarily small power of `n`. -/
theorem small_power : SmallPowerEps := eps_of_layers small_power_layers

end SmallPower
