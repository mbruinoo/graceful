# Brief: second program for the all-caterpillars scan (referee A)

**Target served.** Option A. **Claim under attack** (`src/catpos/ALLCAT.md`, ledger row 279, one writer, one
program): for every caterpillar with at most 3 edges per node at 16 to 31 nodes, every node takes every place of
its side in an α-labelling, except (i) a tree's single two-neighbour node on odd places and (ii) the two ends of a
path of 4k+1 nodes on the middle place; and the two short counts showing (i) and (ii) impossible.
**Hits.** Earlier scans: `wide_A.md` §6 (16 to 24 nodes, same exceptions), HALF.md, row 266. Paths: Cattell 2007
(α-version), Rosa 1977, Kotzig 1973 / Abrham 1993 for path ends.
**Do.** Write your own program without reading the writer's code (different method if you can: search by
longest-edge-first versus by position); reproduce 16 to 26 nodes in full and as far toward 31 as one window
allows; check every labelling from the definition; attack the two counting arguments line by line; compare
(ii) with Cattell's α-theorem for paths as printed (our notes: `notes/papers_read*.md`, LITERATURE.md). Try to
break Conjecture H-infinity with adversarial words at 32 to 60 nodes (long runs, runs at the ends, one leaf only).
**Ends:** first counterexample, or agreement. **Own lead:** a fifth. One window, at most 2 subagents. Output
`tools/meet/referee/allcat_A.md`. Scratch store allowed (tree names and counters only, nothing personal).
No packed words or sum masks above 64 bits.
