# Expected, written before each run

Words: letter (K, L) = a spine node x with K leaves and one arm y that carries L leaves. Ring s>t = first spine node on slot s, last at depth t.

**0. By hand, before any program.** Ring of two letters with K1 = K2 = 0, s = t = 1, works for ALL L1, L2:
from the gap outwards, one side: L1 leaves of y1, x1, y2; other side: y1, x2, L2 leaves of y2.
Lengths: y1's leaves 1..L1, x1y1 L1+1, x1x2 L1+2, x2y2 L1+3, y2's leaves up to L1+L2+3. So spines whose nodes carry exactly one star each close at once.

**1. Which skeletons have a line with that gap and free doubling in every direction?**
A staircase argument (blocks of slots filled in order of length) says: if all of K, L are large and unrelated, the centres must form a path, so 3 letters with K, L all free should have NO full cone unless sets of 2 or more leaves help.
Guess: singles never give a full cone for 2 letters with s, t bounded; pairs do for even numbers. So target 1 closes only with parity classes, or not at all.
Found (1): wrong for free s, t. Three letters DO have full cones (rank 6 of 6) with that gap, e.g. K,L = 1 1 | 2 1 | 1 2. Two letters with s, t fixed (0..3): best rank 3 of 4, and most words have no line.

**2. Three letters, s and t fixed.** Guess: rank 5 at most (one relation always tied to s, t), full rank only from 4 letters on.
Found (2): right. Three letters, s and t from 0..3 (33 to 57 words each, to 16 nodes): rank at most 5 of 6; at 0>0 and 0>1 every word tried has a line. Typical cones keep L1 - L2 + L3 fixed, or leave all free but one L.

**3. Four letters, s and t fixed.** Guess: rank 8 of 8 appears at 18-20 nodes if it appears at all; I give it 40 %. If the best stays at 7, the missing direction is an alternating sum of the L.
Found (3): no full rank. 4 letters, all words with up to 2 extra leaves: best 6 of 8 for s, t in {00, 01, 11}; with s and t FREE best 7 of 8 (some of these stopped at the limit). Per length 2, 3, 4: 4/4, 6/6, 7/8 free; 3/4, 5/6, 6/8 fixed.
So one table for K and L both unlimited at every spine node looks out of reach for cones of lines with that gap.

**4. Tables by letter class.** A class is a number or "that many or more" (written 2+). "+" is served by one leaf that comes off alone and lies where doubling keeps s and t (or by s = 0 / t = 0 for the end nodes).
Guess: closes for K any, L <= 1; closes for L any, K = 0; does not close for K any, L any.
Found (4, first pass, exact search, rings to 5 letters and 18 nodes): letters "any number of leaves + exactly one leg of 2" CLOSE (767 states, nothing unserved). "Exactly one arm with 1 or more leaves, K = 0" closes for even length; odd lengths need another last piece. Bare spine nodes mixed in, or nodes with leaves and no arm mixed in: open so far, a few dead words (010000 with 0 = leaves only, 1 = leaves and a 2-leg).
The guess "K any, L <= 1 closes" needs longer rings for the words with armless nodes.

**5. More letters.** Guess: K any with exactly one arm of 1 or 2 leaves closes with rings to 5; K any and L any does not at any ring length.
