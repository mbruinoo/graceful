# Brief: the inner node (Candidate V′), towards Conjecture H

**Target served.** Option A (`notes/target.md`), caterpillar line. Statement A′ is Proved (README §42, ledger rows
249 to 254): the two spine ends, no side condition. Conjecture H (`src/catpos/HALF.md`) wants every node.

**Missing step, exactly.** A demand about a spine node v INSIDE a piece that (a) is true, (b) reproduces itself
under one cut (with A′ and Statement N as helpers), (c) gives every place of v. Candidate V′
(`src/catpos/INNER.md`, ledger row 255): near end on place 0 or 1, v on any place t ≥ τ(n) of its side, parity and
cases near the ends aside. Known: V′ + A′ + N give all but about 0.4 percent of pairs by one cut; V′ does not yet
give V′ (30 / 16.5 / 8.9 percent missing at 100 / 200 / 400 nodes, halving as n doubles: losses near the spine
ends). Those counts ignore parity and build no labellings.

**What to do.**
1. Truth first: V′ at 24 to 28 nodes for all words, parity rule built in (the rule of `notes/proofs/aprime_24dec.md`
   §2, extended to v as needed; say exactly how). Expected answer written before the run.
2. v within about 25 nodes of a spine end: tables, in the manner of B's Tail Lemma; then recount one cut WITH
   parity and with labellings built on a sample. Does V′ (plus tail tables, A′, N) now reproduce itself?
3. If yes: write the cut lemma by hand in the form of `aprime_24dec.md` §5 and name the base. If no: say what the
   surviving losses look like and write the next candidate (two anchored nodes? a window for the near end?).
4. Statement N (`aprime_24dec.md` §8) is a Conjecture with one reader and one program and is used here: do not
   referee it, but list exactly which instances of it you use.

**Ends the attempt if:** V′ is false on a family that grows with n; or the share not reproduced by one cut stops
falling when tail tables are added; or the number of anchored nodes needed grows with n.

**Search done before launch.** Own: `INNER.md`, `SUM.md` §4 (zigzag layout; `fromaxis.cpp`), `BASE.md`,
`aprime_24dec.md`, `base_A.md` (the referee's lead: v at the end of a piece reaches about three quarters),
`HALF.md`, `TAIL.md`, `LEMMA2.md`, ledger rows 244 to 255. Literature: Cattell 2007 (every place of a path node in
α-labellings); Flandrin, Fournier, Germa 1983 (paths, graceful; their proof also fixes an end and moves an inner
vertex, Theorem 2 strong form with condition (c), worth a look for the shape of the hypothesis; private
translation exists, not in the repository); Kotzig 1973 Lemma 5; Luiz, Campos, Richter 2020. No novelty claim.

**Tables.** Scratch store first (`tools/scratch/scratch.py`, `export
SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`; tree names and counters only, nothing personal).
**Own lead.** A fifth of the unit. **Size.** One usage window; at most 3 subagents; at the limit stop and report.
Output `src/catpos/INNER2.md`; a picture for the author of whatever statement survives. Pull before push; nothing
to `main`; report by send_message; exact status words.
