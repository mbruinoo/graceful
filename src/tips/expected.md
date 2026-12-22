# Written before each run

## Run 1. Which tip is the reliable one? (exact ready counts, legs-only trees)
* Every tip works from about 9 nodes on (the join worker saw this to 22 nodes for v without spare leaves).
* By count of lines: the tip farthest from v has the most lines; the tip of a leg on v the fewest.
* "The tip of the shortest leg always has the largest count" dies before 12 nodes. "The deepest tip has the largest count" dies too, but later.

## Run 2. The hard spot: K legs of 2 on one node q
* Set-up: put the K legs as one *block* into the throat of a line of the rest H, where q stands at depth t.
  All arcs of H grow by 2K, so only the block matters: q on slot 0, slots 1..t blocked, slots t+1..t+2K free, lengths 1..2K.
* Guess: a filling exists for every t up to about K/2, with a few small exceptions, and no parity condition
  (the far end of a leg may lie on either side of its first node).
* Guess: a tip of the block comes off alone in some filling whenever a filling exists and K is 4 or more.
* Guess: legs of 3 allow t up to about K; one long leg beside the short ones makes everything easy.

## Run 3. Fattening a small filling to all sizes
* Interval lemma: X, Y, D intervals of k numbers, k odd, mid X = mid Y + mid D or mid Y - mid D: then k legs q - x - y, lengths x and |x - y|.
* So each leg of a small filling may be blown up to k_g legs (k_g odd), if the linear equations between the sizes and t allow it.
* Guess: most fillings are rigid (0 free directions); a few with K = 6 to 9 have 2 free directions, and some ten of them cover all (K, t) with t up to K/2 apart from a finite list.
Found (run 2, 3): exact, largest t with a filling for K = 1..10: 1 1 2 3 3 4 5 6 6 7, and every smaller t works. (I first wrote this as (2K+1)/3 rounded down; that is wrong at K = 8.) All fillings are rigid (0 free directions): my guess was wrong.
(A first run counted legs of 1 node by mistake; those numbers were thrown away.)

## Run 4. Nested pairs with a patch
* t = 0: pairs i, 2K+1-i with the even one next to q. Lengths: even ones from q, odd ones inside the pairs. Works for every K, by hand.
* t > 0: the same nest, sum 2K+2t+1, breaks only near slots t+1..2t, near the centre and near the top. Guess: for every fixed t a patch of
  about 2t legs near these places repairs it, the same patch for all large K of one parity.
Found (run 4, first part): patches at the two ends and the centre exist at K near 50 for every t to 12, but they are accidents of that size: they use
lengths of different zones that happen to be equal. With zones kept apart there is none (even with fractions: exactly t/2 lengths stay wrong, a parity law).
With zones at 1/8, 1/4, 3/8, 1/2 as well, the obstruction is gone. New guess: one patch for each t and each K mod 8, for every t.

## Run 5. The rest H: how shallow can q stand?
* H = v with leaves, bare legs a, b, .. and a path of m nodes that ends in q.  v on 0, throat.
* Guess: with one leg a the least depth of q stays at 0 to 3 for all a and m (the end of the leg takes the depth); with two long legs it also stays bounded,
  with exceptions when m is 1 or 2.

## Run 6. Legs of 3, and mixes of 2 and 3, as one block
* Guess: range of t grows faster than for legs of 2, about t up to the number of legs, since the third node comes back to the side of the first.

## Run 7. Random legs-only trees of 50 and 100 nodes
* Family 1: a random legs-only rest H of 8 to 16 nodes, one node q in it carrying all the other nodes as legs of 2 (and some of 3). Guess: 90 percent built.
* Family 2: any random legs-only tree. Guess: the rule mostly fails, since few of them have one node with many short legs, or it cannot be decided quickly.

## Run 8. A tip of H that comes off alone
* Not planned: noticed that such a tip survives the hanging unless it stands between q and the throat.  Guess: with one bare leg on v it exists at depth 0 or 1 for most a and m.
Found: only for a leg of 2 or 3 at depth 1, never for 4 to 9 (m to 8); at depth 2 or 3 for every leg of 4 to 10 and nearly every m.  Whole trees rebuilt and checked: 20,000, wrong 0.
Run 7 found: 45 of 100 at 50 nodes and 54 of 100 at 100 nodes, not 90.  Family 2 did not finish at 50 nodes.
Run 6 found: about 2b for b legs of 3 (blocks to 15 nodes), faster than for legs of 2, as guessed.
