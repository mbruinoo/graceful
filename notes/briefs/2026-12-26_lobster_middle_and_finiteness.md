# Brief: the middle pairs, and why the block catalogue is finite (26 Dec 2026)

**Asked by the author** ("yes go for 2 and 3 now", items 2 and 3 of the helm's wish list). **Target** A (`notes/target.md`).

## The two missing steps

**(M) A tool for the middle.** README section 42 (caterpillars) and section 43 / Statement T (lobsters, `src/lobster/ANYLETTERS.md`, referee row 293) place the two spine ends on places (p, q) only when one of them is within 4 of an extreme of its side. Referee A's own lead: for p in 5..9 and q in 5..11, blocks of at most 16 nodes removed at both ends settle none of 65 pairs. Find a method that reaches pairs with both p and q away from the extremes, for all sizes.

**(F) Why finite.** The induction closes on a finite catalogue (39 states plus 530, or 119, larger blocks; a 38-state kept set, row 288) and nobody can say why. Find a statement, with proof, that bounds the catalogue a priori: for instance a Myhill-Nerode style argument from the Pasting Lemma (`notes/proofs/lobster_tails_26dec.md`: only a window of width K = 4 around the interface matters), giving an explicit bound on the number of interface states for spine letters 0, 1, 2 and then for branches of depth d.

These are one thread: (F) asks what an interface remembers; (M) needs interfaces that can move the end's place.

## Ideas on the table (none tested)

1. **Swaps (subset sums).** Within one α-labelling find local exchanges that keep it an α-labelling of the same tree and move the spine end's place by a known amount; several independent ones in a long lobster reach an interval of places. On record: three leaves can be exchanged, two hanging 2-paths cannot (`notes/rainbow_26dec.md`). Source of the idea: Tong 1994 (base plus differences 1, 2, 4, ...; if a residue cannot be made, infinitely many cases fail: compare our parity exceptions).
2. **Blocks that shift.** Two blocks with equal start and end state but different effect on the end's place (the Part 2 worker, session of `2026-12-26_lobster_all_deg3_part2.md`, may tabulate this: ask the helm before redoing it).
3. **Cut in the middle.** Kotzig 1973 Lemma 5: cut an edge of the spine, label both halves with their cut ends on extreme places (which T provides), join. What pairs (p, q) for the far ends does that reach? T gives each half one free end with the other near an extreme: this may reach the middle directly. Try this first; it uses only what is refereed.
4. **Depth law** (`src/lobster/DEG3.md`): for a block of k bare nodes with balanced sides a + b = p + q + 1 - k/2. A law of this kind for every block type would say exactly which (p, q) a chain of blocks can reach.
5. The caterpillar inner-node theorem (`notes/proofs/inner_25dec.md`, n at least 14,000) reaches inner places by a different route: read how, and whether it transfers.

## Prior hits

`notes/proofs/inner_25dec.md`, `aprime26_25dec.md` (parity rule; credit Anick 2016 Lemma 2 for the graceful form); `tools/meet/referee/anyletters_A.md`; `src/lobster/SCAN.md`; ledger rows 282 to 295; `notes/literature_inner_25dec.md` sections 1 to 13 (no paper places a chosen node on a chosen number for lobsters; Luiz thesis and Barrientos-Minion for caterpillar-type results); Müyesser-Pokrovskiy and Letzter-Pokrovskiy-Williams (pinned vertices, approximate; `notes/rainbow_26dec.md`). Literature names to search for (F): transfer matrix, finite automaton / regular language of labellings, interface or boundary states, "α-labelling" with "pathwidth".

## Ends when

(M): a statement for all sizes reaching a region of middle pairs, with its argument and a check on sizes 40 to 100, or the first three ideas each shown not to work with the smallest case. (F): a proved bound, or a concrete family where the number of states grows without bound (that would be a finding too).

## Size and rules

One session, at most 2 helpers, about a fifth for your own lead. Scratch store allowed (`tools/scratch`; export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app; tree names and counters only, nothing personal); the block tables are there and in `tools/meet/referee/work_anyletters_A/`: do not rebuild them. Write `notes/lobster_middle_26dec.md`, leading with what was found, a Words table for coined handles, status words exactly as in CLAUDE.md (never Proved: the helm enters that after referee and reader). Branch `claude/youthful-keller-1aenwz` only; pull before push; no binaries or raw logs. Report to the parent with send_message.
