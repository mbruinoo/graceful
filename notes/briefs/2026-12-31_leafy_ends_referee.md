# Brief: referee for Theorem Q (leaves at every end) and Theorem P⁺ (pieces of caterpillar)

31 Dec 2026, acting helm. Model: Sonnet (first referee pass: an identity, finite tables, own programs that look for a counterexample). The deciding read comes later.

**Target served.** Busy nodes and leaves everywhere: with Q and P⁺ the free parts of a tree grow from single leaves to pieces of caterpillar.

**Claim 1, Theorem P⁺:** [`notes/proofs/pendant_B.md`](../proofs/pendant_B.md) §8 (one page). §§0–7 there are **Proved**: take them as given. Do this first.
* Lemma C: the two tables, the blocks (for all k ≥ 2, odd ones with one block of three digits), own program for k ≤ 7.
* Lemma D: the balance with leaves at every node of the cluster; the last row of a cluster; a cluster that begins with an end node, both as the centre and as z₂.
* The changed counts: h = 13w+2H, N′−H in the shares, H ≤ λ/8,640,000.
* One whole tree, own builder or that of pendant_A with a cluster added.

**Claim 2, Theorem Q:** [`src/blurred/PENDANT.md`](../../src/blurred/PENDANT.md) §7. It stands on Lemmas 9, 10, 10′ of [`WEAVE_SHORT.md`](../../src/blurred/WEAVE_SHORT.md) (two referees, no reader B): take these as stated, but say exactly which form is used and whether the statement there really gives it.
* Lemma 4 and Lemma 5 (balance law) by hand; by program on random windows.
* The corollary: one branch node with three neighbours and one end never fit. Does it hold also if the branch node has two edges up or none?
* Lemmas 6 and 7: own program over many (excess, side) lists; every condition.
* Lemma 8, the hardest: do the T and U exist with the sums wanted; the interval [5w/9, 13w/9) for every kind of new edge; the paths upwards (two special nodes never in one piece, no cycle through a U); "random directions in each stage".
* 7.5: the counts, the number of edges mod w, the side of z₂.
* One whole tree with three leafy ends, own final check, if it can be had in reasonable time.

Do not run the pages' programs before your verdict. Runs of about a minute, parts in parallel. **Report** `tools/meet/referee/leafy_ends_A.md`: for each claim *stands / stands with these words / breaks at*, with the smallest case.
