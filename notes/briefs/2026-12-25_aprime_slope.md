# Brief: A′ with a smaller slope (0.26, fallback 0.28)

**Target served.** Option A, caterpillar line, Conjecture H. **Why:** `src/catpos/THREE.md` (ledger row 262): the
inner-node layout X, B, M2, (M3), Y Fails with A′ at the proved slope 8/25 and has room only with a smaller one;
every later step gains room from it. The slope is set by the base sizes, not by the argument: the one-cut walk
closes every demand from 74 nodes at 0.26 and from 97 at 0.24.

**Statement to establish (A′-26).** As A′ (`notes/proofs/aprime_24dec.md` §1), with μ(n) replaced by
⌊26n/100⌋ − c for the best constant c you can carry, from the least n₀ you can carry. If 0.26 costs a base that
does not close, settle for 0.28 and say so. A two-level statement is fine (slope 8/25 below n₀, 0.26 from n₀),
if the induction closes with it: check that the cut lemma only calls pieces at sizes where the slope it needs is
available.

**Missing step, exactly.** (1) Re-run the hand part (§5 cut lemma, §3 Tail Lemma) with the new slope: which
inequalities change, from what size, and how long the tail pieces must now be. (2) The base between the old
theorem and n₀, every word, by the walk plus search for leftovers. (3) Program hygiene: no 64-bit masks or words
above 64 (`src/catpos/MASK.md`); every labelling tested from the definition.

**Ends the attempt if:** a demand with q ≥ the new threshold that is impossible at a size the hand part needs
(give it), or the base cost exceeds one window with no sign of closing; then report the best slope that does close.
**Search done.** Own notes: `aprime_24dec.md`, `BASE.md`, `SUM.md`, `base_A.md`, `THREE.md` §§ on slope,
`inner_A.md` (slack test at 0.34n and 0.36n), rows 249 to 262. Literature as in
`notes/briefs/2026-12-24_exact_sum.md`. No novelty claim.
**Tables.** Scratch store first; put the leftover-demand table there (tree names and counters only, nothing
personal). **Own lead.** A fifth. **Size.** One usage window, at most 3 subagents; at the limit stop and report.
Output `src/catpos/SLOPE.md`, programs `src/catpos/slope/`. This is the writer's unit; referee A and reader B follow.
