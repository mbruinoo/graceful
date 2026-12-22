# Draft: more terms for OEIS A373721

Not submitted. The author submits it under their own OEIS account (Edit on https://oeis.org/A373721).

**Sequence.** A373721: number of trees with n nodes which have nodes that cannot be gracefully labeled 0
(M. Arnold, June 2024). Offset 0. Published data, a(0) to a(14):

    0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14

**Proposed new terms, a(15) to a(22):**

    16, 19, 19, 26, 26, 34, 34, 39

Full data line after the edit:

    0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14, 16, 19, 19, 26, 26, 34, 34, 39

**Extensions line.**

    a(15)-a(22) from [name], Dec 22 2026

**Comment to propose** (plain statements of what the search found; nothing here is claimed as a theorem):

    For n <= 22 every such tree is a path u-v-w with a >= 1 leaves attached at u and b >= 1 leaves at w, possibly
    with a pendant path attached at v, and the node that cannot be labeled 0 is v or the end of that path
    (exhaustive search; compare Conjecture 6 of Van Bussel). For n <= 24 every node of degree >= 3 of every tree
    can be labeled 0 (exhaustive search).

**How the numbers were obtained.** `src/exhaust` in this repository (see `src/exhaust/WRITEUP.md` §1–2 for the
commands and run times): an exhaustive search over all trees for a graceful labelling with a chosen node on 0,
every labelling found re-checked from the definition by separate code. The count per size is the last column
of the table in §2. The terms a(6) to a(14) from the same program equal the published ones.

**Before submitting, check:**

1. The worker's final summary is in and the numbers above still match `src/exhaust/WRITEUP.md`.
2. A second, independent recount of a(15) to a(22) (not yet done: these numbers have one source).
3. The count is of *trees*; the program counts failing (tree, node-kind) pairs. They agree because each failing
   tree found has exactly one failing kind of node; the recount should confirm this directly.
4. Whether Arnold and Vitor (2026) already give these terms. Per the notebook's earlier reading of that paper
   (`src/attack2/explore/lit5/REPORT.md`): they tested all 7,741 trees with 15 nodes and found every failing root on
   a "scorpion" (Van Bussel's D, D′); the notes record no count per size and nothing past 15 nodes for general
   trees. So a(15) may be implicit there; a(16) on were not found. Cite the paper in the submission
   by title and journal: M. Arnold, Vitor, "A Flexible Edge Search Algorithm for Graceful Tree Labeling",
   IJCSMT 12(3) (2026) 295–333. Not re-opened on 22 Dec 2026; the DOI recorded in older notes did not lead to
   the paper when the author tried it, so give no DOI.
