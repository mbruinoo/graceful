/-
  The stacking step (README §15, Corollary 15.5 and its relatives), core Lean 4 only.

  A labelled graph is a list of edges between natural numbers; the vertices ARE their labels.
  `Graceful E N`:  N edges, all labels in 0..N, edge lengths are 1..N in some order, and every
                   label 0..N is joined to 0.   (N edges + connected on N+1 vertices = a tree.)
  `Block B m N`:   N edges, labels are 0 or in m+1..m+N, edge lengths are m+1..m+N in some order,
                   and every label m+1..m+N is joined to 0 inside B.
  `stack`:         a graceful tree with m edges plus a block at offset m is a graceful tree
                   with m+N edges.  The old labels are not touched, so 0 stays where it was.
-/

namespace Stack

abbrev Edge := Nat × Nat

def len (e : Edge) : Nat := if e.1 ≤ e.2 then e.2 - e.1 else e.1 - e.2

/-- `Reach E u v`: v can be reached from u along edges of E -/
inductive Reach (E : List Edge) : Nat → Nat → Prop where
  | refl (u : Nat) : Reach E u u
  | step {u v w : Nat} : Reach E u v → ((v, w) ∈ E ∨ (w, v) ∈ E) → Reach E u w

theorem Reach.mono {E F : List Edge} (h : ∀ e, e ∈ E → e ∈ F) {u v : Nat} (r : Reach E u v) :
    Reach F u v := by
  induction r with
  | refl => exact Reach.refl _
  | step _ hvw ih =>
    exact Reach.step ih (hvw.elim (fun a => Or.inl (h _ a)) (fun a => Or.inr (h _ a)))

structure Graceful (E : List Edge) (N : Nat) : Prop where
  size  : E.length = N
  verts : ∀ e, e ∈ E → e.1 ≤ N ∧ e.2 ≤ N
  lens  : (E.map len).Perm (List.range' 1 N)
  conn  : ∀ v, v ≤ N → Reach E 0 v

structure Block (B : List Edge) (m N : Nat) : Prop where
  size  : B.length = N
  verts : ∀ e, e ∈ B → (e.1 = 0 ∨ (m+1 ≤ e.1 ∧ e.1 ≤ m+N)) ∧ (e.2 = 0 ∨ (m+1 ≤ e.2 ∧ e.2 ≤ m+N))
  lens  : (B.map len).Perm (List.range' (m+1) N)
  conn  : ∀ v, m+1 ≤ v → v ≤ m+N → Reach B 0 v

theorem stack {T B : List Edge} {m N : Nat} (hT : Graceful T m) (hB : Block B m N) :
    Graceful (T ++ B) (m + N) where
  size := by rw [List.length_append, hT.size, hB.size]
  verts := by
    intro e he
    rcases List.mem_append.mp he with h | h
    · have := hT.verts e h; omega
    · have := hB.verts e h; omega
  lens := by
    rw [List.map_append]
    have h : List.range' 1 (m + N) = List.range' 1 m ++ List.range' (1 + m) N := by
      rw [List.range'_append_1]
    rw [h, Nat.add_comm 1 m]
    exact List.Perm.append hT.lens hB.lens
  conn := by
    intro v hv
    by_cases h : v ≤ m
    · exact (hT.conn v h).mono (fun e he => List.mem_append.mpr (Or.inl he))
    · exact (hB.conn v (by omega) hv).mono (fun e he => List.mem_append.mpr (Or.inr he))

/-- a list of length N that contains every number of s .. s+N-1 is a rearrangement of that interval -/
theorem perm_range_of_surj : ∀ (N : Nat) (L : List Nat) (s : Nat), L.length = N →
    (∀ x, s ≤ x → x < s + N → x ∈ L) → L.Perm (List.range' s N)
  | 0, L, s, hlen, _ => by
    have : L = [] := List.length_eq_zero_iff.mp hlen
    subst this; simp
  | N+1, L, s, hlen, hsurj => by
    have hs : s ∈ L := hsurj s (Nat.le_refl _) (by omega)
    have h1 : L.Perm (s :: L.erase s) := List.perm_cons_erase hs
    have h2 : (L.erase s).length = N := by rw [List.length_erase_of_mem hs]; omega
    have h3 : ∀ x, s+1 ≤ x → x < s+1+N → x ∈ L.erase s := by
      intro x a b
      exact (List.mem_erase_of_ne (by omega)).mpr (hsurj x (by omega) (by omega))
    have ih := perm_range_of_surj N (L.erase s) (s+1) h2 h3
    rw [List.range'_succ]
    exact h1.trans (List.Perm.cons s ih)

end Stack

#print axioms Stack.stack
