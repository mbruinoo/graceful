# Brief: all long class K lobsters by a kept set of states (26 Dec 2026)

To: the session that found the lead (referee A on the lobster tails), while it is alive.

**Target** (`notes/target.md`): A, trees with at most 3 edges per node; lobsters.

**The lead** (`tools/meet/referee/lobster_tails_A.md` §4; ledger row 288, Observation, one program): with blocks of 16 nodes there is a set of 38 hole-free states that can be kept for ever whatever letters 0, 1, 2 the two strands read (no 000). So the middle of every long class K lobster can be built upwards without getting stuck.

**Missing steps, in this order.**
1. *Top* (the risky one): from each of the 38 states, close every remaining middle of bounded size. Parity may forbid closing from some states when only 1 1 1 ... or 2 0 2 0 ... remains; the set was found without regard to that. If the set must shrink to states that can always close (or the statement must carry a parity condition), find the largest sub-set that is still kept for ever and say what statement it supports.
2. *Bottom*: from the two spine ends on places p, q, reach a state of the set. Say for which (p, q).
3. A second program for the set and the closing table, sharing no code with the first.

**Ends when:** either a precise all-sizes statement for class K (with which end places, from which size, with which exceptions) is written with every step tied to an argument or a named finite computation, ready for a referee; or step 1 fails, in which case report the obstructing states and the smallest lobster that shows it. Remember the family with no α-labelling at all (Brinkmann et al. 2012 Thm 1.1; k odd legs, 4k+3 nodes): the statement must exclude it, and it is a ready test of the parity handling.

**Prior hits.** Own notes: `src/lobster/TAILS.md` (the one-block case), `src/catpos/` and `notes/proofs/inner_25dec.md` (caterpillar analogue, done by cuts and size bounds, not states). Literature: McGill and Ollis 2019, Thm 3.2 (`notes/literature_inner_25dec.md` §9) count α-labellings of paths by a transfer matrix over finitely many "types": the same form of argument, for paths only, counting not prescribing; Abrham and Kotzig 1990 (not in hand). No such argument for lobsters or caterpillars with leaves was found in the searches of 25 and 26 Dec. Not searched under automata or transfer-matrix names beyond that: spend a few minutes on arXiv before writing "new".

**Size.** One session, at most 2 helpers; about a fifth for your own lead. Keep the tables in the scratch store (`lobster/`; tree names and counters only, nothing personal) and say how to rebuild them. Write-up in `src/lobster/ANYLETTERS.md` with a Words table. Status words as in CLAUDE.md; do not write Proved.
