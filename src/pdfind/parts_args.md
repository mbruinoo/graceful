## 1. The exact procedure

[`exact.py`](exact.py) turns "T has a line with v on slot 0 that serves every leaf class" into a yes/no formula. A SAT solver either gives the line or ends with an exhaustive NO.

* *The line.* Which node is on which slot; for each length L, on which slot the bracket of that length starts; which edge has length L.
* *A leaf comes off.* Take off a leaf y (and maybe a partner z). Every bracket left loses as many units as it passed over leaves taken off: 0, 1 or 2. The rest is graceful iff no two of the new lengths agree
  (there are as many brackets left as lengths allowed, and none can become 0 or too long). Two brackets of old lengths L < M can only agree afterwards if M − L is 1 or 2. So it is enough to look at neighbours in length:

```
   one leaf:   length L not over y, length L+1 over y                 → both become L        forbidden
   two leaves: L loses k, L+1 loses k+1  (k = 0, 1)                    → equal                forbidden
               L loses 0, L+2 loses 2                                  → equal                forbidden
```

  This is complete, because it is just "no two lengths agree" (argued here, not refereed; the counts below test it).
* *True pair.* Both leaves are also required not to come off alone. *Classes:* leaves alike under symmetries of T that fix v. One leaf of each class is enough.

What the rule says about a pair, longest bracket first (this is T4 of [README §24](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)): brackets longer than both pass over both, shorter than both over neither,
and in between each passes over exactly one, except that two neighbours in length may instead pass over both and over neither, the longer one over both (the block "02"). Call a pair *sorted* if there is no such block.

| nodes | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| rooted trees | 20 | 48 | 115 | 286 | 719 | 1,842 | 4,766 | 12,486 | 32,973 |
| exact procedure says NO | 1 | 1 | 5 | 6 | 14 | 16 | 34 | 44 | 83 |
| of these, v of largest degree | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

The NO row is the row on record in [`glue_A.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/glue_A.md), number by number. Every YES line passes [`check.py`](check.py), written from the definition.

*Certificates.* [`cert.py`](cert.py) solves a NO case with a second solver that writes a proof, and [`rup.cpp`](rup.cpp), about 40 lines, checks every step of it. The check covers the formula, not the translation; the table above covers the translation.

**Sorted pairs are not enough.** PD with sorted pairs only **fails** at 10 nodes, on `((())(()())(()(())))`, and again at 13 on `(()(())(()((((()(()))))))`; both NOs have a checked proof. With the block 02 allowed both have lines.
At 10 to 13 nodes these are the only two exceptions among all 3,264 pairs. So an induction for PD must keep the block 02. It also matters for the search: see §2.

## 2. The finder

[`beam.cpp`](beam.cpp) draws brackets longest first. For every leaf it knows, at every moment, whether that leaf can still come off:

```
   core  = slots that every bracket so far passes over.   A leaf can be the longer one of a pair, or come off alone, only if it is put into the core.
   alone = no shorter bracket has passed over it since.
   cand  = slots where a partner would still work: each new bracket must pass over exactly one of leaf and partner (or make the block 02).
```

A drawing in which some leaf class has lost its last chance is thrown away at once. So the search never finishes a line only to find a leaf unserved. Without the leaf condition the same program gives a plain graceful line for random trees on 50 nodes in at most 0.24 s (12 of 12) and for 10 of 12 on 100 nodes in under 5 s: the leaves are the whole difficulty.

What made the difference, in this order:

1. *Backing up.* Keep the dead ends that got furthest, take back a random number of brackets, go on from there with a handful (2 to 32) of drawings side by side.
2. *The right length sum.* If every bracket still to come passed over the core, the lengths still needed would have to add up to a number read off the drawing. Prefer drawings where this nearly fits.
3. *The block 02.* The three-armed trees of §4 stood open after 8 s a tree without it, and all fall within 4 s with it.

The finder never says NO.
