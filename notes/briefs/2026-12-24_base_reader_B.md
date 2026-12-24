# Brief: reader B on Statement A′ (write the clean proof; it counts only if your own check passes)

**Target served.** Option A (`notes/target.md`), caterpillar line, towards Conjecture H (`src/catpos/HALF.md`).

**Statement A′.** Caterpillars with at most 3 edges per node and no three bare spine nodes in a row, n ≥ 28: with
one spine end on place 0 or 1, the other spine end takes every place q ≥ μ(n) = ⌊8n/25⌋ − 3 of its side in an
α-labelling, parity-excluded demands aside (q ≥ 4 at 18 to 27 nodes).

**State of play.** Worker: `src/catpos/SUM.md`, `BASE.md`, `SUM_PARITY.md`. Referee A: `tools/meet/referee/sum_A.md`
and `base_A.md`: stands with repairs, no counterexample (ledger rows 249 to 252). Repairs known: "no 0 0 0" must
be in the lemma; the parity rule (referee's §2); T4 added to T1 to T3; beyond 900 nodes 3 nodes to spare, not 5;
in the referee's own parity argument the place-2 cut must be used for every b ≥ 11.

**Your job (reader B under the Proved rule in CLAUDE.md).** Write the clean, corrected proof of A′ in ONE file,
`notes/proofs/aprime_24dec.md`, in the house form of `notes/proofs/wide_24dec.md`: statement, definitions (parity
rule stated once, exactly), the joining rule (Kotzig 1973, Lemma 5; Classical, one line of credit), the cut lemma
with Case 1, Case 2 and the parity moves as one argument, and the base. Do not copy an argument you have not
checked; where the two write-ups differ, decide and say why. Then run your own check: your own program for the
base 18 to 107 nodes (separate from both the worker's and the referee's; you may read their reports but write the
code yourself), and the family F labelled as far as the proof needs. State exactly from which size the proof is
by hand and which sizes rest on programs. Verdict line at the top: "proof complete, my check passes" or what
fails. Draw one picture for the author (`figures/aprime_cuts.png`, script in `src/figs/`), plain vocabulary.

**Ends the attempt if:** a step you cannot make true by a local repair; say which, with the smallest example.

**Search done before launch.** Own notes as above plus `LEMMA2.md`, `wide_24dec.md`, `sameside_24dec.md`.
Literature: Cattell 2007; Flandrin, Fournier, Germa 1983; Kotzig 1973; Luiz, Campos, Richter 2020; Chung and
Hwang 1981. Nothing found stating a result of this shape; no novelty claim, and do not make one.

**Own lead.** About a fifth: the step from A′ to "every node takes every place" fails for an INNER node when v is
always at the end of a piece (referee's lead); a statement about a node inside a piece is wanted.
**Size.** One usage window; at most 3 subagents; on the limit stop and report, do not retry. Scratch store allowed
(tree names and counters only, nothing personal). Pull before push. Nothing to `main`. Report by send_message.
