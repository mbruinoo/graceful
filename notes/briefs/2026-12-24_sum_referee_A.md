# Brief: referee A on the cut lemma of SUM.md (Statement A)

**Target served.** Option A (`notes/target.md`), caterpillar line: Conjecture H (`src/catpos/HALF.md`), every node
of a caterpillar with at most 3 edges per node and no three bare spine nodes in a row takes every place of its side.

**What is to be attacked.** `src/catpos/SUM.md` section 3: the cut lemma for Statement A (one end of the inner path
on place 0 or 1, the other on any place q ≥ λ(n) = 7⌊n/24⌋ − 3 of its side; cut where the count on q's side reaches
q; λ + 3 adds up over the cut), claimed for n ≥ 83 given A at 24 to n − 1 nodes. Written by hand by the worker,
read by nobody else. It is known not to close the induction: parity cases T1 to T3 are open.

**Your job (referee A under the Proved rule in CLAUDE.md): attack, do not repair beyond one line.**
1. Read section 3 line by line against the joining rule (Kotzig 1973, Lemma 5; `src/catpos/LEMMA2.md` and
   `notes/proofs/wide_24dec.md` show the house form). List every step that is false, unjustified, or true only
   with an unstated condition. For each: the smallest counterexample you can find, or "holds".
2. Write your own program, not sharing code with the worker's, that takes random words at 83 to 150 nodes and
   random admissible (p, q), performs the cut the lemma prescribes, and checks the two demands land where the
   lemma says. Report counts. Also try to break it at the edges: q = λ(n) exactly, q near the top, n = 83, 84,
   words with long leafed stretches, words with bare nodes switching sides.
3. Say exactly what T1 to T3 are, whether they are the only holes, and whether you see a reason they are
   harmless or fatal. Do not spend more than a fifth of the unit trying to close them.
4. Verdict: stands / stands with these repairs / Fails (smallest counterexample).

**Ends the attempt if:** a counterexample to the cut lemma that no one-line repair removes.

**Search done before launch.** Own notes: `src/catpos/SUM.md`; `HALF.md` (two earlier plans, one Fails, row 245;
margin β + 16, row 246); `tools/meet/referee/wide_A.md`; `notes/proofs/wide_24dec.md`; ledger rows 244 to 249.
Literature as in `notes/briefs/2026-12-24_exact_sum.md` (Cattell 2007; Flandrin, Fournier, Germa 1983; Kotzig 1973;
Luiz, Campos, Richter 2020); nothing found that states a demand of this shape. No novelty claim.

**Own lead.** About a fifth of the unit. **Size.** Half a usage window; at most 2 subagents; on hitting the limit
stop and report, do not retry. Output: `tools/meet/referee/sum_A.md` and your program under
`tools/meet/referee/sum_A/`. Scratch store allowed (tree names and counters only, nothing personal). Pull before
push. Nothing to `main`. Report to the parent by send_message. Exact status words.
