import TwoStars.Walk11

/-!
# One tree: the edges of the finished numbering and the left-over lengths
-/

open Finset SimpleGraph

namespace TwoStars

open Env State

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
variable {u v : V} {c γ : ℝ} (X : Ctx G u v c γ)

namespace Ctx

include X

variable {ω : X.B.Ω} {f : V → ℤ} (D : X.Done ω f)

/-- the other end of the edge whose length is taken by the item `q` -/
noncomputable def partner (i : ℕ) (hi : i < X.len) (q : Fin (X.Cs f i).size × Fin 4) : V :=
  match q.2 with
  | 1 => if h : (X.Cs f i).par q.1.1 < (X.Cs f i).size then X.node f i hi ⟨_, h⟩ else X.node f i hi q.1
  | 2 => (X.D.cut.nb (X.node f i hi q.1)).toList[0]?.getD (X.node f i hi q.1)
  | 3 => (X.D.cut.nb (X.node f i hi q.1)).toList[1]?.getD (X.node f i hi q.1)
  | 0 => X.node f i hi q.1

/-- the neighbours in `S` of a node of a piece, as the piece records them -/
theorem tch_eq (i : ℕ) (hi : i < X.len) (j : Fin (X.Cs f i).size) :
    (X.Cs f i).tch j.1 = (X.D.cut.nb (X.node f i hi j)).toList.map f := by
  have e := X.Cs_eq f hi
  have jl : j.1 < (X.O ⟨i, hi⟩).k := by rw [← X.size_eq f hi]; exact j.2
  rw [congrArg (fun C : Piece => C.tch j.1) e]
  show (if h : j.1 < (X.O ⟨i, hi⟩).k then _ else _) = _
  rw [dif_pos jl]
  rfl

theorem par_node (i : ℕ) (hi : i < X.len) (j : Fin (X.Cs f i).size) (j0 : 0 < j.1) :
    ∃ h : (X.Cs f i).par j.1 < (X.Cs f i).size,
      X.node f i hi ⟨_, h⟩ = X.D.R.par (X.node f i hi j) := by
  have h : (X.Cs f i).par j.1 < (X.Cs f i).size := by
    have := (X.Cs f i).lt (j.1 - 1)
    rw [Nat.sub_add_cancel j0] at this
    exact this.trans j.2
  refine ⟨h, ?_⟩
  have pe : (X.Cs f i).par j.1 = (X.O ⟨i, hi⟩).up j.1 := congrArg (fun C : Piece => C.par j.1) (X.Cs_eq f hi)
  obtain ⟨k, hk⟩ : ∃ k, j.1 = k + 1 := ⟨j.1 - 1, by omega⟩
  have kl : k + 1 < (X.O ⟨i, hi⟩).k := by rw [← X.size_eq f hi, ← hk]; exact j.2
  have s := (X.O ⟨i, hi⟩).spec k kl
  unfold node
  have a : Fin.cast (X.size_eq f hi) ⟨_, h⟩ = ⟨(X.O ⟨i, hi⟩).up (k+1), ((X.O ⟨i, hi⟩).lt k).trans kl⟩ :=
    Fin.ext (pe.trans (congrArg (X.O ⟨i, hi⟩).up hk))
  have b : Fin.cast (X.size_eq f hi) j = ⟨k+1, kl⟩ := Fin.ext (by simp [hk])
  rw [a, b]; exact s

theorem partner_adj (i : ℕ) (hi : i < X.len) (q : Fin (X.Cs f i).size × Fin 4) (l : ℤ)
    (h : itemR X.D.F.M (X.Cw f) D.o i q = some (true, l)) (Gf : X.GoodS ω f) :
    G.Adj (X.node f i hi q.1) (X.partner i hi q)
      ∧ l = |X.f0 D (X.node f i hi q.1) - X.f0 D (X.partner i hi q)| := by
  obtain ⟨j, c'⟩ := q
  unfold itemR Env.val at h
  have touch : ∀ (k : ℕ) (g : ℤ), ((X.Cs f i).tch j.1)[k]? = some g →
      G.Adj (X.node f i hi j) ((X.D.cut.nb (X.node f i hi j)).toList[k]?.getD (X.node f i hi j))
        ∧ g = X.f0 D ((X.D.cut.nb (X.node f i hi j)).toList[k]?.getD (X.node f i hi j)) := by
    intro k g e
    rw [X.tch_eq i hi j, List.getElem?_map] at e
    obtain ⟨w, hw, rfl⟩ := Option.map_eq_some_iff.1 e
    rw [hw, Option.getD_some]
    have m : w ∈ X.D.cut.nb (X.node f i hi j) := mem_toList.1 (List.mem_of_getElem? hw)
    obtain ⟨mS, a⟩ := mem_filter.1 m
    exact ⟨a, (X.f0_S D (mem_union_right _ mS)).symm⟩
  rw [X.f0_piece D i hi j]
  match c', h with
  | 0, h => simp at h
  | 1, h =>
    dsimp only at h
    split at h
    · exact absurd h (by simp)
    next jn =>
    have j0 : 0 < j.1 := Nat.pos_of_ne_zero jn
    obtain ⟨hp, pn⟩ := X.par_node (f := f) i hi j j0
    have e : X.partner i hi (j, 1) = X.node f i hi ⟨_, hp⟩ := dif_pos hp
    rw [e]
    have nr : X.node f i hi j ≠ X.D.R.root := by
      intro c
      have m : X.node f i hi j ∈ X.PN := (X.mem_PN).2 ⟨i, hi, j, rfl⟩
      exact X.PN_S' m (c ▸ mem_union_left _ (mem_union_left _ X.D.cut.rA))
    refine ⟨(X.D.cut.adj _ _).2 (Or.inl ⟨nr, pn.symm⟩), ?_⟩
    rw [X.f0_piece D i hi ⟨_, hp⟩]
    have l' := (Prod.mk.inj (Option.some.inj h)).2
    rw [← l']
    obtain ⟨jv, jl⟩ := j
    cases jv with
    | zero => exact absurd j0 (lt_irrefl _)
    | succ k => rfl
  | 2, h =>
    obtain ⟨g, hg, e⟩ := Option.map_eq_some_iff.1 h
    obtain ⟨a, b'⟩ := touch 0 g hg
    refine ⟨a, ?_⟩
    have l' := (Prod.mk.inj e).2
    rw [← l', b']
    rfl
  | 3, h =>
    obtain ⟨g, hg, e⟩ := Option.map_eq_some_iff.1 h
    obtain ⟨a, b'⟩ := touch 1 g hg
    refine ⟨a, ?_⟩
    have l' := (Prod.mk.inj e).2
    rw [← l', b']
    rfl

/-- a node of a piece next to a node of `S` -/
theorem item_of_S (i : ℕ) (hi : i < X.len) (j : Fin (X.Cs f i).size) (w : V) (wS : w ∈ X.Sc)
    (a : G.Adj (X.node f i hi j) w) (Gf : X.GoodS ω f) :
    ∃ q l, itemR X.D.F.M (X.Cw f) D.o i q = some (true, l) ∧ q.1 = j ∧ X.partner i hi q = w := by
  have m : w ∈ X.D.cut.nb (X.node f i hi j) := mem_filter.2 ⟨wS, a⟩
  obtain ⟨k, hk, e⟩ := List.mem_iff_getElem.1 (mem_toList.2 m)
  have inj : Set.InjOn f X.Sc := Gf.proper.inj.mono fun x hx => mem_union_right _ hx
  have sh : Shape2 (X.Gn f) (X.Cs f i) (X.rr i) :=
    X.shape f _ inj i fun _ s hs _ => mem_image_of_mem _ hs
  have len2 := (opts_len _ (sh.tch j.1)).1
  rw [X.tch_eq i hi j, List.length_map] at len2
  have ge : (X.D.cut.nb (X.node f i hi j)).toList[k]? = some w := by
    rw [List.getElem?_eq_getElem hk, e]
  have it : ((X.Cs f i).tch j.1)[k]? = some (f w) := by
    rw [X.tch_eq i hi j, List.getElem?_map, ge]; rfl
  have k2 : k = 0 ∨ k = 1 := by omega
  rcases k2 with rfl | rfl
  · refine ⟨(j, 2), |(D.o i j).1 - f w|, ?_, rfl, ?_⟩
    · show ((X.Cs f i).tch j.1)[0]?.map _ = _
      rw [it]; rfl
    · show _[0]?.getD _ = w
      rw [ge]; rfl
  · refine ⟨(j, 3), |(D.o i j).1 - f w|, ?_, rfl, ?_⟩
    · show ((X.Cs f i).tch j.1)[1]?.map _ = _
      rw [it]; rfl
    · show _[1]?.getD _ = w
      rw [ge]; rfl

/-- a node of a piece next to its parent in the piece -/
theorem item_of_par (i : ℕ) (hi : i < X.len) (j : Fin (X.Cs f i).size)
    (w : V) (wn : w ∉ X.D.cut.S') (e : X.D.R.par (X.node f i hi j) = w) :
    ∃ q l, itemR X.D.F.M (X.Cw f) D.o i q = some (true, l) ∧ q.1 = j ∧ X.partner i hi q = w := by
  have j0 : 0 < j.1 := by
    refine Nat.pos_of_ne_zero fun c => wn ?_
    have t : X.node f i hi j = X.top ⟨i, hi⟩ := by
      exact (congrArg (X.O ⟨i, hi⟩).node (Fin.ext (by simpa using c))).trans (X.O ⟨i, hi⟩).top
    have := (mem_filter.1 (X.top_mem ⟨i, hi⟩)).2.2
    have h2 : X.D.R.par (X.node f i hi j) ∈ X.D.cut.S' := (congrArg X.D.R.par t).symm ▸ this
    rwa [e] at h2
  obtain ⟨hp, pn⟩ := X.par_node (f := f) i hi j j0
  have it : ∃ l, itemR X.D.F.M (X.Cw f) D.o i (j, 1) = some (true, l) := by
    unfold itemR Env.val
    have jn : j.1 ≠ 0 := by omega
    simp [jn]
  obtain ⟨l, it⟩ := it
  refine ⟨(j, 1), l, it, rfl, ?_⟩
  have pe : X.partner i hi (j, 1) = X.node f i hi ⟨_, hp⟩ := dif_pos hp
  rw [pe, pn, e]

end Ctx

end TwoStars
