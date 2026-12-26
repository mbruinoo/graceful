# Brief: reader B on the inner-node theorem (Conjecture H for n ≥ 14,000)

**Target served.** Option A, caterpillar line: Conjecture H with an explicit size. **State.** Writer
`src/catpos/INNER4.md` (row 270); referee A `tools/meet/referee/inner4_A.md`: stands with repairs, six lines to
fix (row 271). Ingredients, all Proved: A′-26 (`notes/proofs/aprime26_25dec.md`), Statement N
(`notes/proofs/aprime_24dec.md` §8), Theorem U2 (`notes/proofs/surplus2_25dec.md`).
**Missing step:** the clean, repaired proof in one file, with your own check (Proved rule, CLAUDE.md).

**Your job.** Write `notes/proofs/inner_25dec.md`, self-contained: the statement with n₀ (14,000; do not chase
12,500 unless it costs nothing), the joining rule, the layouts with conditions derived (sides named correctly),
Lemmas 1 to 3 as exact finite statements with the programs behind each, the parity section in the referee's
repaired form, the size argument, the small-t bound counted honestly, leaves, a Words table, and a list of every
computed fact with the two separate programs that give it. Then your own check, `notes/proofs/check_inner/`:
(a) a program following YOUR printed text literally, no extra modes, on random and adversarial words at 14,000 to
40,000 nodes and at smaller sizes for comparison; (b) the size certificates verified in exact rational arithmetic
by a short verifier of your own that reads certificates and does not search; (c) Lemma 3 for t = 61 to 899, which
has only the writer's program: a second program, or say plainly it has one; (d) labellings built and tested from
the definition at the largest sizes you can reach, and say what that size is; (e) a cold read of the hand parts
by a subagent that has not seen the sources.

**Ends the attempt if:** a line you cannot make rigorous; a certificate that fails exactly; a computed fact with
one program and no cheap second. Say which, exactly; do not round up.
**Search done.** Rows 255 to 271; `INNER3.md`, `inner3_A.md` for the errors already found. No novelty claim.
**Own lead.** A fifth. **Size.** One usage window, at most 3 subagents; at the limit stop and report. Scratch
store allowed (tree names and counters only, nothing personal). No sum masks or packed words above 64. One picture
for the author if the statement's picture should change. End with "proof complete, my check passes" or what is
missing.
