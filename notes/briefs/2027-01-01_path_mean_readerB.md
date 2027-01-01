# Brief: reader B on "on average the path gives the fewest different lengths"

1 Jan 2027 UTC, acting helm. Serves README §59. Model: the stronger one, because this is the deciding read. About an hour and a half. Input: [`path_mean.md`](../path_mean.md), [referee A](../../tools/meet/referee/path_mean_A.md) (no gap; five repairs).

Write the clean, complete proof in one file, `notes/proofs/path_mean_B.md`: statement **A** (every shift strictly raises the average number of different lengths, n ≥ 4; so path alone lowest, star alone highest), **B** for d = 1 and d ≥ n/3, **C** (j = 2). Check each step yourself before writing it; do not copy a step you have not redone. Take in A's repairs: weights put into the counting inequality, disjoint classes of images, the table's units, credit.

* **Credit, in one line each:** Csikvári (the shift and its order); Wu, Yan and Zhang, arXiv:1411.7458, Theorem 3.4 and identity (19): for d ≥ n/2 along one edge, and their leg moves, B is **Classical**. Zhou 1988 and Reid 1976 (cycles in the complement): named, unread.
* Everything is by hand; keep it so. Simplify where you can: is there a shorter bound for the losses? Is the last fifth enough to settle strands of 4 places (n/4 ≤ d < n/3)?
* A **Words** table and one worked example: path of 4 nodes against the star, 25/12 and 5/2, all numberings listed or counted.
* Own small check program, `notes/proofs/check_path_mean_B/`, under a minute.

End with: does your own check pass, and what, if anything, you changed or added (then a fresh reader follows).
