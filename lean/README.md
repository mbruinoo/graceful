# Machine-checked pieces (Lean 4, core library only)

| File | What Lean checks | README result |
|---|---|---|
| `LeafFill.lean` | The construction in Theorem F, odd case (`b = 2j+1` legs of two edges, `a = m − j` leaves, `j < m`): the new labels are exactly `m+1 … 2m+3j+2`, once each; the new edge lengths are exactly the same interval, once each; on each leg the outer edge is shorter than the inner one. | Theorem F, "if" direction, Step 2 |
| `LeafFillEven.lean` | The same for the even case (`b = 2j+2` legs, `a = m − j` leaves, `j < m`): labels and lengths are each exactly `m+1 … 2m+3j+4`, once each; outer edge shorter than inner. | Theorem F, "if" direction, Step 3 |

Not yet in Lean: the "only if" direction, the step from a block to "the enlarged tree is
graceful" (needs a definition of graceful tree), and every other theorem.

"Exactly, once each" is stated as three facts: every label is in the interval (`label_range`), different vertices
get different labels (`label_inj`), every number in the interval is used (`label_surj`); likewise for lengths.

## Running it

```sh
nix --extra-experimental-features "nix-command flakes" build nixpkgs#lean4 --no-link --print-out-paths
<that path>/bin/lean lean/LeafFill.lean
<that path>/bin/lean lean/LeafFillEven.lean
```

Checked with Lean 4.35.0. No output other than the `#print axioms` lines means every proof was accepted. Those
lines should list only `propext` and `Quot.sound` (standard); `sorryAx` would mean an unfinished proof.
No Mathlib is used: the proofs are case splits closed by `omega` (linear integer arithmetic).
