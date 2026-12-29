/-!
# The short words left over by the walks that do have a labelling

Eight words (seven trees, 25 to 27 nodes): the word `v` and the own numbers, listed for the cap, then for each
letter of `v` and for the last bare node the spine node, then each branch node followed by its leaves.  They come
from `tools/meet/referee/work_alpha4_B/seven.txt` (and one more search for the second word of one tree); they are
tested from the definition by `witness`.
-/

namespace Lobster4

def labelled : List (String × List Nat) := [
  ("ea0ebedacd", [4, 4, 0, 5, 6, 0, 2, 3, 1, 6, 7, 2, 3, 8, 8, 10, 11, 11, 9, 12, 5, 1, 7, 10, 12, 9, 13]),
  ("ecdece0bd", [5, 5, 0, 0, 1, 2, 3, 4, 7, 4, 2, 10, 3, 6, 7, 12, 8, 11, 13, 14, 1, 6, 8, 9, 9, 15]),
  ("e1dece0bd", [6, 1, 0, 3, 2, 7, 0, 5, 4, 4, 8, 6, 7, 9, 9, 10, 10, 12, 13, 5, 1, 11, 8, 2, 3]),
  ("e1dece0b0", [6, 1, 0, 3, 2, 7, 0, 5, 4, 4, 9, 5, 6, 7, 2, 8, 10, 11, 12, 9, 3, 8, 10, 1, 13, 14]),
  ("e1dece0cd", [6, 1, 0, 3, 2, 7, 0, 5, 4, 4, 9, 5, 6, 7, 2, 8, 10, 11, 12, 10, 1, 13, 14, 9, 3, 8]),
  ("0cdedb0be", [1, 0, 2, 3, 0, 4, 4, 6, 7, 5, 9, 14, 3, 12, 18, 6, 10, 17, 7, 13, 15, 5, 2, 11, 16, 1, 8]),
  ("0cdedccd", [1, 0, 2, 3, 0, 4, 4, 6, 13, 5, 7, 14, 9, 9, 15, 10, 10, 11, 12, 1, 8, 3, 6, 7, 5, 2, 8]),
  ("0c0cea2", [1, 0, 2, 3, 0, 4, 4, 6, 7, 5, 9, 14, 10, 6, 11, 12, 16, 2, 5, 1, 8, 8, 13, 17, 3, 7, 15])]

end Lobster4
