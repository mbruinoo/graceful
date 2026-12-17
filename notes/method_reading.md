<!-- Helper hand-back, saved verbatim by the coordinator. -->

All four items exist. The note's details mostly check out. I could not open some sub-items, listed at the end of this section.

- **(4) Knuth, "Claude's Cycles"**, 28 Feb 2026, revised 14 Apr 2026. https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf. I read all of it.
- **(1) Anthropic research page on the Riemann zeta function** (https://anthropic.com/research/riemann-zeta), published 10 Aug 2026 and updated 13 Aug. The page confirms:
  - The bound went from 41.6% to 67.2% of zeros on the critical line.
  - A first attempt "generated and tried 650 ideas, none of which worked".
  - About 60 subagents worked over about 1.5 days.
  - 54 arXiv papers were checked for novelty. This figure comes from a model summary of the page, not from my own reading of the line.
- **The "how it arrived" PDF**: "How the two-thirds argument was found: two agent runs and their literature", https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf. I read the coordinator chapter, pp. 3–14, in full and skimmed the run summaries.
  - It says Claude wrote it from logs and that the mathematics in it "has not been independently verified".
  - It reveals something the note left out: an earlier session ran about 1,000 agents and left a ledger of 106 "survivor" ideas.
- **(2) "Formalizing Fermat's Last Theorem"**, 4 Sep 2026, https://anthropic.com/research/formalizing-fermats-last-theorem. I read a summary of the page. There is a companion PDF of reasoning excerpts and a repo, github.com/anthropics/fermats-last-theorem. I did not read either.
- **(3) github.com/anthropics/formal-math** exists. The folder `isp-hilbert-spaces/` holds `paper.pdf`, the Lean files and `DEVIATIONS.md`. I saw only the README's summary of the deviations, not the file itself.
- **Bonus, the most relevant to your problem**: github.com/no-way-labs/residue (Aquino-Michaels, "Completing Claude's cycles"). Knuth cites it. I read the README only, not the paper.
- **Not opened**: the raw zeta transcripts PDF, the FLT companion PDF, the full DEVIATIONS.md, the residue paper itself.

## B. Practices you could adopt (source first, then [inference])

1. **Keep a ledger of failures and use it as a do-not-repeat list.**
   - Zeta PDF, §3: the coordinator sorted all 106 earlier survivors into four "deflating" classes: known theorem restated, equivalent to the conjecture, finite numerical check, near-tautology. It then gave the ledger to subagents only as a do-not-repeat list.
   - Knuth: the human required "After EVERY exploreXX.py run, IMMEDIATELY update this file [plan.md]". Results were lost when restarts happened without it.
   - Residue README: "Structure the record-keeping, not the reasoning", and "If the Strategy Register hasn't changed in 5 explorations, stop and assess."
2. **Write a brief as a research memo, with a forecast and a control case.**
   - Zeta PDF, §1 and §11: each brief carried the target, the objects to use, prior reports to read, and the coordinator's predicted outcome. It also demanded a control case where the conjecture is known to fail.
   - Both decisive ideas came against the brief's forecast. One agent found the briefed route empty and inverted it. The other found its inequality "against the brief's steer".
   - [Inference] Your equivalent is to test each candidate rule on a placement problem known to have no solution, as a "proves too much" check.
3. **Treat an obstruction as an object.**
   - Zeta PDF, §5–6: a moonshot agent was briefed to return "the sharpest failure point". It came back with a quantified obstruction (an indefinite form).
   - Twelve hours later that obstruction, read as a resource, became the brief that worked.
4. **Bank partial results and keep them separate from the main target.**
   - Zeta PDF, §8 and §10: the coordinator kept a firewall. The proportion result is "Neither" a proof nor a disproof of the main conjecture.
   - It recorded the ledger entry as "a candidate ... needs a human expert".
   - It froze the one-half version before revising to two thirds.
5. **Verification by blind referees with disjoint jobs.**
   - Zeta PDF, §7: the coordinator stated "my prior is that it's wrong" and named two suspects.
   - Within 10 minutes it launched three hostile referees. Each was assigned one step of the proof, given a worked attack plan, and forbidden to read the others' reports. One ran a numerical counterexample hunt.
   - Further checks:
     - a re-derivation agent that was forbidden to read the proof;
     - a cold-read referee that saw only the draft;
     - a referee asked to re-prove the lemma blind from its bare statement, which took under 2 minutes.
   - The referees found the one real gap and its repair.
   - The coordinator also checked the key steps line by line itself.
6. **Novelty checks.**
   - Zeta PDF, §7: the referees searched the names the agent recalled from memory and found the published input theorem.
   - A literature agent then asked why the original authors had got less from the same input. It found one half of a theorem already in a 2000 note.
7. **When search fails at larger sizes, stop and look at the small solutions.**
   - Knuth: after exploration 25, "SA can find solutions but cannot give a general construction. Need pure math." Exploration 30 went back to an m=4 annealing solution and noticed each layer's choice depended on a single coordinate. Exploration 31 was the construction.
   - Knuth postscript, the case that got stuck: Claude "spent the last part ... mostly on making the search quicker instead of looking for an actual construction". Switching to a CP-SAT solver found solutions in seconds.

## C. Combinatorial specifics (Knuth note, plus the residue README)

- **Reformulation 1**: one permutation per vertex. Each cycle at a vertex follows the direction its permutation assigns. The required property becomes "each functional digraph is one cycle".
- **Try the simplest class first** (linear or quadratic rules), then reject it.
- **Reformulation 2, the "fiber decomposition"**: layer the vertices by s = i+j+k mod m, so every arc goes from layer s to layer s+1.
- **Near miss** (exploration 27): each cycle was individually Hamiltonian, and conflicts sat only on one hyperplane. Exploration 29 proved that whole approach impossible and pruned it.
- **Knuth's "generalizable" test**: a rule may depend only on whether each coordinate is 0, m−1, or neither. Then the solution for m=3 decides validity for all odd m.
  - Exact count: 996 of 11,502 cycles for m=3 generalize. Of the 4,554 decompositions for m=3, 760 are valid for all odd m.
  - [Inference] This is a "restricted rule class plus small-case certificate" pattern. It transfers directly to placements that depend only on boundary or edge status.
- **Residue README**:
  - A layer-sign parity invariant explains why the odd construction cannot extend to even m.
  - Pairing a symbolic agent with a computational one helped; neither alone did.
  - Search pruning (most-constrained-first with forward checking) gave a 67,000× speedup.

## D. Cautions (not independently refereed)

- **Zeta 2/3 result.**
  - Within the session it was "refereed only by other Claude instances".
  - The page says external experts looked "on short notice", which is not peer review.
  - One referee gave about 0.4 credence to the full unconditional claim.
  - The PDF admits two attribution slips by the coordinator.
- **formal-math README claims.** These include refuting the Exponential Time Hypothesis ("refute ETH") and "VP ≠ VNP". Being checked in Lean only means the formal statement matches the paper if someone checks that by hand. Secondary coverage of the invariant-subspace counterexample says no operator-theory expert verdict has appeared.
- **Even case of Knuth's problem.**
  - Residue checked it computationally to m=2,000; its Lean formalization is "in progress".
  - The GPT-written proof of the even case is described by Knuth only as "apparently flawless".
- **The odd case is solid.** Knuth proved it by hand, and the proof was formalized in Lean (github.com/kim-em/KnuthClaudeLean).

The extracted texts of the Knuth note and the zeta PDF are in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/knuth/k.txt and /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/zeta/how.txt.
