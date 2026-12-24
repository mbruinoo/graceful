# Brief: referee A on Theorem U2 (surplus 2, "two ahead")

**Target served.** Option A, caterpillar line. **Statement** (`src/catpos/SURPLUS2.md`): caterpillar, n ≥ 16, at
most 3 edges at every node, no three marked (bare) spine nodes in a row, sides nameable so that in every stretch
the marked nodes of one side exceed the other's by at most 2. Then every node takes every place of its side in an
α-labelling, with the one parity exception. Hand part: a cut always exists from 65 nodes, both pieces large enough
from 98; computed part 16 to 97 nodes, nothing open. **Conjecture** until you, a second program set and reader B.

**Your job (referee A under the Proved rule in CLAUDE.md): attack.**
1. Line by line, against the proved surplus-1 version (`notes/proofs/wide_24dec.md`, `src/catpos/LEMMA2.md`,
   `tools/meet/referee/wide_A.md`): the writer names the weakest points as §2 (the changed branches of the cut
   lemma) and the hand-over between `fill.cpp` and the window check from 63 nodes on. Smallest counterexample or
   "holds" per step.
2. A second program set for 31 to 97 nodes with its OWN cuts and its OWN list of demands. The writer's `mid.cpp`
   now borrows reader B's search routine from 50 nodes on, so nothing of the writer's or of B's search may be
   reused; B's class test may be read. Check 16 to 30 by plain search where feasible.
3. Program hygiene, learned today (`src/catpos/MASK.md`, `notes/proofs/check_wide/mask65/README.md`): a 64-bit
   mask fails from 65 nodes (64 sums) and a word kept in 64 bits fails above 64 letters. Your programs must be
   safe to 97 nodes and must test every labelling from the definition without masks. Say how.
4. Verdict: stands / stands with these repairs / Fails (smallest counterexample).

**Ends the attempt if:** a word and demand the statement covers that cannot be met, or a gap in the cut lemma no
local repair removes.
**Search done.** Own notes as above plus `HALF.md` (margin β + 16, row 246), ledger rows 236, 244 to 248, 256, 260.
Literature: Kotzig 1973 Lemma 5; Luiz, Campos, Richter 2020 Conjecture 2; Chung and Hwang 1981 (overlap at one
tree). No novelty claim. **Context:** a separate line with no side condition (A′ and N, Proved 24 Dec) may
overtake this ladder; that does not change your job.
**Own lead.** A fifth. **Size.** One usage window; at most 3 subagents; at the limit stop and report. Output
`tools/meet/referee/surplus2_A.md`, programs under `tools/meet/referee/surplus2_A/`. Scratch store allowed (tree
names and counters only, nothing personal). Pull before push; nothing to `main`; report by send_message.
