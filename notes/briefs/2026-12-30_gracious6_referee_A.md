# Brief: referee A on "every tree is 6-gracious" (30 Dec 2026)

Attack [`src/gracious/WRITEUP.md`](../../src/gracious/WRITEUP.md), round 4, with [`CERTIFICATE.md`](../../src/gracious/CERTIFICATE.md) and `src/gracious/check/`. Grannell, Griggs and Holroyd (2001) proved k = 2 to 5 (transcription in the
author's readable folder is not needed: take the definition from the repository and check it against the paper's statement as quoted there; say if you cannot). Try to break it.

1. **The definition and the put-back step**, above all the repair (the node next to the cut is relabelled): prove by hand that a listed piece really does go back onto **every** labelled rest, for every numbering and colouring of the attaching nodes, including pieces at two and three nodes, nodes that coincide or are adjacent, and a repair node that is itself a piece node.
2. **"Every tree with at least 6 edges contains a listed piece"**: read the argument in `check/` for trees of every size; look for an unhandled shape (a long path, a big star, spiders, two high-degree nodes). Test with your own enumeration on small and random large trees.
3. **The base** (at most 5 edges), and the induction itself (the rest must be a smaller tree with the same property; the property must be the one the put-back step needs).
4. Run the two checkers; make a control that must fail (spoil one certificate line, drop one piece). Test whole trees end to end: cut, label the rest, put back, check from the definition.

Report file `tools/meet/referee/gracious6_A.md` (check it does not exist): **stands / stands with a small repair / does not stand**, what you ran and running times. **Model: Sonnet** (first attack by program). No status is yours to set. At most 4 threads, no single wait over 3 minutes.
Report ONCE to the deputy, under 120 words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; change no one else's files; contact nobody.

## Added by the acting helm (30 Dec 04:31 UTC): attack in this order

1. The definition against the paper (Grannell, Griggs, Holroyd 2001; our notes `notes/papers_read_9_gracious.md`): vertex counts, edge counts, the two-colour rule, non-null trees.
2. The put-back step, above all the repair when the relabelled node **or its parent** touches another cut.
3. The claim that rooting at the centroid and only counting branches of 100 or more nodes covers trees of every size.
4. A third program of your own for half B, coarser: random and structured trees to 200 edges, spiders, five stars of four leaves on a node, looking for a tree without a listed piece.
5. A short search for papers citing Grannell, Griggs and Holroyd with k = 6 or more.

Reader B follows if this stands (an Opus worker, the helm's choice).
