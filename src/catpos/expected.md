# Guesses written before each run

**1. The table (before looking).** Caterpillars with at most 3 edges per node: a node misses a position that balance allows only in small trees; I expect the last exceptions near 12 to 14 nodes, except ends of bare tails (Lemma 2 of `src/slots`: if the node below misses slot 0,
the whole tail does), which would go on for ever if there is one stem: the tree of 6 nodes a-b-c-d-e with an extra leaf at d misses 0 at c. So infinite families, but only of that kind. With wide nodes: families without end.
   Result of 1: at most 3 edges per node: exceptions to balance 3, 7, 15, 21, 29, 31, 34, 26, 7, 1 at 6 to 15 nodes, none at 16, 17, 18 (17, 18: v with at most 2 edges). The endless tail family I expected is not there.
**2. Two ports (before `ports.cpp`).** A word over 0, 1: spine nodes in order, 1 = carries a leaf. E(w) = pairs (position of the first spine node, position of the last) over all alpha-labellings of w. Cutting a spine edge gives two words, and the joining rule needs of each only a pair.
So E(xy) contains the joins of E(x) and E(y), and nothing further is ever asked. Guess: E(w) = what balance allows from about 16 nodes on; the closure under joining, started from small exact sets, keeps it.
   Result of 2: wrong for words with few leaves. A path has exactly one partner per place (q = l - 1 - p), words with one or two leaves nearly so. Elsewhere all pairs but a band p near q and the two corners. Joining alone gives 99.5% of all pairs at 18 nodes (from exact smaller sets).
   Endless exceptions at the last spine node: 0 1^m (one parity only), paths of 4k+1 nodes and 1 0^4k (the middle).
**3. Closure (before `closure.cpp`).** Start from exact sets to 16 nodes, then joining only (sets may only be too small). Guess: every node of every word full to 26 nodes, except the families above and their kind (all other nodes with an odd number of edges; path end plus one leaf).
   Result of 3: better than guessed. With exact sets to 19 nodes, joining alone fills everything at 17 to 23 nodes except two families that balance forbids: (A) the end of a path of 4k+1 nodes, middle place; (B) v has 2 neighbours and every other inner node has 3: only places of one parity.
   Joining alone does NOT do long bare tails: v at the end of a bare tail of more than half the nodes, middle place (first at 24 nodes, then at 25, 28, 29, 32: endless).
**4. The closed statement J_j (before `closure3.cpp`).** For every place t of v there are labellings with the first spine node outside its first j places / outside its last j places, and the same for the last spine node, in all four combinations. I expect: closed under a cut near the middle when the surplus
of bare spine nodes on one side is at most beta in every stretch and j = beta + 2; and true from about 12 to 16 nodes on when bare runs and leafed runs are bounded.
   Result of 4: J as first written is false for v near an end; corrected (condition on an end only if v is at least one spine step away from it), with j = beta + 3. Class "bare runs at most 2, leafed runs at most 3, surplus at most 1": J_4 holds for all words at 17, 18, 19 nodes (exact) and at 26 to 40 (by joining).
   Result of 4, continued: base closed for beta = 1 (17 to 42) and beta = 2 (21 to 53). 12 demands at 20 nodes impossible for beta = 2.
**5. Large sizes.** Guess: works in the class, breaks for few leaves or uneven words. Wrong: 200 and 500 nodes all built, also with a leaf at 5% of the spine nodes. (A first run that hung was my word generator, not the builder.)
**6. Bare tails.** I had written that no spine edge can be cut in the labellings of 010...0 with v in the middle. Wrong: the first node can be cut off, and some split into interleaved pieces.
**7. A published target (before looking).** Luiz, Campos, Richter 2020, Conjecture 2: every caterpillar of diameter at least 5 has a graceful labelling with 0 on any given node. Strong form: an alpha-labelling with 0 there. Guess: strong form true from about 10 nodes on, with small exceptions (centre of the path of 5 nodes has diameter 4).
   Result of 7: strong form (alpha) false without end once a spine node may carry many leaves ("1 0 [0] k"). With at most one leaf per spine node: place 0 is missed only up to 13 nodes. So the target is Conjecture 2 for maximum degree 3.
   A rule of plain zigzag pieces only (`zig.py`) puts v on 0 in about 80% of the cases at 19 nodes, share slowly falling: not enough alone.
**8. Wider runs, surplus 1 (= even number of leafed nodes between neighbouring bare ones).** Guess: J_4 from about 20 nodes on for up to 4 bare in a row; the more bare nodes in a row, the later.
   Result of 8: J_4 from 28 nodes for up to 4 or 6 bare and up to 6 leafed in a row (surplus 1). With no bound on leafed runs only family B and neighbours of it remain.
**9. One-sided classes.** Q_y - P_x <= j is |x| >= T_Q - j. So it is enough that some side O satisfies: in every stretch, (bare nodes on O) - (bare nodes on E) <= beta. beta = 0: ALL BARE SPINE NODES ON ONE SIDE, no other condition on spacing. Guess: J_3 holds there from about 20 to 25 nodes, with family B (long leafed runs) as only exceptions.
   Result of 9: yes. beta = 0, any leafed runs: J_3 from 25 nodes except family B (n = 27). beta = 1 with unbounded bare runs: runs out of memory, tails fail as known.
**10. Clean class S:** all interior bare spine nodes on one side (the two end letters free). Guess: j = 4 needed; usable cut always exists for large n.
   Result of 10: S: J_4 holds from 32 nodes to 40 except family B and one oddity C (word 0 1 0 1^k 0, v = the leaf at step 1, places first/last). A usable cut always exists for j = 4 at 30 to 40.
**11. J with parity (Jp).** Nodes of weight 1 (two neighbours) at an end of the word also get a prescribed parity of place. Claim: every demand allowed by the balance rule mod 2 is met, for class S from about 35 nodes on, except things like C at the extreme places. Then the step needs no separate treatment of B: x and y pass the parity on.
   Result of 11: from 37 nodes the demands left by joining are all near an end, and those tried by search are all solvable: joining lists are incomplete. Cuts: with parity asked at EVERY end letter and j = 5 a usable cut exists for all pairs at 36 to 42; with j = 4 a few pairs lack one.
**12. Jp5 with feedback** (search what joining misses, put it back in the tables). Guess: truly impossible demands only for v within 2 steps of the end that carries the demand and an extreme place, from about 24 nodes on.
   Result of 12: guess wrong, better than hoped: with 3,000-step restarts the direct search meets every sampled demand from 28 nodes on (3 of 3,000 open at 24, 4 at 26), also near the ends. So Jp5 seems to hold in class S from 28 nodes with NO exceptions beyond the balance rule. Base window about 28 to 66.
   Result of 12: base closed: all allowed demands met from 31 to 61 nodes; every pair has a usable cut from 61 on. My rules for the parity at the cut were wrong three times on the way (forced places next to a leaf on place 0; a bare cut end with v the only other bare node; the tight shapes at the far end); `sweep.cpp` and `casecheck.py` caught what my reading did not.

**13. The bare tail (after the class with bare nodes on one side).** Guess before testing: the only stuck place is the middle of the larger side (tables: yes, all missing entries are of this kind), and the edge with sum (size of a side) − 1 can be opened to take 4c nodes. Result: rule right (15,951 of 15,951). I expected it to reach only tails well over half; it already reaches the shortest stuck tails for X from about 15 nodes on (249 of 250), and for smaller X search finds the rest. Credit, checked afterwards by a second reader of the paper: built from Kotzig 1973, Theorem 4, Lemma 5 and the exchange of Lemma 9; the insertion itself is not in that paper (one paper checked; no novelty claimed).

**14. One start for a whole class.** Guess: cutting inside X with v on place 0 of the inner half gives the start for every X of the class. Result: yes, except 0 1…1 with an even number of 1s, which I had not foreseen: parity on both sides of the cut. Starts exist there too, by search.

15. **Class U(1), `unify.cpp`** (24 Dec, written before the run). Expected: from about 31 to 34 nodes on every demand (j = 5) is met or excluded by its first sums; below that, open pairs thin out with size as for class S (β = 0: 160 pairs at 25 nodes, 0 at 31).

Result: 31 to 34 nodes, 0 open (n = 25 to 30: 538, 209, 114, 46, 10, 9 pairs not found). Excluded by the first sums: always the same 44 or 52 demands per size, all with the bare interior nodes in one run of at most 2 beside v at an end.

16. **Margin**: a cut between a spine node on E and the next on O nearest the balance point misses the balance by at most 3, and O - E inside a piece is at most β + 1, so j = β + 4 should do. (Agrees with the scan: j = 5 enough at M ≤ 6, not at 9; j = 6 enough at 9.)
17. **Base above 34 nodes** (`cuts.cpp`, `mid.cpp`, `wide_base.sh`), expected: nothing open; from about 57 nodes on every pair has a simple cut. Samples of 1500 left-over words at 35, 38, 41, 44, 47 nodes: nothing open.

18. **All sizes** (`window.cpp`, `small.cpp`): expected a cut always; found: always, except for words 0 0 0 1 … with v at step 2 (same trees as 1 0 1 …). Left out by the rule "no 000". From 65 nodes on no word is left, so the base is 31 to 64 nodes. Places without wishes, 16 to 30 nodes: nothing missing.

Result of 17 (24 Dec, 07:47 UTC): 35 to 64 nodes, 0 open, as expected; search needed up to 58 nodes, only cuts from 59 on (expected: 57).

19. **Surplus 2, margin 6** (24 Dec, before the run). Expected: pairs not settled die out about 4 to 6 nodes later than at surplus 1 (0 from about 35 to 38 nodes on), since a margin of 6 on both sides needs longer rows; the excluded demands keep the four shapes A to D. Ends the attempt: open demands that a complete search shows impossible at 40 nodes and more outside the four shapes.

Result of 19 (partial, stopped at 26 nodes): 4,939 and 2,980 pairs not settled at 25 and 26 nodes; thins out, but slowly.

20. **Proportional margin** (`half.cpp`). Idea: wish "not on the last M places" with M = floor(side/2) + k instead of 5. It passes to the pieces (M(P+P') - P' is at most M(P)), and a side is at most twice the other plus 1, so the fit of the pieces needs no condition on the sides. First scan, k = 0, runs of at most 2 bare nodes, random words: 24 nodes 10 of 16,000 impossible, 30 nodes 0 impossible and 1 open. Expected for k = 2 to 4: the impossible ones move up by some nodes but vanish by 36.

Result of 20: the demands behave as expected (0 impossible at 32 nodes in 60,000), but the wish does not pass to a piece on the upper places; the claim that it does was wrong. Run of `unify` with HALF=1 stopped before 28 nodes finished.

21. **Surplus 2 with the old margin 5** (24 Dec, before the run). `margincut.cpp`: in all words of surplus at most 2 with 20 to 22 letters, and in 15,000 random ones of 45, some cut has a miss of at most 5, or 6 with both pieces free and none tight. So the margin of WIDE.md should do. Expected for the base (`unify 2 .. 5`, no 000): 0 open from 31 to 33 nodes on, as at surplus 1; excluded demands the same 36 or 40 per size. Ends it: open pairs at 34 nodes that a longer search does not settle.

Result of 21: as expected. 27 to 33 nodes: 113, 44, 10, 9, 0, 0, 2 pairs not settled; the 2 at 33 found by a longer search. 34 and 35 nodes (cuts, then mid): 0 open.

22. **Surplus 2, sizes 44 to 103** (24 Dec). Expected: no pair without a simple cut from about 65 nodes on, as at surplus 1; the pairs without a cut at 44 to 64 all met by `mid` or a longer search. Found so far: `BETA=2 window 16`: 4,009,752,810 states, 0 without a cut, |R_x − R_y| ≤ 5 (the 14-letter window is too narrow: 43,304). `smallb`: from 73 nodes on always a cut. `fill`: 66 to 72 nodes 0 without a cut (the first 68 to 72 also with the older `cuts` on the same beginnings: 69 to 72 done, 0). 34 to 42 nodes: 0 open; 1, 3, 4, 6, 5 pairs at 38 to 42 needed a longer search.
    Check of `fill` against `cuts` at 42 nodes: every pair `fill` lists is on the list of `cuts`; `cuts` has 29,000 more (of 5,933,416), where it starts its search for a right cut one step too late. That errs on the safe side.
