/-!
# The 24 trees of §43.6 with no α-labelling and without the parity property

One line per tree, all its words `v` (the tree of a word is the cap, the letters of `v`, and a last bare spine
node).  Letters as in §43.6: `e d a b c 0 1 2`.
-/

namespace Lobster4

def exceptionTrees : List (List String) := [
  ["dae", "ead", "ebe"],
  ["e1e"],
  ["d1e", "e1d", "e2e"],
  ["dad", "dbe", "ebd"],
  ["01e", "e10"],
  ["0ad", "0be", "da0", "dce", "eb0", "ecd"],
  ["d1d", "d2e", "e2d"],
  ["dbd"],
  ["dbee", "eebd"],
  ["01d", "02e", "d10", "e20"],
  ["0bd", "db0", "dcd"],
  ["0bee", "dcee", "eeb0", "eecd"],
  ["d2d"],
  ["d2ee", "ee2d"],
  ["010"],
  ["02d", "d20"],
  ["02ee", "ee20"],
  ["0b0", "0cd", "dc0"],
  ["0cee", "eec0"],
  ["dbae", "eabd"],
  ["020"],
  ["0bae", "dcae", "eab0", "eacd"],
  ["0ced", "dec0"],
  ["0cdee", "eedc0"]]

/-- The letter numbers of a word written with the characters `edabc012`. -/
def ofString (s : String) : List Nat := s.toList.map fun c => "edabc012".toList.idxOf c

def exceptionWords : List (List Nat) := exceptionTrees.flatten.map ofString

end Lobster4
