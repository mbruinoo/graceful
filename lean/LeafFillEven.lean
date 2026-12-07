/-
  Theorem F (leaves as filler), "if" direction, even case.  Core Lean 4 only (no Mathlib).

  b = 2j+2 legs of two edges and a = m - j leaves (so 2a + b = 2m + 2), where j < m.
    leg i  (i < 2j+2):   0 — f i — s i      with  s i = m+1+i,  f i = 2m+2+i+p i
    leaf t (t < m-j-1):  0 — (m+2j+3+t)
    last leaf (t = m-j-1): 0 — (2m+2j+3)     (the hole among the first labels)
  New labels and new edge lengths are each exactly  m+1 .. 2m+3j+4, once each.
-/

namespace LeafFillEven

def p (j i : Nat) : Nat := if i ≤ j then 2*j - 2*i else 4*j + 3 - 2*i

inductive Cell where
  | fst  (i : Nat)
  | snd  (i : Nat)
  | leaf (t : Nat)
deriving DecidableEq

inductive Edge where
  | inner (i : Nat)
  | outer (i : Nat)
  | leaf  (t : Nat)
deriving DecidableEq

def Cell.valid (m j : Nat) : Cell → Prop
  | .fst i  => i < 2*j+2
  | .snd i  => i < 2*j+2
  | .leaf t => t < m - j

def Edge.valid (m j : Nat) : Edge → Prop
  | .inner i => i < 2*j+2
  | .outer i => i < 2*j+2
  | .leaf t  => t < m - j

def leafLabel (m j t : Nat) : Nat := if t + 1 < m - j then m+2*j+3+t else 2*m+2*j+3

def label (m j : Nat) : Cell → Nat
  | .fst i  => 2*m+2 + i + p j i
  | .snd i  => m+1+i
  | .leaf t => leafLabel m j t

def length (m j : Nat) : Edge → Nat
  | .inner i => label m j (.fst i) - 0
  | .outer i => label m j (.fst i) - label m j (.snd i)
  | .leaf t  => label m j (.leaf t) - 0

theorem label_range (m j : Nat) (h : j < m) (c : Cell) (hc : c.valid m j) :
    m+1 ≤ label m j c ∧ label m j c ≤ 2*m+3*j+4 := by
  cases c <;> simp only [Cell.valid] at hc <;> simp only [label, p, leafLabel] <;> (try split) <;> omega

theorem label_inj (m j : Nat) (h : j < m) (c d : Cell) (hc : c.valid m j) (hd : d.valid m j)
    (e : label m j c = label m j d) : c = d := by
  cases c <;> cases d <;> simp only [Cell.valid] at hc hd <;> simp only [label, p, leafLabel] at e <;>
    (try split at e) <;> (try split at e) <;> first
      | (congr 1; omega)
      | (exfalso; omega)

theorem label_surj (m j : Nat) (h : j < m) (x : Nat) (h1 : m+1 ≤ x) (h2 : x ≤ 2*m+3*j+4) :
    ∃ c : Cell, c.valid m j ∧ label m j c = x := by
  by_cases a1 : x ≤ m+2*j+2
  · exact ⟨.snd (x-m-1), by simp only [Cell.valid]; omega, by simp only [label]; omega⟩
  · by_cases a2 : x ≤ 2*m+1+j
    · refine ⟨.leaf (x-m-2*j-3), by simp only [Cell.valid]; omega, ?_⟩
      simp only [label, leafLabel]; split <;> omega
    · by_cases a3 : x = 2*m+2*j+3
      · refine ⟨.leaf (m-j-1), by simp only [Cell.valid]; omega, ?_⟩
        simp only [label, leafLabel]; split <;> omega
      · by_cases a4 : x ≤ 2*m+2*j+2
        · refine ⟨.fst (2*j - (x - (2*m+2))), by simp only [Cell.valid]; omega, ?_⟩
          simp only [label, p]; split <;> omega
        · refine ⟨.fst (4*j+3 - (x - (2*m+2))), by simp only [Cell.valid]; omega, ?_⟩
          simp only [label, p]; split <;> omega

theorem length_range (m j : Nat) (h : j < m) (e : Edge) (he : e.valid m j) :
    m+1 ≤ length m j e ∧ length m j e ≤ 2*m+3*j+4 := by
  cases e <;> simp only [Edge.valid] at he <;> simp only [length, label, p, leafLabel] <;> (try split) <;> omega

theorem length_inj (m j : Nat) (h : j < m) (e f : Edge) (he : e.valid m j) (hf : f.valid m j)
    (q : length m j e = length m j f) : e = f := by
  cases e <;> cases f <;> simp only [Edge.valid] at he hf <;> simp only [length, label, p, leafLabel] at q <;>
    (try split at q) <;> (try split at q) <;> first
      | (congr 1; omega)
      | (exfalso; omega)

theorem length_surj (m j : Nat) (h : j < m) (x : Nat) (h1 : m+1 ≤ x) (h2 : x ≤ 2*m+3*j+4) :
    ∃ e : Edge, e.valid m j ∧ length m j e = x := by
  by_cases a1 : x ≤ m+2*j+2
  · -- an outer edge: length m+1+p i
    by_cases par : (x - m - 1) % 2 = 0
    · refine ⟨.outer (j - (x-m-1)/2), by simp only [Edge.valid]; omega, ?_⟩
      simp only [length, label, p]; split <;> omega
    · refine ⟨.outer ((4*j+3 - (x-m-1))/2), by simp only [Edge.valid]; omega, ?_⟩
      simp only [length, label, p]; split <;> omega
  · by_cases a2 : x ≤ 2*m+1+j
    · refine ⟨.leaf (x-m-2*j-3), by simp only [Edge.valid]; omega, ?_⟩
      simp only [length, label, leafLabel]; split <;> omega
    · by_cases a3 : x = 2*m+2*j+3
      · refine ⟨.leaf (m-j-1), by simp only [Edge.valid]; omega, ?_⟩
        simp only [length, label, leafLabel]; split <;> omega
      · by_cases a4 : x ≤ 2*m+2*j+2
        · refine ⟨.inner (2*j - (x - (2*m+2))), by simp only [Edge.valid]; omega, ?_⟩
          simp only [length, label, p]; split <;> omega
        · refine ⟨.inner (4*j+3 - (x - (2*m+2))), by simp only [Edge.valid]; omega, ?_⟩
          simp only [length, label, p]; split <;> omega

theorem decreasing (m j i : Nat) : length m j (.outer i) < length m j (.inner i) := by
  simp only [length, label, p]; split <;> omega

end LeafFillEven

#print axioms LeafFillEven.label_inj
#print axioms LeafFillEven.label_surj
#print axioms LeafFillEven.length_inj
#print axioms LeafFillEven.length_surj
#print axioms LeafFillEven.decreasing
