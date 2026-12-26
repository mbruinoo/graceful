# Brief: reader B, α-labellings of all lobsters with at most 3 edges per node (26 Dec 2026)

**Target** A (`notes/target.md`): trees with at most 3 edges per node; lobsters after caterpillars.

**Missing step.** Statement: every lobster with at most 3 edges per node and at least 3 nodes has an α-labelling, except `0PL`, `0CL`, `LCL`, `00CL`, `0PCL` (8, 9, 10, 10, 12 nodes) and `(0P)^k 0` with k odd (4k+3 nodes). Written as the "own lead" of `tools/meet/referee/younso_table_check.md` (row 309). Referee A (`tools/meet/referee/subcubic_lobster_alpha_A.md`) found it stands with one repair: the finiteness of the left-over words with `L` or `C` must also rule out a loop over `0`, `P` followed by an `L` or `C` (`work_subcubic_alpha_A/finite.py`). It counts only when reader B writes the clean proof in one file and B's own check passes.

**Task.** Write `notes/proofs/subcubic_lobster_alpha_26dec.md`: statement; why every such lobster is a word; the ring step with the gap and the exit measured from the outer end *of its own side*; rows as finite data; the closure as a statement about a finite graph, with the repair; the 61 left-over words that do have an α-labelling; the family over `0`, `P` (blocks to 9 letters); the parity argument; the corollary for Question 6.2.1 of Brinkmann et al. (lobsters from 15 nodes on: state and argue which lobsters have the parity property). Tie each step to an argument or a named computation. Your own check, in `notes/proofs/check_subcubic_lobster_alpha/`: a short verifier that reads stored rows, tests each from the definition, and redoes closure, finiteness and the family. Read neither `closure.py` nor `alpha_left.py` before it runs. For the five trees, a complete search by a **different** plan from the two existing ones (both make the edge sums 0, 1, 2, … in turn): for instance, label the nodes one by one.

**Ends when:** proof complete and your check passes, or a step fails (which step, smallest lobster).

**Prior hits.** Younso, hexagon 2611.01156v1 (ring lemma, ports, table for graceful; his table not seen): credit the method; Brinkmann, Crevals, Mélot, Rylands, Steffen 2012 (Thm 1.1, Question 6.2.1, counts to 36 nodes); Luiz, Campos, Richter 2019 (α for part of the class); README §35; `src/lobster/DEG3.md` (Statement D). Tables: scratch store `deg3rows/refA_*.gz` (referee) and `t6.gz`, `ta.gz`, `zpr.gz`, `subr.gz`, `whole.gz` (writer); formats at the top of `rows.cpp` and `gen.cpp`.

**Own lead (a fifth).** Fewer rows: blocks of 5 letters or exits 0 to 2 alone leave infinitely many words, but how few of the rows with 6 letters suffice? A table small enough to print would let a stranger check it.

**Size.** One session, at most 2 helpers. Branch `claude/youthful-keller-1aenwz` only; pull before push; no binaries or raw logs; never write Proved (report, the helm enters it). Report once to the parent with send_message.
