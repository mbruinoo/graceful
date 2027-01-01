# Brief: the few places where adding one leaf gets stuck

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3. Follow-up of the [stocktake](../rules_stocktake.md), for the session that wrote it. Model: Sonnet (measurement first; a proof attempt only if the list turns out to be nameable).

**The lead.** For rule R, the requests that no single-leaf step reaches number 1, 3, 6, 15, 18, 28 at 6 to 11 nodes, out of 4, 18, 63, 204, 635, 1,936: **25% down to 1.4%.** If the stuck ones are a short list of describable trees, an induction splits in two: a step for all others, and the list by construction.

**Prior work, and why this may still die.** §32 (Proved): no step that freezes the smaller labelling works on paths and three-leg spiders, so those are the base, not part of the step. LAST(2) (one smaller labelling fixed in advance) fails at 22. "Ready and any other leaf comes off" fails at 11: that is this question with the free leaves limited, so check first how it differs from what is counted here. [Dead ideas](../dead_ideas_audit.md): the number of moves needed from an easier tree grew. §28 (twins), §38 (legs first, leaves last; A and B).

**Do**
1. **All stuck requests to 11, then 12, 13 (14 if cheap), by name.** Draw the smallest ones. Is there a pattern (few legs, legs of 2, p beside v, a small total of something)? Does the share keep falling? Expected first.
2. **Other small steps on the stuck ones:** two leaves at once; a leg of 2 nodes; a leaf whose removal leaves v with 2 neighbours or makes p a leaf (with what would have to be true there); a change of v. Which single extra step clears most? Is there a **fixed set of steps that clears all of them** to 13?
3. **How much choice is there?** For requests that are not stuck: the share of ready labellings of the smaller tree from which the step works, least over trees, by size. If the least goes to 0 the step cannot be proved by counting; if it stays away from 0, say so loudly.
4. **Honest statement** of what a proof would still need: reachable "from some labelling" is weaker than "from the one the induction hands us". Say which strengthening of R would close that gap and test it.
5. **Counting rule, half an hour:** literature for "number of graceful labellings of paths is increasing" (Adamaszek math/0608513; Aldred, Siran, Siran 2003; OEIS A006967) and for the same over leaves. Then one try by hand at the path case.

**Ends the attempt if** the stuck list shows no pattern and keeps growing in number with no fixed set of steps. **Report** `notes/exceptions.md`, result first, one picture. Runs about a minute each, in parallel parts.
