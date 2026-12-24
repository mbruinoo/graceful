# Brief: a hand argument for the three-piece recipe (inner node, case (b))

**Target served.** Option A, caterpillar line, Conjecture H (`src/catpos/HALF.md`).

**Where things stand.** Proved: A′ (one spine end on 0 or 1, the other on any q ≥ μ(n)) and N (far end on every
place, near end free); `notes/proofs/aprime_24dec.md`. Holding under referee A, not Proved: Lemma 1 and Lemma 2 of
`src/catpos/INNER2.md` (one cut reaches every pair (spine node v, place) except (a) at most 6 middle nodes,
(b) v near a spine end whose end half is poor in nodes of v's side, and two parity cases;
`tools/meet/referee/inner_A.md`). **Observation:** in case (b) three pieces by A′ are always enough (0 missed to
406 nodes; two pieces fail at every size; modest slack in μ).

**Missing step, exactly.** A hand argument that in case (b) a fixed layout always fits. Start from referee A's
recipe (inner_A.md, own lead): three LONG pieces, M1 with v at an end, M2 to its right and below, M3 right of
that and above, then X and Y by N; 24 of 24 sampled hard pairs at 300 nodes. Equivalent target, if it is easier:
a statement that places BOTH ends of a piece at chosen places (the next statement after A′ and N), strong enough
for case (b).

**What to do.**
1. Write the recipe's inequalities: for word w, node v, place t, which cut points make the five pieces' demands
   allowed (A′ for M1 to M3 with their thresholds μ, N for X and Y). Test the inequalities as written, by program,
   on case (b) pairs at 100 to 400 nodes; the program must follow the text, not search.
2. Prove that the inequalities always have a solution from some size on, or find the family where they do not.
   Throw adversarial families at it (nearly all-leafed, side switches, long poor ends) at 200 to 800 nodes.
3. Cases (a) and the two parity cases: say what each needs; close what is cheap, name what is not.
4. Say from which size the whole argument would run and what base it leaves (25 nodes up to that size).

**Ends the attempt if:** the recipe needs a number of pieces that grows with n; or its inequalities fail on a
family that persists with n and no fixed variant repairs it.

**Search done before launch.** Own notes: `INNER.md`, `INNER2.md`, `inner_A.md`, `aprime_24dec.md` (§5 for the
house form of a cut lemma, §8 for N), `base_A.md`, `SUM.md` §4 (zigzag layout, `fromaxis.cpp`), `HALF.md`,
`TAIL.md`, ledger rows 249 to 261. Literature: Flandrin, Fournier, Germa 1983 (paths; their strong form of
Theorem 2 fixes a condition at an end while moving an inner vertex); Cattell 2007; Kotzig 1973 Lemma 5; Luiz,
Campos, Richter 2020. Nothing found stating a both-ends result for caterpillars. No novelty claim.

**Tables.** Scratch store first (`tools/scratch/scratch.py`, `export
SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`; tree names and counters only, nothing personal).
**Own lead.** A fifth. **Size.** One usage window; at most 3 subagents; at the limit stop and report, do not
retry. Output `src/catpos/THREE.md`, a picture for the author of the recipe on one tree (`figures/`, script in
`src/figs/`, plain vocabulary, no coined handles on the image). Pull before push; nothing to `main`; report by
send_message; exact status words.
