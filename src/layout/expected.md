# Guesses written before each run

**1. k equal stars (before `stars.py`).** Outer piece: star, common node r, star. The other k - 2 stars inside, centres high, low, high, low, ... By hand: lengths s, 2s, 3s, ... and (k-2)s, (k-3)s, ...: graceful for every k >= 2 and every size s.
More generally k equal caterpillars, laid alternately, work when the root is in the middle of its side (x nodes on that side, d of them outside the root: x = 2d + 1 mod s).
   Result of 1: right, 1,599 pairs. And the rule itself is Koh, Rogers, Tan 1980 (Theorem 5 with Corollary 7a): any collection of interlaced trees leaves exactly m - 1 lengths, and any host tree with those lengths joins them.
**2. One cut (before `onecut.py`).** One cut edge uw, one equation: depth of u in its piece = depth of w in its piece. A spine node has 2 possible depths, a leaf a run of them. Guess: a tree with c = 1 needs more cuts exactly when for every edge
that leaves two caterpillars the two depth sets do not meet. That should give every extra tree with c = 1 in the table of `src/jump0`, and no other.
   Result of 2: guess wrong. The table of src/jump0 counts edges off one staircase. A lone node may then lie in the MIDDLE of a piece's zigzag, which nested pieces do not allow. Second kind of solution: leaf w belongs at u, lies in the zigzag as a leaf
   of z, and w is halfway between z and u (Cattell's move). **2b.** Guess: the two kinds together give the exhaustive list exactly.
   Result of 2b: guess wrong again: the INNER piece needs no gap, so its end may stand on any slot with t nodes before it, on either side. With slot sets for the inner piece: see tables/onecut.txt.
   Final result of 2: the three kinds together give the exhaustive list exactly, 9 to 14 nodes.
**3. Unequal stars as a linear system (before `cone.py`).** Stars inside at r's shell, sides H or L each, r at distance t from the gap. Length of a high centre t + (highs used before), of a low one t + (rest) - 1 + (highs used before); must be the rests in some order.
By hand for H L H L H L: sizes a, b, a, c, b, a with a star of size a next to r: c is free. Guess: the number of free sizes for m inner stars is about m/2 + 1 at best, so all-different sizes need further cuts.
**4. What do the exceptions share?** Guess: few different edges that leave caterpillars, and small slot sets there; parity as such is not the reason.
   Result of 3: at most 2, 2, 3, 3, 3 free sizes for k = 3 to 7 stars; no choice of all-different sizes of 2 or more works for k = 3, 4, 5 (direct test). Fewer than guessed.
   Result of 4: guess half right. 30 of 78 trees that no nested cut serves have a single edge to cut (297 of 2,767 in all); the others have 3 to 5 cuts, all missing.
**5. How many extra cuts for k all-different stars (2, 3, ..., k + 1 leaves)?** Guess: 1 or 2 extra are always enough, since each extra cut adds a factor of about n choices against one more equation, and the count of orders grows like k!.
   Result of 5: 2 extra cuts are enough for k = 3 to 9 (n to 64); 1 is enough only at k = 4 as far as found. Always the two extra cuts are leaves. No order rule seen. From k = 10 on the search mostly runs out of time.
**6. Equal profiles (before the test in `stars.py`).** Any gap-labelled tree with r at y + d nodes from the gap, then m branches, each with x = 2d + 1 nodes on the root's side, y on the other, root in the middle of its side, laid alternately: argued, so 0 failures expected.
**7. The one-cut rule at 30 to 500 nodes (before `onebig.py`).** Two random caterpillars joined at random nodes. Guess: the share that one cut serves goes to 1, since a cut edge can be chosen in more ways.
   Result of 6: 20,000 random cases, 0 wrong.
   Result of 7: guess wrong. The share falls: 95, 93, 80, 52, 42 percent at 20, 30, 50, 100, 200 nodes; the number of edges to choose from falls too (4.5 to 2.5).
