# Guesses written before each run

**1. Counting (before `cover.cpp`).** Re-hang leaf x; in all K leaves change numbers (x and K - 1 others), all other nodes stay. The K numbers and the K lengths are dealt out again. Choices: about n^(K-1) for
the other leaves. Conditions: K lengths must fit. So about C_K / n repairs of size K for one leaf move, with C_K growing like K!. The first write-up (`src/jump0` section 4) said "no n in it"; that forgot
that x itself cannot be chosen. Guess: at fixed K the share of leaf moves that can be repaired falls like 1/n, so the least repair creeps up like log n / log log n and "10 edges, flat" is an illusion of the range 50 to 1,000.
Second guess: labellings with regular stretches (staircases) do not follow the count, because many sums coincide there.
   Result: share times n is 0.5, 1.1, 2.1, 4.2 for K = 1 to 4, constant from 20 to 400 nodes. First guess right. Staircases follow the same law, slightly later: second guess wrong.
**2. All repairs, not only leaves (before `cover_all.cpp`).** Guess: the same 1/n with constants two to four times larger, since a moved inner node must please several edges at once.
**3. Prediction (before `count.cpp`).** With the expected numbers N_K added up, half of the moves are repaired when their sum passes 0.7. Guess: median least repair 6 at 50 nodes, 9 at 1,000, 12 at a million.
   Result of 2: same law, constants about 1.5, 5.5, 20 for K = 1, 2, 3 (three to ten times the leaves-only ones). No constant K can do for typical labellings.
   3 was dropped as a separate program (two leaves on one node trading numbers were counted as repairs); the shares of `cover.cpp` give the prediction instead.
**4. Long walks (before `long.cpp`).** Thousands of random leaf moves, each repaired, at 50 to 200 nodes. Guess: no drift; work per repair and the K = 3 share stay at the level of fresh random labellings.
**5. Growth n to n + 1.** The new number n and the new length n must meet at the node on 0, so a neighbour of that node must move. Guess: works, somewhat larger repairs than re-hanging.
   Result of 5: my search stalls near 30 nodes, but exact counts show growth is CHEAP at small sizes (mean 0.47 to 1.56 edges elsewhere at 5 to 11 nodes, worst 6): the search moves nodes, the cheap repairs re-hang branches.
   Same 1/n law for growth (share x n about 2.2, 3, 7 for K = 0, 1, 2). Leaves-only repairs vanish when the missing length is near n.
**6. Tree or labelling? (before `spread.cpp`).** Many labellings of ONE tree at 40 nodes: guess: the K = 3 share varies by less than a factor 2 between them, more between trees; pushing it down by choice of labelling gets to about half.
   Result of 6: factor 5 between labellings of one tree (guess wrong), pushed down to a third, but 160 of 160 random leaf moves from pushed-down labellings repaired at once.
**7. Every leaf move (before `all_moves.cpp`).** Guess: a few unrepaired moves per labelling, all with a missing length above 0.8 n, equally for pushed-down labellings. Repairs: one long chain, few or no switches, spread over the whole line.
   Result of 7: 3,983 of 3,984 moves repaired within a second, pushed down or not. Repairs are 1 to 2 closed chains over half the line, about 8 nodes of which 2 are inner nodes; not switches. Not local on the line.
**8. How few leaves? (all_moves with STAIR=r: a zigzag caterpillar; r = 0 is a path, r = 0.5 random).** Guess: fine down to about 25 percent leaves, then failures rise fast; a path fails mostly.
   Result of 8: guess wrong in kind. The one unrepaired move of 7 stays unrepaired after 10 s. Zigzags resist at every leaf share, also at middle missing lengths: the labelling matters after all, and the K = 3 share was the wrong adversary.
**9. Shaking a zigzag (all_moves with STAIR and SHAKE=m: m re-labellings of the same tree first).** Candidate P: share of leaves that can turn over (parent - d and parent + d both on the line).
Guess: P rises with m and repairability comes back with it, within about n steps.
   Result of 9: guess wrong. 60 re-labellings leave the zigzag an α-labelling and as hard as before; the share of turnable leaves hardly differs from random (0.29, 0.35). What differs: edges not over the best gap, 0 against 9.
**10. Same tree, labellings with different u = edges not over the best gap (labellings from the piece builder with at least MINCUT cuts).** Guess: failures fall steadily with u and are gone at u about n/6.
   Result of 10: failures (0.5 s) fall from 20 to 50 percent of the tries at u = 0 to 0 to 12 percent at u of 5 or more; exact at 10, 11 nodes: least repair of 6 or more in 1.3 percent (u = 0) against 0.3 to 0.7.
**11. Parity (before the split runs).** Sum of all lengths = n(n-1)/2 and |a-b| = a+b mod 2, so sum of deg*number = n(n-1)/2 mod 2 for every graceful labelling. If only leaves change numbers, a re-hang from q to p changes the
sum by p - q. Prediction: with p an inner node and p - q odd, leaves alone NEVER repair, at any K; found repairs there always move a node of even degree. In a labelling whose S has only odd degrees, p or q itself must move.
   Result of 11: right. 0 of 15,061 odd moves by leaves alone, 5,979 of 14,381 even ones.
