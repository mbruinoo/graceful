# Brief: referee A for the caterpillar theorem (target A)

Launched by the helm, 23 Dec 2026. Serves target A in `notes/target.md`.

**What is refereed.** `src/catpos/WRITEUP.md` section 3 (the step) and section 4 (the consequence by joining):
in an evenly leafed caterpillar with 16 or more nodes every node takes every place of its side in some
alpha-labelling. One writer, not refereed. Ledger row 225.

**Missing step.** A second reader has not attacked the two lemmas, and the base for side difference 2
(sizes 21 to 53) rests on one program.

**Job (referee A: attack, do not repair).**
1. Attack the two lemmas of section 3; the writer names the weak points: the case t smaller than R_x, and the
   bound on piece sizes. Look for a caterpillar in the class where the induction asks a half for a demand the
   base does not supply.
2. Write your own program, from the wording of the statement only, for the base with difference 2 (21 to 53
   nodes), and for the theorem itself on every caterpillar of the class at as many sizes as is cheap (16 up).
   Do not read the writer's code first.
3. Check that the class in the statement is the class the proof uses (the three conditions, "every stretch").
4. Section 4: is every hypothesis of Kotzig's joining rule (Kotzig 1973 Lemma 5; README section 39) met?

**What ends the attempt.** A counterexample or a gap you cannot close (say exactly where), or: no gap found and
the second program agrees. Then reader B writes the clean proof.

**Hits from our notes and the literature.** Ledger rows 220 (interim), 221 (Kotzig 1973: Lemma 8 / Remark 12
pass a place to the far end of an attached path for k greater than 2d, k not 4d+1; Theorem 4 for path ends),
206/218 (Cattell 2007 Thm 2 and its two missing cases), 215 (Flandrin, Fournier, Germa 1983). Writer's two
literature searches found no such statement. `src/catpos/tables/`, scratch run "catpos" (17 rows).

**A fifth for your own lead.** The writer's lead: labellings that split into two pieces each using one solid
block of lengths while their nodes interleave (17 of 164 at 16 nodes). If the attack finishes early, say whether
that is a known wider joining rule.

Scratch store allowed (`tools/scratch`; tree names and counters only, nothing personal):
`export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`.
Report to `tools/meet/referee/catpos_A.md`, push to `claude/youthful-keller-1aenwz` (pull first, no rebase), then
message the parent. Nothing to `main`.
