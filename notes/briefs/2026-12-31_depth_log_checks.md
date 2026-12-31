# Brief: checks of "every fixed depth, a power of log n" (31 Dec 2026)
**Page:** [`DEPTH_LOG.md`](../../src/blurred/DEPTH_LOG.md). Claim: error at most K_D·|U| + (log₂ n)^(K_D) + K_D. It replaces EVERY_DEPTH (n^ε), whose reader B stops unless nearly done. **Serves:** the target; the largest claim of this line. **Prior work:** UNEVEN section 8; diameter at most 5 graceful is Classical; nothing of this kind was found.
**Referee A** (Sonnet, first attack, partly by program), in this order:
1. *(7)(b), the clock:* write out one example with three levels by hand, one lane that skips a level (parents of level 1, children of level 3), and check that the amounts before each moment are as claimed; is all mass below F in I inside S + Q; what if S + Q − 2δ₀ is near 0 in one interval?
2. *(7)(a):* errors multiply per height and not per place in the list. A lane from an early family to a late one, with many clock changes between.
3. *(3), (2):* small families of children, families of the same τ, parents listed before children always.
4. *Lemma 1 with the new V:* "never changes again". Nodes of Z: their parents and children. Families of equal height that share children families. Is the rank argument right in dimension r?
5. *The last stretch,* nested; children split by the end of their parent (that was the gap in EVERY_DEPTH; here the lanes' rows should cover it; do they in every layer and also for lanes (U, G)?).
6. *Shares:* Γ ≥ (M_F/2)·1 needs the drafts of BOTH intervals; intervals of unequal length; g₀.
7. *Constants:* one table, who depends on whom; ρ, E on r, R, L only.
8. Unnamed cases: D = 1, 2; one family only; all nodes in Z; a family whose nodes have no children in families; |U| near n.
A program that builds the whole numbering from the text for three layers, with a lane that skips, would be worth more than many small ones.
**Reader B** (the stronger model: the deciding read), after A: `notes/proofs/depth_log_B_31dec.md`, a clean self-contained page with the tools as proved in [`uneven_B`](../proofs/uneven_B_31dec.md), one table of constants, own check, by hand; if possible an explicit exponent K_D. If B changes the argument, a fresh reader follows, as for diameter 6.
**Ends:** a verdict. Anything fatal goes to the writer at once.
