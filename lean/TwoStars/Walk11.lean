import TwoStars.Walk10

/-!
# One tree: the finished numbering, and the left-over numbers and lengths
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

variable {ω : X.B.Ω} {f : V → ℤ} (D : X.Done ω f)

/-! ## the pairs -/

theorem pair_lt (j : Fin X.B.H) : 2 * ((j:ℤ)+1) < X.D.F.M := by
  have h := j.2
  unfold Start.H at h
  have e : X.B.M = X.D.F.M := rfl
  have := X.D.F.even
  omega

theorem out_eq : X.B.out = outO X.D.F.O := rfl

/-- a pair that carries a corner leaf was not taken out -/
theorem not_out (F : X.Facts ω) (j : Fin X.B.H) (h : ω j = 1 ∨ ω j = 2) : (j:ℤ)+1 ∉ X.B.out := by
  intro c
  have p := F.pos j
  unfold Start.prob at p
  rw [if_pos c, if_neg] at p
  · exact lt_irrefl _ p
  · rcases h with h | h <;> rw [h] <;> decide

theorem fold_pair (j : Fin X.B.H) (x : ℤ) (h : x = (j:ℤ)+1 ∨ x = X.D.F.M - ((j:ℤ)+1)) : X.B.fold x = (j:ℤ)+1 := by
  have := X.pair_lt j
  unfold Start.fold
  change min x (X.D.F.M - x) = _
  omega

theorem at_pair (ω : X.B.Ω) (j : Fin X.B.H) (x : ℤ) (h : x = (j:ℤ)+1 ∨ x = X.D.F.M - ((j:ℤ)+1)) :
    X.B.at' ω x = ω j := by
  unfold Start.at'
  have e := X.fold_pair j x h
  have e' : (X.B.fold x - 1).toNat = j.1 := by rw [e]; omega
  rw [dif_pos (e' ▸ j.2)]
  congr 1
  exact Fin.ext e'

theorem pair_Xn (F : X.Facts ω) (j : Fin X.B.H) (h : ω j = 1 ∨ ω j = 2) (x : ℤ)
    (hx : x = (j:ℤ)+1 ∨ x = X.D.F.M - ((j:ℤ)+1)) : x ∈ X.B.Xn := by
  have lt := X.pair_lt j
  refine mem_filter.2 ⟨?_, ?_, ?_⟩
  · unfold TwoStars.X
    change x ∈ Ioo 0 X.D.F.M
    rw [mem_Ioo]; omega
  · rw [X.fold_pair j x hx]; exact X.not_out F j h
  · change 2 * x ≠ X.D.F.M
    omega

theorem low_navail (ω : X.B.Ω) (j : Fin X.B.H) (h : ω j = 2) :
    ¬ X.B.avail ω (false, (j:ℤ)+1) := by
  intro a
  have a2 := a.2
  unfold Start.freeAt at a2
  rw [X.at_pair ω j _ (Or.inl rfl), h] at a2
  have e := X.fold_pair j _ (Or.inl rfl)
  simp [e] at a2

theorem high_navail (ω : X.B.Ω) (j : Fin X.B.H) (h : ω j = 1) :
    ¬ X.B.avail ω (false, X.D.F.M - ((j:ℤ)+1)) := by
  intro a
  have a2 := a.2
  unfold Start.freeAt at a2
  rw [X.at_pair ω j _ (Or.inr rfl), h] at a2
  have e := X.fold_pair j _ (Or.inr rfl)
  simp [e] at a2
  exact a2 rfl

theorem len_navail (ω : X.B.Ω) (j : Fin X.B.H) (h : ω j = 1 ∨ ω j = 2) :
    ¬ X.B.avail ω (true, X.D.F.M - ((j:ℤ)+1)) := by
  intro a
  have a2 := a.2
  unfold Start.freeAt at a2
  rw [X.at_pair ω j _ (Or.inr rfl)] at a2
  have lt := X.pair_lt j
  have big : X.B.M / 2 < X.D.F.M - ((j:ℤ)+1) := by
    change X.D.F.M / 2 < _
    have := X.D.F.even
    omega
  rcases h with h | h <;> rw [h] at a2 <;> simp [big] at a2

/-! ## the frame's numbers are out of play -/

theorem Sp_nX {x : ℤ} (h : x ∈ X.D.F.Sp.image X.D.F.g) : x ∉ X.B.Xn := by
  intro c
  obtain ⟨c1, c2, c3⟩ := mem_filter.1 c
  unfold TwoStars.X at c1
  change x ∈ Ioo 0 X.D.F.M at c1
  rw [mem_Ioo] at c1
  change 2 * x ≠ X.D.F.M at c3
  have even := X.D.F.even
  rw [X.D.F.nums] at h
  rcases mem_union.1 h with h | h
  · rcases mem_union.1 h with h | h
    · simp only [mem_insert, mem_singleton] at h; omega
    · have := mem_Ico.1 h; omega
  · rcases X.D.F.O2 with e | e
    · rw [e] at h; exact notMem_empty _ h
    · have ne : X.D.F.O ≠ ∅ := by rw [e]; exact insert_ne_empty _ _
      apply c2
      rw [X.out_eq]
      unfold outO
      rw [if_neg ne, mem_singleton]
      rw [e, mem_insert, mem_singleton] at h
      have M := X.M_big
      have : (100:ℤ) ≤ 10^50 := by norm_num
      unfold Start.fold
      change min x (X.D.F.M - x) = 2
      omega

/-! ## the numbering -/

/-- the finished numbering -/
noncomputable def f0 (w : V) : ℤ := by
  classical
  exact if w ∈ X.D.F.Sp ∪ X.Sc then f w
    else if h : ∃ p : Σ i : Fin X.len, Fin (X.Cs f i.1).size, X.node f p.1.1 p.1.2 p.2 = w then
      (D.o h.choose.1.1 h.choose.2).1
    else if h : ∃ j ∈ X.cj ω 1, D.eu j = w then X.D.F.M - ((h.choose.1:ℤ)+1)
    else if h : ∃ j ∈ X.cj ω 2, D.ev j = w then (h.choose.1:ℤ)+1
    else 0

theorem f0_S {w : V} (h : w ∈ X.D.F.Sp ∪ X.Sc) : X.f0 D w = f w := by
  unfold f0; rw [if_pos h]

theorem PN_not {w : V} (h : w ∈ X.PN) : w ∉ X.D.F.Sp ∪ X.Sc := by
  intro c
  have := X.PN_S' h
  rw [mem_union, not_or] at this
  rcases mem_union.1 c with c | c
  swap
  · exact this.1 c
  by_cases e : w ∈ X.D.F.E
  · exact this.1 (X.D.EA e)
  apply this.2
  rcases X.D.F.leaf w c e with l | l
  · exact mem_union_left _ (mem_union_left _ ((mem_lvs G).2 ⟨l.1, l.2⟩))
  · exact mem_union_left _ (mem_union_right _ ((mem_lvs G).2 ⟨l.1, l.2⟩))

theorem f0_piece (i : ℕ) (hi : i < X.len) (j : Fin (X.Cs f i).size) :
    X.f0 D (X.node f i hi j) = (D.o i j).1 := by
  have m : X.node f i hi j ∈ X.PN := (X.mem_PN).2 ⟨i, hi, j, rfl⟩
  unfold f0
  rw [if_neg (X.PN_not m)]
  have ex : ∃ p : Σ i : Fin X.len, Fin (X.Cs f i.1).size, X.node f p.1.1 p.1.2 p.2 = X.node f i hi j :=
    ⟨⟨⟨i, hi⟩, j⟩, rfl⟩
  rw [dif_pos ex]
  have key : ∀ (p : Σ i : Fin X.len, Fin (X.Cs f i.1).size), X.node f p.1.1 p.1.2 p.2 = X.node f i hi j →
      (D.o p.1.1 p.2).1 = (D.o i j).1 := by
    rintro ⟨⟨i', hi'⟩, j'⟩ e
    obtain ⟨a, b⟩ := X.node_inj f hi' hi j' j e
    subst a
    have : j' = j := Fin.ext b
    subst this
    rfl
  exact key _ ex.choose_spec

/-- the corner leaves are leaves, and nothing else claims them -/
theorem cor_mem {w : V} (h : w ∈ lvs G u \ X.D.F.Sp ∨ w ∈ lvs G v \ X.D.F.Sp) :
    w ∈ X.Xl ∧ w ∉ X.D.F.Sp ∪ X.Sc ∧ w ∉ X.PN := by
  have xl : w ∈ X.Xl := by
    rcases h with h | h
    · exact mem_union_left _ (mem_union_left _ (Finset.mem_sdiff.1 h).1)
    · exact mem_union_left _ (mem_union_right _ (Finset.mem_sdiff.1 h).1)
  refine ⟨xl, fun c => ?_, fun c => X.PN_S' c (mem_union_right _ xl)⟩
  rcases mem_union.1 c with c | c
  · rcases h with h | h <;> exact (Finset.mem_sdiff.1 h).2 c
  · exact disjoint_left.1 X.D.cut.dis xl c

theorem f0_cu {j : Fin X.B.H} (hj : j ∈ X.cj ω 1) : X.f0 D (D.eu j) = X.D.F.M - ((j:ℤ)+1) := by
  obtain ⟨_, nS, nP⟩ := X.cor_mem (Or.inl (D.eu_mem j hj))
  unfold f0
  rw [if_neg nS, dif_neg (fun ⟨p, e⟩ => nP (e ▸ (X.mem_PN).2 ⟨_, _, _, rfl⟩))]
  have ex : ∃ j' ∈ X.cj ω 1, D.eu j' = D.eu j := ⟨j, hj, rfl⟩
  rw [dif_pos ex]
  have : ex.choose = j := D.eu_inj ex.choose_spec.1 hj ex.choose_spec.2
  rw [this]

theorem f0_cv {j : Fin X.B.H} (hj : j ∈ X.cj ω 2) : X.f0 D (D.ev j) = (j:ℤ)+1 := by
  obtain ⟨_, nS, nP⟩ := X.cor_mem (Or.inr (D.ev_mem j hj))
  unfold f0
  rw [if_neg nS, dif_neg (fun ⟨p, e⟩ => nP (e ▸ (X.mem_PN).2 ⟨_, _, _, rfl⟩))]
  have nu : ¬ ∃ j' ∈ X.cj ω 1, D.eu j' = D.ev j := by
    rintro ⟨j', hj', e⟩
    have a := (Finset.mem_sdiff.1 (D.eu_mem j' hj')).1
    have b := (Finset.mem_sdiff.1 (D.ev_mem j hj)).1
    rw [e] at a
    exact disjoint_left.1 X.lvs_disj a b
  rw [dif_neg nu]
  have ex : ∃ j' ∈ X.cj ω 2, D.ev j' = D.ev j := ⟨j, hj, rfl⟩
  rw [dif_pos ex]
  have : ex.choose = j := D.ev_inj ex.choose_spec.1 hj ex.choose_spec.2
  rw [this]

/-! ## which nodes have a number -/

theorem mem_cl {w : V} : w ∈ X.cl D ↔ (∃ j ∈ X.cj ω 1, D.eu j = w) ∨ (∃ j ∈ X.cj ω 2, D.ev j = w) := by
  unfold cl
  rw [mem_union, mem_image, mem_image]

theorem Kl_leaf {w : V} (h : w ∈ X.Kl) : ∃ a ∈ X.D.Cn, G.Adj a w ∧ G.degree w = 1 := by
  obtain ⟨a, ac, h⟩ := mem_biUnion.1 h
  exact ⟨a, ac, (mem_lvs G).1 (X.D.twol a ac h)⟩

theorem Kl_nuv {w : V} (h : w ∈ X.Kl) : w ∉ lvs G u ∧ w ∉ lvs G v := by
  obtain ⟨a, ac, ad, d⟩ := X.Kl_leaf h
  have na := X.D.CnL a ac
  rw [mem_union, not_or] at na
  have aA := X.D.CnA a ac
  refine ⟨fun c => ?_, fun c => ?_⟩
  · have e := deg_one_only G d ad.symm ((mem_lvs G).1 c).1.symm
    exact aA (by rw [e]; exact X.D.EA X.D.F.uE)
  · have e := deg_one_only G d ad.symm ((mem_lvs G).1 c).1.symm
    exact aA (by rw [e]; exact X.D.EA X.D.F.vE)

theorem Sp_out {w : V} (h : w ∈ X.D.F.Sp) (n : w ∉ X.Sc) : w ∈ lvs G u ∨ w ∈ lvs G v := by
  have e : w ∉ X.D.F.E := fun c => n (X.D.EA c)
  rcases X.D.F.leaf w h e with l | l
  · exact Or.inl ((mem_lvs G).2 ⟨l.1, l.2⟩)
  · exact Or.inr ((mem_lvs G).2 ⟨l.1, l.2⟩)

theorem not_WW (w : V) : w ∉ X.WW D ↔ w ∈ X.D.F.Sp ∪ X.Sc ∨ w ∈ X.PN ∨ w ∈ X.cl D := by
  constructor
  · intro h
    unfold WW at h
    rw [mem_union, mem_union, not_or, not_or] at h
    obtain ⟨⟨a, b⟩, c'⟩ := h
    rcases X.cover w with s | x | p
    · exact Or.inl (mem_union_right _ s)
    · have key : ∀ (y : V) (e : Fin X.B.H → V) (k : Fin 4), w ∈ lvs G y →
          w ∉ (lvs G y \ X.D.F.Sp) \ (X.cj ω k).image e → w ∈ X.D.F.Sp ∨ w ∈ (X.cj ω k).image e := by
        intro y e k hw n
        by_cases s : w ∈ X.D.F.Sp
        · exact Or.inl s
        refine Or.inr (by_contra fun ni => n ?_)
        exact Finset.mem_sdiff.2 ⟨Finset.mem_sdiff.2 ⟨hw, s⟩, ni⟩
      rcases mem_union.1 x with x | x
      swap
      · exact absurd x c'
      rcases mem_union.1 x with x | x
      · rcases key u D.eu 1 x a with s | s
        · exact Or.inl (mem_union_left _ s)
        · exact Or.inr (Or.inr (mem_union_left _ s))
      · rcases key v D.ev 2 x b with s | s
        · exact Or.inl (mem_union_left _ s)
        · exact Or.inr (Or.inr (mem_union_right _ s))
    · exact Or.inr (Or.inl p)
  · intro h c
    unfold WW at c
    rcases mem_union.1 c with c | c
    swap
    · have xl : w ∈ X.Xl := mem_union_right _ c
      obtain ⟨nu, nv⟩ := X.Kl_nuv c
      rcases h with h | h | h
      · rcases mem_union.1 h with h | h
        · rcases X.Sp_out h (disjoint_left.1 X.D.cut.dis xl) with l | l
          exacts [nu l, nv l]
        · exact disjoint_left.1 X.D.cut.dis xl h
      · exact X.PN_S' h (mem_union_right _ xl)
      · rcases (X.mem_cl D).1 h with ⟨j, hj, e⟩ | ⟨j, hj, e⟩
        · exact nu (e ▸ (Finset.mem_sdiff.1 (D.eu_mem j hj)).1)
        · exact nv (e ▸ (Finset.mem_sdiff.1 (D.ev_mem j hj)).1)
    have c2 : (w ∈ lvs G u \ X.D.F.Sp ∧ w ∉ (X.cj ω 1).image D.eu)
        ∨ (w ∈ lvs G v \ X.D.F.Sp ∧ w ∉ (X.cj ω 2).image D.ev) := by
      rcases mem_union.1 c with c | c
      exacts [Or.inl (Finset.mem_sdiff.1 c), Or.inr (Finset.mem_sdiff.1 c)]
    have cm := X.cor_mem (c2.imp And.left And.left)
    rcases h with h | h | h
    · exact cm.2.1 h
    · exact cm.2.2 h
    rcases c2 with ⟨m, ni⟩ | ⟨m, ni⟩
    · rcases mem_union.1 h with h | h
      · exact ni h
      obtain ⟨j, hj, e⟩ := mem_image.1 h
      have a := (Finset.mem_sdiff.1 (D.ev_mem j hj)).1
      rw [e] at a
      exact disjoint_left.1 X.lvs_disj (Finset.mem_sdiff.1 m).1 a
    · rcases mem_union.1 h with h | h
      swap
      · exact ni h
      obtain ⟨j, hj, e⟩ := mem_image.1 h
      have a := (Finset.mem_sdiff.1 (D.eu_mem j hj)).1
      rw [e] at a
      exact disjoint_left.1 X.lvs_disj a (Finset.mem_sdiff.1 m).1

/-! ## what the pieces took -/

theorem item_false (x : ℤ) : (∀ i < X.len, ∀ q, itemR X.D.F.M (X.Cw f) D.o i q ≠ some (false, x))
    ↔ ∀ i < X.len, ∀ j : Fin (X.Cs f i).size, (D.o i j).1 ≠ x := by
  constructor
  · intro h i hi j e
    refine h i hi (j, 0) ?_
    show some (false, (D.o i j).1) = some (false, x)
    rw [e]
  · intro h i hi q e
    obtain ⟨j, c'⟩ := q
    unfold itemR Env.val at e
    match c', e with
    | 0, e => exact h i hi j (by simpa using e)
    | 1, e =>
      dsimp only at e
      split at e
      · exact absurd e (by simp)
      · simp at e
    | 2, e =>
      obtain ⟨g, _, h⟩ := Option.map_eq_some_iff.1 e
      exact Bool.noConfusion (Prod.mk.inj h).1
    | 3, e =>
      obtain ⟨g, _, h⟩ := Option.map_eq_some_iff.1 e
      exact Bool.noConfusion (Prod.mk.inj h).1

theorem piece_start (i : ℕ) (hi : i < X.len) (j : Fin (X.Cs f i).size) :
    (D.o i j).1 ∈ X.B.Xn ∧ X.B.avail ω (false, (D.o i j).1) ∧ (D.o i j).1 ∉ X.UN f := by
  have h := D.placed.avail i hi (j, 0) (false, (D.o i j).1) rfl
  have h' : (D.o i j).1 ∈ (X.S0 ω f).avN := h
  obtain ⟨a, b, c'⟩ := mem_filter.1 h'
  exact ⟨a, b, c'⟩

theorem avN_iff (x : ℤ) : x ∈ D.sf.avN ↔ x ∈ X.B.Xn ∧ X.B.avail ω (false, x) ∧ x ∉ X.UN f
    ∧ ∀ i < X.len, ∀ j : Fin (X.Cs f i).size, (D.o i j).1 ≠ x := by
  rw [D.avN, X.item_false D]
  change x ∈ X.B.Xn.filter _ ∧ _ ↔ _
  rw [mem_filter]
  exact ⟨fun h => ⟨h.1.1, h.1.2.1, h.1.2.2, h.2⟩, fun h => ⟨⟨h.1, h.2.1, h.2.2.1⟩, h.2.2.2⟩⟩

theorem mem_nimg (x : ℤ) : x ∈ (X.WW D)ᶜ.image (X.f0 D) ↔ x ∈ X.UN f
    ∨ (∃ i < X.len, ∃ j : Fin (X.Cs f i).size, (D.o i j).1 = x)
    ∨ (∃ j ∈ X.cj ω 1, X.D.F.M - ((j:ℤ)+1) = x) ∨ (∃ j ∈ X.cj ω 2, (j:ℤ)+1 = x) := by
  rw [mem_image]
  constructor
  · rintro ⟨w, hw, rfl⟩
    rcases (X.not_WW D w).1 (mem_compl.1 hw) with s | p | cl
    · rw [X.f0_S D s]
      exact Or.inl (mem_image_of_mem _ s)
    · obtain ⟨i, hi, j, rfl⟩ := (X.mem_PN (f := f)).1 p
      exact Or.inr (Or.inl ⟨i, hi, j, (X.f0_piece D i hi j).symm⟩)
    · rcases (X.mem_cl D).1 cl with ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
      · exact Or.inr (Or.inr (Or.inl ⟨j, hj, (X.f0_cu D hj).symm⟩))
      · exact Or.inr (Or.inr (Or.inr ⟨j, hj, (X.f0_cv D hj).symm⟩))
  · rintro (h | ⟨i, hi, j, rfl⟩ | ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩)
    · obtain ⟨w, hw, rfl⟩ := mem_image.1 h
      exact ⟨w, mem_compl.2 ((X.not_WW D w).2 (Or.inl hw)), X.f0_S D hw⟩
    · exact ⟨_, mem_compl.2 ((X.not_WW D _).2 (Or.inr (Or.inl ((X.mem_PN).2 ⟨i, hi, j, rfl⟩)))),
        X.f0_piece D i hi j⟩
    · exact ⟨_, mem_compl.2 ((X.not_WW D _).2 (Or.inr (Or.inr ((X.mem_cl D).2 (Or.inl ⟨j, hj, rfl⟩))))),
        X.f0_cu D hj⟩
    · exact ⟨_, mem_compl.2 ((X.not_WW D _).2 (Or.inr (Or.inr ((X.mem_cl D).2 (Or.inr ⟨j, hj, rfl⟩))))),
        X.f0_cv D hj⟩

theorem UN_Sp {x : ℤ} (h : x ∈ X.D.F.Sp.image X.D.F.g) (Gf : X.GoodS ω f) : x ∈ X.UN f := by
  obtain ⟨w, hw, rfl⟩ := mem_image.1 h
  exact mem_image.2 ⟨w, mem_union_left _ hw, Gf.g w hw⟩

/-- a number of `S` is out of play or was free at the start -/
theorem UN_cases {x : ℤ} (h : x ∈ X.UN f) (Gf : X.GoodS ω f) : x ∉ X.B.Xn ∨ X.B.avail ω (false, x) := by
  obtain ⟨w, hw, rfl⟩ := mem_image.1 h
  by_cases s : w ∈ X.D.F.Sp
  · exact Or.inl (X.Sp_nX (mem_image.2 ⟨w, s, (Gf.g w s).symm⟩))
  have wS : w ∈ X.Sc := (mem_union.1 hw).resolve_left s
  exact Or.inr (Gf.mid w wS (fun c => s (X.D.F.ES c))).2.1

theorem Zset_iff (x : ℤ) : x ∈ Zset X.B ω ↔ x ∈ X.B.Xn ∧ X.B.at' ω x = 0 := by
  unfold Zset; rw [mem_filter]

theorem zero_navail {x : ℤ} (h : X.B.at' ω x = 0) (b : Bool) : ¬ X.B.avail ω (b, x) := by
  intro a
  have a2 := a.2
  unfold Start.freeAt at a2
  change (if b = true then _ else _) = true at a2
  rw [h] at a2
  cases b <;> simp at a2

theorem Xn_range {x : ℤ} (h : x ∈ X.B.Xn) : 0 < x ∧ x < X.D.F.M := by
  have := (mem_filter.1 h).1
  unfold TwoStars.X at this
  exact mem_Ioo.1 this

/-- **the left-over numbers** -/
theorem free_nums (F : X.Facts ω) (Gf : X.GoodS ω f) (x : ℤ) :
    x ∈ freeNums (X.WW D) (X.f0 D) ↔ x ∈ D.sf.avN ∨ x ∈ Zset X.B ω := by
  have hi := X.D.F.hi
  have M := X.M_big
  have h100 : (100:ℤ) ≤ 10^50 := by norm_num
  have even := X.D.F.even
  unfold freeNums
  rw [Finset.mem_sdiff, mem_Ico, X.mem_nimg D]
  constructor
  · rintro ⟨⟨x0, xn⟩, ni⟩
    rw [not_or, not_or, not_or] at ni
    obtain ⟨nU, nP, n1, n2⟩ := ni
    have nSp : x ∉ X.D.F.Sp.image X.D.F.g := fun c => nU (X.UN_Sp c Gf)
    have nF : x ∉ ({0, X.D.F.M, X.D.F.M / 2} : Finset ℤ) ∪ Ico (X.D.F.M+1) (Fintype.card V : ℤ) ∪ X.D.F.O := by
      rwa [← X.D.F.nums]
    rw [mem_union, mem_union, not_or, not_or] at nF
    obtain ⟨⟨a, b'⟩, o⟩ := nF
    simp only [mem_insert, mem_singleton, not_or] at a
    rw [mem_Ico] at b'
    have xM : 0 < x ∧ x < X.D.F.M := by omega
    have xn' : x ∈ X.B.Xn := by
      refine mem_filter.2 ⟨?_, ?_, ?_⟩
      · change x ∈ Ioo 0 X.D.F.M
        exact mem_Ioo.2 xM
      · intro c
        rw [X.out_eq] at c
        unfold outO at c
        split at c
        · exact notMem_empty _ c
        next ne =>
        have e := X.D.F.O2.resolve_left ne
        apply o
        rw [e, mem_insert, mem_singleton]
        rw [mem_singleton] at c
        unfold Start.fold at c
        change min x (X.D.F.M - x) = 2 at c
        omega
      · change 2 * x ≠ X.D.F.M
        omega
    by_cases z : X.B.at' ω x = 0
    · exact Or.inr ((X.Zset_iff x).2 ⟨xn', z⟩)
    refine Or.inl ((X.avN_iff D x).2 ⟨xn', ⟨xn', ?_⟩, nU, fun i hi j e => nP ⟨i, hi, j, e⟩⟩)
    unfold Start.freeAt
    change (decide (X.B.at' ω x ≠ 0) && !(decide (X.B.at' ω x = 1) && decide (x = X.B.M - X.B.fold x))
      && !(decide (X.B.at' ω x = 2) && decide (x = X.B.fold x))) = true
    have fr := Start.fold_range (B := X.B) X.reg.2.ok xn'
    have fi := Start.fold_idx (B := X.B) X.reg.2.ok xn'
    set j : Fin X.B.H := ⟨(X.B.fold x - 1).toNat, fi.1⟩ with hj
    have jv : (j.1:ℤ) + 1 = X.B.fold x := fi.2
    have aj : X.B.at' ω x = ω j := by
      unfold Start.at'
      rw [dif_pos fi.1]
    rw [Bool.and_eq_true, Bool.and_eq_true]
    refine ⟨⟨by simpa using z, ?_⟩, ?_⟩
    · rw [Bool.not_eq_true', Bool.and_eq_false_iff]
      by_cases c : X.B.at' ω x = 1
      swap
      · exact Or.inl (decide_eq_false c)
      refine Or.inr (decide_eq_false fun e => n1 ⟨j, mem_filter.2 ⟨mem_univ _, aj ▸ c⟩, ?_⟩)
      change x = X.D.F.M - X.B.fold x at e
      omega
    · rw [Bool.not_eq_true', Bool.and_eq_false_iff]
      by_cases c : X.B.at' ω x = 2
      swap
      · exact Or.inl (decide_eq_false c)
      refine Or.inr (decide_eq_false fun e => n2 ⟨j, mem_filter.2 ⟨mem_univ _, aj ▸ c⟩, ?_⟩)
      omega
  · rintro (h | h)
    · obtain ⟨xn', av, nU, nP⟩ := (X.avN_iff D x).1 h
      have r := X.Xn_range xn'
      refine ⟨by omega, ?_⟩
      rintro (c | ⟨i, hi, j, e⟩ | ⟨j, hj, e⟩ | ⟨j, hj, e⟩)
      · exact nU c
      · exact nP i hi j e
      · exact X.high_navail ω j (mem_filter.1 hj).2 (e ▸ av)
      · exact X.low_navail ω j (mem_filter.1 hj).2 (e ▸ av)
    · obtain ⟨xn', z⟩ := (X.Zset_iff x).1 h
      have r := X.Xn_range xn'
      refine ⟨by omega, ?_⟩
      have nav := X.zero_navail z false
      rintro (c | ⟨i, hi, j, e⟩ | ⟨j, hj, e⟩ | ⟨j, hj, e⟩)
      · rcases X.UN_cases c Gf with n | a
        exacts [n xn', nav a]
      · exact nav (e ▸ (X.piece_start D i hi j).2.1)
      · have := X.at_pair ω j x (Or.inr e.symm)
        rw [z, (mem_filter.1 hj).2] at this
        exact absurd this (by decide)
      · have := X.at_pair ω j x (Or.inl e.symm)
        rw [z, (mem_filter.1 hj).2] at this
        exact absurd this (by decide)

theorem avN_Z {x : ℤ} (h : x ∈ D.sf.avN) : x ∉ Zset X.B ω := fun c =>
  X.zero_navail ((X.Zset_iff x).1 c).2 false ((X.avN_iff D x).1 h).2.1

end Ctx

end TwoStars
