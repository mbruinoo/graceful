# Brief: referee A for the same-side caterpillar theorem

Launched by the helm, 23 Dec 2026. Serves target A in `notes/target.md` (one statement with a full proof for all
sizes that a specialist would recognise). Under the Proved rule of 23 Dec you are referee A: you attack; a later
reader B writes the clean proof.

**The claim.** `src/catpos/THEOREM.md` (one writer, not refereed; ledger row 230): a caterpillar with 15 or more
nodes, at most one leaf per spine node, whose bare spine nodes (spine ends aside) all lie on the same side:
every node takes every place of its side in some α-labelling, with one stated exception (a lone bare spine node
takes exactly the even places). Corollaries: every node can get 0 in a graceful labelling; two such trees joined
by any edge have an α-labelling.

**Missing step.** Nobody but the writer has checked the case analysis or the base.

**Attack in this order** (the writer's own request, and none of it waits on the writer's running program):
1. Lemma 1: the choice of the parity at the cut, and the tight shapes.
2. The list of excluded demands: is it complete, and is each exclusion really forced (balance rule, README §41)?
3. Lemma 2 (the cut lemma) and the passage from "n at least 96" down to the computed base: is every size between
   covered by something, with no gap at the seams (60/61, 90–95)?
4. The joining rule used (Theorem J, README §39; Kotzig 1973 Lemma 5): are its hypotheses met at every use?
5. The corollaries: does "every place of its side" give label 0 for every node, including the exception?

**Your own program.** Write your own search for the base, **without reading `cover.cpp` or `base.cpp` first**
(read them only afterwards, to explain a disagreement). At least: every tree of the class with 15 to 24 nodes,
every node, every place, by direct search for an α-labelling; then random trees of the class at 40 to 200 nodes
with random demands, built by the proof's recipe if you can follow it, and every output checked as an
α-labelling. Look in the scratch store first for tables (`tools/scratch`, run labels of the catpos unit;
`export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`; tree names and counters only, nothing
personal), and put any large table you build there.

**What ends it.** A report `tools/meet/referee/sameside_A.md` with: verdict (no gap / gap at X / false, with the
smallest counterexample), every hole however small, what your program covered, and what you did not check.
A counterexample ends the attempt at once: report it first.

**Hits from our notes.** Row 228 and `notes/proofs/catpos_23dec.md` (the earlier class, Proved; same halving
method; neither class contains the other, `src/catpos/overlap.py`); `tools/meet/referee/catpos_A.md` (the earlier
referee's report; its section 7 on bare tails); README §39, §41; `notes/papers_read_4.md` (Luiz, Campos, Richter
2020, Conjecture 2: all caterpillars of diameter at least five are 0-rotatable). Not opened: Barrientos, Folding
trees gracefully; Barrientos and Minion 2020. No novelty is claimed.

**A fifth for your own lead.** For example: does the same argument reach two leaves per spine node, or bare
nodes on both sides with a bounded count on the minority side?

No vocabulary or picture rules bind your report, as long as it can be translated back; give a Words table if you
coin terms. Push to `claude/youthful-keller-1aenwz` only (pull first, no rebase, no force). Report to the helm by
message when done; avoid angle brackets and ampersands in messages.
