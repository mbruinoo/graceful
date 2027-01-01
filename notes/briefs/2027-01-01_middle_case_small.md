# Brief: how small can the trees be before the large-tree method really fails?

1 Jan 2027 UTC, acting helm. Target: the conjecture for **every** tree. Missing step: a method that works from a few dozen or a few hundred nodes on, not from an astronomical size. Model: Sonnet (programs and measurements).

**Idea.** Proofs for large trees place most of the tree at random and keep a reserve (single leaf edges, or short paths) that is fitted in at the end. The proofs need enormous sizes; the method itself may not. Find out from what size it works *in practice*, on which trees it fails first, and **which step fails.** That step is what a proof for all sizes has to replace.

**Before starting:** our own runs and solvers (README §49, `src/blurred/NO_STARS.md`, `src/blurred/SWITCHES.md`, `src/leafy`, the building game notes, ledger `tools/meet/FINDINGS.md`): take what exists, name it in the report. Folz's §§13–16 and his Propositions 1.5, 1.6 for the reserve idea ([paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf); read only; write your own program from the description, copy no code).

**Do**
1. A rule-based builder: place everything but a reserve, then finish by exchanges *inside the reserve only*. No general search, no solver; a fixed number of restarts, written down beforehand.
2. Coarse first: n = 50, 100, 200, 400, 1000; random trees, random trees of degree at most 3, and the awkward ones (few leaves, many leaves at few nodes, equal legs, binary, broom-like, the trees on which older rules failed). Expected result written before the run.
3. For each kind: the size at which it works nearly always; what the failures have in common (sizes of reserve, lengths left over, parity).
4. The smallest reserve that suffices, as a function of n. **Is there a fixed reserve (say 10 edges) that always finishes?** If so, state that as a one-sentence candidate for an induction and try to kill it: all trees to 12 or so nodes, then big ones.

**Ends the attempt if** the needed reserve grows with n on every kind of tree, or success at 100 nodes depends on luck with no pattern. **Report** `src/reserve/REPORT.md`, with one picture of a real small tree with its reserve coloured, beside its linear diagram. Runs of about a minute, in parallel parts.
