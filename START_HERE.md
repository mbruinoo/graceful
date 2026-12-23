# Start here

A research notebook on the **Graceful Tree Conjecture**: can the n nodes of every tree get the numbers 0 to n − 1, all different, so that
the differences along the edges are 1 to n − 1, once each? **It is open, and nothing here proves it.** The home picture: nodes on a line, one arc per length.

**Target now** ([target.md](notes/target.md)): option A, trees with at most 3 edges per node. The slots Conjecture says that, from some size on, a simple
balance rule decides which places the root can take, with one known kind of exception. First unit, on caterpillars: ledger row 220, unfinished. Options C and B's first unit ended on 23 December 2026
(rows 213, 216). What is missing everywhere is an induction step; several statements that would imply the conjecture are only observed.

## Read these first

1. [CLAUDE.md](CLAUDE.md): how the author wants the work done.
2. [STATE.md](STATE.md), top part: what is settled, open, dead, unrefereed.
3. [note.md](notes/note_root_positions/note.md): the best short account of the main results, with proofs.
4. [README.md](README.md) §38 to §41: current candidates, slot sets, balance rule.
5. [target.md](notes/target.md): hypotheses, missing steps, what ends an attempt.
6. [backlog_23dec.md](notes/proofs/backlog_23dec.md): clean proofs of the latest results.
7. [audit_23dec.md](notes/audit_23dec.md): what has gone wrong in the way we work.
8. [LITERATURE.md](LITERATURE.md): what is known, and how much of each paper was read.
9. [GLOSSARY.md](GLOSSARY.md): every term, with a picture.
10. [INTUITION.md](INTUITION.md): the author's original idea.

## Status words

**Proved**: complete argument, checked under the rules in CLAUDE.md and the ledger. **Classical**: someone else's; cited. **Conjecture**: believed, with evidence.
**Observation**: true in every case checked; the bound is given. **Fails**: a counterexample is recorded.
"Argued" means written out but not yet refereed.

## Where things are

* Every claim and its fate: the [ledger](tools/meet/FINDINGS.md). Later rows correct earlier ones.
* Has this been tried? [notes/INDEX.md](notes/INDEX.md), then README §7 for failures.
* Write-ups and tables: `src/<unit>/WRITEUP.md` and `src/<unit>/tables/`. A dated note at the top overrides the text below it.
* Referee reports: [tools/meet/referee](tools/meet/referee). Lean: [lean/README.md](lean/README.md). OEIS data: [oeis/A373721](oeis/A373721/README.md).

If `git pull` refuses with "unrelated histories", the clone is shallow: run `git fetch --unshallow`.
