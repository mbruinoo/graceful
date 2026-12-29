# Referee A on the long-arms theorem (29 Dec 2026)

**Verdict: stands with repairs** (wording only; made in [`LONG_ARMS.md`](../../../src/lobster/LONG_ARMS.md)). I found no gap in
the induction and no counterexample. No status word is changed by this report.

## Repairs
1. **The swap at the last junction was too strong.** "Mixed" (letters 6 to fifth from the end) is not the same read backwards:
   a word of 1s with a 2 in the fifth place from the end is mixed one way only. Swapping the arm and the final piece turns each
   round, so both must be mixed read from either end (letters 6 to sixth from the end). Now said. The theorem itself is untouched.
2. **Wrong citation for "never excluded".** Rule 1 of the 27 Dec B file assumes the far end is not on an extreme place; here
   the root can be (e = 0). Lemma 1 of `lobster_deg3_27dec.md` §2 covers it: an excluded pair needs letters 4 to fourth from
   the end all 1/3 or 0/2 in turn, and the page's window lies among these also after one or two letters are removed. An empty or
   one-letter window is never "mixed", as it should be; a window 0 0 or 2 2 is mixed, and Lemma 1 covers it.
3. **The class.** "What is inside K" did not say: the arm is mixed, at least 26 nodes, joined by the far end of its word; the
   path pieces are mixed and strictly between the junctions; counts include what hangs. "Arms of any length" omitted the 26.
4. **§4** said `build.cpp` labels by the rule of the proof. It takes m from the room actually there and searches U instead of
   using the table (its header comment also still says +16; code and page say 18).
5. **§5** Younso's claim, if right, contains "graceful" for large members of K.

## What I checked by hand
* **Join.** Stacked U, B, A have inner sums short of exactly |U| − 1 and |U| + |B| − 1. u–b has sum |U| − 1 when depth of u =
  place of b; x–a has sum |U| + |B| − 1 when a is on place δ + β, β = nodes of B on x's colour. So the sums of W are 0 … |W| − 2.
  U is lowest, so u keeps its place; A is highest, so the root keeps its depth; then t–u is the two-piece rule. Holds for m = 1,
  2 and every first letter. t and b come from two labellings of two trees, which is allowed.
* **Room.** At most 1 node of a's colour in the first letter, at most 4 in the first two; σ₁ ≥ β₀ + 12 when m = 2; a's side has
  at least (place of a) + 6 nodes; A has at least 44 − 8 = 36 nodes. The pair (depth of a ≥ 5, e ≤ 4), from the top, is one of
  D's for every e, same side or not. D's two exceptions have 22 and 25 nodes.
* **Not near a spine.** Correct: a path meets at most two of the three parts at u; a part with a spine longer than 2D has a node
  more than D from u.
* **Corollaries** of §3: both are the joining rule with depth 0. Degrees stay at most 3.

## Programs ([`work_long_arms_A/`](work_long_arms_A/), `sh run.sh`)
| what | how much | result |
|---|---|---|
| table of 20, complete search over U from the definition | 20 starts | every row is a solution; the small table on the page agrees |
| exclusion, forcing written again | all mixed words of 11, 12, 13 letters, with 0, 1, 2 letters removed, e = 0 … 4 | 0 excluded |
| own builder (the proof's rule and the table) and own tester; smallest members | 300 trees of 97 to 104 nodes, each e | 1,500 right |
| same, random nests | 120 trees, 198 to 1,999 nodes, depth to 9, each e | 600 right |
| same, chains of small arms | about 1,950 nodes, depth 26 | all right (stopped at 55 requests) |
| the writer's `run.sh` | as stated | passes |

Long pieces in my builder are labelled by reader B's `lib.h` (and its plain search when that gives up); every whole tree is
tested from the definition by my code. Not checked: `short2.cpp` (§6). No complete search for an α-labelling of a member of K
done from scratch.

## Prior work (about 20 minutes of web search, our notes)
No statement containing the theorem was found.
* Kotzig 1973 Lemma 5: the two-piece tool; Chen, Lü, Yeh 1997: the same with a graceful second tree (§3's first corollary);
  Huang, Kotzig, Rosa 1982 and Koh, Rogers, Tan 1980: gluing and products at other places. None places the junctions of K.
* Burzio and Ferrarese 1998 (subdivisions of graceful trees): K's trees are not subdivisions. Not reread.
* Mishra and Panigrahi; sparklesviii (degree 4): lobsters only. Brinkmann et al. 2012: computer, at most 36 nodes; K starts at 97.
* Sethuraman and Murugan 2016 (copies of one caterpillar, recursively; abstract only) gives graceful trees from identical
  pieces; Sethuraman and co-authors' α constructions join given α-trees by their own rules. **Unread**; the nearest to look at.
* Younso 2612.01789: see repair 5. Zhang 2612.06107 (very few leaves) and Younso 2612.01478 (long bare paths): do not reach K.
