# Brief: reader B for nearly all leaves, and the joint size for all trees

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: the stronger one, a new session.

**Write 1:** `notes/proofs/few_nonleaves_number_B.md`, the clean proof of Theorem F (n ≥ 10^400·q) from [the first version](../proofs/few_nonleaves_number.md), with the seven repairs of [referee A](../../tools/meet/referee/few_nonleaves_A.md) taken in. First the credit: most constants are Folz's; ours are those his limits leave open, and the averaging step. Liu (10^1500) and Long (10^550000 for all trees) named in one line each, as unchecked claims. §1 readable in ten minutes. Then your own check: derive §§5.3, 5.5, 6.3 again from nothing; verdict; list of changed arguments.

**Draw** `figures/few_nonleaves.png` (script in `src/figs/`): Lemma 1 on a small tree: one node with a large pile on 0, a rest of 6 to 10 nodes whose positive numbers and lengths are the same set (with gaps), and the leaves that fill exactly those gaps. The tree beside its linear diagram; two colours; the script re-checks the labelling.

**Write 2, if Theorem F stands:** `notes/proofs/one_size.md`, one page: every tree with n ≥ n₀ is graceful, from [Theorem L](../proofs/long_stretches_number_B.md) (stretches m ≤ 2·leaves − 3), [the middle case](../proofs/middle_case_B.md) and Theorem F. Choose η, check that the three cases meet at their borders (nodes or edges, ≥ or >), state n₀ as an explicit expression, count the exponentials, and give one number of the form "a tower of k tens" that is surely above it. Say beside it that Long claims a far smaller size.
