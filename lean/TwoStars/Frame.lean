import TwoStars.PlaceS

/-!
# §3: the special nodes and the fixed elements
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- a leaf hanging at `u` -/
def LeafAt (u w : V) : Prop := G.Adj u w ∧ G.degree w = 1

/-- the special nodes of §3.  `E` are those that are not leaves of `u` or `v`; `O` the further fold pair taken out,
`Dx` what of it is left as a length. -/
structure Frame (u v : V) where
  M : ℤ
  Sp : Finset V
  E : Finset V
  g : V → ℤ
  O : Finset ℤ
  Dx : Finset ℤ
  even : 2 ∣ M
  lo : (Fintype.card V : ℤ) ≤ M + 4
  hi : M + 1 ≤ Fintype.card V
  uE : u ∈ E
  vE : v ∈ E
  ES : E ⊆ Sp
  cE : E.card ≤ 4
  cS : Sp.card ≤ 8
  gu : g u = 0
  gv : g v = M
  proper : Proper G Sp g
  O2 : O = ∅ ∨ O = {2, M - 2}
  DO : Dx = ∅ ∨ Dx = {2} ∧ O = {2, M - 2}
  nums : Sp.image g = {0, M, M / 2} ∪ Ico (M+1) (Fintype.card V : ℤ) ∪ O
  lens : (inside G Sp).image (elen g) = Ico M (Fintype.card V : ℤ) ∪ {M / 2} ∪ (O \ Dx)
  leaf : ∀ w ∈ Sp, w ∉ E → LeafAt G u w ∨ LeafAt G v w
  evenE : ∀ w ∈ E, 2 ∣ g w
  Eleaf : ∀ w ∈ E, ¬ LeafAt G u w ∧ ¬ LeafAt G v w
  Evals : ∀ w ∈ E, g w ∈ ({0, M, M+2, 2} : Finset ℤ)

variable {G}

/-- numbers given to a short list of nodes -/
def assign : List (V × ℤ) → V → ℤ
  | [], _ => 0
  | (a, y) :: l, w => if w = a then y else assign l w

theorem assign_image (l : List (V × ℤ)) (nd : (l.map Prod.fst).Nodup) :
    (l.map Prod.fst).toFinset.image (assign l) = (l.map Prod.snd).toFinset := by
  have key : (l.map Prod.fst).map (assign l) = l.map Prod.snd := by
    induction l with
    | nil => rfl
    | cons p l ih =>
      obtain ⟨a, y⟩ := p
      rw [List.map_cons, List.nodup_cons] at nd
      rw [List.map_cons, List.map_cons, List.map_cons]
      refine congrArg₂ _ (by simp [assign]) ?_
      rw [← ih nd.2]
      refine List.map_congr_left fun w hw => ?_
      have : w ≠ a := fun c => nd.1 (c ▸ hw)
      simp [assign, this]
  ext z
  rw [mem_image, List.mem_toFinset, ← key, List.mem_map]
  simp only [List.mem_toFinset]

theorem leafAt_only {u w : V} (h : LeafAt G u w) (t : V) (a : G.Adj w t) : t = u := by
  have : (G.neighborFinset w).card = 1 := by rw [card_neighborFinset_eq_degree]; exact h.2
  obtain ⟨z, hz⟩ := card_eq_one.1 this
  have h1 : u ∈ G.neighborFinset w := (mem_neighborFinset ..).2 h.1.symm
  have h2 : t ∈ G.neighborFinset w := (mem_neighborFinset ..).2 a
  rw [hz, mem_singleton] at h1 h2
  rw [h1, h2]

/-- proper labellings from the list of edges -/
theorem proper_of {W : Finset V} {f : V → ℤ} (es : List (V × V)) (inj : (W.image f).card = W.card)
    (cover : ∀ a ∈ W, ∀ b ∈ W, G.Adj a b → (a, b) ∈ es ∨ (b, a) ∈ es)
    (dist : (es.map fun p => |f p.1 - f p.2|).Nodup) : Proper G W f := by
  refine ⟨card_image_iff.1 inj, fun d hd d' hd' e => ?_⟩
  have rep : ∀ d ∈ inside G W, ∃ p ∈ es, d = s(p.1, p.2) := by
    intro d hd
    induction d using Sym2.ind with
    | _ a b =>
      obtain ⟨de, h⟩ := mem_filter.1 hd
      rcases cover a (h a (Sym2.mem_mk_left _ _)) b (h b (Sym2.mem_mk_right _ _)) (mem_edgeFinset.1 de) with c | c
      · exact ⟨_, c, rfl⟩
      · exact ⟨_, c, Sym2.eq_swap⟩
  obtain ⟨p, pm, rfl⟩ := rep d hd
  obtain ⟨p', pm', rfl⟩ := rep d' hd'
  rw [elen_mk, elen_mk] at e
  rw [List.inj_on_of_nodup_map dist pm pm' e]

/-- the edges inside `W`, when they are exactly those listed -/
theorem inside_image {W : Finset V} {f : V → ℤ} (es : List (V × V))
    (mem : ∀ p ∈ es, p.1 ∈ W ∧ p.2 ∈ W ∧ G.Adj p.1 p.2)
    (cover : ∀ a ∈ W, ∀ b ∈ W, G.Adj a b → (a, b) ∈ es ∨ (b, a) ∈ es) :
    (inside G W).image (elen f) = (es.map fun p => |f p.1 - f p.2|).toFinset := by
  ext z
  rw [mem_image, List.mem_toFinset, List.mem_map]
  constructor
  · rintro ⟨d, hd, rfl⟩
    induction d using Sym2.ind with
    | _ a b =>
      obtain ⟨de, h⟩ := mem_filter.1 hd
      rcases cover a (h a (Sym2.mem_mk_left _ _)) b (h b (Sym2.mem_mk_right _ _)) (mem_edgeFinset.1 de) with c | c
      · exact ⟨_, c, rfl⟩
      · exact ⟨_, c, by rw [elen_mk]; exact abs_sub_comm _ _⟩
  · rintro ⟨p, pm, rfl⟩
    obtain ⟨a, b, ab⟩ := mem p pm
    refine ⟨s(p.1, p.2), mem_filter.2 ⟨mem_edgeFinset.2 ab, fun x hx => ?_⟩, rfl⟩
    rcases Sym2.mem_iff.1 hx with rfl | rfl
    exacts [a, b]

/-- **`u` and `v` neighbours** -/
theorem frame_adj (u v : V) (uv : G.Adj u v) (du : G.degree u ≠ 1) (dv : G.degree v ≠ 1)
    (n20 : 20 ≤ Fintype.card V) (a b : V) (la : LeafAt G u a) (lb : LeafAt G u b) (ab : a ≠ b) :
    Nonempty (Frame G u v) := by
  set n : ℤ := (Fintype.card V : ℤ) with hn
  have n20' : (20:ℤ) ≤ n := by rw [hn]; exact_mod_cast n20
  have uv' : u ≠ v := uv.ne
  have au : a ≠ u := la.1.ne'
  have bu : b ≠ u := lb.1.ne'
  have av : a ≠ v := fun c => dv (c ▸ la.2)
  have bv : b ≠ v := fun c => dv (c ▸ lb.2)
  have onlyA := leafAt_only la
  have onlyB := leafAt_only lb
  by_cases par : 2 ∣ n - 1
  · set M := n - 1 with hM
    set l : List (V × ℤ) := [(u, 0), (v, M), (b, M/2)] with hl
    have nd : (l.map Prod.fst).Nodup := by simp [hl, uv', bu.symm, bv.symm]
    set W : Finset V := {u, v, b} with hW
    set f := assign l with hf
    have fu : f u = 0 := by simp [hf, hl, assign]
    have fv : f v = M := by simp [hf, hl, assign, uv'.symm]
    have fb : f b = M/2 := by simp [hf, hl, assign, bu, bv]
    have img : W.image f = {0, M, M/2} := by
      rw [hW, image_insert, image_insert, image_singleton, fu, fv, fb]
    have cW : W.card = 3 := by rw [hW]; simp [uv', bu.symm, bv.symm]
    have cover : ∀ p ∈ W, ∀ q ∈ W, G.Adj p q → (p, q) ∈ [(u, v), (u, b)] ∨ (q, p) ∈ [(u, v), (u, b)] := by
      intro p hp q hq pq
      simp only [hW, mem_insert, mem_singleton] at hp hq
      rcases hp with rfl | rfl | rfl
      · rcases hq with rfl | rfl | rfl
        · exact absurd pq (G.loopless.irrefl _)
        · simp
        · simp
      · rcases hq with rfl | rfl | rfl
        · simp
        · exact absurd pq (G.loopless.irrefl _)
        · exact absurd (onlyB _ pq.symm) uv'.symm
      · rcases hq with rfl | rfl | rfl
        · simp
        · exact absurd (onlyB _ pq) uv'.symm
        · exact absurd pq (G.loopless.irrefl _)
    have mem : ∀ p ∈ [(u, v), (u, b)], p.1 ∈ W ∧ p.2 ∈ W ∧ G.Adj p.1 p.2 := by
      intro p hp
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
      rcases hp with rfl | rfl
      · exact ⟨by simp [hW], by simp [hW], uv⟩
      · exact ⟨by simp [hW], by simp [hW], lb.1⟩
    have ls : ([(u, v), (u, b)].map fun p => |f p.1 - f p.2|) = [M, M/2] := by
      simp only [List.map_cons, List.map_nil, fu, fv, fb, zero_sub, abs_neg]
      rw [abs_of_nonneg (show 0 ≤ M by omega), abs_of_nonneg (show 0 ≤ M/2 by omega)]
    have inj : (W.image f).card = W.card := by
      rw [img, cW, card_insert_of_notMem, card_insert_of_notMem, card_singleton]
      · rw [mem_singleton]; omega
      · rw [mem_insert, mem_singleton]; omega
    refine ⟨{ M := M, Sp := W, E := {u, v}, g := f, O := ∅, Dx := ∅, even := par, lo := by omega, hi := by omega
              uE := by simp, vE := by simp, ES := by rw [hW]; intro z hz; simp at hz ⊢; tauto
              cE := card_le_two.trans (by norm_num), cS := by omega, gu := fu, gv := fv
              proper := proper_of _ inj cover (by rw [ls]; simp; omega)
              O2 := Or.inl rfl, DO := Or.inl rfl, nums := ?_, lens := ?_, leaf := ?_, evenE := ?_, Eleaf := ?_, Evals := ?_ }⟩
    · rw [img, ← hn, show Ico (M+1) n = ∅ by rw [Ico_eq_empty]; omega, union_empty, union_empty]
    · rw [inside_image _ mem cover, ls, ← hn, show Ico M n = {M} by
        ext z; rw [mem_Ico, mem_singleton]; omega]
      simp
    · intro w hw hE
      simp only [hW, mem_insert, mem_singleton] at hw
      rcases hw with rfl | rfl | rfl
      · exact absurd (mem_insert_self _ _) hE
      · exact absurd (mem_insert_of_mem (mem_singleton_self _)) hE
      · exact Or.inl lb
    · intro w hw
      rcases mem_insert.1 hw with rfl | hw
      · rw [fu]; exact dvd_zero _
      · rw [mem_singleton.1 hw, fv]; exact par
    · intro w hw
      rcases mem_insert.1 hw with rfl | hw
      · exact ⟨fun h => G.loopless.irrefl _ h.1, fun h => du h.2⟩
      · rw [mem_singleton.1 hw]
        exact ⟨fun h => dv h.2, fun h => G.loopless.irrefl _ h.1⟩
    · intro w hw
      rcases mem_insert.1 hw with rfl | hw
      · rw [fu]; simp
      · rw [mem_singleton.1 hw, fv]; simp
  · set M := n - 2 with hM
    have par' : 2 ∣ M := by omega
    set l : List (V × ℤ) := [(u, 0), (v, M), (b, M/2), (a, M+1)] with hl
    have nd : (l.map Prod.fst).Nodup := by simp [hl, uv', bu.symm, bv.symm, au.symm, av.symm, ab.symm]
    set W : Finset V := {u, v, b, a} with hW
    set f := assign l with hf
    have fu : f u = 0 := by simp [hf, hl, assign]
    have fv : f v = M := by simp [hf, hl, assign, uv'.symm]
    have fb : f b = M/2 := by simp [hf, hl, assign, bu, bv]
    have fa : f a = M+1 := by simp [hf, hl, assign, au, av, ab]
    have img : W.image f = {0, M, M/2, M+1} := by
      rw [hW, image_insert, image_insert, image_insert, image_singleton, fu, fv, fb, fa]
    have cW : W.card = 4 := by rw [hW]; simp [uv', bu.symm, bv.symm, au.symm, av.symm, ab.symm]
    have cover : ∀ p ∈ W, ∀ q ∈ W, G.Adj p q → (p, q) ∈ [(u, v), (u, b), (u, a)]
        ∨ (q, p) ∈ [(u, v), (u, b), (u, a)] := by
      intro p hp q hq pq
      simp only [hW, mem_insert, mem_singleton] at hp hq
      rcases hp with rfl | rfl | rfl | rfl
      · rcases hq with rfl | rfl | rfl | rfl
        · exact absurd pq (G.loopless.irrefl _)
        all_goals simp
      · rcases hq with rfl | rfl | rfl | rfl
        · simp
        · exact absurd pq (G.loopless.irrefl _)
        · exact absurd (onlyB _ pq.symm) uv'.symm
        · exact absurd (onlyA _ pq.symm) uv'.symm
      · rcases hq with rfl | rfl | rfl | rfl
        · simp
        · exact absurd (onlyB _ pq) uv'.symm
        · exact absurd pq (G.loopless.irrefl _)
        · exact absurd (onlyB _ pq) au
      · rcases hq with rfl | rfl | rfl | rfl
        · simp
        · exact absurd (onlyA _ pq) uv'.symm
        · exact absurd (onlyA _ pq) bu
        · exact absurd pq (G.loopless.irrefl _)
    have mem : ∀ p ∈ [(u, v), (u, b), (u, a)], p.1 ∈ W ∧ p.2 ∈ W ∧ G.Adj p.1 p.2 := by
      intro p hp
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
      rcases hp with rfl | rfl | rfl
      · exact ⟨by simp [hW], by simp [hW], uv⟩
      · exact ⟨by simp [hW], by simp [hW], lb.1⟩
      · exact ⟨by simp [hW], by simp [hW], la.1⟩
    have ls : ([(u, v), (u, b), (u, a)].map fun p => |f p.1 - f p.2|) = [M, M/2, M+1] := by
      simp only [List.map_cons, List.map_nil, fu, fv, fb, fa, zero_sub, abs_neg]
      rw [abs_of_nonneg (show 0 ≤ M by omega), abs_of_nonneg (show 0 ≤ M/2 by omega),
        abs_of_nonneg (show 0 ≤ M+1 by omega)]
    have inj : (W.image f).card = W.card := by
      rw [img, cW, card_insert_of_notMem, card_insert_of_notMem, card_insert_of_notMem, card_singleton]
      all_goals simp only [mem_insert, mem_singleton]; omega
    refine ⟨{ M := M, Sp := W, E := {u, v}, g := f, O := ∅, Dx := ∅, even := par', lo := by omega, hi := by omega
              uE := by simp, vE := by simp, ES := by rw [hW]; intro z hz; simp at hz ⊢; tauto
              cE := card_le_two.trans (by norm_num), cS := by omega, gu := fu, gv := fv
              proper := proper_of _ inj cover (by rw [ls]; simp; omega)
              O2 := Or.inl rfl, DO := Or.inl rfl, nums := ?_, lens := ?_, leaf := ?_, evenE := ?_, Eleaf := ?_, Evals := ?_ }⟩
    · rw [img, ← hn, show Ico (M+1) n = {M+1} by ext z; rw [mem_Ico, mem_singleton]; omega, union_empty]
      ext z; simp
    · rw [inside_image _ mem cover, ls, ← hn, show Ico M n = {M, M+1} by
        ext z; rw [mem_Ico, mem_insert, mem_singleton]; omega]
      ext z; simp; tauto
    · intro w hw hE
      simp only [hW, mem_insert, mem_singleton] at hw
      rcases hw with rfl | rfl | rfl | rfl
      · exact absurd (mem_insert_self _ _) hE
      · exact absurd (mem_insert_of_mem (mem_singleton_self _)) hE
      · exact Or.inl lb
      · exact Or.inl la
    · intro w hw
      rcases mem_insert.1 hw with rfl | hw
      · rw [fu]; exact dvd_zero _
      · rw [mem_singleton.1 hw, fv]; exact par'
    · intro w hw
      rcases mem_insert.1 hw with rfl | hw
      · exact ⟨fun h => G.loopless.irrefl _ h.1, fun h => du h.2⟩
      · rw [mem_singleton.1 hw]
        exact ⟨fun h => dv h.2, fun h => G.loopless.irrefl _ h.1⟩
    · intro w hw
      rcases mem_insert.1 hw with rfl | hw
      · rw [fu]; simp
      · rw [mem_singleton.1 hw, fv]; simp

end TwoStars
