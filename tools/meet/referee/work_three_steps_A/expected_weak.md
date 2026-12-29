# Expected weak places (written before opening any program of src/cubic3/)
1. Node cap against the "good" threshold: the tree of v+e has n(v)+1 nodes; the limit must be below the cap (off by one).
2. Dropping larger sets: the direction of n'>=n and of the parity state (equal or dead); an empty set covers all, so it must itself be good.
3. Merging open rows "with the same continuations": the signature must cover exit places for every further word.
4. Rows: own checker; turning round must re-order branch numbers; cap rows turned end in the far end leaf.
5. Words: k-free for SOME leaf-to-leaf path; `ke` is in the class only through another spine although it is written with k.
6. Parity excuse wider than (eb)^t ee.
7. Places above 15 dropped (safe: fewer joins), or wrapped (unsafe).
8. Small search: complete over words to 22 nodes, no symmetry cut that skips labellings.
