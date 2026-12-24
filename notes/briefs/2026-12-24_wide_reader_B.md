# Brief: reader B on the wider caterpillar theorem (Theorem U), 24 Dec 2026

**Target served.** `notes/target.md`, target A. Under the Proved rule of 23 Dec (CLAUDE.md) referee A has attacked
the argument (`tools/meet/referee/wide_A.md`: stands, one false sentence in Lemma 1 repaired in one line). Missing
step: you write the clean, corrected proof in one file, `notes/proofs/wide_24dec.md`, and it counts only if your
own check passes. Ends with that file and your verdict: "proof complete, my check passes" or the exact gap.

**Statement.** Caterpillar, at least 16 nodes, at most 3 edges per node. Mark the spine nodes with exactly two
neighbours, the two spine ends aside. (1) No three marked in a row. (2) The sides can be named E and O so that in
every stretch of the spine the marked nodes on O exceed those on E by at most 1. Then every node takes every place
of its side in some α-labelling, except that the only node with exactly two neighbours, if there is just one,
takes exactly the even places.

**Sources.** Writer: `src/catpos/WIDE.md`, `src/catpos/LEMMA2.md` (hand proof of the cut lemma for n ≥ 104).
Referee: `tools/meet/referee/wide_A.md` (its §3 has the steps "finite check implies all sizes"; its
`work_wide_A/settled_extra.txt` has two labellings for the piece 1010101010101010 that the sizes 65–67 hang on:
print them in the proof). Model for the form of your file: `notes/proofs/sameside_24dec.md` (the same-side case,
Proved; your theorem contains it).

**What your file must contain.** The statement; a Words table; Lemma 1 with A's repair, written out so no case
rests on a program; Lemma 2 by hand for n ≥ 104 (A's slip in §4 K2/K4 corrected) and what carries 65–103; the
base; a table, size by size, of which separate programs cover it (two or more at every size; say plainly where two
programs share a routine or the list of tight shapes); the credits (Kotzig 1973 Lemma 5; Chung and Hwang 1981 for
the all-leafed tree at 0, ledger rows 241–243; "universal α-graceful" of Makadia and others 2019); one picture.
No novelty claim.

**Your own check.** Your own programs, written from your text, none of the writer's or A's code opened first: the
named cut of Lemma 2 on all short words and many long ones; a base without seeds for as much of 31–64 as fits
(A reached search-only at 31; say exactly what you reach); Lemma 1 tested literally from your wording. A cold
reader (one subagent) on the hand part.

**Limits.** At most 3 subagents at a time. A few hours; under one usage window; if you hit the usage limit, stop
and report, do not retry. Scratch store allowed (tree names and counters only, nothing personal); A's list of
unsettled pairs is there as wide_refA/bad_18_30.txt.gz.

**Your own lead** (about a fifth). A's Observation: among caterpillars with at most 3 edges per node at 16–24
nodes, the only trees with a missing place (parity exception aside) are the paths of 17 and 21 nodes (the two end
places of a path of 4k+1 nodes add to exactly 2k: Cattell 2007). What demand carries the exact sum, not only its
parity?

**Report** to the helm by send_message to @parent. Do not edit README, the ledger, WIDE.md or INTUITION.md.
