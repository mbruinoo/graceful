# Non-crossing placements (17 Dec 2026)

Status: Lemma NC and Corollary NC1 **Proved** (two independent referees, 17 Dec, found no gap; each also checked every statement by its own program for m <= 9). Corollary NC2: **Observation** (m <= 9); its argument below was completed from the referees' remarks and has not been re-refereed.

"Cross" is symmetric: take the bracket that starts further left as [a,b].

Setting. Labels 0..m on a line; a graceful placement has one bracket of each length 1..m and the brackets form a tree
on the m+1 labels. Two brackets [a,b], [c,d] *cross* if a < c < b < d (they overlap without nesting and without
sharing an endpoint).

**Lemma NC.** Let P be a graceful tree placement on 0..m, m >= 2, in which no two brackets cross. Then exactly one
of the following holds, and in either case deleting the named label and closing the gap gives a graceful tree
placement on 0..m-1 with no two brackets crossing:
 (a) label 0 is a leaf, joined to m by the bracket of length m, and the bracket of length m-1 is [1,m];
 (b) label m is a leaf, joined to 0 by the bracket of length m, and the bracket of length m-1 is [0,m-1].

Proof. The bracket of length m is [0,m]. The bracket of length m-1 is [1,m] or [0,m-1].
Case [1,m]. Any other bracket at 0 is [0,k] with 1 <= k <= m-1. If k = 1, the brackets [0,1], [1,m], [0,m] form a
cycle, impossible in a tree. If 2 <= k <= m-1 then 0 < 1 < k < m, so [0,k] crosses [1,m], excluded. So 0 has degree 1:
it is a leaf on [0,m]. Delete 0 and lower every other label by 1. No remaining bracket has an end at 0, so each keeps
its length; the remaining lengths are 1..m-1, each once. The remaining graph is the tree minus a leaf, a tree. Order
relations between the remaining endpoints are unchanged, so no two brackets cross. This is (a).
Case [0,m-1]. Mirror image (label x -> m-x): m is a leaf on [0,m]; delete m; no relabelling needed. This is (b).
Both cannot hold: [1,m] and [0,m-1] cannot both be the bracket of length m-1. ∎

**Corollary NC1.** Every non-crossing graceful placement is built from the single edge by one-leaf end insertions
(new point at the far left joined to the top label, or at the far right joined to label 0): build level 1.
(Induction on m with Lemma NC; the base m = 1 is the single bracket.)

**Corollary NC2.** There are exactly 2^(m-1) non-crossing graceful placements on 0..m, and every one draws a
caterpillar.
Argument (from the referees' remarks; not re-refereed).
(i) Both end insertions keep the class. Left insertion: raise every label by 1, add label 0 joined to the top label
m+1. Right insertion: add label m+1 joined to 0. The new bracket [0,m+1] contains every other bracket and meets them
only at an end label, so nothing crosses; old lengths 1..m are kept and m+1 is added; a leaf is added to a tree.
(ii) After a left insertion the old top bracket is [1,m+1], so the result is in case (a) of Lemma NC; after a right
insertion it is [0,m], case (b). By the "exactly one" in Lemma NC the two results differ and the insertion is recovered
from the result, so choice sequences and placements correspond one to one: 2^(m-1).
(iii) Caterpillar. Invariant: T has a path P such that every vertex is on P or adjacent to P, the last edge of P is
the top bracket {0,m}, and the last vertex of P is a leaf of T. Base m = 1. An end insertion adds a leaf v at an end
x of the top bracket. If x is the last vertex of P, put P' = P + v. Otherwise x is next to last and the last vertex y
is a leaf whose only neighbour is x; put P' = (P - y) + v. Either way the new top bracket {x,v} is the last edge of
P' and v is a leaf. A tree with such a path is a caterpillar.

Check by program (noncross.py, all graceful placements m <= 9): non-crossing count 2, 4, ..., 256 = 2^(m-1); all level 1;
all caterpillars.

Attribution: the two end insertions are the classical "sprouting" step that labels caterpillars (Rosa 1967; quoted as
Stanton–Zarnke / Hrnčiar–Haviar in notes/papers_read_1.md, notes/papers_read_4.md). What may be ours is only the
characterisation "non-crossing <=> built by end insertions" and the count; not checked against the literature.

Referees (17 Dec): two independent readings, each with its own brute-force program for m <= 9 (graceful placements 1, 2, 4, 12, 40, 164, 752, 4020, 23576; non-crossing 2^(m-1); exactly one of (a)/(b) in every case). Literature: one referee's brief search found no source pairing graceful labellings with non-crossing drawings or the 2^(m-1) count; not a thorough search.
