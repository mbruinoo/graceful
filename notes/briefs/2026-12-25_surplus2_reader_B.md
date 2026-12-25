# Brief: reader B on Theorem U2 (surplus 2)

**Target served.** Option A, caterpillar line. **State.** Writer: `src/catpos/SURPLUS2.md`. Referee A:
`tools/meet/referee/surplus2_A.md`, stands, no repair (ledger row 263). **Missing step:** under the Proved rule
(CLAUDE.md) reader B writes the clean proof in one file and it counts only if B's own check passes.

**Your job.** Write `notes/proofs/surplus2_25dec.md`: statement, definitions, the cut lemma with every branch,
the size bounds, the base, each computed fact with the two separate programs that give it, and a Words table. Model:
`notes/proofs/wide_24dec.md` (the surplus-1 proof of record). Use referee A's sharper facts where they shorten the
text (difference 5 in place of 8; the finite check that a cut exists from 65 nodes), saying which program gives
each. Then your own check, `notes/proofs/check_surplus2/`: a program that follows YOUR text literally at 98 to
300 nodes and builds labellings tested from the definition; and confirm that at every size 16 to 97 two programs
that share no code cover it (writer's and referee's; note that the writer's `mid.cpp` borrows the earlier reader's
search from 50 nodes, so say which pairs are truly separate, and add your own run where they are not). No 64-bit
sum masks or packed words above 64 (`src/catpos/MASK.md`).

**Ends the attempt if:** a step you cannot make rigorous, or a size with only one program and no cheap second.
Say which, exactly. **Search done.** Rows 236, 244 to 248, 256, 260, 263; literature as in the referee's brief.
No novelty claim. **Own lead.** A fifth (the referee's lead on words outside U2 is a candidate).
**Size.** One usage window, at most 3 subagents; at the limit stop and report. Scratch store allowed (tree names
and counters only, nothing personal). End with the line "proof complete, my check passes" or what is missing.
