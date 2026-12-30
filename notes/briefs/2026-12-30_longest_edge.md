# Brief: which edges can be the longest (30 Dec 2026, ordered by the acting helm on the author's order)

Start from [`src/zeronode/WRITEUP.md`](../../src/zeronode/WRITEUP.md): for trees to 14 nodes, an edge between two non-leaf nodes can be the longest of a graceful labelling unless the odd-even law forbids it
or the tree is one of two small shapes. **Conjecture there:** for diameter at least 6 only the law forbids. It implies the Graceful Tree Conjecture. Do the parts **in this order**.

* **A. Literature**, under these names: 0 and n-1 on adjacent nodes; longest or maximum edge label on a prescribed edge; 0-ubiquitous; 0-centred; Van Bussel 2004; Anick 2016. Search our own
  notes too (README, `LITERATURE.md`, `notes/`, the ledger). Say what is in print, who showed it, and what is unread.
* **B. A second program sharing no code** with `src/zeronode`, for the "no" answers up to 13 nodes, and 14 if cheap. Say whether every count in the table agrees.
* **C. A written reason** for the two small shapes: two stars with centres at most 3 edges apart (give the exact rule in the leaf counts) and a star against a node with two legs of 2.
* **D. The step that would make an induction:** fix the longest edge, then ask where the next longest can go, and which pairs of waiting ends are impossible. Same method, coarse first;
  write the expected result before reading the actual one. **Stop D** when the list of exceptions does not stay short, and say what it looked like.

About a fifth of the unit is your own lead. Status words as in CLAUDE.md; nothing is Proved here. Draw one small picture for each new statement. Write in
`src/zeronode/` (add sections; do not rewrite the helm's text). **Model: Sonnet** (known route: search, programs, measurements). No single wait over 3 minutes; at most 4 threads.
Report ONCE to the deputy, under 150 words, with commands and running times. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; contact nobody.

## Round 2 (30 Dec 04:34 UTC, ordered by the acting helm; about an hour)

Part D says the other impossible pairs all sit in trees with at most 7 non-leaf nodes. Test the clean statement: **in a tree with 8 or more non-leaf nodes, any consistent choice of the longest and next longest edge occurs unless parity forbids it.** Coarse first: all such
trees at 17 and 18 nodes if cheap, and structured awkward trees to 40 nodes (`src/zeronode/nasty.py`), not only random ones. Then the same for the **three** longest edges: which number of non-leaf nodes is enough, and is parity still the only other obstruction. If a
pattern in k appears (the k longest edges are free once there are g(k) non-leaf nodes), state it as a **Conjecture** and say what it would give together with the known theorem for trees with many leaves on a small core (Younso, arXiv 2611.01141, in `LITERATURE.md`).
**End** when an awkward tree with many non-leaf nodes breaks it. Report once, as before.
