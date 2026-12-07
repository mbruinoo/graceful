import Stack
import LeafFill
/-
  Theorem F, odd case, end to end: for j < m, a graceful tree T with m edges, plus 2j+1 legs of two
  edges and m-j leaves hung at the vertex labelled 0 (the edge list `bundle m j`), is a graceful
  tree with 2m+3j+2 edges.
-/
open Stack LeafFill

namespace LeafFillTree

def f (m j i : Nat) : Nat := label m j (.fst i)
def s (m j i : Nat) : Nat := label m j (.snd i)
def lf (m j t : Nat) : Nat := label m j (.leaf t)

def inner (m j : Nat) : List Stack.Edge := (List.range (2*j+1)).map (fun i => (0, f m j i))
def outer (m j : Nat) : List Stack.Edge := (List.range (2*j+1)).map (fun i => (f m j i, s m j i))
def leaves (m j : Nat) : List Stack.Edge := (List.range (m-j)).map (fun t => (0, lf m j t))
def bundle (m j : Nat) : List Stack.Edge := inner m j ++ outer m j ++ leaves m j

theorem mem_inner {m j i : Nat} (h : i < 2*j+1) : (0, f m j i) ∈ bundle m j := by
  simp only [bundle, inner, List.mem_append, List.mem_map, List.mem_range]
  exact Or.inl (Or.inl ⟨i, h, rfl⟩)
theorem mem_outer {m j i : Nat} (h : i < 2*j+1) : (f m j i, s m j i) ∈ bundle m j := by
  simp only [bundle, outer, List.mem_append, List.mem_map, List.mem_range]
  exact Or.inl (Or.inr ⟨i, h, rfl⟩)
theorem mem_leaves {m j t : Nat} (h : t < m-j) : (0, lf m j t) ∈ bundle m j := by
  simp only [bundle, leaves, List.mem_append, List.mem_map, List.mem_range]
  exact Or.inr ⟨t, h, rfl⟩

theorem len_inner (m j i : Nat) : len (0, f m j i) = LeafFill.length m j (.inner i) := by
  simp [len, LeafFill.length, f]
theorem len_outer (m j i : Nat) : len (f m j i, s m j i) = LeafFill.length m j (.outer i) := by
  simp only [len, LeafFill.length, f, s, label, p]; split <;> split <;> omega
theorem len_leaf (m j t : Nat) : len (0, lf m j t) = LeafFill.length m j (.leaf t) := by
  simp [len, LeafFill.length, lf]

theorem bundle_block (m j : Nat) (h : j < m) : Block (bundle m j) m (m + 3*j + 2) where
  size := by simp [bundle, inner, outer, leaves]; omega
  verts := by
    intro e he
    simp only [bundle, inner, outer, leaves, List.mem_append, List.mem_map, List.mem_range] at he
    rcases he with (⟨i, hi, rfl⟩ | ⟨i, hi, rfl⟩) | ⟨t, ht, rfl⟩
    · have := label_range m j h (.fst i) hi; exact ⟨Or.inl rfl, Or.inr (by simp only [f]; omega)⟩
    · have a := label_range m j h (.fst i) hi; have b := label_range m j h (.snd i) hi
      exact ⟨Or.inr (by simp only [f]; omega), Or.inr (by simp only [s]; omega)⟩
    · have := label_range m j h (.leaf t) ht; exact ⟨Or.inl rfl, Or.inr (by simp only [lf]; omega)⟩
  lens := by
    apply perm_range_of_surj
    · simp [bundle, inner, outer, leaves]; omega
    · intro x h1 h2
      obtain ⟨e, he, rfl⟩ := length_surj m j h x h1 (by omega)
      cases e with
      | inner i => exact List.mem_map.mpr ⟨_, mem_inner he, len_inner m j i⟩
      | outer i => exact List.mem_map.mpr ⟨_, mem_outer he, len_outer m j i⟩
      | leaf t  => exact List.mem_map.mpr ⟨_, mem_leaves he, len_leaf m j t⟩
  conn := by
    intro v h1 h2
    obtain ⟨c, hc, rfl⟩ := label_surj m j h v h1 (by omega)
    cases c with
    | fst i  => exact Reach.step (Reach.refl 0) (Or.inl (mem_inner hc))
    | snd i  => exact Reach.step (Reach.step (Reach.refl 0) (Or.inl (mem_inner hc))) (Or.inl (mem_outer hc))
    | leaf t => exact Reach.step (Reach.refl 0) (Or.inl (mem_leaves hc))

/-- **Theorem F, odd case.**  Any graceful tree with m edges stays graceful after hanging
    2j+1 two-edge legs and m-j leaves (j < m) at the vertex labelled 0. -/
theorem leaf_filler_odd {T : List Stack.Edge} {m j : Nat} (hT : Graceful T m) (h : j < m) :
    Graceful (T ++ bundle m j) (m + (m + 3*j + 2)) :=
  stack hT (bundle_block m j h)

end LeafFillTree

#print axioms LeafFillTree.leaf_filler_odd
