# Machine-checked pieces (Lean 4, core library only, no Mathlib)

| File | What Lean checks | README result |
|---|---|---|
| `Stack.lean` | Definitions `Graceful E N` and `Block B m N`, and the stacking step `stack`: a graceful tree with `m` edges plus a block at offset `m` with `N` edges is a graceful tree with `m+N` edges; old labels untouched. | the step behind Corollary 15.5 and Theorems F, M, A1, LB |
| `LeafFill.lean` | The construction of Theorem F, odd case (`2j+1` two-edge legs, `m−j` leaves, `j < m`): labels are exactly `m+1 … 2m+3j+2` once each, lengths likewise, outer edge shorter than inner. | Theorem F, "if", Step 2 |
| `LeafFillEven.lean` | The same for the even case (`2j+2` legs, `m−j` leaves): interval `m+1 … 2m+3j+4`. | Theorem F, "if", Step 3 |
| `LeafFillTree.lean` | End to end, odd case: `leaf_filler_odd`: for every graceful tree `T` with `m` edges and every `j < m`, `T ++ bundle m j` is graceful with `2m+3j+2` edges. | Theorem F, "if", odd `b`, as a statement about trees |

## How to read the definitions (this is the part a person must check)

* A graph is a list of edges between natural numbers; a vertex *is* its label.
* `Graceful E N`: `E` has `N` edges; every label is `≤ N`; the edge lengths are a rearrangement of `1 … N`; every
  label `0 … N` can be reached from `0`. Being a tree is expressed as "connected with `N` edges on `N+1` labels";
  the standard fact that this means "tree" is not proved in Lean.
* `Block B m N`: `N` edges; labels are `0` or in `m+1 … m+N`; lengths are a rearrangement of `m+1 … m+N`; every
  label `m+1 … m+N` can be reached from `0` inside `B`. (The README's "lengths decrease outward" is not needed for
  the stacking step; it is checked separately as `decreasing`.)

## Not yet in Lean

The even case end to end; the "only if" direction of Theorem F; Theorem 15.1 and the other bundle theorems; the
one-gap move.

## Running it

```sh
nix --extra-experimental-features "nix-command flakes" build nixpkgs#lean4 --no-link --print-out-paths   # gives <path>
cd lean && mkdir -p build
<path>/bin/lean -o build/Stack.olean Stack.lean
<path>/bin/lean -o build/LeafFill.olean LeafFill.lean
<path>/bin/lean LeafFillEven.lean
LEAN_PATH=build <path>/bin/lean LeafFillTree.lean
```

Checked with Lean 4.35.0. The only output should be `#print axioms` lines listing `propext`, `Quot.sound` and (for
the list lemmas) `Classical.choice`: Lean's standard axioms. `sorryAx` would mean an unfinished proof.
