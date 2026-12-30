# Paying back complete sets of remainders: controls k = 2 to 5 close, k = 6 does not yet

**Result (second round, 30 Dec).** A compiled closure with the paper's repair reproduces the theorems of Grannell, Griggs and Holroyd for k = 2, 3, 4, 5 (**Classical**; this is a control, one program). For **k = 6 it did not
close** in the hour. The program only cuts away from one root, and the trees it got stuck on do have a piece when cut from the other side, so **no tree without a piece is known**.

## Run it
`g++ -O3 -shared -fPIC -o search.so search.cpp`, then `python3 close3.py k Q1 Q2` (Q1: most edges in a piece at one node; Q2: at two or three nodes). `NOREPAIR=1` switches the repair off.

| k | Q1, Q2 | outcome |
|---|---|---|
| 2 | 4, 4 | closes |
| 3 | 6, 6 | closes |
| 4 | 12, 12 | closes; **does not** without the repair, as in the paper |
| 5 | 20, 20 | closes, in under a minute |
| 6 | 24 to 42 | no: kinds of rooted tree keep growing, or a repeating step appears |

"Closes" means: finitely many kinds of rooted tree have no piece and no step repeats, so trees without a piece have bounded size; those small trees rest on the paper's computer check to 20 edges (the bound was not printed here).

## What blocks k = 6
* The repeating trees are long spines carrying 2-edge branches and leaves. `DOWN=1 python3 checktree.py 6 30 CODE` (a second, separate enumeration of cuts) agrees they have no piece cut away from the root;
  without `DOWN=1` it finds one, made from branches on the root side. So the next version must cut in every direction (grow trees from the middle, or close over pairs of ends).
* Three pieces of two 2-edge branches each, at three nodes of the same colour, fail mod 6 (24 numberings of the nodes); with mixed colours they never fail. Spines that put these branches on one colour are the hard shape.
* Speed: k = 6 makes tens of thousands of labelling searches; the closure itself is Python.
* A search that hits its step limit counts as "fails", which can only keep a tree in the list, never drop it.

## Not done
The proof for all k that every rooted tree with 2k edges hangs at one node (own lead) was not attempted this round.

---

# First round


**Result.** The list of detachable pieces for k = 6 **did not close** in this unit; neither did the controls k = 4 and 5 (k = 2 and 3 closed). This is a limit of the program's size caps and speed, **not** a
counterexample. What did come out (Observation, one program): a piece hung at **one** node can fail when it has k edges, but none fails with 2k edges, as far as checked.

![a piece that fails, and a bigger one that works](../../figures/gracious_pieces.png)

## Words
| word | meaning | example |
|---|---|---|
| k-gracious | graceful with a two-colouring (every edge's length is top colour minus bottom colour), only remainders mod k counted (Grannell, Griggs, Holroyd 2001) | right-hand drawing, k = 4 |
| piece | branches cut off at one node; the node stays and keeps its number; the new nodes and edges must use each remainder equally often | left: two 2-edge branches |
| two-node piece | branches cut off at two nodes; must work for **every** pair of numbers on the two nodes | a leaf at one node, a 2-edge branch at another |

## One-node pieces (`python3 rooted.py k p`: every rooted tree with pk edges)
| k | edges | rooted trees | without labelling |
|---|---|---|---|
| 3 to 10 | k | 4 to 1842 | none for k = 3, 6; else 1 or 2, root with two children that carry only leaves (k = 4: the path of 5 nodes rooted at its middle) |
| 3, 4, 5, 6, 7 | 2k | 48 to 87811 | **none** |
| 4, 5 | 3k | 12486, 235381 | **none** |

(The first-round programs `two.py` and `closure.cpp` are superseded by `close3.py`. Their "two-node" runs left out three-node pieces and the repair.)
