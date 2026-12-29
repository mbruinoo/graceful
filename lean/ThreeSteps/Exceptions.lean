/-!
# The 5 trees of §43.7 with no α-labelling and without the parity property

One line per tree, all its words `v` (the tree of a word is the cap, the letters of `v`, and a last bare spine
node).  Letters as in §43.7: `e a b c d f g h i j k` (`Defs.abj11`).  The note's words are these with a final `e`.
-/

namespace ThreeSteps

def letterChars : List Char := "eabcdfghijk".toList

def ofString (s : String) : List Nat := s.toList.map fun c => letterChars.idxOf c

def exceptionTrees : List (List String) := [
  ["abe", "ece", "eba", "i"],
  ["ace", "aba", "eca", "j"],
  ["aca", "k"],
  ["acee", "eeca", "ada"],
  ["acbe", "aia", "ebca", "eke"]]

def exceptionWords : List (List Nat) := (exceptionTrees.flatMap id).map ofString

end ThreeSteps
