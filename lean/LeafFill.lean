/-
  Theorem F (leaves as filler), "if" direction, odd case.  Core Lean 4 only (no Mathlib).

  Setting.  A graceful tree with m edges uses labels 0..m.  We hang, at the vertex labelled 0,
  b = 2j+1 legs of two edges and a = m - j leaves (so 2a + b = 2m + 1), where j < m.
    leg i  (i < 2j+1):   0 — f i — s i      with  s i = m+1+i,  f i = 2m+2+i+p i
    leaf t (t < m-j):    0 — (m+2j+2+t)
  New labels and new edge lengths must each be exactly the interval  m+1 .. 2m+3j+2, once each,
  and along each leg the outer edge must be shorter than the inner one.
-/

namespace LeafFill

/-- the permutation  p(i) = (j+i) mod (2j+1)  written without `mod` -/
def p (j i : Nat) : Nat := if i ≤ j then j + i else i - j - 1

/-- the new vertices -/
inductive Cell where
  | fst  (i : Nat)   -- first vertex of leg i
  | snd  (i : Nat)   -- second vertex of leg i
  | leaf (t : Nat)
deriving DecidableEq

/-- the new edges -/
inductive Edge where
  | inner (i : Nat)  -- 0 — f i
  | outer (i : Nat)  -- f i — s i
  | leaf  (t : Nat)  -- 0 — leaf t
deriving DecidableEq

def Cell.valid (m j : Nat) : Cell → Prop
  | .fst i  => i < 2*j+1
  | .snd i  => i < 2*j+1
  | .leaf t => t < m - j

def Edge.valid (m j : Nat) : Edge → Prop
  | .inner i => i < 2*j+1
  | .outer i => i < 2*j+1
  | .leaf t  => t < m - j

def label (m j : Nat) : Cell → Nat
  | .fst i  => 2*m+2 + i + p j i
  | .snd i  => m+1+i
  | .leaf t => m+2*j+2+t

/-- edge length = difference of the labels at its two ends (the centre has label 0) -/
def length (m j : Nat) : Edge → Nat
  | .inner i => label m j (.fst i) - 0
  | .outer i => label m j (.fst i) - label m j (.snd i)
  | .leaf t  => label m j (.leaf t) - 0

/-- every new label lies in  m+1 .. 2m+3j+2 -/
theorem label_range (m j : Nat) (h : j < m) (c : Cell) (hc : c.valid m j) :
    m+1 ≤ label m j c ∧ label m j c ≤ 2*m+3*j+2 := by
  cases c <;> simp only [Cell.valid] at hc <;> simp only [label, p] <;> (try split) <;> omega

/-- no two new vertices share a label -/
theorem label_inj (m j : Nat) (h : j < m) (c d : Cell) (hc : c.valid m j) (hd : d.valid m j)
    (e : label m j c = label m j d) : c = d := by
  cases c <;> cases d <;> simp only [Cell.valid] at hc hd <;> simp only [label, p] at e <;>
    (try split at e) <;> (try split at e) <;> first
      | (congr 1; omega)
      | (exfalso; omega)

/-- every number in  m+1 .. 2m+3j+2  is the label of a new vertex -/
theorem label_surj (m j : Nat) (h : j < m) (x : Nat) (h1 : m+1 ≤ x) (h2 : x ≤ 2*m+3*j+2) :
    ∃ c : Cell, c.valid m j ∧ label m j c = x := by
  by_cases a1 : x ≤ m+2*j+1
  · exact ⟨.snd (x-m-1), by simp only [Cell.valid]; omega, by simp only [label]; omega⟩
  · by_cases a2 : x ≤ 2*m+1+j
    · exact ⟨.leaf (x-m-2*j-2), by simp only [Cell.valid]; omega, by simp only [label]; omega⟩
    · by_cases par : (x - (2*m+2) - j) % 2 = 0
      · refine ⟨.fst ((x - (2*m+2) - j)/2), by simp only [Cell.valid]; omega, ?_⟩
        simp only [label, p]; split <;> omega
      · refine ⟨.fst ((x - (2*m+2) + j + 1)/2), by simp only [Cell.valid]; omega, ?_⟩
        simp only [label, p]; split <;> omega

/-- every new edge length lies in  m+1 .. 2m+3j+2 -/
theorem length_range (m j : Nat) (h : j < m) (e : Edge) (he : e.valid m j) :
    m+1 ≤ length m j e ∧ length m j e ≤ 2*m+3*j+2 := by
  cases e <;> simp only [Edge.valid] at he <;> simp only [length, label, p] <;> (try split) <;> omega

/-- no two new edges share a length -/
theorem length_inj (m j : Nat) (h : j < m) (e f : Edge) (he : e.valid m j) (hf : f.valid m j)
    (q : length m j e = length m j f) : e = f := by
  cases e <;> cases f <;> simp only [Edge.valid] at he hf <;> simp only [length, label, p] at q <;>
    (try split at q) <;> (try split at q) <;> first
      | (congr 1; omega)
      | (exfalso; omega)

/-- every number in  m+1 .. 2m+3j+2  is the length of a new edge -/
theorem length_surj (m j : Nat) (h : j < m) (x : Nat) (h1 : m+1 ≤ x) (h2 : x ≤ 2*m+3*j+2) :
    ∃ e : Edge, e.valid m j ∧ length m j e = x := by
  by_cases a1 : x ≤ m+2*j+1
  · -- an outer edge: length m+1+p i, so p i = x-m-1
    by_cases a0 : x - m - 1 < j
    · refine ⟨.outer (x-m-1+j+1), by simp only [Edge.valid]; omega, ?_⟩
      simp only [length, label, p]; split <;> omega
    · refine ⟨.outer (x-m-1-j), by simp only [Edge.valid]; omega, ?_⟩
      simp only [length, label, p]; split <;> omega
  · by_cases a2 : x ≤ 2*m+1+j
    · exact ⟨.leaf (x-m-2*j-2), by simp only [Edge.valid]; omega, by simp only [length, label]; omega⟩
    · by_cases par : (x - (2*m+2) - j) % 2 = 0
      · refine ⟨.inner ((x - (2*m+2) - j)/2), by simp only [Edge.valid]; omega, ?_⟩
        simp only [length, label, p]; split <;> omega
      · refine ⟨.inner ((x - (2*m+2) + j + 1)/2), by simp only [Edge.valid]; omega, ?_⟩
        simp only [length, label, p]; split <;> omega

/-- along each leg the outer edge is shorter than the inner edge -/
theorem decreasing (m j i : Nat) : length m j (.outer i) < length m j (.inner i) := by
  simp only [length, label, p]; split <;> omega

end LeafFill

-- the axioms each result depends on (expected: only Lean's standard ones)
#print axioms LeafFill.label_inj
#print axioms LeafFill.label_surj
#print axioms LeafFill.length_inj
#print axioms LeafFill.length_surj
#print axioms LeafFill.decreasing
