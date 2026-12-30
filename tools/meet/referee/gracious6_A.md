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
