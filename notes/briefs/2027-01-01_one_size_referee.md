# Brief: a referee for the page that joins the three cases

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: Sonnet (a short argument and a second program); the stronger one only if something is in doubt.

**Attack** [`one_size.md`](../proofs/one_size.md): every tree with n ≥ n₀ = N(1/(2·10^5610)) nodes is graceful; n₀ below a tower of 19 tens.

1. The three cases and their borders, from the exact statements of [Theorem L](../proofs/long_stretches_number_B.md), [the middle case](../proofs/middle_case_B.md) and [Theorem F](../proofs/few_nonleaves_number_B.md): words (*stretch*, *leaf*), nodes or edges, ≥ or >, small n, paths and stars. The fact m ≤ 2f − 3.
2. *Hidden demands:* does any of the three proofs use something about the tree that its statement does not say? Read the opening and the last section of each for this.
3. *The size:* your own program for the recipe of [§9](../proofs/middle_case_B.md#9-the-recipe-for-nη), written from the table alone before you look at `tower_B.py`; every operation rounded up. Is 19 right? Is any row below what the theorem needs for so small an η (rows were checked before mainly for η about 1/4)?

**Report** `tools/meet/referee/one_size_A.md`, verdict first.
