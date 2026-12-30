# Referee A: "every tree is 6-gracious" (round 4), 30 Dec 2026

**Verdict: stands with a small repair.** I could not break the statement, the certificate or the put-back step. The repair is to the write-up: its row for half (B) does not by itself cover every tree.

## The repair
1. `check/centroid.py` tests **one** witness tree per size for pieces that point toward the centroid. For k = 6 the sizes with a centroid-rooted tree free of downward pieces are 1–5, 7, 9, 10 edges; at 7, 9 and 10
   one caught witness says nothing about the other such trees of that size. They are covered by the exhaustive run `python3 small.py 6 12` (rerun here: 2288 trees, the only ones without a listed piece have at most 5 edges).
   So (B) is **centroid.py and small.py 6 M with M ≥ 10 together**; the write-up's table and argument should say so.
2. Stale sentence in round 4: the 25-edge tree of `survivor.txt`, "no piece away from the root", belongs to an earlier list. With the present `cert_k6` no 25-edge centroid-rooted tree is free of downward pieces, and the tree has a piece.
3. Minor: `centroid.py` exits 0 whatever it finds (read the text); `mutate.py`'s four forests remove nothing for two of its four choices at k = 6 and three at k = 4, so those controls are empty.

## Put-back step, by hand (holds)
Let T have m edges, P a listed piece with pk edges. T − P is a tree (branches are disjoint and hold no cut node) with m − pk edges.
* **Colouring.** By induction take the rest labelled for the colouring needed. Either colouring is available: x ↦ m − x keeps the node remainders and turns a labelling for one colouring into one for the other.
* **lab.** New nodes and edges use each remainder p times, which is exactly the difference between {0..m} and {0..m−pk} (and between {1..m} and {1..m−pk}). Edge lengths are differences, so all new numbers may be shifted by cut node 1's number r₁; the shift keeps the node remainders because each is used p times.
* **Line colours swapped.** Negate all new numbers and the keys: up − down is unchanged, and lab has all keys.
* **repair.** v is full, so in the rest v is a leaf with neighbour x, length b, and x = r_v ∓ b. Keep the rest's labels except v. The new v and branches use each remainder p times plus one a (seen from x), a + x = r_v, and each length p times plus one b. So the totals are right; the rest minus v need not be gracious.
  x equal to another cut node is fine: its number is then forced by b and agrees. Another cut node cannot be a second neighbour of v (v is full), and v is in no other taken branch (cuts are disjoint).
* **Induction and base.** The property used is the one proved: every smaller tree is 6-gracious. Trees with at most 5 edges have graceful two-colour labellings (checked by `small.py`).

Definition: matches the statement quoted in `notes/papers_read_9_gracious.md`. I did not read the paper itself.

## What was run (my programs in `work_gracious6_A/`, written from CERTIFICATE.md; they import the authors' code only in sound.py)
| run | result | time |
|---|---|---|
| `check_a.py 6` | 2301 lines, 0 bad | 0.3 s |
| `centroid.py 6` | no survivor with 201+ nodes; sizes to 345 edges as above | 112 s |
| `small.py 6 12` | pass | under 5 min |
| `exh.py 6 16`: every tree to 16 edges, **whole induction end to end** (cut, label the rest, put back, check from the definition; random colouring) | 0 failures (48 629 trees with 16 edges); 504 lines used | 310 s |
| `big.py 6 1..4`: the same on random trees to 406 edges (spiders, big stars, long paths, bushy, several high-degree nodes) | 21 426 trees, 0 without a piece, 0 bad labellings; repair used about 8 000 times, x a cut node about 300 | 4 × 150 s |
| `sound.py`: the authors' closure says "has a piece" only if a real piece exists (random subsets of the list, random rooted trees) | about 59 000 claims, 0 false | 4 × 150 s |

**Controls that fail as they should:** one spoiled `lab` number and one spoiled `repair` number (`check_a.py`: 1 bad line each); my finder with the one-node lines removed, or the 6-edge lines removed, finds trees without a piece;
`centroid.py 2` with one of the two k = 2 lines dropped reports "NOT settled". **Not finished:** `mutate.py 6 0`, `6 1` and the list without one-node lines at k = 6 ran about 12 minutes without output and were stopped.

## Not checked
That `check_b.py` + `centroid.cpp` is a correct proof for all sizes was read and tested (above), not proved line by line. Both halves remain computer-only. Status is not mine to set.

## Second pass: the acting helm's attack order (30 Dec 04:31 UTC). Verdict unchanged.

1. **Definition against the paper.** Checked only against our quoted statement (`notes/papers_read_9_gracious.md`): a tree with q edges has q + 1 nodes; node remainders as among 0..q, length remainders as among 1..q; length = up − down.
   That is what `check_a.py` and my `verify` test. The one-node tree (no edges) is trivially fine. **I could not read the paper**: its repository page (oro.open.ac.uk) is blocked from this session. A web search summary of the abstract agrees on k = 2 to 5 for every non-null tree.
2. **Repair when v or its parent x touches another cut.** v cannot be a second cut node and lies in no taken branch, so its only possible untaken neighbour is x: another cut can touch v only by being x. Then x's number is r_v ∓ b, which is what `L[b]` assumes.
   x may not lie in another taken branch (the stated condition; `direct.py` enforces it, and downward pieces in `check_b.py` satisfy it automatically). Only one cut is repaired per numbering, so two full cuts that are each other's parent cause nothing.
   `forced.py` builds, for every listed line and every choice of hub, a tree with the other cut nodes next to the hub or two nodes away, forces that line at the top and runs the whole induction: **259,424 put-backs, 0 failures** (x a cut node 3,667 times over all levels; 4 × 140 s).
3. **Centroid root, branches of 100 or more counted only.** Holds. A tree with n ≥ 201 nodes and no downward piece, rooted at a centroid: two or more large branches (tested); exactly one, of size L ≤ n/2, leaves n − 1 − L ≥ L − 1 ≥ 99 nodes in small branches (tested);
   none leaves n − 1 ≥ 200 (tested). Every smaller n is inside the exact table (to 346 nodes), which adds branches in increasing size, so any multiset is reachable. A kind counts as large if its largest size is at least 100.
4. **Third program for half B** (`family3.py`, finder only): 54,377 structured trees with 6 to 200 edges (m equal branches for every rooted tree of at most 7 nodes, two kinds of branch, spiders, decorated spines, many stars or brooms on one or two nodes):
   **0 without a listed piece**, 13 s. Five stars of four leaves on a node has one.
5. **Later papers with k ≥ 6.** Two web searches found none. This is thin: the citation lists of Semantic Scholar and OpenAlex are blocked here, so "cited by" was **not** checked. Bell and Cummins (2019) cite the paper and are already read in `LITERATURE.md`.

## k = 7 (round 5). Verdict: **stands with a small repair** (the same one as for k = 6)

**Repair.** Half (B) is `centroid.py 7` **together with** `small.py 7 M` for M ≥ 12: the sizes with a centroid-rooted tree free of downward pieces are 1–7 and 12 edges, and only one witness per size is tested.
With M = 12 (run here) the statement is covered exactly. **The base needs no appeal to the paper:** `small.py` gives all trees with at most 6 edges (indeed every listless tree to 12 edges) a checked gracious labelling.

The put-back argument and the centroid argument above do not depend on k (pieces now have up to 42 edges, still below the threshold of 100 nodes for a large branch). Programs as above, with `K=7`.

| run (k = 7) | result | time |
|---|---|---|
| `check_a.py 7` | 1943 lines, 0 bad | 0.3 s |
| `centroid.py 7` | no survivor with 201+ nodes; to 345 edges only at 1–7 and 12; the witnesses at 7 and 12 have a piece | about 15–20 min, over 2 GB of memory |
| `small.py 7 12` | 2288 trees; without a listed piece exactly those with at most 6 edges | under 3 min |
| `exh.py 7 16`: whole induction end to end, every tree to 16 edges | 0 failures | 120 s |
| `big.py 7 1..2`: random trees to 406 edges, end to end | 11,517 trees, 0 failures | 2 × 150 s |
| `forced.py 0..3`: cut nodes next to or near each other, each line forced | 662,425 put-backs, 0 failures | 4 × 140 s |
| `family3.py`: 54,150 structured trees to 200 edges | 0 without a piece | 22 s |
| `sound.py 1..2`: closure says "piece" only when there is one | 32,430 claims, 0 false | 2 × 150 s |

**Controls that fail as they should:** one spoiled `lab` number, one spoiled `repair` number (1 bad line each); without the one-node lines, or without the 7-edge pieces, the finder reports trees without a piece.
No drop-line control of `centroid.py` itself at k = 7 (too slow; the k = 2 one above is the only one).

**Not checked:** round 5's other statements (the largest piece is (k − 1)k; the lemma on k leaves; the 2k hunt). Both halves remain computer-only; there is one program for the sizes-of-all-trees half, tested but not doubled.

**Rerun with the repaired check programs (commit 5896c53).** `check_a.py 7` exit 0; `centroid.py 7` "passes; (B) also needs small.py 7 M with M ≥ 12", exit 0; `small.py 7 12` passes, exit 0; `mutate.py 7` exit 0:
the untouched list passes and all four planted faults are caught. It has no planted fault for `centroid.py` at k = 7, as its README says. Verdict unchanged; the write-up now carries the repair.
