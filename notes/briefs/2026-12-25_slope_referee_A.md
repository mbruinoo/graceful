# Brief: referee A on A′-26 (`src/catpos/SLOPE.md`)

**Target served.** Option A, caterpillar line, Conjecture H: the inner-node layout (`src/catpos/THREE.md`) needs
A′ with a smaller slope than the proved 8/25. **State.** Writer's final: ledger row 264. **Missing step:** nobody
but the writer has read the new size table; the base has one program lineage; the second Tail Lemma program ran
only at 28 and 29 nodes.

**Your job: attack.** (1) The hand part against the proved text (`notes/proofs/aprime_24dec.md` §3, §5): every
inequality whose sizes changed, smallest counterexample or "holds"; check the induction calls pieces only at sizes
where A′-26 or the q ≥ 4 range is available. (2) Your own program, no shared code, for the Tail Lemma at 28 to 35
nodes and for the base 27 to 84 nodes (own reduction, own leftover list; compare counts with the writer's table
`catpos/slope/left26.txt.gz` in the scratch store only after yours is made). (3) Follow the text literally at 85
to 300 nodes, random and adversarial words; build and test labellings from the definition. (4) No sum masks or
packed words above 64 (`src/catpos/MASK.md`). (5) Verdict: stands / stands with repairs / Fails.

**Ends the attempt if:** an allowed demand at or above the threshold that is impossible, at any size.
**Search done.** `SLOPE.md`, `aprime_24dec.md`, `base_A.md`, `BASE.md`, `THREE.md`, rows 249 to 264. No novelty claim.
**Own lead.** A fifth (the writer's lead on slope 0.24 is a candidate). **Size.** One usage window, at most 3
subagents; at the limit stop and report. Output `tools/meet/referee/slope_A.md`, programs `slope_A/`. Scratch
store allowed (tree names and counters only, nothing personal).
