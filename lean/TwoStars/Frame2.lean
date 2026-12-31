import TwoStars.Frame

/-!
# §3: the special nodes when `u` and `v` are not neighbours
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]

theorem no_triangle (hT : G.IsTree) {a b c : V} (ab : G.Adj a b) (bc : G.Adj b c) (ac : G.Adj a c) : False := by
  have p1 : (Walk.cons ac Walk.nil : G.Walk a c).IsPath := by
    simp [Walk.cons_isPath_iff, ac.ne]
  have p2 : (Walk.cons ab (Walk.cons bc Walk.nil) : G.Walk a c).IsPath := by
    simp [Walk.cons_isPath_iff, ab.ne, bc.ne, ac.ne]
  have := (isAcyclic_iff_path_unique.1 hT.isAcyclic) ⟨_, p1⟩ ⟨_, p2⟩
  have := congrArg (fun p : G.Path a c => p.1.length) this
  simp at this

set_option maxHeartbeats 1000000 in
/-- the frame from the chosen nodes: `z` is the node on `M-2`, hanging at `h`; `dl` holds the node on `M+3` if there
is one, `ex` the edge of `x` or `x'` to `v` if there is one -/
theorem frame_far_core (hT : G.IsTree) (u v x x' a b z h : V) (M : ℤ) (uv : ¬ G.Adj u v) (ux : G.Adj u x)
    (xx : G.Adj x x') (du : G.degree u ≠ 1) (dv : G.degree v ≠ 1) (dx : G.degree x ≠ 1) (dx' : G.degree x' ≠ 1 ∨ G.Adj x' v → True)
    (la : LeafAt G u a) (lb : LeafAt G u b) (lz : LeafAt G h z) (hh : h = u ∨ h = v)
    (dl : List V) (hdl : ∀ d ∈ dl, LeafAt G u d)
    (ex : List (V × V)) (hex : ∀ p ∈ ex, p.2 = v ∧ (p.1 = x ∨ p.1 = x') ∧ G.Adj p.1 p.2)
    (ex1 : G.Adj x v → (x, v) ∈ ex) (ex2 : G.Adj x' v → (x', v) ∈ ex)
    (nd : ([u, v, x, x', a, b, z] ++ dl).Nodup) (M20 : 20 ≤ M) (par : 2 ∣ M)
    (n4 : (Fintype.card V : ℤ) = M + 3 ∧ dl = [] ∨ (Fintype.card V : ℤ) = M + 4 ∧ ∃ d, dl = [d])
    (Dx : Finset ℤ) (DxO : Dx = ∅ ∨ Dx = {2})
    (lsn : (([(u, x), (x, x'), (u, a), (u, b), (h, z)] ++ dl.map (fun d => (u, d)) ++ ex).map
      fun p => |assign ([(u, 0), (v, M), (x, M+2), (x', 2), (a, M/2), (b, M+1), (z, M-2)]
          ++ dl.map (fun d => (d, M+3))) p.1
        - assign ([(u, 0), (v, M), (x, M+2), (x', 2), (a, M/2), (b, M+1), (z, M-2)]
          ++ dl.map (fun d => (d, M+3))) p.2|).Nodup ∧
      (([(u, x), (x, x'), (u, a), (u, b), (h, z)] ++ dl.map (fun d => (u, d)) ++ ex).map
      fun p => |assign ([(u, 0), (v, M), (x, M+2), (x', 2), (a, M/2), (b, M+1), (z, M-2)]
          ++ dl.map (fun d => (d, M+3))) p.1
        - assign ([(u, 0), (v, M), (x, M+2), (x', 2), (a, M/2), (b, M+1), (z, M-2)]
          ++ dl.map (fun d => (d, M+3))) p.2|).toFinset
        = Ico M (Fintype.card V : ℤ) ∪ {M / 2} ∪ (({2, M-2} : Finset ℤ) \ Dx)) :
    Nonempty (Frame G u v) := by
  set l : List (V × ℤ) := [(u, 0), (v, M), (x, M+2), (x', 2), (a, M/2), (b, M+1), (z, M-2)]
      ++ dl.map (fun d => (d, M+3)) with hl
  set es : List (V × V) := [(u, x), (x, x'), (u, a), (u, b), (h, z)] ++ dl.map (fun d => (u, d)) ++ ex with hes
  set f := assign l with hf
  have fstl : l.map Prod.fst = [u, v, x, x', a, b, z] ++ dl := by
    simp [hl, List.map_map, Function.comp_def]
  set W : Finset V := ([u, v, x, x', a, b, z] ++ dl).toFinset with hW
  have memW : ∀ p, p ∈ W ↔ p = u ∨ p = v ∨ p = x ∨ p = x' ∨ p = a ∨ p = b ∨ p = z ∨ p ∈ dl := by
    intro p; simp [hW, or_assoc]
  have img : W.image f = (l.map Prod.snd).toFinset := by
    rw [hW, ← fstl]; exact assign_image l (fstl ▸ nd)
  have cW : W.card = l.length := by
    rw [hW, List.toFinset_card_of_nodup nd, ← fstl, List.length_map]
  have snd : l.map Prod.snd = [0, M, M+2, 2, M/2, M+1, M-2] ++ dl.map (fun _ => M+3) := by
    simp [hl, List.map_map, Function.comp_def]
  have sndnd : (l.map Prod.snd).Nodup := by
    rw [snd]
    rcases n4 with ⟨_, e⟩ | ⟨_, d, e⟩ <;> rw [e] <;> simp <;> omega
  have inj : (W.image f).card = W.card := by
    rw [img, List.toFinset_card_of_nodup sndnd, List.length_map, cW]
  have cover : ∀ p ∈ W, ∀ q ∈ W, G.Adj p q → (p, q) ∈ es ∨ (q, p) ∈ es := by
    have leafcase : ∀ p q : V, (p = a ∨ p = b ∨ p = z ∨ p ∈ dl) → G.Adj p q → (q, p) ∈ es := by
      intro p q hp pq
      rcases hp with hp | hp | hp | hp
      · rw [hp] at pq ⊢
        rw [leafAt_only la q pq]; simp [hes]
      · rw [hp] at pq ⊢
        rw [leafAt_only lb q pq]; simp [hes]
      · rw [hp] at pq ⊢
        rw [leafAt_only lz q pq]; simp [hes]
      · rw [leafAt_only (hdl p hp) q pq, hes]
        exact List.mem_append_left _ (List.mem_append_right _ (List.mem_map_of_mem hp))
    intro p hp q hq pq
    by_cases Lp : p = a ∨ p = b ∨ p = z ∨ p ∈ dl
    · exact Or.inr (leafcase p q Lp pq)
    by_cases Lq : q = a ∨ q = b ∨ q = z ∨ q ∈ dl
    · exact Or.inl (leafcase q p Lq pq.symm)
    have core : ∀ r ∈ W, ¬ (r = a ∨ r = b ∨ r = z ∨ r ∈ dl) → r = u ∨ r = v ∨ r = x ∨ r = x' := by
      intro r hr nr
      rcases (memW r).1 hr with c | c | c | c | c | c | c | c
      · exact Or.inl c
      · exact Or.inr (Or.inl c)
      · exact Or.inr (Or.inr (Or.inl c))
      · exact Or.inr (Or.inr (Or.inr c))
      · exact absurd (Or.inl c) nr
      · exact absurd (Or.inr (Or.inl c)) nr
      · exact absurd (Or.inr (Or.inr (Or.inl c))) nr
      · exact absurd (Or.inr (Or.inr (Or.inr c))) nr
    have ux' : ¬ G.Adj u x' := fun c => no_triangle hT ux xx c
    have e1 : (u, x) ∈ es := by simp [hes]
    have e2 : (x, x') ∈ es := by simp [hes]
    have exin : ∀ p ∈ ex, p ∈ es := fun p hp => by
      rw [hes]; exact List.mem_append_right _ hp
    rcases core p hp Lp with rfl | rfl | rfl | rfl <;> rcases core q hq Lq with rfl | rfl | rfl | rfl <;>
      first
      | exact absurd pq (G.loopless.irrefl _)
      | exact Or.inl e1
      | exact Or.inr e1
      | exact Or.inl e2
      | exact Or.inr e2
      | exact absurd pq uv
      | exact absurd pq.symm uv
      | exact absurd pq ux'
      | exact absurd pq.symm ux'
      | exact Or.inl (exin _ (ex1 pq))
      | exact Or.inr (exin _ (ex1 pq.symm))
      | exact Or.inl (exin _ (ex2 pq))
      | exact Or.inr (exin _ (ex2 pq.symm))
  have wu : u ∈ W := (memW _).2 (Or.inl rfl)
  have wv : v ∈ W := (memW _).2 (Or.inr (Or.inl rfl))
  have wx : x ∈ W := (memW _).2 (Or.inr (Or.inr (Or.inl rfl)))
  have wx' : x' ∈ W := (memW _).2 (Or.inr (Or.inr (Or.inr (Or.inl rfl))))
  have wa : a ∈ W := (memW _).2 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl)))))
  have wb : b ∈ W := (memW _).2 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl))))))
  have wz : z ∈ W := (memW _).2 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl rfl)))))))
  have wd : ∀ d ∈ dl, d ∈ W := fun d hd =>
    (memW _).2 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr hd)))))))
  have mem : ∀ p ∈ es, p.1 ∈ W ∧ p.2 ∈ W ∧ G.Adj p.1 p.2 := by
    intro p hp
    rw [hes, List.mem_append, List.mem_append] at hp
    rcases hp with (hp | hp) | hp
    · simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
      rcases hp with rfl | rfl | rfl | rfl | rfl
      · exact ⟨wu, wx, ux⟩
      · exact ⟨wx, wx', xx⟩
      · exact ⟨wu, wa, la.1⟩
      · exact ⟨wu, wb, lb.1⟩
      · refine ⟨?_, wz, lz.1⟩
        rcases hh with e | e <;> rw [e]
        exacts [wu, wv]
    · obtain ⟨d, hd, rfl⟩ := List.mem_map.1 hp
      exact ⟨wu, wd d hd, (hdl d hd).1⟩
    · obtain ⟨e1, e2, e3⟩ := hex p hp
      refine ⟨?_, e1 ▸ wv, e3⟩
      rcases e2 with e | e <;> rw [e]
      exacts [wx, wx']
  have fu : f u = 0 := by simp [hf, hl, assign]
  have uv' : u ≠ v := by
    have := nd
    simp only [List.cons_append, List.nodup_cons, List.mem_cons, not_or] at this
    exact this.1.1
  have fv : f v = M := by simp [hf, hl, assign, uv'.symm]
  have ndl : (W.card : ℤ) ≤ 8 := by
    have : dl.length ≤ 1 := by rcases n4 with ⟨_, e⟩ | ⟨_, d, e⟩ <;> rw [e] <;> simp
    have : W.card ≤ 8 := (List.toFinset_card_le _).trans (by simp; omega)
    exact_mod_cast this
  refine ⟨{ M := M, Sp := W, E := {u, v, x, x'}, g := f, O := {2, M-2}, Dx := Dx, even := par
            lo := by rcases n4 with ⟨e, _⟩ | ⟨e, _⟩ <;> omega
            hi := by rcases n4 with ⟨e, _⟩ | ⟨e, _⟩ <;> omega
            uE := by simp, vE := by simp
            ES := ?_
            cE := ?_
            cS := by omega, gu := fu, gv := fv
            proper := proper_of es inj cover lsn.1
            O2 := Or.inr rfl
            DO := DxO.imp id (fun h => ⟨h, rfl⟩)
            nums := ?_
            lens := by rw [inside_image es mem cover]; exact lsn.2
            leaf := ?_
            evenE := ?_, Eleaf := ?_, Evals := ?_ }⟩
  · intro p hp
    simp only [mem_insert, mem_singleton] at hp
    rcases hp with e | e | e | e <;> rw [e]
    exacts [wu, wv, wx, wx']
  · refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
    refine (card_insert_le _ _).trans (Nat.succ_le_succ ?_)
    exact card_le_two
  · rw [img, snd]
    rcases n4 with ⟨e, d0⟩ | ⟨e, d, d0⟩ <;> rw [d0, e]
    · rw [show Ico (M+1) (M+3) = {M+1, M+2} by ext t; rw [mem_Ico, mem_insert, mem_singleton]; omega]
      ext t
      simp only [List.map_nil, List.append_nil, List.mem_toFinset, List.mem_cons, List.not_mem_nil, or_false,
        mem_union, mem_insert, mem_singleton]
      omega
    · rw [show Ico (M+1) (M+4) = {M+1, M+2, M+3} by
        ext t; rw [mem_Ico, mem_insert, mem_insert, mem_singleton]; omega]
      ext t
      simp only [List.map_cons, List.map_nil, List.cons_append, List.nil_append, List.mem_toFinset, List.mem_cons,
        List.not_mem_nil, or_false, mem_union, mem_insert, mem_singleton]
      omega
  · intro w hw hE
    simp only [mem_insert, mem_singleton, not_or] at hE
    rcases (memW w).1 hw with c | c | c | c | c | c | c | c
    · exact absurd c hE.1
    · exact absurd c hE.2.1
    · exact absurd c hE.2.2.1
    · exact absurd c hE.2.2.2
    · exact Or.inl (c ▸ la)
    · exact Or.inl (c ▸ lb)
    · rcases hh with e | e
      · exact Or.inl (c ▸ e ▸ lz)
      · exact Or.inr (c ▸ e ▸ lz)
    · exact Or.inl (hdl w c)
  · intro w hw
    have vx : v ≠ x ∧ v ≠ x' ∧ u ≠ x ∧ u ≠ x' ∧ x ≠ x' := by
      have := nd
      simp only [List.cons_append, List.nodup_cons, List.mem_cons, not_or] at this
      exact ⟨this.2.1.1, this.2.1.2.1, this.1.2.1, this.1.2.2.1, this.2.2.1.1⟩
    have fx : f x = M+2 := by simp [hf, hl, assign, vx.1.symm, vx.2.2.1.symm]
    have fx' : f x' = 2 := by simp [hf, hl, assign, vx.2.1.symm, vx.2.2.2.1.symm, vx.2.2.2.2.symm]
    simp only [mem_insert, mem_singleton] at hw
    rcases hw with hw | hw | hw | hw <;> rw [hw]
    · rw [fu]; exact dvd_zero _
    · rw [fv]; exact par
    · rw [fx]; exact dvd_add par (dvd_refl _)
    · rw [fx']
  · intro w hw
    have xv : x ≠ v := fun h => uv (h ▸ ux)
    simp only [mem_insert, mem_singleton] at hw
    rcases hw with hw | hw | hw | hw <;> rw [hw]
    · exact ⟨fun h => G.loopless.irrefl _ h.1, fun h => du h.2⟩
    · exact ⟨fun h => dv h.2, fun h => G.loopless.irrefl _ h.1⟩
    · exact ⟨fun h => dx h.2, fun h => dx h.2⟩
    · refine ⟨fun h => no_triangle hT ux xx h.1, fun h => ?_⟩
      have c : (G.neighborFinset x').card = 1 := by rw [card_neighborFinset_eq_degree]; exact h.2
      obtain ⟨z, hz⟩ := card_eq_one.1 c
      have h1 : x ∈ G.neighborFinset x' := (mem_neighborFinset ..).2 xx.symm
      have h2 : v ∈ G.neighborFinset x' := (mem_neighborFinset ..).2 h.1.symm
      rw [hz, mem_singleton] at h1 h2
      exact xv (h1.trans h2.symm)
  · intro w hw
    have vx : v ≠ x ∧ v ≠ x' ∧ u ≠ x ∧ u ≠ x' ∧ x ≠ x' := by
      have := nd
      simp only [List.cons_append, List.nodup_cons, List.mem_cons, not_or] at this
      exact ⟨this.2.1.1, this.2.1.2.1, this.1.2.1, this.1.2.2.1, this.2.2.1.1⟩
    have fx : f x = M+2 := by simp [hf, hl, assign, vx.1.symm, vx.2.2.1.symm]
    have fx' : f x' = 2 := by simp [hf, hl, assign, vx.2.1.symm, vx.2.2.2.1.symm, vx.2.2.2.2.symm]
    simp only [mem_insert, mem_singleton] at hw
    rcases hw with hw | hw | hw | hw <;> rw [hw]
    · rw [fu]; simp
    · rw [fv]; simp
    · rw [fx]; simp
    · rw [fx']; simp

end TwoStars
