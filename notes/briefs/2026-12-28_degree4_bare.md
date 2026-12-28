# Brief: degree-4 lobsters, places 0 to 2 and one state for bare stretches (28 Dec 2026)

**Same thread** as `2026-12-28_degree4_moves.md` (target, hits, credits, rules as there; state: `src/lobster/RESETS4.md` §8). **Model: Sonnet**,
same session if it answers. About 4 hours.

**Reading of §8 by the helm (check it first).** With W₂ = {0, 1, 2} every word closes by 20 letters except those that go on as one of eight short
starts s (`4`, `7`, `9d` from 0; `ee4`, `ee5`, `ee7`, `ee8d`, `ee9` from 1) followed by bare nodes only. So do not ask for all words from places 3 to 5.
A start s followed by at least K bare nodes can stop INSIDE the bare stretch, and there **we choose where**: the place is kept along bare nodes (§4), so stopping
with exactly r bare nodes left is possible for many r. All that is then needed:
* **(B1)** for each s, a block for s e^m from its place to some place p(s) (3 to 8), for every m from some m₀ on. All m needs an argument: a bare block that keeps the place
  p and can be repeated (e^12 from p to p, and lengths generating all large numbers: §3 has 12, 14, 15, 16, 18, 19, 20 for places 0 to 5; places 6 to 8 not done).
* **(B2)** for each such p and a fixed small r (your choice, may depend on p and on what follows), every word e^r y …, y not bare, begins with a stretch from p into W₂. This is a small
  tree of words: a run from p of the same loop with the first r letters fixed.
* **(B3)** the short cases: s followed by fewer than K bare nodes and then another letter, closed by the ordinary lists (say up to which K they are).

**In order.**
1. State exactly which words are open at W₂ = {0,1,2} from 0, 1, 2 and to what length everything else is closed (stored rows, second program).
2. (B1) to (B3). If (B2) fails for one p, use another p(s).
3. If the middle closes: **endings** from places 0, 1, 2 and inside bare stretches: every rest of a word shorter than its list word must be finished, or the last
   stretch before it cut differently. Give the list of pairs (place, rest) with no finish; then the words whose every way of being cut ends in one. Expected: exactly the
   parity family (DEG4 §2) at every length and the short exceptions. If a further family resists, name it: that would be a counterexample to the Conjecture, so check it by complete search at three sizes.
4. Beginnings (cap = place 0), sizes from 28 nodes to the bound the lists give, the induction in half a page, 2,500 built trees to 2,000 nodes tested from the definition, the separate checker (as in the earlier brief, points 4 and 5).
Use the backwards search with short restarts from the start; prove a pair impossible before calling it open for ever.

**Ends the attempt if:** (B1) or (B2) fails for every p of some start s (name it), or the endings leave a set that grows with length and is not the parity family.
**Success:** middle closed; then middle and endings closed. If only the middle closes in this unit, report that and stop: it is a result.
Extend `RESETS4.md` (its opening must state the current result, not the history). Report ONCE to the deputy, under 200 words. Never write Proved.
