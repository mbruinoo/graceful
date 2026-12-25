# Brief: referee A on INNER4.md (Conjecture H for n ≥ 14,000)

**Target served.** Option A, caterpillar line, Conjecture H. **State.** `src/catpos/INNER4.md` (row 270): a
complete computer-assisted argument, unrefereed, using A′-26, N, U2 (Proved). The writer found four slips of its
own late and names §3 (parity) and `sizes.py` as the likeliest places for another. The earlier outline (INNER3) had
three false lines (row 268). **Missing step:** an attack.

**Your job.** (1) Line by line: every layout's conditions in the printed table re-derived from the joining rule
(which side B, X, M count on; which end of each piece is asked for; rounding of every hypothesis). (2) The size
part with your own program, no shared code: build the inequalities from YOUR derivation, then either reproduce
the closure for t ≥ 900 or find a slab that does not close. Floating-point linear programs are not a proof as
they stand: check the dual certificates in exact rational arithmetic (or interval arithmetic) on your side, and
say whether the writer's re-bounding is sound. (3) t < 900 and the bound n ≥ 13,965: re-derive. (4) Lemmas 1 to 3
by your own programs (they share `pieces.h`). (5) Parity section: attack it; 1^k pieces, pieces ending in bare
steps, words with a single two-neighbour node. (6) Leaves: the writer says they are not in exact arithmetic;
say what is missing. (7) Follow the printed text literally (no extra modes) on adversarial families at 14,000 to
40,000 nodes where feasible and at 143 to 3,000; build and test labellings from the definition at the sizes you
can. (8) Verdict: stands / stands with repairs / outline / Fails, and the exact list of lines to fix.

**Ends the attempt if:** a pair (word, node, place) with n ≥ 14,000 that the text does not reach and no listed
layout reaches; or a certificate that is not valid in exact arithmetic with no nearby valid one.
**Search done.** `INNER3.md`, `inner3_A.md`, `INNER4.md`, `aprime26_25dec.md`, `surplus2_25dec.md`, rows 255 to 270.
No novelty claim. **Own lead.** A fifth (lowering 14,000). **Size.** One usage window, at most 3 subagents; at the
limit stop and report. Output `tools/meet/referee/inner4_A.md`, programs `inner4_A/`. Scratch store allowed (tree
names and counters only, nothing personal). No sum masks or packed words above 64.
