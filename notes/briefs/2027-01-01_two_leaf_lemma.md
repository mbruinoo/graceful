# Brief: which two leaves can always go back?

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3. Follow-up of [exceptions](../exceptions.md) §4 item 4, same session. Model: Sonnet (the programs exist; then a hand argument along Lemma 1). **Short: half a unit.**

**Missing step.** An induction gets a labelling it did not choose. A leaf on v or p goes back into *every* ready labelling (Lemma 1, §38). Is there a second such fact, for two leaves (or another small piece), that covers requests with no leaf on v or p?

**Prior work.** Lemma 1 (§38, [`src/count/WRITEUP.md`](../../src/count/WRITEUP.md) §4); twins (§28); nest and pair swap (§38, many short legs); the shape of a smallest counterexample to R* (§38). §32 (Proved): leaves and pairs alone cannot reach long thin spiders; so a lemma helps only away from them, and thin trees need their own construction. Number of moves from an easier tree grows ([dead ideas](../dead_ideas_audit.md)): do not go there again.

**Do**
1. For each request to 12 or 13 nodes with no leaf on v (v keeping 3) or on p: pairs of leaves, a pendant path of 2, two leaves with their node, whose share is 1. Which *positions* recur at every size (both on one node next to v? next to p? one on each?) Expected first.
2. For a recurring position: share over all requests holding it. Always 1? Then write the lemma and a hand proof. Nearly always? Describe the labellings that refuse.
3. If a lemma comes out: what does a smallest counterexample to R* now look like? One paragraph, and the number of requests left to 13 nodes.

**Ends the attempt if** no position has share 1 at two sizes in a row: say so in half a page added to `notes/exceptions.md`, and stop. **Report** there, as §6.
