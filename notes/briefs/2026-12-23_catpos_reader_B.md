# Brief: reader B for the caterpillar theorem (target A)

Launched by the helm, 23 Dec 2026. Serves target A in `notes/target.md`. Ledger rows 225, 226.

**State.** `src/catpos/WRITEUP.md` sections 3 and 4: every node of an evenly leafed caterpillar with 16 or more
nodes takes every place of its side in some alpha-labelling; so two such joined by any edge have an
alpha-labelling. Referee A (`tools/meet/referee/catpos_A.md`) found no gap and confirmed the base with its own
program (difference 2, 21 to 53 nodes; difference 1, 17 to 42).

**Missing step.** Under the rule of 23 Dec a result is Proved only when reader B writes the clean, corrected
proof in one file and B's own check passes.

**Job.**
1. Write the proof from scratch in `notes/proofs/catpos_23dec.md`: statement, definitions, the two lemmas, the
   induction, the base (what is computed, by which programs, with commands), the consequence by joining. One file
   a person can read without the write-up. Take referee A's three wording points: the class is a condition on a
   spine word and a tree has up to four, so "some spine word in W(2)"; Kotzig 1973 has been read (row 221;
   joining rule = Lemma 5, p. 273); the difference-2 base now has a second program.
2. Your own check, in `notes/proofs/check_catpos/`: a program written from YOUR file's statement that tests the
   theorem and each lemma as stated, on every caterpillar of the class at small sizes and on random large ones.
   You may reuse the base tables only after reproducing a sample of them.
3. If you have to change a statement to make the proof go through, say exactly what changed and why.
4. Open with a Words table (handle, plain meaning, small example).

**What ends the attempt.** Your check passes on your file: tell the helm, it is marked Proved. Or you find a
gap: say exactly where; it stays Argued.

**Hits.** Rows 220, 221, 225; Kotzig 1973 Thm 4, Lemma 5, Lemma 8 with Remark 12; Cattell 2007 Thm 2 with its
two missing cases (rows 206, 218); Koh, Rogers, Tan 1980 Thm 5 for the outside-in layout (row 214).

**A fifth for your own lead.** Does the proof go through for a wider class with the same lemmas (difference 3;
two leaves per spine node)? One paragraph, tested, no more.

Scratch store allowed (`tools/scratch`; tree names and counters only, nothing personal):
`export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`.
Push to `claude/youthful-keller-1aenwz` (pull first, no rebase), then message the parent. Nothing to `main`.
