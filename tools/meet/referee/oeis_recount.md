# Recount of OEIS A373721: the draft's terms are right, by full search to n = 24

**Result.** a(15) to a(24) = **16, 19, 19, 26, 26, 34, 34, 39, 43, 53**. The eight terms in
[the draft](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/oeis_A373721_draft.md), a(15) to a(22), all
agree. So do the two later candidates a(23) = 43 and a(24) = 53. Every size to 24 is a *full* recount: all trees, all
nodes of every degree, no restriction to degree 1 and 2. a(2) to a(14) equal the published terms (a(0) = a(1) = 0 is
immediate and was not run). Nothing was submitted or posted.

**Status: Observation**, all trees on n ≤ 24.

| n | trees | node kinds (tree, node up to symmetry) | trees with a node that cannot carry 0 | failing kinds | draft |
|---|---|---|---|---|---|
| 15 | 7,741 | 87,811 | **16** | 16 | 16 |
| 16 | 19,320 | 235,381 | **19** | 19 | 19 |
| 17 | 48,629 | 634,847 | **19** | 19 | 19 |
| 18 | 123,867 | 1,721,159 | **26** | 26 | 26 |
| 19 | 317,955 | 4,688,676 | **26** | 26 | 26 |
| 20 | 823,065 | 12,826,228 | **34** | 34 | 34 |
| 21 | 2,144,505 | 35,221,832 | **34** | 34 | 34 |
| 22 | 5,623,756 | 97,055,181 | **39** | 39 | 39 |
| 23 | 14,828,074 | 268,282,855 | **43** | 43 | (not in the draft) |
| 24 | 39,299,897 | 743,724,984 | **53** | 53 | (not in the draft) |

Trees come from nauty's `gentreeg`; their number equals [A000055](https://oeis.org/A000055) at every size. The number of
node kinds equals the number of rooted trees, [A000081](https://oeis.org/A000081), so no node was dropped or counted twice.

## How a node is decided

Example: the path a-b-c-d-e with a sixth node f on d. Put c on 0. The search then tries to place the edges of
length 5, 4, 3, 2, 1 in turn, and runs out of choices: c fails. Every other node of this tree can carry 0.

1. **"Yes"** ([`recount.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_oeis/recount.cpp)):
   a labelling is found and tested from the definition (labels 0 to n−1 once each, differences 1 to n−1 once each).
   Reading it as n−1−label gives a second node on 0, which is used to save time.
2. **"No", first method** (same file): longest missing edge first, every place for it tried, loose edges allowed, no limit. Equal
   unlabelled branches are tried once.
3. **"No", second method** ([`second.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_oeis/second.cpp),
   no shared code): node by node from the root, any free label. **it confirms every failing kind at every size
   n = 6 to 24**, with no disagreement.
4. **"No", third method** ([`satcheck.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_oeis/satcheck.py),
   the SAT solver CaDiCaL): all failing kinds at n = 6 to 17 confirmed.

Controls against a wrong shortcut: the first method with every shortcut off (`FULL=1`, complete search for every node
kind) gives the same counts at n = 10, 12, 13, 14; the second method run on *every* node gives the same trees count at
n = 7 to 12; SAT on every node at n = 6 to 9 leaves the same failing trees.

The code in `src/exhaust` was not read. Its `WRITEUP.md` was opened only after the numbers to n = 22 existed. The terms
43 and 53 were known to me, from a message, before I ran 23 and 24.

## Which trees fail

Each failing tree has **exactly one** failing kind of node, at every size 6 to 24, so trees and (tree, node) pairs
give the same count. Each has the shape in the draft's comment: a path u-v-w, a leaves on u, b leaves on w, a path of
k more nodes hung on v, and the failing node is the end of that path (v itself when k = 0). "Kind" matters: for
(1,2) with k = 2 the hung path and the arm through u are alike, so two mirror-image nodes fail, which is one kind.

The list has a simple pattern. **Each new pair (a, b) appears at n = a + b + 3 with k = 0 and is still there, with a longer
hung path, at every later size checked.** So a(n) is the running total of this table:

| n | new pairs (a, b), k = 0 | how many | a(n) |
|---|---|---|---|
| 6 | 1,2 | 1 | 1 |
| 8 | 1,4 · 2,3 | 2 | 3 |
| 10 | 2,5 | 1 | 4 |
| 11 | 1,7 | 1 | 5 |
| 12 | 1,8 · 2,7 · 3,6 · 4,5 | 4 | 9 |
| 14 | 1,10 · 2,9 · 3,8 · 4,7 · 5,6 | 5 | 14 |
| 15 | 1,11 · 3,9 | 2 | 16 |
| 16 | 2,11 · 4,9 · 6,7 | 3 | 19 |
| 18 | 1,14 · 2,13 · 3,12 · 4,11 · 5,10 · 6,9 · 7,8 | 7 | 26 |
| 20 | 1,16 · 2,15 · 3,14 · 4,13 · 5,12 · 6,11 · 7,10 · 8,9 | 8 | 34 |
| 22 | 2,17 · 4,15 · 6,13 · 8,11 · 9,10 | 5 | 39 |
| 23 | 1,19 · 3,17 · 5,15 · 7,13 | 4 | 43 |
| 24 | 1,20 · 2,19 · 3,18 · 4,17 · 5,16 · 6,15 · 7,14 · 8,13 · 9,12 · 10,11 | 10 | 53 |

No new pair at n = 7, 9, 13, 17, 19, 21. The failing trees at size n are exactly the pairs in all rows up to n, each with
k = n − a − b − 3. (Printed for each size by
[`shape.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_oeis/shape.py).)

## Wording of the sequence name

The OEIS example at n = 6 is the path a-b-c-d-e with f on d, "no graceful solution with 'c' labeled as '0'". That is
(a, b) = (1, 2), k = 0: the only failing tree my search finds at n = 6, and c its only failing node. So the name means
*trees having at least one node that cannot be labelled 0*, which is what is counted here.

## Are the terms already public?

* **OEIS:** the entry (last changed 23 Jun 2024) stops at a(14). Searches for 16,19,19,26,26,34,34,39 and for
  9,9,14,16,19 return nothing.
* **Van Bussel 2004:** not reachable from here (publisher blocked by this session's network). By the
  [notebook's earlier reading](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/LITERATURE.md) his computer check stops at n = 14 for this question.
* **Arnold and Vitor 2026:** not reachable from here (journal host blocked). The draft now carries a
  [full reading](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/oeis_A373721_draft.md) from the author's copy, which I rely on and did not check: the
  sequence is not printed, all trees were tested at n = 15 only, but the number of failing centres among the k = 0 trees is
  printed to n = 50. For n = 6 to 24 the column quoted there, 1, 0, 2, 0, 1, 1, 4, 0, 5, 2, 3, 0, 7, 0, 8, 0, 5, 4, 10, equals the
  "how many" column above (0 where no row). So their table gives these terms to anyone who *assumes* that no other tree fails;
  the full search is what removes the assumption, for n ≤ 24.
* **Anick 2016:** by the [earlier reading](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_2.md), all trees to 16 edges (17 nodes) were searched and no failing tree
  lies outside Van Bussel's class. So a(15) to a(17) could be derived from published work. Not opened by me.
* Web searches for the numbers found no page listing them. That is a weak search, not proof that they are new.

## Remarks for the author

* The data line could go to a(24): two independent programs now give 43 and 53. I left the draft's terms alone.
* The draft's comment is correct as worded, and its "n <= 22" could read "n <= 24". My search also confirms its last sentence (degree 3 or more, n ≤ 24).

## Reproduce

```sh
cd tools/meet/referee/work_oeis            # needs: apt install nauty; pip install python-sat
g++ -O3 -march=native -o /tmp/recount recount.cpp && g++ -O3 -march=native -o /tmp/second second.cpp
nauty-gentreeg -pq 18 | /tmp/recount 18 > /tmp/r18       # F lines: failing node, parent list. S line: totals
python3 shape.py < /tmp/r18;  /tmp/second < /tmp/r18;  python3 satcheck.py 4 < /tmp/r18
nauty-gentreeg -pq 24 0/64 | /tmp/recount 24 > /tmp/r24.0   # one shard of 64; add up with: sh sum.sh /tmp/r24.*
```

Time on 4 cores: n = 22 about 3 minutes, 23 about 8, 24 about 23.
