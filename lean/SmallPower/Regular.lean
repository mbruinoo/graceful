import Mathlib

/-!
# The determinant step of Lemma 2 (section 4 of `small_power_B_31dec.md`)

Whole-number vectors `v i`, `i ∈ P`.  Throwing out, one at a time, a vector which carries too much of some linear
function, stops before many have gone: the determinant of `∑ v vᵀ`, taken in a basis of the whole-number combinations
of the vectors still there, is a whole number `≥ 1`.

**A difference from the page:** the basis is of the `ℤ`-span of the vectors themselves, not of all whole-number points
in their span.  When the dimension drops, the thrown vector completes a basis of the others' span, so the determinant
does not change.
-/

open Finset Matrix

namespace SmallPower

variable {ι : Type} [DecidableEq ι] {d : ℕ} (v : ι → Fin d → ℤ)

/-- The whole-number combinations of the vectors in `S`. -/
def Nsp (S : Finset ι) : Submodule ℤ (Fin d → ℤ) := Submodule.span ℤ (v '' S)

theorem mem_Nsp {S : Finset ι} {w : ι} (hw : w ∈ S) : v w ∈ Nsp v S :=
  Submodule.subset_span ⟨w, hw, rfl⟩

/-- Coordinates of `v w` in a basis of the span. -/
noncomputable def co {S : Finset ι} {k : ℕ} (b : Module.Basis (Fin k) ℤ (Nsp v S)) (w : ι) : Fin k → ℤ :=
  open Classical in if h : v w ∈ Nsp v S then b.repr ⟨v w, h⟩ else 0

/-- `∑ c cᵀ` over `T`. -/
def gram {k : ℕ} (c : ι → Fin k → ℤ) (T : Finset ι) : Matrix (Fin k) (Fin k) ℤ := ∑ w ∈ T, vecMulVec (c w) (c w)

/-- The same over the reals. -/
def rgram {k : ℕ} (c : ι → Fin k → ℤ) (T : Finset ι) : Matrix (Fin k) (Fin k) ℝ := (gram c T).map (Int.castRingHom ℝ)

theorem det_rgram {k : ℕ} (c : ι → Fin k → ℤ) (T : Finset ι) : (rgram c T).det = ((gram c T).det : ℝ) := by
  rw [rgram, ← RingHom.mapMatrix_apply, ← RingHom.map_det]; rfl

theorem rgram_quad {k : ℕ} (c : ι → Fin k → ℤ) (T : Finset ι) (x y : Fin k → ℝ) :
    x ⬝ᵥ (rgram c T *ᵥ y) = ∑ w ∈ T, (x ⬝ᵥ fun j => (c w j : ℝ)) * (y ⬝ᵥ fun j => (c w j : ℝ)) := by
  have e : rgram c T = ∑ w ∈ T, vecMulVec (fun j => (c w j : ℝ)) (fun j => (c w j : ℝ)) := by
    ext i j
    simp [rgram, gram, Matrix.sum_apply, vecMulVec_apply]
  rw [e, sum_mulVec, dotProduct_sum]
  refine sum_congr rfl fun w _ => ?_
  rw [vecMulVec_mulVec, dotProduct_smul, op_smul_eq_mul, dotProduct_comm _ y]

theorem rgram_psd {k : ℕ} (c : ι → Fin k → ℤ) (T : Finset ι) : (rgram c T).PosSemidef := by
  refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun x => ?_
  · ext i j
    simp [rgram, gram, Matrix.sum_apply, vecMulVec_apply, mul_comm]
  · rw [star_trivial, rgram_quad]
    exact sum_nonneg fun w _ => mul_self_nonneg _

/-- In a basis of the span, the determinant is at least `1`. -/
theorem gram_pos {S : Finset ι} {k : ℕ} (b : Module.Basis (Fin k) ℤ (Nsp v S)) :
    (rgram (co v b) S).PosDef ∧ 1 ≤ (gram (co v b) S).det := by
  classical
  have pd : (rgram (co v b) S).PosDef := by
    refine PosDef.of_dotProduct_mulVec_pos (rgram_psd _ _).1 fun x hx => ?_
    rw [star_trivial, rgram_quad]
    refine lt_of_le_of_ne (sum_nonneg fun w _ => mul_self_nonneg _) fun h => hx ?_
    have zero : ∀ w ∈ S, x ⬝ᵥ (fun j => (co v b w j : ℝ)) = 0 := by
      intro w hw
      have := (sum_eq_zero_iff_of_nonneg fun w _ => mul_self_nonneg _).1 h.symm w hw
      exact mul_self_eq_zero.1 this
    -- every coordinate functional is a combination of the vectors
    let φ : Nsp v S →ₗ[ℤ] ℝ :=
      ∑ j, (x j) • ((Int.castAddHom ℝ).toIntLinearMap ∘ₗ b.coord j)
    have φ_apply : ∀ z, φ z = ∑ j, x j * (b.repr z j : ℝ) := by
      intro z
      simp [φ, LinearMap.sum_apply]
    have φ0 : φ = 0 := by
      have span : Submodule.span ℤ ((fun z : Nsp v S => (z : Fin d → ℤ)) ⁻¹' (v '' S)) = ⊤ :=
        Submodule.span_span_coe_preimage
      refine LinearMap.ext_on span fun z hz => ?_
      obtain ⟨w, hw, e⟩ := hz
      have zw : z = ⟨v w, mem_Nsp v hw⟩ := Subtype.ext e.symm
      rw [LinearMap.zero_apply, φ_apply, zw]
      have := zero w hw
      simpa [co, dif_pos (mem_Nsp v hw), dotProduct] using this
    funext i
    have := congrArg (fun f => f (b i)) φ0
    simp only [LinearMap.zero_apply, φ_apply, Module.Basis.repr_self] at this
    rw [sum_eq_single i] at this
    · simpa using this
    · intro j _ ne
      rw [Finsupp.single_eq_of_ne ne]; simp
    · simp
  refine ⟨pd, ?_⟩
  have := pd.det_pos
  rw [det_rgram] at this
  have : 0 < (gram (co v b) S).det := by exact_mod_cast this
  omega

/-- Passing to a basis of a larger span. -/
theorem gram_change {S1 S2 : Finset ι} (le : S1 ⊆ S2) {k1 k2 : ℕ} (b1 : Module.Basis (Fin k1) ℤ (Nsp v S1))
    (b2 : Module.Basis (Fin k2) ℤ (Nsp v S2)) :
    ∃ T : Matrix (Fin k2) (Fin k1) ℤ, gram (co v b2) S1 = T * gram (co v b1) S1 * Tᵀ ∧
      Function.Injective (fun y : Fin k1 → ℤ => T *ᵥ y) := by
  classical
  have sub : Nsp v S1 ≤ Nsp v S2 := Submodule.span_mono (Set.image_mono (coe_subset.2 le))
  set T : Matrix (Fin k2) (Fin k1) ℤ := LinearMap.toMatrix b1 b2 (Submodule.inclusion sub) with hT
  have inj : Function.Injective (fun y : Fin k1 → ℤ => T *ᵥ y) := by
    intro x y h
    have hx : ∀ x : Fin k1 → ℤ, T *ᵥ x =
        b2.equivFun (Submodule.inclusion sub (b1.equivFun.symm x)) := by
      intro x
      have := LinearMap.toMatrix_mulVec_repr b1 b2 (Submodule.inclusion sub) (b1.equivFun.symm x)
      have e : ⇑(b1.repr (b1.equivFun.symm x)) = x := by
        funext j
        rw [← Module.Basis.equivFun_apply, LinearEquiv.apply_symm_apply]
      rw [e, ← hT] at this
      exact this
    simp only [hx] at h
    exact b1.equivFun.symm.injective (Submodule.inclusion_injective sub (b2.equivFun.injective h))
  refine ⟨T, ?_, inj⟩
  have step : ∀ w ∈ S1, co v b2 w = T *ᵥ co v b1 w := by
    intro w hw
    have m1 := mem_Nsp v hw
    have m2 := sub m1
    have := LinearMap.toMatrix_mulVec_repr b1 b2 (Submodule.inclusion sub) ⟨v w, m1⟩
    unfold co
    rw [dif_pos m1, dif_pos m2, hT]
    exact this.symm
  unfold gram
  rw [Matrix.mul_sum, Matrix.sum_mul]
  refine sum_congr rfl fun w hw => ?_
  rw [step w hw, mul_vecMulVec, vecMulVec_mul, vecMul_transpose]

/-- A basis of the span. -/
theorem exists_basis (S : Finset ι) : ∃ k, Nonempty (Module.Basis (Fin k) ℤ (Nsp v S)) := by
  obtain ⟨k, b⟩ := Submodule.basisOfPid (Pi.basisFun ℤ (Fin d)) (Nsp v S)
  exact ⟨k, ⟨b⟩⟩

/-- When the dimension drops after taking `i` out, the determinant of the rest is one that the whole set has too. -/
theorem drop_case {S : Finset ι} {i : ι} (hi : i ∈ S) {k k' : ℕ} (b : Module.Basis (Fin k) ℤ (Nsp v S))
    (b' : Module.Basis (Fin k') ℤ (Nsp v (S.erase i))) (lt : k' < k) :
    k = k' + 1 ∧ (gram (co v b') (S.erase i)).det ≤ (gram (co v b) S).det := by
  classical
  have sub : Nsp v (S.erase i) ≤ Nsp v S :=
    Submodule.span_mono (Set.image_mono (coe_subset.2 (erase_subset i S)))
  set vi : Nsp v S := ⟨v i, mem_Nsp v hi⟩ with hvi
  set fam : Fin (k' + 1) → Nsp v S := Fin.snoc (fun j => Submodule.inclusion sub (b' j)) vi with hfam
  -- the family spans
  have spans : ⊤ ≤ Submodule.span ℤ (Set.range fam) := by
    have gen : Submodule.span ℤ ((fun z : Nsp v S => (z : Fin d → ℤ)) ⁻¹' (v '' S)) = ⊤ :=
      Submodule.span_span_coe_preimage
    rw [← gen, Submodule.span_le]
    rintro z ⟨w, hw, e⟩
    by_cases wi : w = i
    · have : z = fam (Fin.last k') := by
        rw [hfam, Fin.snoc_last]
        exact Subtype.ext (e.symm.trans (congrArg v wi))
      exact this ▸ Submodule.subset_span ⟨_, rfl⟩
    have m : v w ∈ Nsp v (S.erase i) := mem_Nsp v (mem_erase.2 ⟨wi, hw⟩)
    have : z = Submodule.inclusion sub (∑ j, b'.repr ⟨v w, m⟩ j • b' j) := by
      rw [b'.sum_repr]
      exact Subtype.ext e.symm
    rw [SetLike.mem_coe, this, map_sum]
    refine Submodule.sum_mem _ fun j _ => ?_
    rw [map_smul]
    refine Submodule.smul_mem _ _ (Submodule.subset_span ⟨j.castSucc, ?_⟩)
    rw [hfam, Fin.snoc_castSucc]
  have rankS : Module.finrank ℤ (Nsp v S) = k := by
    rw [Module.finrank_eq_card_basis b, Fintype.card_fin]
  have kk : k = k' + 1 := by
    have h := finrank_le_of_span_eq_top (R := ℤ) (eq_top_iff.2 spans)
    rw [rankS, Fintype.card_fin] at h
    omega
  refine ⟨kk, ?_⟩
  have li : LinearIndependent ℤ fam :=
    linearIndependent_of_top_le_span_of_card_eq_finrank spans (by rw [Fintype.card_fin, rankS, kk])
  set b'' : Module.Basis (Fin (k' + 1)) ℤ (Nsp v S) := Module.Basis.mk li spans with hb''
  have rep : ∀ (z : Nsp v S) (c : Fin (k' + 1) → ℤ), ∑ j, c j • fam j = z → ⇑(b''.repr z) = c := by
    intro z c h
    have : z = ∑ j, c j • b'' j := by
      rw [← h]; simp [hb'']
    rw [this, b''.repr_sum_self]
  have co_i : co v b'' i = Fin.snoc 0 1 := by
    unfold co
    rw [dif_pos (mem_Nsp v hi)]
    refine rep _ _ ?_
    rw [Fin.sum_univ_castSucc]
    simp [hfam, hvi]
  have co_w : ∀ w ∈ S.erase i, co v b'' w = Fin.snoc (co v b' w) 0 := by
    intro w hw
    have m : v w ∈ Nsp v (S.erase i) := mem_Nsp v hw
    unfold co
    rw [dif_pos (sub m), dif_pos m]
    refine rep _ _ ?_
    rw [Fin.sum_univ_castSucc]
    simp only [Fin.snoc_castSucc, Fin.snoc_last, zero_smul, add_zero, hfam]
    have := congrArg (Submodule.inclusion sub) (b'.sum_repr ⟨v w, m⟩)
    rw [map_sum] at this
    simp only [map_smul] at this
    exact this
  -- the Gram matrix is in two blocks
  have blocks : (gram (co v b'') S).submatrix finSumFinEquiv finSumFinEquiv =
      fromBlocks (gram (co v b') (S.erase i)) 0 0 (1 : Matrix (Fin 1) (Fin 1) ℤ) := by
    have split : gram (co v b'') S = gram (co v b'') (S.erase i) + vecMulVec (co v b'' i) (co v b'' i) := by
      unfold gram
      rw [sum_erase_add S _ hi]
    have rest : gram (co v b'') (S.erase i) = ∑ w ∈ S.erase i,
        vecMulVec (Fin.snoc (co v b' w) 0 : Fin (k' + 1) → ℤ) (Fin.snoc (co v b' w) 0) :=
      sum_congr rfl fun w hw => by rw [co_w w hw]
    have l : ∀ x : Fin k', (finSumFinEquiv (Sum.inl x) : Fin (k' + 1)) = x.castSucc := fun x => rfl
    have r : ∀ x : Fin 1, (finSumFinEquiv (Sum.inr x) : Fin (k' + 1)) = Fin.last k' := fun x => by
      rw [Subsingleton.elim x 0]; rfl
    rw [split, rest, co_i]
    ext a c
    rcases a with a | a <;> rcases c with c | c <;>
      simp [submatrix_apply, Matrix.add_apply, Matrix.sum_apply, vecMulVec_apply, l, r, gram,
        Fin.snoc_castSucc, Fin.snoc_last]
    rw [Subsingleton.elim a c]
    simp
  have det'' : (gram (co v b'') S).det = (gram (co v b') (S.erase i)).det := by
    rw [← det_submatrix_equiv_self finSumFinEquiv, blocks, det_fromBlocks_zero₁₂, det_one, mul_one]
  -- and the basis given may be another one
  have gen : ∀ {m : ℕ} (b1 : Module.Basis (Fin m) ℤ (Nsp v S)), m = k →
      ∀ b2 : Module.Basis (Fin m) ℤ (Nsp v S), (gram (co v b1) S).det ≤ (gram (co v b2) S).det := by
    intro m b1 _ b2
    obtain ⟨T, e, -⟩ := gram_change v (Subset.refl S) b1 b2
    have d2 : (gram (co v b2) S).det = T.det ^ 2 * (gram (co v b1) S).det := by
      rw [e, det_mul, det_mul, det_transpose]; ring
    have p1 := (gram_pos v b1).2
    have p2 := (gram_pos v b2).2
    have : 0 < T.det ^ 2 := by
      refine lt_of_le_of_ne (sq_nonneg _) fun h => ?_
      rw [d2, ← h, zero_mul] at p2
      omega
    rw [d2]
    exact le_mul_of_one_le_left (by omega) (by omega)
  subst kk
  rw [← det'']
  exact gen b'' rfl b

/-- A positive semidefinite matrix with diagonal at most `M` has determinant at most `M ^ k`. -/
theorem psd_det_le {k : ℕ} (A : Matrix (Fin k) (Fin k) ℝ) (hA : A.PosSemidef) (M : ℝ) (hM : ∀ j, A j j ≤ M) :
    A.det ≤ M ^ k := by
  rcases Nat.eq_zero_or_pos k with rfl | kpos
  · simp
  set l := hA.1.eigenvalues with hl
  have l0 : ∀ j, 0 ≤ l j := hA.eigenvalues_nonneg
  have dl : A.det = ∏ j, l j := by rw [hA.1.det_eq_prod_eigenvalues]; simp [hl]
  have tr : ∑ j, l j = ∑ j, A j j := by
    have := hA.1.trace_eq_sum_eigenvalues
    simp only [RCLike.ofReal_real_eq_id, id_eq] at this
    exact this.symm
  have kR : (0 : ℝ) < k := by exact_mod_cast kpos
  have amgm := Real.geom_mean_le_arith_mean_weighted univ (fun _ : Fin k => (k : ℝ)⁻¹) l
    (fun _ _ => by positivity) (by simp [kR.ne']) (fun j _ => l0 j)
  have mean : ∑ j : Fin k, (k : ℝ)⁻¹ * l j ≤ M := by
    rw [← mul_sum, tr, inv_mul_le_iff₀ kR]
    have := sum_le_sum (s := univ) fun j (_ : j ∈ univ) => hM j
    simpa using this
  have prod : ∏ j, l j ^ ((k : ℝ)⁻¹) = (∏ j, l j) ^ ((k : ℝ)⁻¹) :=
    Real.finsetProd_rpow univ l (fun j _ => l0 j) _
  rw [prod] at amgm
  have p0 : 0 ≤ ∏ j, l j := prod_nonneg fun j _ => l0 j
  have := pow_le_pow_left₀ (Real.rpow_nonneg p0 _) (amgm.trans mean) k
  rwa [Real.rpow_inv_natCast_pow p0 kpos.ne', ← dl] at this

/-- The determinant at the start. -/
theorem start_bound {S : Finset ι} {k : ℕ} (b : Module.Basis (Fin k) ℤ (Nsp v S)) (B : ℕ)
    (hB : ∀ i ∈ S, ∀ j, |v i j| ≤ B) :
    k ≤ d ∧ ((gram (co v b) S).det : ℝ) ≤ ((S.card : ℝ) * B ^ 2) ^ k := by
  classical
  -- the basis as a matrix
  set Bm : Matrix (Fin d) (Fin k) ℤ := Matrix.of fun x j => (b j : Fin d → ℤ) x with hBm
  have inj : LinearIndependent ℚ fun j => fun x => ((Bm x j : ℤ) : ℚ) := by
    have li : LinearIndependent ℤ fun j => (b j : Fin d → ℤ) :=
      b.linearIndependent.map' (Nsp v S).subtype (Submodule.ker_subtype _)
    rw [← LinearIndependent.iff_fractionRing ℤ ℚ]
    let f : (Fin d → ℤ) →ₗ[ℤ] (Fin d → ℚ) :=
      { toFun := fun z x => (z x : ℚ)
        map_add' := fun a c => by funext x; simp
        map_smul' := fun m a => by funext x; simp }
    have : LinearMap.ker f = ⊥ := by
      refine LinearMap.ker_eq_bot.2 fun a c h => funext fun x => ?_
      have : ((a x : ℤ) : ℚ) = (c x : ℚ) := congrFun h x
      exact_mod_cast this
    exact li.map' f this
  set Q : Matrix (Fin d) (Fin k) ℚ := Bm.map (Int.castRingHom ℚ) with hQ
  have rankQ : Q.rank = k := by
    have : LinearIndependent ℚ Q.col := inj
    have h := LinearIndependent.rank_matrix (M := Qᵀ) (R := ℚ) (by simpa using this)
    rw [rank_transpose, Fintype.card_fin] at h
    exact h
  have kd : k ≤ d := by
    have := Q.rank_le_card_height
    rw [rankQ, Fintype.card_fin] at this
    exact this
  -- `k` rows which are independent
  have rows : ∃ f : Fin k → Fin d, LinearIndependent ℚ fun a => Q (f a) := by
    obtain ⟨κ, a, ainj, sp, li⟩ := exists_linearIndependent' ℚ Q.row
    have : Finite κ := Finite.of_injective a ainj
    have : Fintype κ := Fintype.ofFinite κ
    have card : Fintype.card κ = k := by
      rw [← rankQ, Q.rank_eq_finrank_span_row, ← sp, finrank_span_eq_card li]
    refine ⟨fun x => a ((Fintype.equivFinOfCardEq card).symm x), ?_⟩
    exact li.comp _ (Equiv.injective _)
  obtain ⟨f, hf⟩ := rows
  set BI : Matrix (Fin k) (Fin k) ℤ := Bm.submatrix f id with hBI
  have dI : BI.det ≠ 0 := by
    have u : IsUnit (BI.map (Int.castRingHom ℚ)) := linearIndependent_rows_iff_isUnit.1 hf
    have := (isUnit_iff_isUnit_det _).1 u
    rw [← RingHom.mapMatrix_apply, ← RingHom.map_det] at this
    intro h
    rw [h, map_zero] at this
    exact not_isUnit_zero this
  have coords : ∀ w ∈ S, BI *ᵥ co v b w = fun a => v w (f a) := by
    intro w hw
    funext a
    have := congrArg (fun z : Nsp v S => (z : Fin d → ℤ) (f a)) (b.sum_repr ⟨v w, mem_Nsp v hw⟩)
    simp only [AddSubmonoidClass.coe_finsetSum, SetLike.val_smul, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul] at this
    rw [← this]
    unfold co
    rw [dif_pos (mem_Nsp v hw)]
    simp only [mulVec, dotProduct, hBI, hBm, submatrix_apply, Matrix.of_apply, id_eq]
    exact sum_congr rfl fun j _ => mul_comm _ _
  have prod : BI * gram (co v b) S * BIᵀ = gram (fun w a => v w (f a)) S := by
    unfold gram
    rw [Matrix.mul_sum, Matrix.sum_mul]
    refine sum_congr rfl fun w hw => ?_
    rw [mul_vecMulVec, vecMulVec_mul, vecMul_transpose, coords w hw]
  have dets : (gram (fun w a => v w (f a)) S).det = BI.det ^ 2 * (gram (co v b) S).det := by
    rw [← prod, det_mul, det_mul, det_transpose]; ring
  have pos := (gram_pos v b).2
  have one : (1 : ℤ) ≤ BI.det ^ 2 := by
    have : 0 < BI.det ^ 2 := by positivity
    omega
  have le : (gram (co v b) S).det ≤ (gram (fun w a => v w (f a)) S).det := by
    rw [dets]
    exact le_mul_of_one_le_left (by omega) one
  refine ⟨kd, le_trans (Int.cast_le.2 le) ?_⟩
  rw [← det_rgram]
  refine psd_det_le _ (rgram_psd _ _) _ fun a => ?_
  have diag : rgram (fun w a => v w (f a)) S a a = ∑ w ∈ S, (v w (f a) : ℝ) * (v w (f a) : ℝ) := by
    simp [rgram, gram, Matrix.sum_apply, vecMulVec_apply]
  rw [diag, ← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun w hw => ?_
  have h := hB w hw (f a)
  have h' : |((v w (f a) : ℤ) : ℝ)| ≤ (B : ℝ) := by
    have := (Int.cast_le (R := ℝ)).2 h
    simpa using this
  obtain ⟨h1, h2⟩ := abs_le.1 h'
  nlinarith

/-- A linear function of the vectors. -/
def lin (a : Fin d → ℝ) (i : ι) : ℝ := a ⬝ᵥ fun x => (v i x : ℝ)

/-- A step which keeps the dimension multiplies the determinant by at most `1 - τ`. -/
theorem keep_case {S : Finset ι} {i : ι} (hi : i ∈ S) {k : ℕ} (b : Module.Basis (Fin k) ℤ (Nsp v S))
    (b' : Module.Basis (Fin k) ℤ (Nsp v (S.erase i))) (a : Fin d → ℝ) (τ : ℝ) (τ0 : 0 ≤ τ)
    (big : τ * ∑ w ∈ S, lin v a w ^ 2 < lin v a i ^ 2) :
    ((gram (co v b') (S.erase i)).det : ℝ) ≤ (1 - τ) * ((gram (co v b) S).det : ℝ) := by
  classical
  set M := rgram (co v b) S with hM
  have pd : M.PosDef := (gram_pos v b).1
  have Mpos : 0 < M.det := pd.det_pos
  set c : Fin k → ℝ := fun j => (co v b i j : ℝ) with hc
  set α : Fin k → ℝ := fun j => a ⬝ᵥ fun x => ((b j : Fin d → ℤ) x : ℝ) with hα
  have linw : ∀ w ∈ S, lin v a w = α ⬝ᵥ fun j => (co v b w j : ℝ) := by
    intro w hw
    have h : ∀ x, v w x = ∑ j, co v b w j * (b j : Fin d → ℤ) x := by
      intro x
      have := congrArg (fun z : Nsp v S => (z : Fin d → ℤ) x) (b.sum_repr ⟨v w, mem_Nsp v hw⟩)
      simp only [AddSubmonoidClass.coe_finsetSum, SetLike.val_smul, Finset.sum_apply, Pi.smul_apply,
        smul_eq_mul] at this
      rw [← this]
      unfold co
      rw [dif_pos (mem_Nsp v hw)]
    unfold lin
    simp only [dotProduct, hα, h, Int.cast_sum, Int.cast_mul, mul_sum, sum_mul]
    rw [sum_comm]
    exact sum_congr rfl fun j _ => sum_congr rfl fun x _ => by ring
  -- the other matrix
  have M' : rgram (co v b) (S.erase i) = M - vecMulVec c c := by
    have : gram (co v b) S = gram (co v b) (S.erase i) + vecMulVec (co v b i) (co v b i) := by
      unfold gram
      rw [sum_erase_add S _ hi]
    rw [hM, rgram, rgram, this]
    ext x y
    simp [hc, Matrix.add_apply, vecMulVec_apply]
  -- its determinant is at least the new one
  have low : ((gram (co v b') (S.erase i)).det : ℝ) ≤ (rgram (co v b) (S.erase i)).det := by
    obtain ⟨T, e, inj⟩ := gram_change v (erase_subset i S) b' b
    have T0 : T.det ≠ 0 := by
      intro h
      obtain ⟨z, z0, hz⟩ := exists_mulVec_eq_zero_iff.2 h
      apply z0
      exact inj (by simp [hz])
    have : 0 < T.det ^ 2 := by positivity
    rw [det_rgram, e, det_mul, det_mul, det_transpose]
    have p := (gram_pos v b').2
    have : (gram (co v b') (S.erase i)).det ≤ T.det * (gram (co v b') (S.erase i)).det * T.det := by
      rw [show T.det * (gram (co v b') (S.erase i)).det * T.det
        = T.det ^ 2 * (gram (co v b') (S.erase i)).det by ring]
      exact le_mul_of_one_le_left (by omega) (by omega)
    exact_mod_cast this
  -- the determinant lemma
  have unit : IsUnit M.det := isUnit_iff_ne_zero.2 Mpos.ne'
  set z : Fin k → ℝ := M⁻¹ *ᵥ c with hz
  set t : ℝ := c ⬝ᵥ z with ht
  have Mz : M *ᵥ z = c := by rw [hz, mulVec_mulVec, mul_nonsing_inv _ unit, one_mulVec]
  have dl : (M - vecMulVec c c).det = M.det * (1 - t) := by
    have : M - vecMulVec c c = M * (1 + replicateCol Unit (-z) * replicateRow Unit c) := by
      rw [← vecMulVec_eq, Matrix.mul_add, Matrix.mul_one, mul_vecMulVec, mulVec_neg, Mz, neg_vecMulVec,
        sub_eq_add_neg]
    rw [this, det_mul, det_one_add_replicateCol_mul_replicateRow, dotProduct_neg, ← sub_eq_add_neg]
  -- Cauchy--Schwarz
  have cs : lin v a i ^ 2 ≤ (∑ w ∈ S, lin v a w ^ 2) * t := by
    have h1 : α ⬝ᵥ c = ∑ w ∈ S, lin v a w * (z ⬝ᵥ fun j => (co v b w j : ℝ)) := by
      rw [← Mz, hM, rgram_quad]
      exact sum_congr rfl fun w hw => by rw [linw w hw]
    have h2 : t = ∑ w ∈ S, (z ⬝ᵥ fun j => (co v b w j : ℝ)) ^ 2 := by
      have : z ⬝ᵥ (M *ᵥ z) = t := by rw [Mz, ht, dotProduct_comm]
      rw [← this, hM, rgram_quad]
      exact sum_congr rfl fun w _ => by ring
    have h3 : lin v a i = α ⬝ᵥ c := linw i hi
    rw [h3, h1, h2]
    exact sum_mul_sq_le_sq_mul_sq S _ _
  have τt : τ ≤ t := by
    have s0 : 0 ≤ ∑ w ∈ S, lin v a w ^ 2 := sum_nonneg fun _ _ => sq_nonneg _
    have := lt_of_lt_of_le big cs
    rw [mul_comm] at this
    exact (lt_of_mul_lt_mul_left this s0).le
  rw [M', dl] at low
  refine low.trans ?_
  have eM : ((gram (co v b) S).det : ℝ) = M.det := by rw [hM, det_rgram]
  rw [eM, mul_comm (1 - τ)]
  have h : 1 - t ≤ 1 - τ := by linarith
  exact mul_le_mul_of_nonneg_left h Mpos.le

/-- Throwing out until no vector carries too much.  `Φ` is the determinant at the start. -/
theorem peel (τ : ℝ) (τ0 : 0 < τ) (S : Finset ι) {k : ℕ} (b : Module.Basis (Fin k) ℤ (Nsp v S)) :
    ∃ F ⊆ S, ((S \ F).card : ℝ) ≤ k + τ⁻¹ * Real.log ((gram (co v b) S).det : ℝ) ∧
      ∀ i ∈ F, ∀ a : Fin d → ℝ, lin v a i ^ 2 ≤ τ * ∑ w ∈ F, lin v a w ^ 2 := by
  classical
  induction S using Finset.strongInduction generalizing k with
  | _ S ih =>
  have one : (1 : ℝ) ≤ ((gram (co v b) S).det : ℝ) := by exact_mod_cast (gram_pos v b).2
  have log0 : 0 ≤ Real.log ((gram (co v b) S).det : ℝ) := Real.log_nonneg one
  by_cases reg : ∀ i ∈ S, ∀ a : Fin d → ℝ, lin v a i ^ 2 ≤ τ * ∑ w ∈ S, lin v a w ^ 2
  · refine ⟨S, Subset.refl _, ?_, reg⟩
    rw [sdiff_self, bot_eq_empty, card_empty, Nat.cast_zero]
    have := mul_nonneg (inv_nonneg.2 τ0.le) log0
    positivity
  push Not at reg
  obtain ⟨i, hi, a, big⟩ := reg
  obtain ⟨k', ⟨b'⟩⟩ := exists_basis v (S.erase i)
  obtain ⟨F, FS, count, good⟩ := ih (S.erase i) (erase_ssubset hi) b'
  have one' : (1 : ℝ) ≤ ((gram (co v b') (S.erase i)).det : ℝ) := by exact_mod_cast (gram_pos v b').2
  refine ⟨F, FS.trans (erase_subset _ _), ?_, good⟩
  have iF : i ∉ F := fun h => (mem_erase.1 (FS h)).1 rfl
  have card : ((S \ F).card : ℝ) = ((S.erase i \ F).card : ℝ) + 1 := by
    have : S \ F = insert i (S.erase i \ F) := by
      ext x
      by_cases e : x = i
      · subst e; simp [hi, iF]
      · simp [e]
    rw [this, card_insert_of_notMem (by simp), Nat.cast_add, Nat.cast_one]
  have le : k' ≤ k := by
    have sub : Nsp v (S.erase i) ≤ Nsp v S :=
      Submodule.span_mono (Set.image_mono (coe_subset.2 (erase_subset i S)))
    have h := Submodule.finrank_mono sub
    rwa [Module.finrank_eq_card_basis b', Module.finrank_eq_card_basis b, Fintype.card_fin,
      Fintype.card_fin] at h
  have ti : 0 ≤ τ⁻¹ := inv_nonneg.2 τ0.le
  rcases le.lt_or_eq with lt | eq
  · obtain ⟨kk, dle⟩ := drop_case v hi b b' lt
    have mono := Real.log_le_log (by linarith) (Int.cast_le (R := ℝ).2 dle)
    have := mul_le_mul_of_nonneg_left mono ti
    have kR : (k : ℝ) = k' + 1 := by exact_mod_cast kk
    rw [card, kR]
    linarith
  · subst eq
    have h := keep_case v hi b b' a τ τ0.le big
    have D : (0 : ℝ) < ((gram (co v b) S).det : ℝ) := by linarith
    have τ1 : 0 < 1 - τ := by
      by_contra c
      have : (1 - τ) * ((gram (co v b) S).det : ℝ) ≤ 0 :=
        mul_nonpos_of_nonpos_of_nonneg (by linarith) D.le
      linarith
    have l1 := Real.log_le_log (by linarith) h
    rw [Real.log_mul τ1.ne' D.ne'] at l1
    have l2 := Real.log_le_sub_one_of_pos τ1
    have l3 : Real.log ((gram (co v b') (S.erase i)).det : ℝ) ≤ Real.log ((gram (co v b) S).det : ℝ) - τ := by
      linarith
    have := mul_le_mul_of_nonneg_left l3 ti
    rw [mul_sub, inv_mul_cancel₀ τ0.ne'] at this
    rw [card]
    linarith

/-- **The determinant step.**  Whole-number vectors of length `d` with entries at most `B`.  All but at most
`d + (|P| / L) · d · log (|P| B²)` of them form a set on which no linear function sits on a few. -/
theorem regular (P : Finset ι) (B : ℕ) (hB : ∀ i ∈ P, ∀ j, |v i j| ≤ B) (L : ℝ) (L0 : 0 < L) :
    ∃ F ⊆ P, ((P \ F).card : ℝ) ≤ d + P.card / L * (d * Real.log (P.card * (B : ℝ) ^ 2)) ∧
      ∀ i ∈ F, ∀ a : Fin d → ℝ, lin v a i ^ 2 ≤ L / P.card * ∑ w ∈ F, lin v a w ^ 2 := by
  classical
  rcases P.eq_empty_or_nonempty with rfl | ne
  · exact ⟨∅, Subset.refl _, by simp, by simp⟩
  have Pp : (0 : ℝ) < P.card := by exact_mod_cast card_pos.2 ne
  obtain ⟨k, ⟨b⟩⟩ := exists_basis v P
  obtain ⟨F, FP, count, good⟩ := peel v (L / P.card) (div_pos L0 Pp) P b
  refine ⟨F, FP, count.trans ?_, good⟩
  obtain ⟨kd, start⟩ := start_bound v b B hB
  have one : (1 : ℝ) ≤ ((gram (co v b) P).det : ℝ) := by exact_mod_cast (gram_pos v b).2
  have logd : Real.log ((gram (co v b) P).det : ℝ) ≤ d * Real.log (P.card * (B : ℝ) ^ 2) := by
    have h := Real.log_le_log (by linarith) start
    rw [Real.log_pow] at h
    refine h.trans ?_
    rcases Nat.eq_zero_or_pos B with rfl | Bp
    · simp
    have : (1 : ℝ) ≤ P.card * (B : ℝ) ^ 2 := by
      have h1 : (1 : ℝ) ≤ P.card := by exact_mod_cast card_pos.2 ne
      have h2 : (1 : ℝ) ≤ (B : ℝ) := by exact_mod_cast Bp
      have : (1 : ℝ) ≤ (B : ℝ) ^ 2 := one_le_pow₀ h2
      nlinarith
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast kd) (Real.log_nonneg this)
  rw [inv_div]
  have := mul_le_mul_of_nonneg_left logd (div_nonneg Pp.le L0.le)
  have kdR : (k : ℝ) ≤ d := by exact_mod_cast kd
  linarith

end SmallPower
