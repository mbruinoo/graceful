# Theorem 2 of Cattell 2007, checked on every path up to 20 vertices

R. Cattell, *Graceful labellings of paths*, Discrete Math. 307 (2007) 3161–3176, Theorem 2, gives the depth set of
every vertex of every path. As printed it differs from an exhaustive search at two vertices:

| vertex | printed | found |
|---|---|---|
| centre of P₅ | {1, 2} (the listed exception removes 0) | {1} |
| centre of P₉ | {0, 1, 2, 3, 4} (no exception listed) | {0, 2, 4} |

With those two added to the list of exceptions, the theorem agrees with the search at all 209 vertices of P₂ … P₂₀.

## What is here

1. **The search.** `depth_sets.py` (plain Python, about 100 lines, written to be read) lists every α-labelling of
   each path and records the positions of each vertex. `depth_sets.cpp` is a second program by a different method
   (it places the edge differences from the longest down), written separately.
2. **The output.** `depth_sets_to_20.txt` (from the C++ program, under a second) and `depth_sets_to_18_python.txt`
   (from the Python program; sizes 19 and 20 take it over ten minutes each and were not waited for). One line per
   vertex: `n v class_size alpha_labellings depth_set printed corrected`. The two files agree line for line up to
   18 vertices. The columns `printed` and `corrected` say `ok` or `DIFFERS`.
3. **The Lean proofs** (`lean/`, Lean 4 with Mathlib). `Failures.lean`: `path5_depth` (the centre of P₅ can only
   be at position 1) and `path9_depth` (the centre of P₉ can only be at 0, 2 or 4). `Printed_excerpt.lean`: the
   theorem as printed, and `cattell2_printed_false`, a proof that it does not hold. `Defs_excerpt.lean`: the
   definition of depth set used. These files are part of a larger library and compile inside it.

## What is and is not claimed

* Formally verified in Lean: the printed statement fails at the centres of P₅ and P₉ (those vertices take no
  position outside {1} and {0, 2, 4}).
* By exhaustive computer search, two programs: the depth sets of all vertices of P₂ … P₂₀, and so the agreement of
  the corrected statement up to 20 vertices. That the corrected statement holds for all paths is not checked here.
* Convention: position i of a vertex is its label if it is on the low side, and n − 1 minus its label if on the
  high side, so positions run over 0 … f − 1 for a class of f vertices. Definition 5 of the paper prints m − i for
  the negative depth where Example 4 uses m − 1 − i; we follow the example. The P₉ case does not depend on this.

## Rerun

    python3 depth_sets.py 18
    g++ -O2 -o depth_sets depth_sets.cpp && ./depth_sets 20
