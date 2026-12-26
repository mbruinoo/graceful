# Brief: the rainbow (colouring) methods, read for one question: can they pin a node on a number?

**Why (the author, 26 Dec 2026).** A graceful labelling is a rainbow copy of the tree in the complete graph on
0..n−1 with the edge ij coloured |i − j| (picture `figures/rainbow.png`). Ringel's conjecture was proved for
large n by rainbow embedding in the cyclic colouring. The author asked for this tie to be followed.
**Target served.** A side step from Option A, approved by the author; it serves the notebook's aim (an induction
hypothesis stronger than graceful). Our theorems (README §42) are statements of the form "a rainbow copy with a
chosen node on a chosen number, in α form".

**Hits in our own notes (start here, do not redo).** `notes/papers_read_8.md` lines 130 to 290: a near-graceful
paper with Lemma 5.6 (rainbow embedding "with v at label 0" when every component of T − v is small) and Lemma
5.9, and Dumas with Montgomery's reserve graph. `src/attack2/explore/lit4/REPORT.md` line 61: Letzter,
Pokrovskiy, Williams arXiv:2511.11331 (gracesize; rainbow trees in the distance-coloured complete graph) and
S. Li arXiv:2610.34877 (abstract only then). `lit5`, `lit6` reports. LITERATURE.md. Literature names to search:
rainbow spanning tree, distance colouring / difference colouring, Ringel conjecture (Montgomery, Pokrovskiy,
Sudakov; Keevash and Staden), absorption, switching, near-graceful / approximately graceful (Adamaszek et al.),
gracesize, bipartite / α in rainbow form, harmonious.

**Missing step, exactly.** A lemma from that literature, or a small adaptation, of the form: given T, a node v
and a number k, there is a (near-)rainbow copy of T on the LINE colouring with v on k. And: what in the cyclic
proofs breaks on the line (the line colouring is not regular: colour d has only n − d arcs), stated precisely.

**Do.** (1) Read the papers above that arXiv serves (arxiv.org is allowed; others: say what could not be opened
and list them for the author). For each: the statement, whether a node is pinned, line or cycle, exact or
(1+ε)n, what size of tree. (2) One table: technique, what it needs, whether the line colouring gives it. (3) Test
one idea by computer at small sizes, coarse first: for trees with at most 3 edges per node at 30 to 200 nodes,
does a random-greedy or switching procedure with v pinned on k finish, and for which k (compare with "every
number its side allows")? Write the expected answer before the actual one. (4) Say plainly whether any tool looks
usable for our pinned statements, or none.
**Ends the attempt if:** every pinned-node lemma found needs room (1+ε)n or a cyclic colouring in a way that the
line cannot supply, and the small test shows no procedure finishing by rule.
**Own lead.** A fifth. **Size.** One usage window, at most 2 subagents; at the limit stop and report. Output
`notes/rainbow_26dec.md` (reading notes; short quotations only; no PDFs committed), programs in `src/rainbow/`,
one picture for the author. Scratch store allowed (tree names and counters only, nothing personal). No novelty
claims; papers are not gospel (check a small case of any lemma you intend to rely on).
