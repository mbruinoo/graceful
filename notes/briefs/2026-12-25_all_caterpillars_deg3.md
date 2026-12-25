# Brief: every caterpillar with at most 3 edges per node (drop "no three bare in a row", lower 14,000)

**Target served.** Option A. **State.** `notes/proofs/inner_25dec.md` (Proved): class C (at most 3 edges per
node, no three bare spine nodes in a row), n ≥ 14,000: every node takes every place of its side, one parity
exception. Two restrictions remain inside caterpillars of maximum degree 3: (i) runs of three or more bare spine
nodes; (ii) sizes 25 to 13,999 outside the one-ahead and two-ahead classes.

**Hits of the search.** Paths are the all-bare case: Cattell 2007 Thm 2 and the α-version there (which vertices
of a path take which places in α-labellings; exceptions exist, e.g. Rosa 1977: centre of P₅); so long bare runs
are where α is most restrictive, and the statement must change form there (README §42, `HALF.md` scan, row 266:
at 24 nodes 8 joint demands impossible; `wide_A.md` §6: among all caterpillars with max degree 3 at 16 to 24
nodes the only ones that miss a place, parity aside, are the paths of 17 and 21 nodes). Luiz 2018 Lemma 4.10:
fourteen near-path families with fixed end places. Leads on record: slopes 0.24 and 0.22 (Tail Lemmas close, rows
264, 265, 269); n ≥ 12,500 by the same proof (row 272); true start seems 90 to 140 (rows 267, 270).

**Missing steps.** (a) The right statement with bare runs allowed: scan all caterpillars of max degree 3 at 25 to
34 nodes (every node, every place, α), then samples to 200 with long bare runs; find what replaces "every place"
(a parity rule per run? a bounded exception list?) and whether A′, N and the direct cut go through when pieces
may contain 000. (b) Lowering 14,000: where does the size come from in `inner_25dec.md` (§ on t < 900), and what
does slope 0.22 or 0.24, or a third long piece, buy? Aim: a start below 1,000 with the base then computable, or a
plain reason why not.

**Ends the attempt if:** with bare runs allowed, the set of impossible (node, place) pairs grows without a rule
through 34 nodes; for (b), if no variant brings the start under about 2,000.
**Tables.** Scratch store first (`catpos/slope/pairs32.bin.gz`: every pair to 32 nodes in class C); add yours
(tree names and counters only, nothing personal). **Own lead.** A fifth. **Size.** One usage window, at most 3
subagents; at the limit stop and report. Output `src/catpos/ALLCAT.md`, programs `src/catpos/allcat/`, one
picture for the author. No sum masks or packed words above 64. No novelty claim.
