# Brief: in every large tree, 0 on every node, apart from the known exceptions

1 Jan 2027 UTC, acting helm. Serves the larger finding. Model: the stronger one (a new theorem over three long proofs; no known route for the last case). Up to three hours.

**Aim.** *There is a size from which every node of every tree can carry 0, except the middle node w of a D(a,b) that fails the divisor rule and the far end of a bare path hung at such a w (README §15).* That is Van Bussel's 2004 conjecture for all large trees. It is stronger than "all large trees are graceful" (Folz; README §58) and says exactly which nodes fail.

**Prior work.** Dumas, Dec 2026 (our reading: `papers_read_7.md`): almost all trees have 0 on every node; Theorem 8.1 a degree condition for single trees; Theorem 8.2 the shape of a large exception. Folz, Long, Liu, Choi: nothing on a chosen node in what we have read; check Folz's and Long's theorems once more for it. Small trees: no other exception to 15 nodes.

1. **Map.** For each of the three cases of [`one_size.md`](../proofs/one_size.md) ([few leaves](../proofs/long_stretches_number_B.md), [middle](../proofs/middle_case_B.md), [few non-leaves](../proofs/few_nonleaves_number_B.md)): who gets 0 in the proof as written, and can a node v named in advance get it? Say which lemma stands in the way. No sizes needed at first: "large enough" will do. Folz's or Dumas' version of a case may be easier to change than ours.
2. **Prove the easiest case** for a named v, completely.
3. **The exceptional case.** Few non-leaves, v not the node with the big pile. D(a,b) lives here, with a fixed and b large, so arithmetic must enter. Which shapes near v are forced, and why does anything beyond two stars give enough freedom? Start with v next to the pile node p: v on 0, p on the top number N; the leaves of p take what is left, so the rest must use numbers X and lengths N − X. A leaf of v, or any limb with an edge that is not at v or at a star's middle, should give the freedom. The small-case scan runs beside you ([brief](2027-01-01_zero_anywhere_scan.md)).
4. A fifth for your own lead.

**Ends the attempt:** a family of large trees outside D(a,b) whose node cannot carry 0 (that would refute Van Bussel's conjecture: report at once), or case 3 shown to need something we do not have; then report the theorem with the cases that do work.

**Report** `notes/zero_anywhere.md`: result first, picture, Words table, statuses, guess against result.
