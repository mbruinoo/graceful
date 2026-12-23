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
* Convention. Definition 6 of the paper puts both the positive and the negative depth of v into D(v). Definition 5
  prints the negative depth of the vertex at position i, in a class of m vertices, as m − i; Example 4 (positive 2,
  negative 1, m = 4) uses m − 1 − i. We follow the example, which is the reading under which depths stay inside the
  potential depth set {0, …, m − 1} of Definition 7. **Under the literal m − i the centre of P₅ has depths {1, 2},
  which is what the theorem prints**, so in Theorem 2 the P₅ case can be read as a matter of that convention.
* **Free of any convention: Corollary 1, in labels.** The centre of P₅ has label 1 or 3 in every α-labelling
  (there is one α-labelling up to reversal and complement: 0 4 1 3 2); Corollary 1 excludes 0 and 4 only, so it
  allows 2. The centre of P₉ has label 0, 2, 4, 6 or 8 in every α-labelling; Corollary 1 allows all of 0 … 8.
  Lean: `path5_depth`, `path9_depth`. The five α-labellings of P₉ up to reversal and complement, centre in brackets:
  0 8 1 7 [2] 6 3 5 4 · 1 6 2 8 [0] 7 4 5 3 · 1 6 4 5 [2] 8 0 7 3 · 1 8 0 6 [2] 7 4 5 3 · 1 8 0 6 [4] 5 2 7 3.

## Rerun

    python3 depth_sets.py 18
    g++ -O2 -o depth_sets depth_sets.cpp && ./depth_sets 20

## Graceful labellings (Theorem 3; the survey's sentence)

`graceful_labels.py N` lists every graceful labelling of P₂ … P_N and prints, for each path, the vertices whose
impossible labels differ from the sentence on p. 10 of Gallian's Dynamic Survey (29th ed.): "the only cases … are
n ≡ 3 (mod 4) or n ≡ 1 (mod 12), v in the smaller partite set, i = (n − 1)/2". Run to 13: it differs at P₅
(the centre cannot have 2) and at P₁₁ and P₁₃ (those labels do occur). The impossible pairs up to 13 vertices are
exactly those of Flandrin, Fournier, Germa (Ars Combin. 16 (1983) 149–181): P₃ centre label 1; P₅ centre label 2;
P₇ label 3 on the 2nd, 4th, 6th vertex.
