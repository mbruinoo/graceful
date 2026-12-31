import TwoStars.Walk4

/-!
# One tree: all pieces but the last can be placed with every test close
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

/-- what `f`, the numbers of `S`, has to satisfy -/
structure GoodS (ω : X.B.Ω) (f : V → ℤ) : Prop where
  proper : Proper G (X.D.F.Sp ∪ X.Sc) f
  g : ∀ t ∈ X.D.F.Sp, f t = X.D.F.g t
  mid : ∀ x ∈ X.Sc, x ∉ X.D.F.E → f x ∈ midR X.D.F.M ∧ X.B.avail ω (false, f x) ∧ f x % 2 = 0
  len : ∀ a ∈ X.D.F.Sp ∪ X.Sc, ∀ b ∈ X.D.F.Sp ∪ X.Sc, G.Adj a b → ¬ (a ∈ X.D.F.Sp ∧ b ∈ X.D.F.Sp)
    → X.B.avail ω (true, |f a - f b|)

theorem goodS {ω : X.B.Ω} (F : X.Facts ω) : ∃ f, X.GoodS ω f := by
  obtain ⟨f, a, b, c', d⟩ := X.place_S F
  exact ⟨f, ⟨a, b, c', d⟩⟩

theorem S0_eq (ω : X.B.Ω) (f : V → ℤ) : X.S0 ω f = state0 X.B ω X.n' (qP c X.nV) (X.UN f) (X.UL f) := rfl

instance nonemptyX : Nonempty {x : ℤ // x ∈ TwoStars.X X.D.F.M} :=
  ⟨⟨1, mem_Ioo.2 ⟨one_pos, by
    have M0 := X.M_big
    have : (2:ℤ) ≤ 10^50 := by norm_num
    omega⟩⟩⟩

/-- the weights of a follower test add up to at most 3 -/
theorem folW {n' : ℝ} (q : ℕ) (t : Fk X.B (X.Gn f)) (O : X.B.Ok) (n0 : 0 < X.n')
    (total : X.n' = ∑ x ∈ TwoStars.X X.B.M, h X.B.M X.B.w X.B.z x) :
    ∑ j ∈ (folC X.B (X.Gn f) X.Sb t).J, (folC X.B (X.Gn f) X.Sb t).κ j ≤ 3 := by
  have w0 : (0:ℝ) < X.B.w := by
    have := O.room.zw
    have := O.room.z0
    exact_mod_cast (show 0 < X.B.w by omega)
  have hX : ∀ x ∈ TwoStars.X X.B.M, 0 ≤ h X.B.M X.B.w X.B.z x := fun x hx => by
    unfold TwoStars.X at hx
    exact le_trans (by norm_num) (h_ge O.room X.reg.2.wz (mem_Ioo.1 hx).1 (mem_Ioo.1 hx).2)
  have knn : ∀ x y, 0 ≤ k X.B.M X.B.w X.B.z x y := fun x y => by
    unfold k; split
    exacts [div_nonneg zero_le_one w0.le, le_rfl]
  obtain ⟨gs, kd, o⟩ := t
  cases kd with
  | inl a =>
    have sub : (folC X.B (X.Gn f) X.Sb (gs, .inl a, o)).J ⊆ TwoStars.X X.B.M :=
      (filter_subset _ _).trans (filter_subset _ _)
    have all : ∑ x ∈ TwoStars.X X.B.M, h X.B.M X.B.w X.B.z x / X.n' = 1 := by
      rw [← sum_div, ← total, div_self n0.ne']
    change ∑ j ∈ (folC X.B (X.Gn f) X.Sb (gs, .inl a, o)).J, h X.B.M X.B.w X.B.z j / X.n' ≤ 3
    have := sum_le_sum_of_subset_of_nonneg sub (f := fun x => h X.B.M X.B.w X.B.z x / X.n')
      fun x hx _ => div_nonneg (hX x hx) n0.le
    linarith
  | inr x =>
    by_cases xg : x.1 ∈ gs.1
    · have b : folBase X.B X.Sb gs.1 (.inr x) = ⟨∅, fun _ => 0, fun _ => ∅⟩ := if_pos xg
      have e : (folC X.B (X.Gn f) X.Sb (gs, .inr x, o)).J = ∅ := by
        show (folBase X.B X.Sb gs.1 (.inr x)).J.filter (parOk o) = ∅
        rw [b]; rfl
      rw [e, sum_empty]; norm_num
    have b : folBase X.B X.Sb gs.1 (.inr x) = testF X.Sb x.1 gs.1 := if_neg xg
    have e : folC X.B (X.Gn f) X.Sb (gs, .inr x, o)
        = ⟨(testF X.Sb x.1 gs.1).J.filter (parOk o), (testF X.Sb x.1 gs.1).κ, (testF X.Sb x.1 gs.1).F⟩ := by
      show (⟨(folBase X.B X.Sb gs.1 (.inr x)).J.filter (parOk o), (folBase X.B X.Sb gs.1 (.inr x)).κ,
        (folBase X.B X.Sb gs.1 (.inr x)).F⟩ : CTest ℤ) = _
      rw [b]
    rw [e]
    have sub : (testF X.Sb x.1 gs.1).J.filter (parOk o) ⊆ TwoStars.X X.B.M :=
      (filter_subset _ _).trans (filter_subset _ _)
    have := sum_le_sum_of_subset_of_nonneg sub (f := fun y => k X.B.M X.B.w X.B.z x.1 y) fun y _ _ => knn _ _
    have e' : ∑ y ∈ TwoStars.X X.B.M, k X.B.M X.B.w X.B.z x.1 y = 2 * h X.B.M X.B.w X.B.z x.1 := by
      unfold h; ring
    have xX := x.2
    unfold TwoStars.X at xX
    have := h_le_one O.room (mem_Ioo.1 xX).1 (mem_Ioo.1 xX).2
    change ∑ y ∈ (testF X.Sb x.1 gs.1).J.filter (parOk o), k X.B.M X.B.w X.B.z x.1 y ≤ 3
    linarith

theorem run {ω : X.B.Ω} (F : X.Facts ω) {f : V → ℤ} (Gf : X.GoodS ω f) :
    ∃ p : ℕ → State, Path (nextR X.D.F.M (X.Cw f) (X.Kw f)) (lawR X.D.F.M (X.Cw f)) (X.S0 ω f) p (X.len - 1)
      ∧ (∀ j ≤ X.len - 1, RunState (X.S0 ω f) (p j))
      ∧ (∀ j ≤ X.len - 1, ∀ t : Tc (X.S0 ω f) (X.Gc f),
          |(coreT (X.S0 ω f) (X.Gc f) t).ev (p j) - coreφ (X.S0 ω f) (X.Gc f) t| ≤ (HH γ X.nV)⁻¹)
      ∧ (∀ j ≤ X.len - 1, ∀ t : X.T2 f,
          X.folF f t - (HH γ X.nV ^ 4)⁻¹ - (PP c X.nV ^ 100)⁻¹ ≤ (X.fol ω f t).ev (p j))
      ∧ (∀ j ≤ X.len - 1, ∀ i, (p j).env.Floor (X.Cw f i) (PP c X.nV) (X.rw' i))
      ∧ (∀ s, RunState (X.S0 ω f) s → X.β ≤ s.s → ∀ t : X.T2 f, (X.fol ω f t).Ok s (PP c X.nV)
          ∧ (∀ el, (X.fol ω f t).at el ≤ 1000 * PP c X.nV ^ 4 / X.B.z) ∧ (X.fol ω f t).W ≤ 3 * PP c X.nV ^ 4) := by
  have X0 := X.large.X0
  have n0 := X.large.n0
  have S := X.reg.2
  have R := X.reg.1
  have n'0 := X.n'0
  have O := S.ok
  have H1 : (10:ℝ)^100 ≤ HH γ X.nV := X.HH_big
  have H0 : (0:ℝ) < HH γ X.nV := lt_of_lt_of_le (by positivity) H1
  have Hk : ∀ k : ℕ, (0:ℝ) < HH γ X.nV ^ k := fun k => pow_pos H0 k
  have M0 : (10:ℤ)^50 ≤ X.D.F.M := X.M_big
  have ne : Nonempty {x : ℤ // x ∈ TwoStars.X (X.S0 ω f).M} := X.nonemptyX
  -- the numbers of `S`
  have mid : X.Gc f ⊆ midR X.D.F.M := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.1 hy
    obtain ⟨a, b⟩ := Finset.mem_sdiff.1 hx
    exact (Gf.mid x a b).1
  have GnU : X.Gn f ⊆ X.UN f := image_subset_image subset_union_right
  have GcGn : X.Gc f ⊆ X.Gn f := image_subset_image sdiff_subset
  have GnG1 : X.Gn f ⊆ G1 X.B (X.Gc f) := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.1 hy
    unfold G1
    by_cases e : x ∈ X.D.F.E
    · refine mem_union_right _ ?_
      rw [Gf.g x (X.D.F.ES e)]
      exact X.D.F.Evals x e
    · exact mem_union_left _ (mem_image_of_mem _ (Finset.mem_sdiff.2 ⟨hx, e⟩))
  have inj : Set.InjOn f X.Sc := Gf.proper.inj.mono (by intro x hx; exact mem_union_right _ hx)
  have b : Base (X.S0 ω f) (X.Gn f) X.β (PP c X.nV) := X.base ω _ _ _ GnU
  have total : (X.S0 ω f).n' = ∑ x ∈ TwoStars.X (X.S0 ω f).M, h (X.S0 ω f).M (X.S0 ω f).w (X.S0 ω f).z x := rfl
  have zn : ((X.S0 ω f).z:ℝ) ≤ (X.S0 ω f).n' := R.zn'
  have zr : (0:ℝ) < X.B.z := by
    have := S.z1
    exact_mod_cast (show 0 < X.B.z by omega)
  -- shapes of the pieces
  have Sh : ∀ i, Shape2 (X.Gn f) (X.Cw f i) (X.rw' i) := fun i =>
    X.shape f _ inj i fun _ s hs _ => mem_image_of_mem _ hs
  have Shc : ∀ i < X.len - 1, i ∉ X.sp → Shape2 (X.Gc f) (X.Cw f i) (X.rw' i) := by
    intro i iN hi
    refine X.shape f _ inj i fun h s hs ⟨y, ym, a⟩ => ?_
    refine mem_image_of_mem _ (Finset.mem_sdiff.2 ⟨hs, fun e => hi ?_⟩)
    classical
    unfold sp
    exact mem_filter.2 ⟨mem_range.2 iN, h, y, ym, s, e, a⟩
  -- the numbers
  have types := X.types ω f
  have Sz := X.sizes f _ types
  have d0 : (0:ℝ) ≤ (HH γ X.nV ^ 3)⁻¹ := (inv_pos.2 (Hk 3)).le
  obtain ⟨Sane', mu, small, excl, _, room, end1, end2⟩ := numbers Sz d0 le_rfl
  set K := constP X.n' X.B.ξ (PP c X.nV) (HH γ X.nV) X.B.w X.B.z with hK
  have σK : ∀ a : ℝ, a ≤ 1000 → a * (1 / (X.B.z:ℝ)) * PP c X.nV ^ 4 ≤ K.σ := by
    intro a ha
    show _ ≤ 1000 * PP c X.nV ^ 4 / (X.B.z:ℝ)
    have e : a * (1 / (X.B.z:ℝ)) * PP c X.nV ^ 4 = a * PP c X.nV ^ 4 / X.B.z := by ring
    rw [e]
    have : (0:ℝ) ≤ PP c X.nV ^ 4 := by
      have := le_trans zero_le_one S.P1
      positivity
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right ha this) zr.le
  have βN : X.β ≤ K.sS (X.Cw f) (X.len - 1) := by
    refine X.beta_le.trans ?_
    exact X.left f
  have cher : ∀ i < X.len - 1, ∑ l ∈ range (i+1), (X.Kw f l).card ≤ (X.S0 ω f).ρ := by
    intro i iN
    exact X.sum_Kc_le f (by omega)
  -- along a run
  have Iof : ∀ s, RunState (X.S0 ω f) s → X.β ≤ s.s → Inv (X.S0 ω f) (X.Gn f) s (PP c X.nV) :=
    fun s Rs sb => inv_of b Rs sb
  have bdd : ∀ s, RunState (X.S0 ω f) s → X.β ≤ s.s → Bounded s (PP c X.nV) := by
    intro s Rs sb
    have I := Iof s Rs sb
    refine
      { room := by rw [I.M, I.w, I.z]; exact O.room
        avN := I.avN, A0 := I.A0
        n0 := by rw [I.n']; exact n'0
        P1 := S.P1, ιN := I.ιN, ιL := I.ιL, avL := I.avL, cher := I.cher, ρ := ?_ }
    have h1 : s.ρ ≤ qP c X.nV := Rs.ρ
    rw [I.n']
    exact le_trans (by exact_mod_cast h1) X.qn
  have coreAt' : ∀ s, RunState (X.S0 ω f) s → X.β ≤ s.s → ∀ t el,
      (coreT (X.S0 ω f) (X.Gc f) t).at s el ≤ K.σ := by
    intro s Rs sb t el
    have I := Iof s Rs sb
    have I' : Inv (X.S0 ω f) (X.Gc f) s (PP c X.nV) := { I with used := fun g hg => I.used g (GcGn hg) }
    exact (coreAt _ _ s _ S.P1 O.room S.z1 zn I' t el).trans (σK 8 (by norm_num))
  -- the followers
  have shapeF : ∀ t : Fk X.B (X.Gn f), Shape (folC X.B (X.Gn f) X.Sb t) (1 / (X.B.z:ℝ)) := by
    intro t
    obtain ⟨gs, k, o⟩ := t
    have H : ∀ k' : Kind X.Sb, Shape (coreT X.Sb (G1 X.B (X.Gn f)) (gs, k')) (1 / (X.B.z:ℝ)) :=
      fun k' => coreShape X.Sb (G1 X.B (X.Gn f)) O.room S.z1 zn (gs, k')
    cases k with
    | inl a => exact (H (.inl ())).filter (parOk o)
    | inr x => exact (H (.inr (.inl x))).filter (parOk o)
  have FH : FolH (X.S0 ω f) X.β K (X.fol ω f) := by
    refine ⟨fun t => ?_, fun s Rs sb t => ?_, fun t el => ?_, fun t => ?_⟩
    · cases t with
      | inl t => exact Or.inr ⟨_, rfl⟩
      | inr t =>
        refine Or.inl fun j _ g hg => ?_
        change g ∈ (X.repT t).F j at hg
        unfold RepSpec.F at hg
        simp only [mem_insert, mem_singleton] at hg
        rcases hg with rfl | rfl <;> rfl
    · have B' := bdd s Rs sb
      have I := Iof s Rs sb
      have w0 : 0 < s.w := by
        rw [I.w]
        have := O.room.zw
        have := O.room.z0
        show 0 < X.B.w
        omega
      cases t with
      | inl t =>
        exact asTst_ok B' w0 (le_trans (div_pos (by norm_num) (pow_pos X0 _)).le sb) _ (shapeF t)
      | inr t => exact RepSpec.tst_ok _ B' n0 ω ((X.rep_good t).ab)
    · cases t with
      | inl t =>
        refine (asTst_at _ (div_nonneg zero_le_one zr.le) (shapeF t) el).trans ?_
        refine le_trans ?_ (σK 8 (by norm_num))
        have : (1:ℝ) ≤ PP c X.nV ^ 4 := one_le_pow₀ S.P1
        exact le_mul_of_one_le_right (mul_nonneg (by norm_num) (div_nonneg zero_le_one zr.le)) this
      | inr t =>
        refine (RepSpec.tst_at _ (X.rep_good t) O n0 ω el).trans ?_
        refine le_trans ?_ (σK 24 (by norm_num))
        have h1 : (X.B.z:ℝ) ≤ X.nV := R.zn'.trans R.n'hi
        have h2 : ((24:ℕ):ℝ) / X.nV ≤ 24 * (1 / (X.B.z:ℝ)) := by
          rw [mul_one_div]
          push_cast
          exact div_le_div_of_nonneg_left (by norm_num) zr h1
        refine h2.trans (le_mul_of_one_le_right (mul_nonneg (by norm_num) (div_nonneg zero_le_one zr.le)) ?_)
        exact one_le_pow₀ S.P1
    · show (X.fol ω f t).W ≤ 3 * PP c X.nV ^ 4
      have P4 : (1:ℝ) ≤ PP c X.nV ^ 4 := one_le_pow₀ S.P1
      cases t with
      | inl t =>
        have W3 : (X.fol ω f (.inl t)).W ≤ 3 := by
          show ∑ j ∈ (folC X.B (X.Gn f) X.Sb t).J, (folC X.B (X.Gn f) X.Sb t).κ j ≤ 3
          exact X.folW (n' := X.n') (qP c X.nV) t O n'0 total
        linarith
      | inr t =>
        have : (X.fol ω f (.inr t)).W ≤ 1 := RepSpec.tst_W _ n0 ω (X.rep_card t)
        linarith
  -- the start
  have start1 : ∀ t : Tc (X.S0 ω f) (X.Gc f),
      |(coreT (X.S0 ω f) (X.Gc f) t).ev (X.S0 ω f) - coreφ (X.S0 ω f) (X.Gc f) t| ≤ (HH γ X.nV ^ 3)⁻¹ := by
    intro t
    obtain ⟨⟨gs, hg⟩, k⟩ := t
    have hg' : gs ∈ opts (midR X.D.F.M) := opts_mono mid hg
    have h1 : |(coreT (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k)).ev (X.Se ω)
        - coreφ (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k)| ≤ eC X.B (PP c X.nV) (τR γ X.nV) := by
      rcases k with a | x | l | z
      exacts [F.core (⟨gs, hg'⟩, .inl a), F.core (⟨gs, hg'⟩, .inr (.inl x)),
        F.core (⟨gs, hg'⟩, .inr (.inr (.inl l))), F.core (⟨gs, hg'⟩, .inr (.inr (.inr z)))]
    have h2 : |(coreT (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k)).ev (X.S0 ω f)
        - (coreT (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k)).ev (X.Se ω)| ≤ (((X.UN f).card : ℝ) + (X.UL f).card) * X.σ0 := by
      have H := coreShape (X.S0 ω f) (X.Gc f) O.room S.z1 zn (⟨gs, hg⟩, k)
      rcases k with a | x | l | z <;> exact X.shape_drop H ω (X.UN f) (X.UL f)
    have h3 := X.err f
    have h4 := abs_sub_le ((coreT (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k)).ev (X.S0 ω f))
      ((coreT (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k)).ev (X.Se ω)) (coreφ (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k))
    change |(coreT (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k)).ev (X.S0 ω f)
        - (coreT (X.S0 ω f) (X.Gc f) (⟨gs, hg⟩, k)).ev (X.Se ω)| ≤ _ at h2
    linarith
  have folS : ∀ t : X.T2 f, X.folF f t - (HH γ X.nV ^ 4)⁻¹ ≤ (X.fol ω f t).ev (X.S0 ω f) := by
    intro t
    cases t with
    | inl t =>
      obtain ⟨⟨gs, hg⟩, k, o⟩ := t
      have sub : G1 X.B (X.Gn f) ⊆ G1 X.B (midR X.D.F.M) :=
        union_subset (GnG1.trans (union_subset_union mid (Subset.refl _))) subset_union_right
      have hg' : gs ∈ opts (G1 X.B (midR X.D.F.M)) := opts_mono sub hg
      have h1 : folφ X.B (X.Gn f) (⟨gs, hg⟩, k, o) - τR γ X.nV
          ≤ (folC X.B (X.Gn f) X.Sb (⟨gs, hg⟩, k, o)).ev (X.Se ω) := F.fol (⟨gs, hg'⟩, k, o)
      have h2 := (abs_le.1 (X.shape_drop (shapeF (⟨gs, hg⟩, k, o)) ω (X.UN f) (X.UL f))).1
      have h3 := X.used_small f
      change folφ X.B (X.Gn f) (⟨gs, hg⟩, k, o) - τR γ X.nV - (HH γ X.nV ^ 4)⁻¹
        ≤ (asTst (folC X.B (X.Gn f) X.Sb (⟨gs, hg⟩, k, o))).ev (X.S0 ω f)
      rw [ev_asTst, X.S0_eq]
      linarith
    | inr t =>
      have h1 := X.rep_start F t
      have G' := X.rep_good t
      have b0 : Bounded (X.Se ω) (PP c X.nV) := by
        have I := X.inv0 ω ∅ ∅
        exact
          { room := O.room, avN := I.avN, A0 := I.A0, n0 := n'0, P1 := S.P1, ιN := I.ιN, ιL := I.ιL
            avL := I.avL, cher := I.cher, ρ := X.qn }
      have h2 := RepSpec.drop (X.repT t) G' O n0 (qP c X.nV) ω (X.UN f) (X.UL f) b0
        (bdd _ (runState_refl b) X.beta_xi)
      have h3 := X.rep_small f
      change X.repF t - τR γ X.nV - (HH γ X.nV ^ 4)⁻¹ ≤ ((X.repT t).tst X.B ω X.nV).ev (X.S0 ω f)
      change ((X.repT t).tst X.B ω X.nV).ev (X.Se ω) - _
        ≤ ((X.repT t).tst X.B ω X.nV).ev (X.S0 ω f) at h2
      linarith
  -- the floors for the pieces at special nodes
  have floors : ∀ s, RunState (X.S0 ω f) s → X.β ≤ s.s →
      (∀ t, |(X.fol ω f t).ev s - (X.fol ω f t).ev (X.S0 ω f)| ≤ (PP c X.nV ^ 100)⁻¹) →
      ∀ i, s.env.Floor (X.Cw f i) (PP c X.nV) (X.rw' i) := by
    intro s Rs sb close i
    have I := Iof s Rs sb
    have : Nonempty (Env.Num s.env) := by
      show Nonempty {x : ℤ // x ∈ TwoStars.X s.M}
      rw [I.M]; exact ne
    have t4 : (HH γ X.nV ^ 4)⁻¹ ≤ 1/100 := by
      rw [one_div]
      exact inv_anti₀ (by norm_num) (le_trans (by norm_num) (H1.trans (le_self_pow₀
        (le_trans (by norm_num) H1) (by norm_num))))
    have t5 : (PP c X.nV ^ 100)⁻¹ ≤ 1/100 := by
      rw [one_div]
      refine inv_anti₀ (by norm_num) (le_trans ?_ (le_self_pow₀ S.P1 (by norm_num)))
      exact le_trans (by norm_num) R.P20
    have τe : τR γ X.nV = (HH γ X.nV ^ 4)⁻¹ := rfl
    have low : ∀ t : Fk X.B (X.Gn f), folφ X.B (X.Gn f) t - 3/100
        ≤ (folC X.B (X.Gn f) X.Sb t).ev s := by
      intro t
      have h1 := folS (.inl t)
      have h2 := (abs_le.1 (close (.inl t))).1
      change folφ X.B (X.Gn f) t - τR γ X.nV - (HH γ X.nV ^ 4)⁻¹
        ≤ (asTst (folC X.B (X.Gn f) X.Sb t)).ev (X.S0 ω f) at h1
      change _ ≤ (asTst (folC X.B (X.Gn f) X.Sb t)).ev s - (asTst (folC X.B (X.Gn f) X.Sb t)).ev (X.S0 ω f) at h2
      rw [ev_asTst] at h1 h2
      rw [ev_asTst] at h2
      linarith
    have cg := fun gs => coreT_congr (X.S0 ω f) s I.M I.w I.z I.n' gs
    have np : ∀ y : ℤ, parOk none y := parOk_none
    refine floor_of (S0 := X.S0 ω f) (G0 := X.Gn f) (S := s) (C := X.Cw f i) (P := PP c X.nV) (r := X.rw' i)
      O.room S.wz S.z1 n'0 total I S.P1 (Sh i) (fun j _ x hx nx => ?_) ?_
    · have hg : (X.Cw f i).tch j ∈ opts (G1 X.B (X.Gn f)) :=
        opts_mono (by unfold G1; exact subset_union_left) ((Sh i).tch j)
      have x' : x ∈ TwoStars.X X.B.M := by
        have : s.M = X.D.F.M := I.M
        rw [this] at hx; exact hx
      have h := low (⟨_, hg⟩, .inr ⟨x, x'⟩, none)
      have e : (folC X.B (X.Gn f) X.Sb (⟨_, hg⟩, .inr ⟨x, x'⟩, none)).ev s
          = (testF s x ((X.Cw f i).tch j)).ev s := by
        have e1 : testF s x ((X.Cw f i).tch j) = testF X.Sb x ((X.Cw f i).tch j) := (cg _).2.1 x
        have b : folBase X.B X.Sb ((X.Cw f i).tch j) (.inr ⟨x, x'⟩) = testF X.Sb x ((X.Cw f i).tch j) := if_neg nx
        rw [e1]
        show (⟨(folBase X.B X.Sb ((X.Cw f i).tch j) (.inr ⟨x, x'⟩)).J.filter (parOk none),
          (folBase X.B X.Sb ((X.Cw f i).tch j) (.inr ⟨x, x'⟩)).κ,
          (folBase X.B X.Sb ((X.Cw f i).tch j) (.inr ⟨x, x'⟩)).F⟩ : CTest ℤ).ev s = _
        rw [b, filter_true_of_mem fun y _ => np y]
      have φ : folφ X.B (X.Gn f) (⟨_, hg⟩, .inr ⟨x, x'⟩, none) = 3/4 := if_neg nx
      rw [e, φ] at h
      linarith
    · have hg : (X.Cw f i).tch 0 ∈ opts (G1 X.B (X.Gn f)) :=
        opts_mono (by unfold G1; exact subset_union_left) ((Sh i).tch 0)
      have h := low (⟨_, hg⟩, .inl (), none)
      have e : (folC X.B (X.Gn f) X.Sb (⟨_, hg⟩, .inl (), none)).ev s
          = (testR s ((X.Cw f i).tch 0)).ev s := by
        have e1 : testR s ((X.Cw f i).tch 0) = testR X.Sb ((X.Cw f i).tch 0) := (cg _).1
        rw [e1]
        show (⟨(testR X.Sb ((X.Cw f i).tch 0)).J.filter (parOk none), (testR X.Sb ((X.Cw f i).tch 0)).κ,
          (testR X.Sb ((X.Cw f i).tch 0)).F⟩ : CTest ℤ).ev s = _
        rw [filter_true_of_mem fun y _ => np y]
      have φ : folφ X.B (X.Gn f) (⟨_, hg⟩, .inl (), none) = 7/8 := rfl
      rw [e, φ] at h
      linarith
  -- the walk
  have l0 : (0:ℝ) < HH γ X.nV ^ 6 := Hk 6
  have x0 : (0:ℝ) ≤ (HH γ X.nV ^ 4)⁻¹ := (inv_pos.2 (Hk 4)).le
  have E1s : (HH γ X.nV)⁻¹ ≤ 1/40000 := by
    rw [one_div]
    exact inv_anti₀ (by norm_num) (le_trans (by norm_num) H1)
  obtain ⟨p, path, close⟩ := walk (S0 := X.S0 ω f) (G0 := X.Gn f) b total (X.Cw f) (X.Kw f) X.rw' X.sp
    (X.len - 1) Sh (X.Gc f) GcGn Shc K Sane' rfl rfl rfl rfl (le_refl _) βN small mu cher coreAt'
    (X.fol ω f) FH ((HH γ X.nV ^ 4)⁻¹) ((HH γ X.nV)⁻¹) ((PP c X.nV ^ 100)⁻¹) ((HH γ X.nV ^ 3)⁻¹)
    ((HH γ X.nV ^ 4)⁻¹) (HH γ X.nV ^ 6) (inv_pos.2 (Hk 4)) x0 l0 d0 excl E1s start1
    (fun s Rs sb cl i _ => floors s Rs sb cl i) room end1 end2
  have rs : ∀ j ≤ X.len - 1, RunState (X.S0 ω f) (p j) := by
    intro j
    induction j with
    | zero => intro _; rw [path.1]; exact runState_refl b
    | succ j ih =>
      intro jN
      have Rj := ih (by omega)
      obtain ⟨o, _, e⟩ := path.2 j (by omega)
      have ep : pin X.D.F.M (p j) = p j := pin_eq X.D.F.M Rj.M
      have Rj' : RunState (X.S0 ω f) (pin X.D.F.M (p j)) := by rw [ep]; exact Rj
      haveI : Nonempty (Env.Num (pin X.D.F.M (p j)).env) := ne
      rw [e]
      exact runState_after b Rj' (X.Cw f j) o (X.Kw f j)
  have sb : ∀ j ≤ X.len - 1, X.β ≤ (p j).s := by
    have ss : ∀ j ≤ X.len - 1, (p j).s = X.B.ξ - ∑ l ∈ range j, ((X.Cw f l).size:ℝ) / X.n'
        ∧ (p j).n' = X.n' := by
      intro j
      induction j with
      | zero => intro _; rw [path.1, sum_range_zero, sub_zero]; exact ⟨rfl, rfl⟩
      | succ j ih =>
        intro jN
        obtain ⟨a, b'⟩ := ih (by omega)
        obtain ⟨o, _, e⟩ := path.2 j (by omega)
        rw [e, sum_range_succ]
        refine ⟨?_, b'⟩
        show (p j).s - ((X.Cw f j).size:ℝ) / (p j).n' = _
        rw [a, b']; ring
    intro j jN
    rw [(ss j jN).1]
    refine le_trans (X.beta_le.trans (X.left f)) (sub_le_sub_left ?_ _)
    exact sum_le_sum_of_subset_of_nonneg (range_mono jN) fun _ _ _ => div_nonneg (Nat.cast_nonneg _) n'0.le
  refine ⟨p, path, rs, fun j jN => (close j jN).1, fun j jN t => ?_,
    fun j jN => floors _ (rs j jN) (sb j jN) (close j jN).2,
    fun s Rs b' t => ⟨FH.ok s Rs b' t, FH.at_ t, FH.W t⟩⟩
  have h1 := (close j jN).2 t
  have h2 := folS t
  have h3 := (abs_le.1 h1).1
  linarith

end Ctx

end TwoStars
