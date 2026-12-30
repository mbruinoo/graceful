# Brief: paying back complete sets of remainders, k = 6 and on (30 Dec 2026)

**Target.** The author's star cutting, in the form where the debt can vanish. "Adds something to the field", and a test of the four-colour route
(unavoidable list + reducible pieces) on a statement about every tree. Read first: [`papers_read_9_gracious.md`](../papers_read_9_gracious.md).
**Known.** Grannell, Griggs, Holroyd 2001: every tree is k-gracious for k = 2, 3, 4, 5 (numbers and lengths counted by their remainders mod k). By hand: a list of detachable
pieces that no tree avoids, each with a rooted k-labelling. k = 6 on: not found in two searches (30 Dec) nor in the survey's sentence. Nearest: trees are 6- and 7-cordial
([arXiv:1604.02105](https://arxiv.org/abs/1604.02105), [arXiv:1909.12351](https://arxiv.org/abs/1909.12351)), a weaker balance, by similar inductions. Read both for tricks; spend twenty minutes more searching.

**Missing step.** Have a program do what they did by hand. (1) Redo k = 3, 4, 5 as a control. (2) k = 6: generate rooted pieces of 6p edges, decide for which root remainders they have a rooted labelling (their Lemma 2 cuts the work),
and find a list no tree avoids. When a piece fails for some pair of roots (a parity obstruction is likely for even k), use their repair: also relabel the edge next to the cut. (3) Then k = 7.
(4) Measure how the largest piece needed grows with k. Bounded by a small multiple of k would be the interesting answer: a real labelling needs k more than twice the number of edges.

**Ends the attempt:** a tree shape for which no bundle of pieces of up to 4k edges works, even with the repair; or the list for k = 6 not closing within the unit. Report which.
**A result** needs a certificate file and a second program that checks both halves (no tree avoids the list; every labelling right). Unrefereed until referee A.
**Model: Sonnet** (search along a known route). About a fifth for your own lead. At most 4 threads. Write to `src/gracious/WRITEUP.md`, Words table, one picture with a real tree.
Report ONCE to the deputy, under 120 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR.

## Second round (30 Dec 2026, 02:27 UTC; same session, Sonnet)

First round: k = 6 not closed, and k = 4, 5 not reproduced ([write-up](../../src/gracious/WRITEUP.md)).
1. **Controls first.** Compiled closure (one-node pieces to about k² edges, two-node pieces to 2k, backtracking), with the paper's repair at a cut (Theorem 3, Case 2; Theorem 4, Case 1). It must close k = 4 and 5. The paper's own piece lists
   ([notes](../papers_read_9_gracious.md); transcription in the readable folder) are a legitimate start: check them, then see what is missing for 6.
2. **Then k = 6**, same program.
3. **Own-lead fifth, or more if it moves:** a proof for all k that every rooted tree with 2k edges can hang at one node with complete sets of remainders (Observation for k = 3 to 7). Look for a construction by the sizes of the branches at the root;
   the failures at k edges (root with two children carrying only leaves) say what has to be avoided.

**Ends the round:** k = 4 or 5 still open after the repair is in and one hour of work; then write what blocks them. One report to the deputy.

## Round 3 (30 Dec, ordered by the acting helm)

Cut in **all directions** (not only away from one root) for k = 6, with k = 2 to 5 rerun the same way **first**, as the control. A closed k = 6 for all trees would extend a published
theorem (Grannell, Griggs and Holroyd, 2001, k up to 5). The round ends when k = 6 closes, or when a named family of rests keeps coming back with no cut; then list it with the
smallest example drawn. If it closes: write it up for a referee and claim nothing yet. Add a section to `src/gracious/WRITEUP.md`, keep the earlier rounds. Report once to the deputy
session session_01MUVKBFwyvLjQVpCbJoMBsB, under 100 words.
