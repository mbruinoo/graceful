# Brief: every node of a lobster on every place its side allows (27 Dec 2026)

**Target.** Option A (`notes/target.md`), and the route to all trees there: a lobster whose every node takes chosen
places can be joined to other trees at inner nodes, not only at its two spine ends. Score of this unit: how small a
lobster, and which of its nodes, can be used as a joint.

**Statement to prove (now a Conjecture, one writer, unrefereed: `src/lobster/SCAN.md` §5, ledger row 280).** In
class K (spine words over 0, 1, 2 with no 000), from 20 nodes on, every node takes every place of its side unless
excluded. Then the same with letter 3 (forked branches, Statement D's class).

**What is there (search of 27 Dec, helm).**
* Evidence: (node, place) misses at 15 to 21 nodes: 203, 126, 24, 6, 1, 0, 0 (all words; 19,374 trees at 20 nodes,
  33,504 at 21); last miss 0 1 2 1 2 1 2 1 0, middle spine node, place 2 of 12. Samples at 24 to 60 nodes: no miss.
  Program: `src/lobster/places.cpp` (`python3 words.py all 21 2 no000 | ./places 12 1000000 4 1`, about 4 min).
  Scratch store has end-pair tables (`lobster/lob_pairs25.tgz` and others in SCAN §8), no node-place table: if you
  build one, store it and say where (CLAUDE.md, Keep the tables).
* How caterpillars went from ends to every node (README §42): (i) induction carrying wishes, statement J(w, v):
  v on place t plus a wish at each spine end; Lemma 1 (one cut away from v, turn inside out, ask one part for v on
  the shifted place and the other only for the joint's depth), Lemma 2 (a cut always exists):
  `notes/proofs/sameside_24dec.md` §2–4, `surplus2_25dec.md` §2–4. (ii) direct cut for large n:
  `inner_25dec.md`, Stacking Lemma, a short piece holding v from exact tables, long pieces from the end theorems.
* What lobsters have for the ends: Statement T and D (one end within 4 of an extreme; `lobster_anyletters_26dec.md`,
  `lobster_deg3_27dec.md`), Theorem 23 places (`lobster_middle_low_B_26dec.md`), long tails. Not covered: an end on
  places 5 to 22. Referee A's lead (`tools/meet/referee/lobster_deg3_A.md` §6, Observation at 22 to 24 nodes): every
  pair of end places is possible unless parity excludes it, bar listed exceptions; "the condition min(p, q) ≤ 4 is a
  limit of the method". A route was sketched, not worked out, in `src/lobster/ANYLETTERS.md` §8.
* Literature: not found for lobsters (`notes/literature_inner_25dec.md` §13; names: 0-rotatable, k-ubiquitously
  graceful, universal α-graceful; Luiz, Campos, Richter 2019 on lobsters is unread).

**Missing step, exactly.** A cut lemma for lobsters: for every word w in K, node v and allowed place t, a cut
w = x | y (through the spine, v in y) such that the request passed to y (v on a shifted place, joint end at a wish)
and to x (joint end's depth) are both inside what T, D and the 23-places theorem promise, or inside a finite table.
The danger is the uncovered strip 5 to 22 for end places: find out whether cuts can always avoid it, and if not,
what finite table closes it. v may be a spine node, a leaf, or the outer node of a leg: treat all three.

**Ends the attempt if:** no choice of cut avoids the strip for a family of words of unbounded size (give the
family), or the carried wishes grow with n. A proved statement for spine nodes only, or from a larger size, is a
result: write it.

**Deliver.** One write-up `notes/proofs/lobster_every_node_27dec.md` with the status word you can defend (writer
only: Conjecture, with the argument; the helm sends referee A and reader B), a check folder with one command, a
Words table, and a picture of one cut in the linear diagram (`figures/`, script in `src/figs/`). Machine first, then
by hand: say which computations stay machine-only. A fifth of the unit is yours for a lead of your own.

Opus, single thread, about three hours; report ONCE to the parent (the new helm). Branch
`claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR. Scratch store per `tools/scratch`
(never print the token).
