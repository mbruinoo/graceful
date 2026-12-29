/-!
# The 30 trees with no α-labelling and without the parity property (letters `0123abcde`)

One line per tree, all its words `v` (the tree of a word is the cap, the letters of `v`, and a last bare spine
node).  Letters: `e d a b c 0 1 2 3`.  84 words.  From `tools/meet/referee/work_alpha4_2_B/exceptions.txt`.
-/

namespace Lobster4.Nine

def exceptionTrees : List (List String) := [
  ["ead", "ebe", "dae"],
  ["e1e"],
  ["ebd", "dad", "dbe"],
  ["e1d", "e2e", "d1e"],
  ["eebd", "dbee"],
  ["eb0", "ecd", "da0", "dce", "0ad", "0be"],
  ["e10", "e3e", "01e"],
  ["dbd"],
  ["e2d", "d1d", "d2e"],
  ["eeb0", "eecd", "dcee", "0bee"],
  ["ee2d", "d2ee"],
  ["db0", "dcd", "0bd"],
  ["e20", "e3d", "d10", "d3e", "01d", "02e"],
  ["d2d"],
  ["eec0", "0cee"],
  ["ee20", "ee3d", "d3ee", "02ee"],
  ["eabd", "dbae"],
  ["dc0", "0b0", "0cd"],
  ["e30", "010", "03e"],
  ["d20", "d3d", "02d"],
  ["ee30", "03ee"],
  ["dec0", "0ced"],
  ["eab0", "eacd", "dcae", "0bae"],
  ["d30", "020", "03d"],
  ["de30", "03ed"],
  ["ed30", "a30", "03de", "03a"],
  ["eedc0", "0cdee"],
  ["030"],
  ["eed30", "03dee"],
  ["dd30", "b30", "03dd", "03b"]]

/-- The letter numbers of a word written with the characters `edabc0123`. -/
def ofString (s : String) : List Nat := s.toList.map fun c => "edabc0123".toList.idxOf c

def exceptionWords : List (List Nat) := exceptionTrees.flatten.map ofString

end Lobster4.Nine
