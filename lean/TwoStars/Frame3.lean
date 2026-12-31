import TwoStars.Frame2

/-!
# §3: the special nodes exist
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

/-- the frame, given a non-leaf neighbour `x` of `u` with a further neighbour `x'` -/
theorem frame_far (hT : G.IsTree) (u v x x' : V) (uv : ¬ G.Adj u v) (uv' : u ≠ v) (ux : G.Adj u x)
    (xx : G.Adj x x') (x'u : x' ≠ u) (x'v : x' ≠ v) (du : G.degree u ≠ 1) (dv : G.degree v ≠ 1)
    (dx : G.degree x ≠ 1) (n24 : 24 ≤ Fintype.card V)
    (a b c d e : V) (la : LeafAt G u a) (lb : LeafAt G u b) (lc : LeafAt G u c) (ld : LeafAt G u d)
    (le : LeafAt G v e) (ls : [a, b, c, d].Nodup) (ax : a ≠ x' ∧ b ≠ x' ∧ c ≠ x' ∧ d ≠ x' ∧ e ≠ x') :
    Nonempty (Frame G u v) := by
  set n : ℤ := (Fintype.card V : ℤ) with hn
  have n24' : (24:ℤ) ≤ n := by rw [hn]; exact_mod_cast n24
  have xv : x ≠ v := fun h => uv (h ▸ ux)
  -- leaves are none of the inner nodes
  have lne : ∀ {h w : V}, LeafAt G h w → w ≠ u ∧ w ≠ v ∧ w ≠ x := by
    intro h w l
    exact ⟨fun q => du (q ▸ l.2), fun q => dv (q ▸ l.2), fun q => dx (q ▸ l.2)⟩
  have hub : ∀ w, LeafAt G u w → w ≠ e := by
    intro w l q
    exact uv' (leafAt_only le u (q ▸ l.1.symm))
  have xu : x ≠ u := ux.ne'
  have x'x : x' ≠ x := xx.ne'
  simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true,
    List.nodup_nil, and_true] at ls
  -- which leaf takes `M-2`, and which edge to `v` there is
  obtain ⟨z, h, ex, Dx, lz, hh, zne, hex, ex1, ex2, DxO, kind⟩ :
      ∃ (z h : V) (ex : List (V × V)) (Dx : Finset ℤ), LeafAt G h z ∧ (h = u ∨ h = v) ∧ (z = c ∨ z = e) ∧
        (∀ p ∈ ex, p.2 = v ∧ (p.1 = x ∨ p.1 = x') ∧ G.Adj p.1 p.2) ∧
        (G.Adj x v → (x, v) ∈ ex) ∧ (G.Adj x' v → (x', v) ∈ ex) ∧ (Dx = ∅ ∨ Dx = {2}) ∧
        ((ex = [(x', v)] ∧ z = e ∧ h = v ∧ Dx = ∅) ∨ (ex = [(x, v)] ∧ z = c ∧ h = u ∧ Dx = ∅)
          ∨ (ex = [] ∧ z = c ∧ h = u ∧ Dx = {2})) := by
    by_cases q : G.Adj x' v
    · have nxv : ¬ G.Adj x v := fun c => no_triangle hT xx q c
      refine ⟨e, v, [(x', v)], ∅, le, Or.inr rfl, Or.inr rfl, ?_, fun c => absurd c nxv, fun _ => by simp,
        Or.inl rfl, Or.inl ⟨rfl, rfl, rfl, rfl⟩⟩
      intro p hp
      rw [List.mem_singleton.1 hp]
      exact ⟨rfl, Or.inr rfl, q⟩
    by_cases r : G.Adj x v
    · refine ⟨c, u, [(x, v)], ∅, lc, Or.inl rfl, Or.inl rfl, ?_, fun _ => by simp, fun c => absurd c q,
        Or.inl rfl, Or.inr (Or.inl ⟨rfl, rfl, rfl, rfl⟩)⟩
      intro p hp
      rw [List.mem_singleton.1 hp]
      exact ⟨rfl, Or.inl rfl, r⟩
    · exact ⟨c, u, [], {2}, lc, Or.inl rfl, Or.inl rfl, by simp, fun c => absurd c r, fun c => absurd c q,
        Or.inr rfl, Or.inr (Or.inr ⟨rfl, rfl, rfl, rfl⟩)⟩
  -- the parity of `n`
  obtain ⟨M, dl, par, hdl, n4, M20, dld⟩ : ∃ (M : ℤ) (dl : List V), 2 ∣ M ∧ (∀ w ∈ dl, LeafAt G u w) ∧
      (n = M + 3 ∧ dl = [] ∨ n = M + 4 ∧ ∃ w, dl = [w]) ∧ 20 ≤ M ∧ (dl = [] ∨ dl = [d]) := by
    by_cases q : 2 ∣ n - 3
    · exact ⟨n-3, [], q, by simp, Or.inl ⟨by ring, rfl⟩, by omega, Or.inl rfl⟩
    · refine ⟨n-4, [d], by omega, fun w hw => ?_, Or.inr ⟨by ring, d, rfl⟩, by omega, Or.inr rfl⟩
      rw [List.mem_singleton.1 hw]; exact ld
  have nd : ([u, v, x, x', a, b, z] ++ dl).Nodup := by
    have A := lne la
    have B := lne lb
    have C := lne lc
    have D := lne ld
    have E := lne le
    have ae := hub a la
    have be := hub b lb
    have de := hub d ld
    have zz : z ≠ u ∧ z ≠ v ∧ z ≠ x ∧ z ≠ x' ∧ z ≠ a ∧ z ≠ b ∧ z ≠ d := by
      rcases zne with q | q <;> rw [q]
      · exact ⟨C.1, C.2.1, C.2.2, ax.2.2.1, Ne.symm ls.1.2.1, Ne.symm ls.2.1.1, ls.2.2⟩
      · exact ⟨E.1, E.2.1, E.2.2, ax.2.2.2.2, ae.symm, be.symm, de.symm⟩
    rcases dld with q | q <;> rw [q]
    · simp only [List.append_nil, List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or,
        not_false_eq_true, List.nodup_nil, and_true]
      exact ⟨⟨uv', xu.symm, x'u.symm, A.1.symm, B.1.symm, zz.1.symm⟩,
        ⟨xv.symm, x'v.symm, A.2.1.symm, B.2.1.symm, zz.2.1.symm⟩,
        ⟨x'x.symm, A.2.2.symm, B.2.2.symm, zz.2.2.1.symm⟩,
        ⟨ax.1.symm, ax.2.1.symm, zz.2.2.2.1.symm⟩,
        ⟨ls.1.1, zz.2.2.2.2.1.symm⟩, zz.2.2.2.2.2.1.symm⟩
    · simp only [List.cons_append, List.nil_append, List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false,
        not_or, not_false_eq_true, List.nodup_nil, and_true]
      exact ⟨⟨uv', xu.symm, x'u.symm, A.1.symm, B.1.symm, zz.1.symm, D.1.symm⟩,
        ⟨xv.symm, x'v.symm, A.2.1.symm, B.2.1.symm, zz.2.1.symm, D.2.1.symm⟩,
        ⟨x'x.symm, A.2.2.symm, B.2.2.symm, zz.2.2.1.symm, D.2.2.symm⟩,
        ⟨ax.1.symm, ax.2.1.symm, zz.2.2.2.1.symm, ax.2.2.2.1.symm⟩,
        ⟨ls.1.1, zz.2.2.2.2.1.symm, ls.1.2.2⟩, ⟨zz.2.2.2.2.2.1.symm, ls.2.1.2⟩, zz.2.2.2.2.2.2⟩
  refine frame_far_core hT u v x x' a b z h M uv ux xx du dv dx (fun _ => trivial) la lb lz hh dl hdl ex hex
    ex1 ex2 nd M20 par n4 Dx DxO ?_
  -- the lengths
  have H : ∀ (w : V) (l : List (V × ℤ)) (y : ℤ) (a' : V), w ≠ a' → assign ((a', y) :: l) w = assign l w :=
    fun w l y a' q => by simp [assign, q]
  have nd' := nd
  have vals : ∀ (l : List (V × ℤ)), (l.map Prod.fst).Nodup → ∀ p ∈ l, assign l p.1 = p.2 := by
    intro l
    induction l with
    | nil => simp
    | cons q l ih =>
      intro n p hp
      rw [List.map_cons, List.nodup_cons] at n
      rcases List.mem_cons.1 hp with e | hp'
      · rw [e]; simp [assign]
      · have : p.1 ≠ q.1 := fun c => n.1 (c ▸ List.mem_map_of_mem hp')
        obtain ⟨qa, qy⟩ := q
        rw [H p.1 l qy qa this]
        exact ih n.2 p hp'
  set l : List (V × ℤ) := [(u, 0), (v, M), (x, M+2), (x', 2), (a, M/2), (b, M+1), (z, M-2)]
    ++ dl.map (fun w => (w, M+3)) with hl
  have fstl : l.map Prod.fst = [u, v, x, x', a, b, z] ++ dl := by
    simp [hl, List.map_map, Function.comp_def]
  have val := vals l (fstl ▸ nd)
  have fu : assign l u = 0 := val (u, 0) (by simp [hl])
  have fv : assign l v = M := val (v, M) (by simp [hl])
  have fx : assign l x = M+2 := val (x, M+2) (by simp [hl])
  have fx' : assign l x' = 2 := val (x', 2) (by simp [hl])
  have fa : assign l a = M/2 := val (a, M/2) (by simp [hl])
  have fb : assign l b = M+1 := val (b, M+1) (by simp [hl])
  have fz : assign l z = M-2 := val (z, M-2) (by simp [hl])
  have fd : ∀ w ∈ dl, assign l w = M+3 := fun w hw =>
    val (w, M+3) (by rw [hl]; exact List.mem_append_right _ (List.mem_map_of_mem hw))
  -- the list of lengths
  have dlen : (dl.map (fun w => (u, w))).map (fun p => |assign l p.1 - assign l p.2|) = dl.map (fun _ => M+3) := by
    rw [List.map_map]
    refine List.map_congr_left fun w hw => ?_
    simp only [Function.comp, fu, fd w hw, zero_sub, abs_neg]
    exact abs_of_nonneg (by omega)
  have zlen : |assign l h - assign l z| = if h = u then M-2 else 2 := by
    rcases hh with q | q <;> rw [q, fz]
    · rw [if_pos rfl, fu, zero_sub, abs_neg]; exact abs_of_nonneg (by omega)
    · rw [if_neg uv'.symm, fv]; rw [abs_of_nonneg (by omega)]; ring
  have base : ([(u, x), (x, x'), (u, a), (u, b), (h, z)].map fun p => |assign l p.1 - assign l p.2|)
      = [M+2, M, M/2, M+1, if h = u then M-2 else 2] := by
    simp only [List.map_cons, List.map_nil, zlen]
    rw [fu, fx, fx', fa, fb]
    simp only [zero_sub, abs_neg]
    rw [abs_of_nonneg (show 0 ≤ M+2 by omega), show M + 2 - 2 = M by ring, abs_of_nonneg (show 0 ≤ M by omega),
      abs_of_nonneg (show 0 ≤ M/2 by omega), abs_of_nonneg (show 0 ≤ M+1 by omega)]
  have exlen : (ex.map fun p => |assign l p.1 - assign l p.2|)
      = if ex = [(x', v)] then [M-2] else if ex = [(x, v)] then [2] else [] := by
    have e1 : |assign l x' - assign l v| = M - 2 := by
      rw [fx', fv, abs_sub_comm]; exact abs_of_nonneg (by omega)
    have e2 : |assign l x - assign l v| = 2 := by
      rw [fx, fv, abs_of_nonneg (by omega)]; ring
    rcases kind with ⟨q, _⟩ | ⟨q, _⟩ | ⟨q, _⟩ <;> rw [q]
    · rw [if_pos rfl, List.map_cons, List.map_nil, e1]
    · have : [(x, v)] ≠ [(x', v)] := by simp [x'x.symm]
      rw [if_neg this, if_pos rfl, List.map_cons, List.map_nil, e2]
    · simp
  rw [show (Fintype.card V : ℤ) = n from hn.symm]
  have all : (([(u, x), (x, x'), (u, a), (u, b), (h, z)] ++ dl.map (fun d => (u, d)) ++ ex).map
      fun p => |assign l p.1 - assign l p.2|)
      = [M+2, M, M/2, M+1, if h = u then M-2 else 2] ++ dl.map (fun _ => M+3)
        ++ (if ex = [(x', v)] then [M-2] else if ex = [(x, v)] then [2] else []) := by
    rw [List.map_append, List.map_append, base, dlen, exlen]
  rw [all]
  have xx2 : [(x, v)] ≠ [(x', v)] := by simp [x'x.symm]
  have M2 : M / 2 ≠ M ∧ M/2 ≠ 2 ∧ M/2 ≠ M - 2 ∧ M / 2 ≠ M+1 ∧ M/2 ≠ M+2 ∧ M/2 ≠ M+3 := by omega
  have tail : ∃ ys : List ℤ, [if h = u then M-2 else 2] ++
      (if ex = [(x', v)] then [M-2] else if ex = [(x, v)] then [2] else []) = ys ∧ ys.Nodup ∧
        ys.toFinset = ({2, M-2} : Finset ℤ) \ Dx ∧ (∀ y ∈ ys, y = 2 ∨ y = M-2) := by
    rcases kind with ⟨q, _, hv, D⟩ | ⟨q, _, hu, D⟩ | ⟨q, _, hu, D⟩
    · refine ⟨[2, M-2], by rw [q, hv, if_neg uv'.symm, if_pos rfl]; rfl, by simp; omega, by rw [D]; simp, by simp⟩
    · refine ⟨[M-2, 2], by rw [q, hu, if_pos rfl, if_neg xx2, if_pos rfl]; rfl, by simp; omega, ?_, by simp⟩
      rw [D]; ext t; simp; omega
    · refine ⟨[M-2], by rw [q, hu, if_pos rfl]; simp, by simp, ?_, by simp⟩
      rw [D]; ext t
      simp only [List.toFinset_cons, List.toFinset_nil, insert_empty_eq, mem_singleton, mem_sdiff, mem_insert]
      omega
  obtain ⟨ys, ey, ynd, yset, yv⟩ := tail
  set zl : ℤ := if h = u then M-2 else 2 with hzl
  set xl : List ℤ := if ex = [(x', v)] then [M-2] else if ex = [(x, v)] then [2] else [] with hxl
  have perm : ([M+2, M, M/2, M+1, zl] ++ dl.map (fun _ => M+3) ++ xl).Perm
      (([M+2, M, M/2, M+1] ++ dl.map (fun _ => M+3)) ++ ys) := by
    rw [← ey]
    have : [M+2, M, M/2, M+1, zl] = [M+2, M, M/2, M+1] ++ [zl] := rfl
    rw [this, List.append_assoc, List.append_assoc, List.append_assoc]
    refine List.Perm.append_left _ ?_
    rw [← List.append_assoc, ← List.append_assoc]
    exact List.Perm.append_right _ List.perm_append_comm
  refine ⟨perm.nodup_iff.2 ?_, ?_⟩
  · rw [List.nodup_append]
    refine ⟨?_, ynd, fun s hs t ht => ?_⟩
    · rcases n4 with ⟨_, q⟩ | ⟨_, w, q⟩ <;> rw [q] <;> simp <;> omega
    · rcases yv t ht with c' | c' <;>
      · rcases n4 with ⟨_, q⟩ | ⟨_, w, q⟩ <;> rw [q] at hs <;> simp at hs <;> omega
  · rw [List.toFinset_eq_of_perm _ _ perm, List.toFinset_append, yset]
    congr 1
    rcases n4 with ⟨e, q⟩ | ⟨e, w, q⟩ <;> rw [q, e]
    · rw [show Ico M (M+3) = {M, M+1, M+2} by ext t; rw [mem_Ico, mem_insert, mem_insert, mem_singleton]; omega]
      ext t
      simp only [List.map_nil, List.append_nil, List.mem_toFinset, List.mem_cons, List.not_mem_nil, or_false,
        mem_union, mem_insert, mem_singleton]
      omega
    · rw [show Ico M (M+4) = {M, M+1, M+2, M+3} by
        ext t; rw [mem_Ico, mem_insert, mem_insert, mem_insert, mem_singleton]; omega]
      ext t
      simp only [List.map_cons, List.map_nil, List.cons_append, List.nil_append, List.mem_toFinset,
        List.mem_cons, List.not_mem_nil, or_false, mem_union, mem_insert, mem_singleton]
      omega

end TwoStars
