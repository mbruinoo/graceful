# Brief: referee A on the lobster tail statement

**Target served.** Option A (at most 3 edges per node), lobsters. **Claim under attack** (`src/lobster/TAILS.md`,
ledger row 282; one writer, one program): the tail statement for all n ≥ 19, by (a) a cut into two shorter tails
for q ≥ 12 with a written n to n + 8 step, (b) labellings with a repeatable block of 8 arcs for q = 4 to 11 from
73 nodes, (c) direct search at 19 to 72 nodes.
**Hits.** Repeating a block inside an α-labelling: Kotzig 1973 (joining), Stanton and Zarnke 1973 and Koh, Rogers,
Tan 1980 (products), Barrientos 2025 (path-like moves, in our notes §7), McGill and Ollis 2019 Thm 3.2 (a state
determines its continuations: the closest printed relative of "same state, so the block repeats"; notes §9).
Parity: Brinkmann et al. 2012 Thm 1.1; Anick 2016 Thm 3. Own: `src/lobster/SCAN.md`, row 280.
**Do.** Attack, in this order: the step "same state, so the block repeats for ever" in (b) (write the state down
exactly; find what it omits); the parity-with-forcing lemma in (a); the n to n + 8 step. Write your own program
without reading the writer's: rebuild (c) at 19 to 40 nodes in full and sample to 72; for (b) take the writer's
stored labellings (scratch store `lobster/lob_tails.tgz`), insert the block 1, 2, 5 and 20 times with your own
code and test every result from the definition; look for a pair the statement promises and search calls
impossible. **Ends:** first counterexample or first false line that does not repair; or agreement.
**Own lead:** a fifth (for instance: does the block method work when the strands read any letters, i.e. all of
class K?). One window, at most 2 subagents. Output `tools/meet/referee/lobster_tails_A.md`. Scratch store
allowed (tree names and counters only, nothing personal). No packed words or sum masks above 64 bits.
