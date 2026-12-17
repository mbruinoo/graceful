# Non-crossing placements (17 Dec 2026) — status: argument written, awaiting referees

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
caterpillar. (Count: each step of the build is one of two choices and, by the "exactly one" in Lemma NC, different
choice sequences give different placements. Caterpillar: each new leaf is attached to the vertex at label 0 or the top
label, which is the previous step's new leaf or the vertex it was attached to... see check; the claim "caterpillar"
is verified by program for m <= 9 and the hand argument for it is NOT written here.)

Check by program (noncross.py, all graceful placements m <= 9): non-crossing count 2, 4, ..., 256 = 2^(m-1); all level 1;
all caterpillars.

Attribution: the two end insertions are the classical "sprouting" step that labels caterpillars (Rosa 1967; quoted as
Stanton–Zarnke / Hrnčiar–Haviar in notes/papers_read_1.md, notes/papers_read_4.md). What may be ours is only the
characterisation "non-crossing <=> built by end insertions" and the count; not checked against the literature.
