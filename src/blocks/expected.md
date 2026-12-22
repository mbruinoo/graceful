# Written before looking (22 Dec 2026, 12:20)

* **Definition.** If B sits on |B| neighbouring slots and everything outside passes over, count lengths: the outside brackets need
  lengths above |B|, there are exactly as many as there are such lengths, so B's own brackets have lengths 1 .. |B|-1 and the
  joining bracket has length |B|. So a block is nothing but a *graceful line of B alone, with w on slot t*, t the depth of the parent.
  I expect the "joining length" to carry no information, and the state to be (graceful line of B, t).
* **Coverage.** Not every tree is covered (292 of 1,970 at 13 nodes, known). At every branch: rarely, under a tenth of trees.
* **Which t can w take in a line of B alone?** I expect: every t for w of degree 1 or 2 once B has about 7 nodes, holes for hubs, parity
  holes when all other degrees are odd.
* **Growth at fixed t.** With j = 0 it dies early for t >= 1 (depth law). j = 3 serves nearly everything, j = 2 most of it, hubs fail as in
  src/renumber section 2.
* **Two blocks.** They cannot both be blocks (each would pass over the other). A pair has to be nested or be one block of a forest.
  I expect the depth law to become a weighted sum over all nodes with weight 2 - degree, and that alternating which of two
  bare legs is innermost does not help.
* **All sizes.** I hope for: a long spine with bounded bushes hung on it is a chain of blocks inside blocks, each with a throat, and the
  only thing handed from one to the next is t. Then a finite check over (bush types) x (t up to a bound) gives a statement for all
  lengths. I expect it to work for small bushes and t up to about 8, and hubs of unbounded size to be out of its reach.
