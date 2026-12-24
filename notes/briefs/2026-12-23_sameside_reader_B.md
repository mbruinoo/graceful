# Brief: reader B for the same-side caterpillar theorem

Launched by the helm, 24 Dec 2026. Serves target A (`notes/target.md`). Under the Proved rule of 23 Dec you are
reader B: referee A has attacked (`tools/meet/referee/sameside_A.md`: no gap that affects the result; one step
of Lemma 1 wrong as written, replaced by a count mod 2; four wording points). You write the clean, corrected
proof in ONE file, `notes/proofs/sameside_24dec.md`, and it counts only if your own check passes.

**The claim.** `src/catpos/THEOREM.md`: a caterpillar with 15 or more nodes, at most one leaf per spine node,
bare spine nodes (spine ends aside) all on the same side: every node takes every place of its side in some
α-labelling, except that a lone bare spine node takes exactly the even places. Corollaries: every node can get 0
in a graceful labelling; two such trees joined by any edge have an α-labelling.

**Missing step, and what ends the attempt.**
1. Write the whole argument yourself, self-contained apart from results already Proved in the README (Theorem J
   §39, balance rule §41) and Classical ones (Kotzig 1973 Lemma 5, p. 273). Use A's mod-2 count in Lemma 1.
2. **Lemma 2 by hand.** A confirmed it for all sizes by a finite check but did not re-derive the case analysis
   line by line. You do: every case written and checked, or say exactly which case rests on a program.
3. **The base without seeds.** A's base for 31–61 nodes was seeded with the writer's labellings (each rechecked
   from the definition). Your program must not read the writer's or A's labellings or code (`cover.cpp`,
   `base.cpp`, A's sources) before it has produced its own answer. Cover as much of 15–61 as a direct search or
   your own construction can reach in reasonable time, and say exactly which sizes rest on which program. The
   computer-assisted part needs two separate programs for every size; state plainly, size by size, whether that
   holds (writer's + A's + yours).
4. The seams: the argument says "n at least 96" and usable cuts are checked from 61 to 95. Make the join between
   the hand argument and the computed range explicit, with no size left to neither.
5. Verdict at the top in one of: *proof complete, my check passes* / *complete except X* / *false, with the
   smallest counterexample*. A counterexample ends the attempt: report it at once.

**Limits on cost.** At most 3 subagents at a time. If the account's usage limit cuts you off, commit what you
have and stop; do not retry in a loop.

**Hits from our notes.** Row 228 and `notes/proofs/catpos_23dec.md` (reader B's file for the earlier class: same
halving method, a model for the layout); rows 230, 233; `notes/library_check_23dec.md` (not printed in the 22
works read; unopened: Cahit 2002 on zero-rotatable caterpillars, Makadia–Karavadiya–Kaneria 2019, Barrientos–Minion
2017 and 2019; Luiz–Campos–Richter 2020 Conjecture 2 read on 17 Dec, `notes/papers_read_4.md`). No novelty claim.
Scratch store for tables: `tools/scratch`, `export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`
(tree names and counters only, nothing personal).

**A fifth for your own lead.** A's Observation: with exactly one bare node on the wrong side, every node still
takes every place at 16–20 nodes (one miss at 15). Does the proof extend?

Open the file with the result and its status line, then a Words table for any coined term. Push to
`claude/youthful-keller-1aenwz` only (pull first, no rebase, no force; nothing to main). Report to the helm.
