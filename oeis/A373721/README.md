# A373721 extended from a(14) to a(25): the evidence

**Result.** An exhaustive search over all trees and all their nodes gives

    n     0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 | 15 16 17 18 19 20 21 22 23 24 25
    a(n)  0 0 0 0 0 0 1 1 3 3  4  5  9  9 14 | 16 19 19 26 26 34 34 39 43 53 53

The terms to a(14) are the published ones ([OEIS A373721](https://oeis.org/A373721)); a(15) to a(25) are the proposed
extension. All 411 trees counted for n ≤ 25 are listed one by one, with the node that fails.

**Status: Observation**, all trees on n ≤ 25. It is a computer search, not a proof. In particular it does not prove
Van Bussel's conjecture that no other tree ever fails; it says that none does up to 25 nodes.

## What is counted

A *graceful labelling* of a tree on n nodes gives the nodes the labels 0 to n−1, once each, so that the differences along
the n−1 edges are 1 to n−1, once each. a(n) is the number of trees on n nodes in which **some node gets label 0 in no
graceful labelling**.

The smallest one: the path a-b-c-d-e with a sixth node f on d. Node c can never be 0; every other node can. So a(6) = 1.

Every failing tree found has one shape: a path u-v-w, a ≥ 1 leaves at u, b ≥ 1 leaves at w, and possibly a path of t
further nodes hung on v. The failing node is the far end of that path (v itself if t = 0). When the hung path looks the
same as one arm (a = 1, t = 2), its mirror image fails too. The tree still counts once.

## Files

| file | what it is |
|---|---|
| [`a373721.txt`](a373721.txt) | every failing tree, n = 6 to 25: graph6, edge list, failing nodes, a, b, t. Plain text, for upload as an a-file |
| [`a373721_summary.txt`](a373721_summary.txt) | per n = 0 to 25: trees, tree-node kinds, nodes searched, a(n), time |
| [`a373721.cpp`](a373721.cpp) | the search; one file |
| [`run.sh`](run.sh) | runs it for a range of n on all cores |
| [`prog.py`](prog.py) | short Python version straight from the definition, no other software needed; candidate for the PROG section |
| [`second.cpp`](second.cpp), [`satcheck.py`](satcheck.py) | the second and third method for "no" |
| [`check.sh`](check.sh) | runs the cross-checks below |
| [`lists.py`](lists.py) | makes the two text files from the search output and compares with Van Bussel's rule |

## Run it yourself

Needed: a C++ compiler (g++) and nauty (`apt install nauty`; on other systems the program may be called `gentreeg`).

```sh
g++ -O3 -march=native -o a373721 a373721.cpp
nauty-gentreeg -pq 12 | ./a373721 12          # nine F lines (failing trees), then a line with fail=9, which is a(12)
python3 prog.py                               # a(0) to a(10) from the definition alone, 10 seconds
```

The whole table and both files:

```sh
./run.sh 1 25                                 # results in out/; can be stopped and started again
python3 lists.py out 25                       # writes the two text files; stops with an error if any comparison fails
```

Time for one size, 4 cores at 2.3 GHz: under 10 seconds to n = 19; then 22 s (n = 20), 83 s (21), 4 min (22),
13 min (23), 34 min (24), 117 min (25; in two stretches, because the machine was restarted; finished pieces were kept).
Each further node costs about three times as much. `-fast` halves the time by two shortcuts (see below).

## How each answer is reached

**"Yes, this node can be 0"** is always an explicit labelling, tested again from the definition.

**"No"** is reached in three independent ways, for every failing node on the list:

1. [`a373721.cpp`](a373721.cpp): a complete search, longest missing edge first, every edge tried in every place.
2. [`second.cpp`](second.cpp): a complete search node by node from the chosen root. No shared code, another order. (Taken over from the
   [first recount](../../tools/meet/referee/oeis_recount.md).)
3. [`satcheck.py`](satcheck.py): the definition written as a logical formula, given to the SAT solver CaDiCaL, which finds it unsatisfiable.

## Nothing skipped by reasoning

Earlier runs in this repository saved time with short arguments. Here each skipped part was computed as well:

| skipped earlier, and why | computed directly here | agrees |
|---|---|---|
| nodes of degree 1: a leaf can be 0 exactly if its neighbour can once the leaf is gone ([`src/exhaust`](../../src/exhaust/WRITEUP.md)) | every leaf of every tree searched by itself, n ≤ 25; the statement then tested on the results for each size | yes |
| a second node taken from the same labelling x, read as n−1−x (first recount) | every node has its own labelling, n ≤ 25 | yes |
| only one of several nodes that a symmetry exchanges (both) | every node searched, n ≤ 25: 2,615,922,250 at n = 25 | yes |
| of several equal branches only the first tried, inside a "no" (first recount; also the default here) | search with that shortcut off (`-allbranches`): all nodes of all trees n ≤ 13, and all nodes of the failing trees at n = 14. The formula with no symmetry breaking at all (`plainsat`): every failing node, n ≤ 25 | yes |
| quick random search before the complete one (all) | complete search alone (`-onlycomplete`): all nodes, n ≤ 16 | yes |
| a(0), a(1) "immediate" | n = 1 run like the others: the one node gets 0. n = 0: the empty tree has no node, so nothing to run and a(0) = 0 | yes |

"Agrees" means: the same failing nodes in the same trees, not only the same number. Also:

* Method 2 on **every** node of every tree, n ≤ 13: same failing nodes. `-fast` (symmetry and n−1−x used), n ≤ 21: same.
* The number of trees equals [A000055](https://oeis.org/A000055) and the number of tree-node kinds equals
  [A000081](https://oeis.org/A000081) at every size, both computed from their recurrences in [`lists.py`](lists.py).
* [`prog.py`](prog.py) makes its own trees and shares nothing with the rest: same a(n), n ≤ 11.
* [`src/exhaust`](../../src/exhaust/WRITEUP.md), a separate program with its own trees, has the same count for n = 6 to 25. So a(25) has two counts too.

```sh
./check.sh complete 6 16;  ./check.sh branches 6 13;  ./check.sh failing-branches 14 14;  ./check.sh every2 6 13
./check.sh fail2 6 25;  ./check.sh sat 6 25;  ./check.sh plainsat 6 25      # the last two need: pip install python-sat
```

## The list and Van Bussel's rule

The list comes out of the search. *Separately*, [`lists.py`](lists.py) makes a list from arithmetic alone. With t = 0 and
m = a + b + 2 edges, v **can** be 0 exactly when m has a divisor d ≤ m/2 and there is a j from 0 to d − 1, even if d is odd,
with a or b equal to m/d − 2 + j (Van Bussel's Theorem 3, in the form of the [README, §29](../../README.md), where it is proved;
I have not compared his exact wording). A hung path of any length t changes nothing. **The two lists are identical for every n = 6 to 25**: same
trees, same failing nodes, same a, b, t. The trees were matched twice, by rooted-tree names and by nauty's canonical form.

That the trees of this shape fail is therefore known. What only the search shows is that **no other tree fails**, for
n ≤ 25. This is Conjecture 6 of Van Bussel (Discrete Math. 277 (2004) 193–218), which he checked to n = 14. Arnold and Vitor (2026)
tested all trees at n = 15 and tabulate the failing trees with t = 0 to n = 50; see the [draft](../../notes/oeis_A373721_draft.md) for what is in print.

## Entry text, in the order of the OEIS form

`[your name]` is a placeholder. Style as noted in the [draft](../../notes/oeis_A373721_draft.md). Van Bussel 2004 is already linked in the entry.

DATA (replace the line):

    0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14, 16, 19, 19, 26, 26, 34, 34, 39, 43, 53, 53

COMMENTS (add):

    From _[your name]_, Dec 22 2026: (Start)
    Verified by exhaustive search over all trees and all nodes for n <= 25 (two independent programs).
    For n <= 25 every such tree consists of a path u-v-w with a >= 1 leaves attached at u and b >= 1 leaves
    attached at w, and possibly a path attached at v. Up to automorphism, the node that cannot be labeled 0 is the
    far end of that path, or v if there is none. In particular, every node of degree >= 3 can be labeled 0.
    These are the trees of Conjecture 6 of Van Bussel (2004), and a(n) agrees with the partial sums of his
    Table 1 for n <= 18.
    (End)

REFERENCES (add):

    M. Arnold and F. Vitor, A Flexible Edge Search Algorithm for Graceful Tree Labeling, International Journal of
    Computer Science and Mathematical Theory 12(3) (2026), 295-333.

LINKS (add, after uploading [`a373721.txt`](a373721.txt)):

    [your name], <a href="/A373721/a373721.txt">Trees counted by a(n) for n = 6..25</a>

PROG (add): the text of [`prog.py`](prog.py), signature line included.

KEYWORD: keep `nonn,more`.

EXTENSIONS (add):

    a(15)-a(25) from _[your name]_, Dec 22 2026

Nothing here has been submitted. The author does that.
