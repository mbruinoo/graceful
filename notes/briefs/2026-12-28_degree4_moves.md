# Brief: follow-up, degree-4 lobsters by moves between small places (28 Dec 2026)

**Same session as `2026-12-28_degree4_resets.md`** (it found the lead: `src/lobster/RESETS4.md` §2, §7). Target, hits, credits, rules and delivery as
there. **Model: Sonnet**: the data are built on demand by an existing loop. About 4 hours.

**Statement wanted (no resets, no states with memory).** Let W = {0, …, 5}.
* **(M)** For every p in W there is a finite list of words, such that every long enough word begins with exactly one of them, and each has a
  block (or joined blocks) from p to SOME q in W.
Then every long word is cut from its first letter on, always arriving in W: any q will do, because (M) holds from every place of W. From place 0
this is done (all words by 8 letters, at most 114 open at any length). **Run the same loop from p = 1, 2, 3, 4, 5.** That is the whole middle of the proof, if it holds.

**In order.**
1. The loop from places 1 to 5, with restarts, open words counted at each length. Write expected counts first. If one p does not close,
   try W without it (a place nobody needs to visit can be dropped, provided the other lists avoid arriving there), or a larger W (0 to 7).
   A word family that stays open from some p at every length: name it (forced kinds of DEG4 §6 keep q − p fixed mod p, which still leaves q = p) and use the exact statement for bare stretches (§4).
2. **Endings.** When the rest of the word is shorter than its list word, it must be finished: list all pairs (p, rest) that have no finish. `d9e` has none from any
   p. For each bad rest: cut the last list word before it differently (another q, or a longer stretch across the join). That is a finite list; close it or give the pair
   that resists. Endings with the parity property of DEG4 §2 are true exceptions: identify them by the count, at every length, not one by one.
3. **Beginnings:** the cap (first end leaf) followed by any word arrives in W, after at most so many letters.
4. If 1 to 3 close: the Conjecture of DEG4 from some size N on, with the smaller sizes from its complete search (27 nodes). If N is above 27, say what is left between and do it through the lists.
5. Write the induction as a proof, half a page, with machine parts named; build 2,000 random and 500 periodic trees to 2,000 nodes from the lists only, each tested from the definition; a second, separate checker that reads the
   lists and verifies (a) every row from the definition, (b) that every list is complete (every word has a prefix in it), (c) the endings.

**Ends the attempt if:** for some p in every W tried the number of open words does not fall by 12 letters, with the family named. **Success:** (M), endings, beginnings all closed.
Report ONCE to the deputy, under 200 words. If (M) closes for all p, say so in the first sentence. Never write Proved.
