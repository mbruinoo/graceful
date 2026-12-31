import TwoStars.Walk12

/-!
# One tree: the finished numbering is a partial graceful labelling, and the left-over lengths
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

variable {ω : X.B.Ω} {f : V → ℤ} (D : X.Done ω f)

theorem Sc_free {w : V} (h : w ∈ X.Sc) : w ∉ X.WW D :=
  (X.not_WW D w).2 (Or.inl (mem_union_right _ h))

theorem Sp_free {w : V} (h : w ∈ X.D.F.Sp) : w ∉ X.WW D :=
  (X.not_WW D w).2 (Or.inl (mem_union_left _ h))

theorem PN_free {w : V} (h : w ∈ X.PN) : w ∉ X.WW D := (X.not_WW D w).2 (Or.inr (Or.inl h))

theorem u_Sc : u ∈ X.Sc := X.D.EA X.D.F.uE
theorem v_Sc : v ∈ X.Sc := X.D.EA X.D.F.vE

theorem placed_mem {a b : V} : s(a, b) ∈ placed G (X.WW D) ↔ G.Adj a b ∧ a ∉ X.WW D ∧ b ∉ X.WW D := by
  unfold placed
  rw [mem_filter, mem_edgeFinset, mem_edgeSet]
  constructor
  · intro h
    exact ⟨h.1, h.2 a (by simp), h.2 b (by simp)⟩
  · intro h
    refine ⟨h.1, fun x hx => ?_⟩
    rcases Sym2.mem_iff.1 hx with rfl | rfl
    exacts [h.2.1, h.2.2]

theorem f0_u (Gf : X.GoodS ω f) : X.f0 D u = 0 := by
  have m := X.D.F.ES X.D.F.uE
  rw [X.f0_S D (mem_union_left _ m), Gf.g u m, X.D.F.gu]

theorem f0_v (Gf : X.GoodS ω f) : X.f0 D v = X.D.F.M := by
  have m := X.D.F.ES X.D.F.vE
  rw [X.f0_S D (mem_union_left _ m), Gf.g v m, X.D.F.gv]

theorem cu_placed (Gf : X.GoodS ω f) {j : Fin X.B.H} (hj : j ∈ X.cj ω 1) : s(D.eu j, u) ∈ placed G (X.WW D)
    ∧ elen (X.f0 D) s(D.eu j, u) = X.D.F.M - ((j:ℤ)+1) := by
  have l := (mem_lvs G).1 (Finset.mem_sdiff.1 (D.eu_mem j hj)).1
  refine ⟨(X.placed_mem D).2 ⟨l.1.symm, (X.not_WW D _).2 (Or.inr (Or.inr ((X.mem_cl D).2 (Or.inl ⟨j, hj, rfl⟩)))),
    X.Sc_free D X.u_Sc⟩, ?_⟩
  rw [elen_mk, X.f0_cu D hj, X.f0_u D Gf, sub_zero]
  have := X.pair_lt j
  exact abs_of_nonneg (by omega)

theorem cv_placed (Gf : X.GoodS ω f) {j : Fin X.B.H} (hj : j ∈ X.cj ω 2) : s(D.ev j, v) ∈ placed G (X.WW D)
    ∧ elen (X.f0 D) s(D.ev j, v) = X.D.F.M - ((j:ℤ)+1) := by
  have l := (mem_lvs G).1 (Finset.mem_sdiff.1 (D.ev_mem j hj)).1
  refine ⟨(X.placed_mem D).2 ⟨l.1.symm, (X.not_WW D _).2 (Or.inr (Or.inr ((X.mem_cl D).2 (Or.inr ⟨j, hj, rfl⟩)))),
    X.Sc_free D X.v_Sc⟩, ?_⟩
  rw [elen_mk, X.f0_cv D hj, X.f0_v D Gf, abs_sub_comm]
  have := X.pair_lt j
  exact abs_of_nonneg (by omega)

theorem item_placed (Gf : X.GoodS ω f) (i : ℕ) (hi : i < X.len) (q : Fin (X.Cs f i).size × Fin 4) (l : ℤ)
    (h : itemR X.D.F.M (X.Cw f) D.o i q = some (true, l)) :
    s(X.node f i hi q.1, X.partner i hi q) ∈ placed G (X.WW D)
      ∧ elen (X.f0 D) s(X.node f i hi q.1, X.partner i hi q) = l := by
  obtain ⟨a, e⟩ := X.partner_adj D i hi q l h Gf
  have mp : X.node f i hi q.1 ∈ X.PN := (X.mem_PN).2 ⟨i, hi, q.1, rfl⟩
  have pn : X.partner i hi q ∈ X.Sc ∨ X.partner i hi q ∈ X.PN := by
    have nbS : ∀ k : ℕ, (X.D.cut.nb (X.node f i hi q.1)).toList[k]?.getD (X.node f i hi q.1) ∈ X.Sc
        ∨ (X.D.cut.nb (X.node f i hi q.1)).toList[k]?.getD (X.node f i hi q.1) ∈ X.PN := by
      intro k
      cases h' : (X.D.cut.nb (X.node f i hi q.1)).toList[k]? with
      | none => exact Or.inr mp
      | some w =>
        rw [Option.getD_some]
        exact Or.inl (mem_filter.1 (mem_toList.1 (List.mem_of_getElem? h'))).1
    obtain ⟨j, c'⟩ := q
    match c' with
    | 0 => exact Or.inr mp
    | 1 =>
      refine Or.inr ?_
      show (if h : (X.Cs f i).par j.1 < (X.Cs f i).size then X.node f i hi ⟨_, h⟩ else X.node f i hi j) ∈ X.PN
      split
      · exact (X.mem_PN).2 ⟨i, hi, _, rfl⟩
      · exact mp
    | 2 => exact nbS 0
    | 3 => exact nbS 1
  refine ⟨(X.placed_mem D).2 ⟨a, X.PN_free D mp, ?_⟩, by rw [elen_mk, ← e]⟩
  rcases pn with s | p
  exacts [X.Sc_free D s, X.PN_free D p]

/-- **every placed edge is one of four kinds** -/
theorem placed_cases (Gf : X.GoodS ω f) (d : Sym2 V) (hd : d ∈ placed G (X.WW D)) :
    d ∈ inside G (X.D.F.Sp ∪ X.Sc)
    ∨ (∃ j ∈ X.cj ω 1, d = s(D.eu j, u)) ∨ (∃ j ∈ X.cj ω 2, d = s(D.ev j, v))
    ∨ ∃ i, ∃ hi : i < X.len, ∃ q l, itemR X.D.F.M (X.Cw f) D.o i q = some (true, l)
        ∧ d = s(X.node f i hi q.1, X.partner i hi q) := by
  induction d using Sym2.ind with
  | _ a b =>
    obtain ⟨ab, aW, bW⟩ := (X.placed_mem D).1 hd
    have corner : ∀ x y : V, G.Adj x y → x ∈ X.cl D →
        (∃ j ∈ X.cj ω 1, s(x, y) = s(D.eu j, u)) ∨ (∃ j ∈ X.cj ω 2, s(x, y) = s(D.ev j, v)) := by
      intro x y xy h
      rcases (X.mem_cl D).1 h with ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
      · have l := (mem_lvs G).1 (Finset.mem_sdiff.1 (D.eu_mem j hj)).1
        exact Or.inl ⟨j, hj, by rw [deg_one_only G l.2 xy l.1.symm]⟩
      · have l := (mem_lvs G).1 (Finset.mem_sdiff.1 (D.ev_mem j hj)).1
        exact Or.inr ⟨j, hj, by rw [deg_one_only G l.2 xy l.1.symm]⟩
    -- a node of a piece and a node of `S` or of a piece
    have key : ∀ x y : V, G.Adj x y → x ∈ X.PN → (y ∈ X.D.F.Sp ∪ X.Sc ∨ y ∈ X.PN) →
        (∃ i, ∃ hi : i < X.len, ∃ q l, itemR X.D.F.M (X.Cw f) D.o i q = some (true, l)
          ∧ s(x, y) = s(X.node f i hi q.1, X.partner i hi q)) := by
      intro x y xy xp h
      have viaS : y ∈ X.Sc → ∃ i, ∃ hi : i < X.len, ∃ q l, itemR X.D.F.M (X.Cw f) D.o i q = some (true, l)
          ∧ s(x, y) = s(X.node f i hi q.1, X.partner i hi q) := by
        intro ys
        obtain ⟨i, hi, j, rfl⟩ := (X.mem_PN (f := f)).1 xp
        obtain ⟨q, l, it, e1, e2⟩ := X.item_of_S D i hi j y ys xy Gf
        exact ⟨i, hi, q, l, it, by rw [e1, e2]⟩
      rcases h with h | h
      · rcases mem_union.1 h with h | h
        swap
        · exact viaS h
        by_cases c : y ∈ X.Sc
        · exact viaS c
        exfalso
        have xs : x = u ∨ x = v := by
          rcases X.Sp_out h c with l | l <;> obtain ⟨la, ld⟩ := (mem_lvs G).1 l
          · exact Or.inl (deg_one_only G ld xy.symm la.symm)
          · exact Or.inr (deg_one_only G ld xy.symm la.symm)
        have m : x ∈ X.Sc := by
          rcases xs with rfl | rfl
          exacts [X.u_Sc, X.v_Sc]
        exact X.PN_S' xp (mem_union_left _ m)
      · have xnr : ∀ z, z ∈ X.PN → z ∉ X.D.cut.S' := fun z hz => X.PN_S' hz
        rcases (X.D.cut.adj x y).1 xy with ⟨_, p⟩ | ⟨_, p⟩
        · obtain ⟨i, hi, j, rfl⟩ := (X.mem_PN (f := f)).1 xp
          obtain ⟨q, l, it, e1, e2⟩ := X.item_of_par D i hi j y (xnr y h) p
          exact ⟨i, hi, q, l, it, by rw [e1, e2]⟩
        · obtain ⟨i, hi, j, rfl⟩ := (X.mem_PN (f := f)).1 h
          obtain ⟨q, l, it, e1, e2⟩ := X.item_of_par D i hi j x (xnr x xp) p
          exact ⟨i, hi, q, l, it, by rw [e1, e2, Sym2.eq_swap]⟩
    rcases (X.not_WW D a).1 aW with ha | ha | ha
    swap
    · rcases (X.not_WW D b).1 bW with hb | hb | hb
      · exact Or.inr (Or.inr (Or.inr (key a b ab ha (Or.inl hb))))
      · exact Or.inr (Or.inr (Or.inr (key a b ab ha (Or.inr hb))))
      · rcases corner b a ab.symm hb with h | h <;> rw [Sym2.eq_swap]
        exacts [Or.inr (Or.inl h), Or.inr (Or.inr (Or.inl h))]
    swap
    · rcases corner a b ab ha with h | h
      exacts [Or.inr (Or.inl h), Or.inr (Or.inr (Or.inl h))]
    rcases (X.not_WW D b).1 bW with hb | hb | hb
    · refine Or.inl (mem_filter.2 ⟨by simpa using ab, fun x hx => ?_⟩)
      rcases Sym2.mem_iff.1 hx with rfl | rfl
      exacts [ha, hb]
    · obtain ⟨i, hi, q, l, it, e⟩ := key b a ab.symm hb (Or.inl ha)
      exact Or.inr (Or.inr (Or.inr ⟨i, hi, q, l, it, by rw [Sym2.eq_swap]; exact e⟩))
    · rcases corner b a ab.symm hb with h | h <;> rw [Sym2.eq_swap]
      exacts [Or.inr (Or.inl h), Or.inr (Or.inr (Or.inl h))]

/-! ## lengths of the four kinds -/

theorem inside_elen (d : Sym2 V) (hd : d ∈ inside G (X.D.F.Sp ∪ X.Sc)) : elen (X.f0 D) d = elen f d := by
  induction d using Sym2.ind with
  | _ a b =>
    have h := (mem_filter.1 hd).2
    rw [elen_mk, elen_mk, X.f0_S D (h a (by simp)), X.f0_S D (h b (by simp))]

theorem UL_of (d : Sym2 V) (hd : d ∈ inside G (X.D.F.Sp ∪ X.Sc)) : elen (X.f0 D) d ∈ X.UL f := by
  rw [X.inside_elen D d hd]
  exact mem_image_of_mem _ hd

/-- the lengths of the edges of the frame are out of play -/
theorem lens_nX {x : ℤ} (h : x ∈ (inside G X.D.F.Sp).image (elen X.D.F.g)) : x ∉ X.B.Xn := by
  intro c
  obtain ⟨c1, c2, c3⟩ := mem_filter.1 c
  unfold TwoStars.X at c1
  change x ∈ Ioo 0 X.D.F.M at c1
  rw [mem_Ioo] at c1
  change 2 * x ≠ X.D.F.M at c3
  have even := X.D.F.even
  rw [X.D.F.lens] at h
  rcases mem_union.1 h with h | h
  · rcases mem_union.1 h with h | h
    · have := mem_Ico.1 h; omega
    · rw [mem_singleton] at h; omega
  · obtain ⟨h, _⟩ := Finset.mem_sdiff.1 h
    rcases X.D.F.O2 with e | e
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

/-- a length of `S` is out of play or was free at the start -/
theorem UL_cases (Gf : X.GoodS ω f) {x : ℤ} (h : x ∈ X.UL f) : x ∉ X.B.Xn ∨ X.B.avail ω (true, x) := by
  obtain ⟨d, hd, rfl⟩ := mem_image.1 h
  induction d using Sym2.ind with
  | _ a b =>
    obtain ⟨de, h⟩ := mem_filter.1 hd
    have ab : G.Adj a b := by simpa using de
    have ha := h a (by simp)
    have hb := h b (by simp)
    by_cases c : a ∈ X.D.F.Sp ∧ b ∈ X.D.F.Sp
    · refine Or.inl (X.lens_nX (mem_image.2 ⟨s(a, b), mem_filter.2 ⟨de, fun x hx => ?_⟩, ?_⟩))
      · rcases Sym2.mem_iff.1 hx with rfl | rfl
        exacts [c.1, c.2]
      · rw [elen_mk, elen_mk, Gf.g a c.1, Gf.g b c.2]
    · exact Or.inr (Gf.len a ha b hb ab c)

theorem piece_len (i : ℕ) (hi : i < X.len) (q : Fin (X.Cs f i).size × Fin 4) (l : ℤ)
    (h : itemR X.D.F.M (X.Cw f) D.o i q = some (true, l)) :
    l ∈ X.B.Xn ∧ X.B.avail ω (true, l) ∧ X.B.z < X.B.M - l ∧ l ∉ X.UL f := by
  have h' : l ∈ (X.S0 ω f).avL := D.placed.avail i hi q (true, l) h
  obtain ⟨a, b, c', d⟩ := mem_filter.1 h'
  exact ⟨a, b, c', d⟩

/-- **the finished numbering is a partial graceful labelling** -/
theorem lens_inj (F : X.Facts ω) (Gf : X.GoodS ω f) : Set.InjOn (elen (X.f0 D)) (placed G (X.WW D)) := by
  have corner : ∀ j : Fin X.B.H, (ω j = 1 ∨ ω j = 2) → X.D.F.M - ((j:ℤ)+1) ∈ X.B.Xn
      ∧ ¬ X.B.avail ω (true, X.D.F.M - ((j:ℤ)+1)) := fun j h =>
    ⟨X.pair_Xn F j h _ (Or.inr rfl), X.len_navail ω j h⟩
  have kinds : ∀ d ∈ placed G (X.WW D),
      (d ∈ inside G (X.D.F.Sp ∪ X.Sc))
      ∨ (∃ j : Fin X.B.H, ((ω j = 1 ∧ d = s(D.eu j, u)) ∨ (ω j = 2 ∧ d = s(D.ev j, v)))
          ∧ elen (X.f0 D) d = X.D.F.M - ((j:ℤ)+1))
      ∨ ∃ i, ∃ hi : i < X.len, ∃ q, itemR X.D.F.M (X.Cw f) D.o i q = some (true, elen (X.f0 D) d)
          ∧ d = s(X.node f i hi q.1, X.partner i hi q) := by
    intro d hd
    rcases X.placed_cases D Gf d hd with h | ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩ | ⟨i, hi, q, l, it, rfl⟩
    · exact Or.inl h
    · exact Or.inr (Or.inl ⟨j, Or.inl ⟨(mem_filter.1 hj).2, rfl⟩, (X.cu_placed D Gf hj).2⟩)
    · exact Or.inr (Or.inl ⟨j, Or.inr ⟨(mem_filter.1 hj).2, rfl⟩, (X.cv_placed D Gf hj).2⟩)
    · refine Or.inr (Or.inr ⟨i, hi, q, ?_, rfl⟩)
      rw [(X.item_placed D Gf i hi q l it).2]; exact it
  intro d hd d' hd' e
  have inS : ∀ d ∈ inside G (X.D.F.Sp ∪ X.Sc), ∀ d' ∈ placed G (X.WW D),
      elen (X.f0 D) d = elen (X.f0 D) d' → d' ∉ inside G (X.D.F.Sp ∪ X.Sc) → False := by
    intro d hd d' hd' e n
    have m := X.UL_of D d hd
    rcases kinds d' hd' with h | ⟨j, h, l⟩ | ⟨i, hi, q, it, _⟩
    · exact n h
    · have a12 : ω j = 1 ∨ ω j = 2 := h.imp And.left And.left
      rw [e, l] at m
      obtain ⟨jX, na⟩ := corner j a12
      rcases X.UL_cases Gf m with k | k
      exacts [k jX, na k]
    · exact (X.piece_len D i hi q _ it).2.2.2 (e ▸ m)
  by_cases c : d ∈ inside G (X.D.F.Sp ∪ X.Sc)
  · by_cases c' : d' ∈ inside G (X.D.F.Sp ∪ X.Sc)
    · refine Gf.proper.lens c c' ?_
      rw [← X.inside_elen D d c, ← X.inside_elen D d' c']; exact e
    · exact (inS d c d' hd' e c').elim
  by_cases c' : d' ∈ inside G (X.D.F.Sp ∪ X.Sc)
  · exact (inS d' c' d hd e.symm c).elim
  rcases (kinds d hd).resolve_left c with ⟨j, h, l⟩ | ⟨i, hi, q, it, de⟩
  <;> rcases (kinds d' hd').resolve_left c' with ⟨j', h', l'⟩ | ⟨i', hi', q', it', de'⟩
  · have jj : j = j' := by
      apply Fin.ext
      rw [l, l'] at e
      omega
    subst jj
    rcases h with ⟨a, rfl⟩ | ⟨a, rfl⟩ <;> rcases h' with ⟨b, rfl⟩ | ⟨b, rfl⟩
    · rfl
    · rw [a] at b; exact absurd b (by decide)
    · rw [a] at b; exact absurd b (by decide)
    · rfl
  · have a12 : ω j = 1 ∨ ω j = 2 := h.imp And.left And.left
    have av := (X.piece_len D i' hi' q' _ it').2.1
    rw [← e, l] at av
    exact absurd av (corner j a12).2
  · have a12 : ω j' = 1 ∨ ω j' = 2 := h'.imp And.left And.left
    have av := (X.piece_len D i hi q _ it).2.1
    rw [e, l'] at av
    exact absurd av (corner j' a12).2
  · rw [e] at it
    obtain ⟨ii, qq⟩ := D.placed.once i hi i' hi' q q' _ it it'
    subst ii
    have : q = q' := eq_of_heq qq
    subst this
    rw [de, de']

theorem vals_inj (F : X.Facts ω) (Gf : X.GoodS ω f) : Set.InjOn (X.f0 D) (↑(X.WW D))ᶜ := by
  -- which kind of node, and what its number says about the kind
  have kind : ∀ w, w ∉ X.WW D →
      (w ∈ X.D.F.Sp ∪ X.Sc ∧ (X.f0 D w ∉ X.B.Xn ∨ X.B.avail ω (false, X.f0 D w)) ∧ X.f0 D w ∈ X.UN f)
      ∨ (∃ i, ∃ hi : i < X.len, ∃ j, w = X.node f i hi j ∧ X.f0 D w = (D.o i j).1
          ∧ X.B.avail ω (false, X.f0 D w) ∧ X.f0 D w ∈ X.B.Xn ∧ X.f0 D w ∉ X.UN f)
      ∨ (∃ j : Fin X.B.H, ((ω j = 1 ∧ w = D.eu j ∧ X.f0 D w = X.D.F.M - ((j:ℤ)+1))
            ∨ (ω j = 2 ∧ w = D.ev j ∧ X.f0 D w = (j:ℤ)+1))
          ∧ X.f0 D w ∈ X.B.Xn ∧ ¬ X.B.avail ω (false, X.f0 D w)) := by
    intro w hw
    rcases (X.not_WW D w).1 hw with h | h | h
    · have m : X.f0 D w ∈ X.UN f := by rw [X.f0_S D h]; exact mem_image_of_mem _ h
      exact Or.inl ⟨h, X.UN_cases m Gf, m⟩
    · obtain ⟨i, hi, j, rfl⟩ := (X.mem_PN (f := f)).1 h
      have e := X.f0_piece D i hi j
      obtain ⟨a, b, c'⟩ := X.piece_start D i hi j
      exact Or.inr (Or.inl ⟨i, hi, j, rfl, e, e ▸ b, e ▸ a, e ▸ c'⟩)
    · refine Or.inr (Or.inr ?_)
      rcases (X.mem_cl D).1 h with ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
      · have a := (mem_filter.1 hj).2
        have e := X.f0_cu D hj
        refine ⟨j, Or.inl ⟨a, rfl, e⟩, ?_, ?_⟩
        · rw [e]; exact X.pair_Xn F j (Or.inl a) _ (Or.inr rfl)
        · rw [e]; exact X.high_navail ω j a
      · have a := (mem_filter.1 hj).2
        have e := X.f0_cv D hj
        refine ⟨j, Or.inr ⟨a, rfl, e⟩, ?_, ?_⟩
        · rw [e]; exact X.pair_Xn F j (Or.inr a) _ (Or.inl rfl)
        · rw [e]; exact X.low_navail ω j a
  intro a ha b hb e
  have ha' : a ∉ X.WW D := by simpa using ha
  have hb' : b ∉ X.WW D := by simpa using hb
  rcases kind a ha' with ⟨aS, a1, a2⟩ | ⟨i, hi, j, rfl, av, a1, a2, a3⟩ | ⟨j, h, a1, a2⟩
  <;> rcases kind b hb' with ⟨bS, b1, b2⟩ | ⟨i', hi', j', rfl, bv, b1, b2, b3⟩ | ⟨j', h', b1, b2⟩
  · rw [X.f0_S D aS, X.f0_S D bS] at e
    exact Gf.proper.inj aS bS e
  · exact absurd (e ▸ a2) b3
  · rcases a1 with k | k
    exacts [absurd (e ▸ b1) k, absurd (e ▸ k) b2]
  · exact absurd (e.symm ▸ b2) a3
  · have it : itemR X.D.F.M (X.Cw f) D.o i (j, 0) = some (false, (D.o i j).1) := rfl
    have it' : itemR X.D.F.M (X.Cw f) D.o i' (j', 0) = some (false, (D.o i j).1) := by
      show some (false, (D.o i' j').1) = _
      rw [← av, ← bv, e]
    obtain ⟨ii, qq⟩ := D.placed.once i hi i' hi' _ _ _ it it'
    subst ii
    have := (Prod.mk.inj (eq_of_heq qq)).1
    subst this
    rfl
  · exact absurd (e ▸ a1) b2
  · rcases b1 with k | k
    exacts [absurd (e.symm ▸ a1) k, absurd (e.symm ▸ k) a2]
  · exact absurd (e.symm ▸ b1) a2
  · have big : ∀ j : Fin X.B.H, X.D.F.M < 2 * (X.D.F.M - ((j:ℤ)+1)) := fun j => by
      have := X.pair_lt j; omega
    rcases h with ⟨p, rfl, x⟩ | ⟨p, rfl, x⟩ <;> rcases h' with ⟨p', rfl, y⟩ | ⟨p', rfl, y⟩ <;>
      rw [x, y] at e
    · have : j = j' := Fin.ext (by omega)
      rw [this]
    · have := big j; have := X.pair_lt j'; omega
    · have := big j'; have := X.pair_lt j; omega
    · have : j = j' := Fin.ext (by omega)
      rw [this]

end Ctx

end TwoStars
