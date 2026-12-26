# Brief: referee A on BASE.md (Statement A′, base and cut lemma)

**Target served.** Option A (`notes/target.md`), caterpillar line, Conjecture H (`src/catpos/HALF.md`).

**What is to be attacked.** `src/catpos/BASE.md`: Statement A′ (no three bare spine nodes in a row; one spine end
on place 0 or 1, the other on any q ≥ μ(n) = ⌊8n/25⌋ − 3 of its side; parity-excluded demands aside; n ≥ 28).
Claimed: complete by program for all words at 28 to 107 nodes; cut lemma from 96 nodes, Case 2 by program for 97
to 900 nodes and by hand beyond. One program only so far; the worker lists its own weak points at the end.

**Your job (referee A; you already know SUM.md and wrote `tools/meet/referee/sum_A.md`).**
1. A second, separate program for the base, 28 to 107 nodes, sharing no code, no tables and no parity routine with
   the worker's (use your own parity rule from sum_A.md §2; if the two rules differ anywhere, that is a finding).
   The worker's reduction "a cut depends only on the beginning of the word, the sizes and q" is itself a claim:
   test it directly on full words at sizes where listing is possible, and by random full words above.
2. The 41,867 leftover cases at 28 to 43 nodes and the one at 49: re-derive the list yourself and check each
   labelling from the definition.
3. The cut lemma from 96 nodes: line by line; Case 2's stop at endings of 30 nodes and the hand estimate beyond
   900 are the named weak points. Smallest counterexample or "holds" for each step.
4. The parity moves T1 to T4 inside the lemma: your §4 and the worker's `SUM_PARITY.md` are two hand arguments
   with no reader. Compare them against each other and say where they differ.
5. Verdict: stands / stands with these repairs / Fails (smallest counterexample).

**Ends the attempt if:** a word and demand at 28 to 107 nodes that A′ covers and that cannot be met, or a gap in
the cut lemma that no one-line repair removes.

**Search done before launch.** Own notes: `src/catpos/SUM.md`, `BASE.md`, `SUM_PARITY.md`, `HALF.md`,
`tools/meet/referee/sum_A.md`, ledger rows 244 to 251. Literature as in `notes/briefs/2026-12-24_exact_sum.md`.
No novelty claim.

**Own lead.** About a fifth: whether A′ gives "every node takes every place" (SUM.md §4) looks like the largest
hole before Conjecture H; a first opinion on it is welcome. **Size.** One usage window; at most 2 subagents; on
the limit stop and report. Output: `tools/meet/referee/base_A.md`, programs under `tools/meet/referee/base_A/`.
Scratch store allowed (tree names and counters only, nothing personal). Pull before push. Nothing to `main`.
