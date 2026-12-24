# Brief: referee A on the wider caterpillar theorem (Theorem U), 24 Dec 2026

**Target served.** `notes/target.md`, target A. The write-up is `src/catpos/WIDE.md` (rebuild notes in its
HANDOVER); picture `figures/catpos_wide.png`. Missing step before the word Proved: an attack by a reader who did
not write it (the Proved rule of 23 Dec in CLAUDE.md; reader B comes after you). Ends with your report in
`tools/meet/referee/wide_A.md`: for each lemma, "holds", "gap (stated exactly)" or "false (smallest
counterexample)", and one overall line.

**Statement under attack.** Caterpillar, at least 16 nodes, at most 3 edges per node. Mark the spine nodes with
exactly two neighbours, the two spine ends aside. (1) No three marked in a row. (2) The sides can be named E and
O so that in every stretch of the spine the marked nodes on O exceed those on E by at most 1. Then every node
takes every place of its side in some α-labelling, except that if the tree has just one node with exactly two
neighbours, that node takes exactly the even places.

**Already known (do not redo).** The same-side case is Proved: `notes/proofs/sameside_24dec.md`, referee report
`tools/meet/referee/sameside_A.md`; its method (halving, Kotzig 1973 Lemma 5) is the same. Prior work read:
ledger rows 237–243 (Chung and Hwang 1981 has the all-leafed tree, node at 0 only).

**Press here** (the writer's own list):
1. Lemma 2 (a usable cut exists for every size from 65 nodes on) rests on `window.cpp` and `small.cpp`, one
   implementation each. Write your own program for the same finite check, from the statement, without reading
   theirs first. Say whether the reduction "finite check implies all sizes" is itself argued completely.
2. Base 31–64: `unify.cpp` and `mid.cpp` both use reader B's search routine for the last step. Write an
   independent base check (no seeds, none of their code) for as much of 31–64 as fits; say exactly which sizes you
   covered. Also 16–30 directly.
3. The list of tight shapes A to D in §1: `tight.py` compared it with plain search at 31 and 32 nodes only. Extend.
4. Lemma 1 by hand: go through it line by line, including the parity exception.
5. Does the class as worded match the class as coded (words with 000; the naming of E and O; spine ends)?

**Limits.** At most 3 subagents at a time. Rough size: a few hours of compute, under one usage window; if you hit
the usage limit, stop and report, do not retry. Scratch store allowed (tree names and counters only, nothing
personal); look there and in HANDOVER before rebuilding a table.

**Your own lead** (about a fifth): what is the first caterpillar with at most 3 edges per node outside the class
where "every place" fails or needs a new idea? (The bottom picture of `figures/catpos_wide.png`.)

**Report** to the helm by send_message to @parent. Do not edit WIDE.md, README or the ledger.
