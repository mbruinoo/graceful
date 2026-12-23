# Brief: the arithmetic of the piece layout (target B)

*Helm, 23 Dec 2026. To the session that found the lead (jump0 / repair worker). Target C ended (ledger row 213);
this is the first unit of target B in `notes/target.md`, in the form the worker's own finding gave it.*

## The claim to attack

Every tree T can be cut into caterpillars, the pieces laid outside in as zigzags (`src/jump0/WAYBACK.md` §3,
glossary "Piece layout"), so that the cut edges take exactly the lengths left free at the joints. That is a
graceful labelling of T with no search over labellings: only cuts, order, side and (for each piece) which
zigzag.

## Missing step, exactly

A rule, for all sizes, that picks cuts, order and sides so the cut edges hit the free lengths. Known: least
cuts suffice for 3,111 of 3,159 trees to 14 nodes; one more for 47; two more for 1; builder works to 50 nodes,
fades by 100 (search, not rule).

## Steps

1. By hand: k equal stars hung on one node (your suggestion). Then k unequal stars; then caterpillars hung by
   an inner spine node. Aim: a closed rule and a proof, any k.
2. What freedom does one piece have? For a caterpillar of m nodes laid as a zigzag in a shell, list which of
   its nodes can sit at which offsets (this is the depth set of the piece; Cattell 2007 Thm 2 for paths, with
   the P5 correction of row 208; Rosa 1977 L1 for the two ends, row 212). The arithmetic is then a system:
   one equation per cut edge.
3. Count the system: unknowns against equations, as a function of the cut structure. Where is it tight? The
   48 trees needing extra cuts should be exactly the tight ones; say what they share.
4. Throw the rule at 100, 200, 500 nodes (random trees, lobsters, equal stars, complete binary trees).
5. About a fifth of the unit: your own lead. Your (a) and (b) from the repair report are both welcome if they
   serve this target.

## Ends the attempt if

The number of extra cuts needed grows with n with no rule tracking it, or the rule-built share at 200 nodes
stays where the searching builder's is.

## Hits from our notes and the literature (helm's search)

* `src/two/WRITEUP.md`, row 176: the shell lemma, by hand, unrefereed; referee reports none yet. Same rule.
* `src/blocks/WRITEUP.md`: earlier block layouts.
* Row 210: your own tables (`src/jump0/tables/wayback.txt`); keep building on them, do not rebuild.
* Literature names to search in your first twenty minutes and report: Stanton and Zarnke 1973 and Koh, Rogers,
  Tan (building big graceful trees from small ones, "Δ-construction"); Burzio and Ferrarese 1998 (subdivision,
  generalised Δ); Hrnčiar and Haviar 2001 (transfers; diameter 5); Chen, Lu, Yeh 1997 (in the author's Drive,
  read: rows near 190); "interlaced trees", "caterpillar decomposition", "spine". Cattell's p. 3169 move.
  Mavronicolas and Michael, "A substitution theorem for graceful trees". If the piece layout is one of these
  under another name, say so first.
* Lean: `lean/Graceful/Joining.lean`, `Gluing.lean` hold the joining and gluing rules, machine-checked; the
  shell lemma would fit beside them.

## Housekeeping

Scratch store authorised (tree names and counters only, nothing personal). Write-up in `src/layout/` with a
Words table. Report: interim after step 1, final at the end. What became of your repair result: logged as row
213, row 207 corrected by a note, target C closed on it, the parity rule queued for a referee.
