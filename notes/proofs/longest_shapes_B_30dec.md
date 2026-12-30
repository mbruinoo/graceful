# The two small shapes: which middle edges can be the longest (reader B, 30 Dec 2026)

**Found.** Both rules hold for all sizes, each with a complete argument by hand. Rule 2 no longer needs the 96 linear systems:
parity, one repeated length and two short equations settle it. Nothing in either proof is machine-only.
The question is Van Bussel's (which trees are *m-edge-ubiquitously graceful*; MSc thesis, Toronto 2000, and Discrete Math. 277,
2004). The neighbouring case, the middle edge of a diameter-5 tree whose ends have degree 2, is Van Bussel 2000, Theorem 4.3. No novelty is claimed.

## Words
| word here | plain meaning | tiny example |
|---|---|---|
| longest edge | the edge of length N (N = number of edges); its two ends carry 0 and N | path 0-2-1: the edge 0-2 is the longest |
| can be longest | some graceful labelling of the tree gives that edge length N | in the path with 3 nodes, either edge can |
| star with a leaves | a node u with a leaves hanging on it | a = 2: u with leaves x, x' |
| leg of 2 | a bare path of 2 nodes hanging at a node | m-p-q |
| leaf numbers | the numbers on the leaves of one node | u on 0 with leaves on 4 and 5 |
| mirror | replace every number x by N - x; lengths do not change | 0-2-1 becomes 2-0-1 |

A leaf on a node numbered 0 makes an edge whose length equals the leaf's number.

## Rule 1: two stars with centres 2 apart
**Statement.** Take the path u - m - v, hang a >= 0 leaves on u and b >= 0 leaves on v, and put N = a + b + 2 (the number of edges).
The edge u-m can be longest if and only if N has a divisor y < N such that, with k = N/y - 1 and r = b + 1 - k,
0 <= r <= y - 1, and y is even or r is even.

**Proof.** By the mirror, u is on 0 and m on N. Let v be on y, where 0 < y < N. Let X be the set of the a leaf numbers at u, and
C = {1, ..., N-1} minus X. Then |C| = b + 1, y is in C, and the leaves of v carry C without y. The leaves at u and the edge u-m use
the lengths X and N. So the other edges, m-v and the leaf edges at v, must use exactly the lengths in C. The edge m-v has length N - y,
and a leaf of v on z has length |z - y|. Hence the labelling is graceful exactly when N - y is in C and f(z) = |z - y| is a one-to-one
map from C without y onto C without N - y.

*Only if.* For z < y we have f(z) = y - z, again below y. So f sends the members of C below y, one-to-one, to members of C below y
other than N - y. If N - y were below y, a finite set would map one-to-one into a smaller one. So N - y >= y, and f permutes the members
of C below y: that set is closed under z -> y - z.

Start at N - y and subtract y while the value is above y. Every value met is in C, and it ends at some t with 0 < t <= y. If t < y, then
t is already the image y - s of some s < y in C, and also the image of t + y, contradicting one-to-one. (If no step was taken, t = N - y >= y,
so t < y does not arise.) So t = y. Hence N - y = ky with k >= 1, so N = (k+1)y, and y, 2y, ..., ky are all in C.

Now take w in C above y. If w is not N - y, it is some f(s); s cannot be below y, because then f(s) is below y. So s = w + y is in C.
Repeat. C is finite, so the climb ends, and it can only end at N - y. So w = N - y - jy is a multiple of y. Therefore C consists of
y, 2y, ..., ky together with a set R of members below y, closed under z -> y - z, with |R| = b + 1 - k = r. Hence 0 <= r <= y - 1.
The numbers 1, ..., y-1 fall into pairs {z, y - z} and, when y is even, the single number y/2. So r odd forces y even.

*If.* Given such a y, choose R with r members closed under z -> y - z (pairs, plus y/2 when r is odd) and put C = R with {y, ..., ky}.
Then C has b + 1 members, y is in C, and N - y = ky is in C. The map f permutes R and sends 2y, ..., ky to y, ..., (k-1)y. So it maps
C without y onto C without N - y. Label u = 0, m = N, v = y, the leaves of v by C without y, and the leaves of u by the other
N - 1 - (b+1) = a numbers. This is graceful. ∎

*Consequence.* If N is prime and a >= 1, the edge is never longest: y = 1 gives r = b + 2 - N = -a < 0.

**Example.** a = 1, b = 1: N = 4, y = 2, k = 1, r = 1. So u, m, v are on 0, 4, 2; C = {1, 2}; the leaf of v is on 1 and the leaf of u on 3.

## Rule 2: a star against a node with two legs of 2
**Statement.** Take a node u with a >= 0 leaves, joined to m, and two legs m - p - q and m - r - s. The edge u-m can be longest if and only if
a is odd or a is a multiple of 5.

**Proof.** Here N = a + 5. By the mirror, u = 0 and m = N; write p, q, r, s also for the numbers on those nodes. The leaves of u take numbers
equal to their lengths. So C = {p, q, r, s}, the four numbers of {1, ..., N-1} that those leaves leave over, must be exactly the four lengths
N - p, |p - q|, N - r, |r - s|. Conversely four distinct such numbers with this property give a graceful labelling.

**a even, so N odd: it can be longest only if 5 divides N.** N - p and N - r are in C and are different. N - p is not p, as N is odd. So there
are two cases (the second up to the choice of which leg is called which).

* **N - p = r.** Then N - r = p, so the other two lengths |p - q|, |r - s| are q and s. Modulo 2, |p - q| + |r - s| is p + q + r + s,
  and it equals q + s. So p + r = N is even. Impossible.
* **N - p is q or s, and N - r is the other of q, s.** Then the other two lengths |p - q|, |r - s| are p and r.
  * s = N - p and q = N - r: then |p - q| = |p + r - N| = |r - s|, two equal lengths. Impossible.
  * q = N - p and s = N - r: then {|N - 2p|, |N - 2r|} = {p, r}. If |N - 2p| = p, then p = N/3 (p = N is excluded), and |N - 2r| = r gives
    r = N/3 = p. Impossible. So |N - 2p| = r and |N - 2r| = p. Write N - 2p = er and N - 2r = dp with e, d = 1 or -1.
    If e = d = 1, then 2p + r = 2r + p, so p = r. If e = d = -1, then 2p - r = 2r - p, so p = r. If e = 1 and d = -1, then
    N = 2p + r = 2r - p, so r = 3p and N = 5p. If e = -1 and d = 1, then in the same way p = 3r and N = 5r.

So 5 divides N, and (p, q, r, s) is (1, 4, 3, 2) times N/5 or (3, 2, 1, 4) times N/5 (the same labelling with the legs exchanged).

**Labellings.**

| case | p, q, r, s | lengths N-p, \|p-q\|, N-r, \|r-s\| |
|---|---|---|
| a even, 5 divides a, N = 5t | t, 4t, 3t, 2t | 4t, 3t, 2t, t |
| a odd, N >= 8 (even) | N-2, N/2-1, 2, 1 | 2, N/2-1, N-2, 1 |
| a = 1, N = 6 | 1, 2, 3, 5 | 5, 1, 3, 2 |

In each row the four numbers are distinct, lie strictly between 0 and N, and equal the set of lengths. With a even, 5 divides N = a + 5
exactly when 5 divides a. ∎

*Consequence.* The exceptions are the a that are even and not multiples of 5 (a = 2, 4, 6, 8, 12, ...). At a = 10 the edge can be longest.

## What is machine and what is hand
Both proofs are by hand. No computation is used in them, so nothing is machine-only. The program below is only a check.

## Check
`sh notes/proofs/check_longest_shapes_B/run.sh` (g++ only, one thread, about 2 minutes). Written without opening the referee's programs
or those in `src/zeronode`. It passed with 0 mismatches:

* rule 1 against exhaustive search of the whole tree (both ways round), a, b <= 12;
* the step "one-to-one exactly when C has the stated form", every set C with N <= 18;
* rule 1's labellings built and verified, a, b <= 200;
* rule 2 against search of the whole tree, a <= 40, and against all quadruples, a <= 100, including the form of every solution with N odd;
* rule 2's labellings verified, a <= 5000.

Control: the same program with rule 1's "y even or r even" removed and rule 2's multiples of 5 removed reports mismatches, as it must.
