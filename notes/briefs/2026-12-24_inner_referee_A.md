# Brief: referee A on INNER2.md §1 (the cut for an inner node)

**Target served.** Option A, caterpillar line, Conjecture H. **Missing step named by the worker:** Lemma 1 and
Lemma 2 of `src/catpos/INNER2.md` are argued by hand from Statement N (Proved) for n ≥ 55 and read by nobody;
parity exceptions are not treated by hand; case (b) (v near a spine end) rests on "three pieces by A′ are enough",
for which no reason is known (ledger row 259).

**Your job.** (1) Attack §1 line by line; smallest counterexample or "holds" per step; say exactly which parity
cases the hand argument skips and whether they bite. (2) Your own program, no shared code: follow Lemma 1's cut
literally on random and adversarial words at 55 to 300 nodes, spine nodes AND leaves (the worker counted spine
nodes only), and report what share Lemma 2's two leftover types really account for. (3) Case (b): try to break
"three pieces are enough" with families built for it at 100 to 400 nodes; if the number of pieces needed grows
with n, say so plainly, since that ends the route. (4) Verdict.

**Ends the attempt if:** a counterexample to Lemma 1 with no local repair, or the piece count in (3) grows with n.
**Search done.** Own notes: `INNER.md`, `INNER2.md`, `aprime_24dec.md`, `base_A.md`, `HALF.md`, `TAIL.md`, rows 249
to 259. Literature as in `notes/briefs/2026-12-24_inner_node.md`. No novelty claim.
**Size.** Half a usage window, at most 2 subagents, stop and report at the limit; a fifth for your own lead.
Output: `tools/meet/referee/inner_A.md`, programs under `tools/meet/referee/inner_A/`.
