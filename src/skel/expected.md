# Written before the runs

22 Dec 2026, before any run of this folder.

1. **Bigger lines next to smaller ones.** Birth = a first leaf put on what was a leaf. Guess: for every pair (bigger skeleton, one end node taken off) some stored line below gives a ready line above with at most 2 edges re-numbered; for about half of the pairs 0 is enough. For a *given* stored line below, 3 edges fail for one line in five.
2. **Settling the bigger skeleton from the lines below only** (birth of 1, 2 or 3 leaves at once, at most 3 edges re-numbered, then cones): all 9 skeletons with 4 inner nodes, more than 20 of the 26 with 5.
3. **The 32 open skeletons with 6 inner nodes:** most close with clean sets of 3 to 6 leaves; 3 to 8 stay open for lack of search.
4. **Lines needed per skeleton** (after throwing away the ones not needed): grows, about times 3 per extra free node (a node that is not v and not p), not bounded.
5. **Tournament.** (a) star of 2 or 3 leaves at once: survives, never the only way. (b) hang a star: dies at once as an only rule, because the node must stand at the right depth. (c) new inner node on an edge: dies early.
6. **Tower with at most 3 edges per step:** 30 nodes fine, 50 mostly, at 100 the search is stuck on long bare legs.
