# Expected results, written before each run

Demand of a placed dot v on a line of T: the number of vertices of T not yet placed whose path to the line enters it at
v. Rule M: every line of the chain has an end dot whose demand is the largest demand on the line.

## 0. Reproduction (rule `M`, exhaustive)
Reported by the early-game worker: N holds to 13 and fails at 14 on one tree; B and A hold to 17.
Expected: same numbers (1,301 of 1,301 at 13; one failure of 3,159 at 14 in N; 0 failures in B and A).

## 1. Ports
* `P1` (some dot of largest demand has a port on every line but the last). Weaker than M, because an end dot always has a
  port. Expected: rescues class N at 14, and holds wherever we can run it (to 15 or 16) in N; in class T (single inserts
  only) it fails where plain T fails (first at 11 or 12).
* `Pall` (every dot of largest demand has a port): close to P1, fails somewhere around 10 to 12 in N.
* `W` (every waiting dot has a port): fails very early (7 to 8) in N, about 9 to 10 in A.
* `P>=t` (every dot with demand at least t has a port): t = 2 fails early (8 to 9); t = max is Pall.
* `any` (some waiting dot has a port, i.e. the chain is never stuck for single inserts): holds like P1.
Actual (first pass, n <= 14): P1 and `any` hold in N, B, A to 14: the port version rescues N at 14. Pall fails in N at 14 on the
same X tree, holds in B and A. Pge=1 fails at 9 (S(2,2,2,2)), Pge=2 at 12 (N) and 13 (B, A), **Pge=3 and Pge=4 hold to
14 in all classes, N included** (not expected).
Next: P1, Pge=3, Pge=4 to 16. Expected: P1 holds in N at 16; Pge=3 fails at 16 (hub with three branches of 5 dots).
Actual: Pge=3 fails at 15 in N (hub with three branches K1,4, 1-0 1-2 1-3 1-4 1-5 0-6 0-11 6-7 6-8 6-9 6-10 11-12 11-13 11-14); a fixed
threshold is dead, the family (hub with three equal stars) scales.

## 2. Rooted form (`lines.cpp`)
Every graceful line on m dots of every tree, with the class (T, N, B, A) in which it can be built from one edge by
moves; for each class the rooted trees (S, v) that have no such line with v on an end dot.
Expected: over all graceful lines the missing rooted trees are Van Bussel's family D' only (few per size). For class A the
same list; for B nearly the same; for N a few more; for T many more.
Actual (m <= 12): class A and B miss exactly the Van-Bussel-like shapes to 11 (counts A: 0,1,1,3,3,6,7 for m = 5..11), and at 12 also a
PATH with the root third dot from one end (which has a graceful line with the root at 0 by Rosa, but no buildable one).
No missing rooted tree seen has a leaf child at its root.
## 3. Spare leaves at the root
H1(X): if v has at least one leaf child in S then S has an X-buildable line with v on an end dot. Table: missing rooted trees
by number j of leaf children of the root, sizes to 14. Expected: A, B, N none with j >= 1; T has misses with j = 1, maybe 2.
Actual (m <= 13): H1 holds in A and B (0 misses with j >= 1), fails in N at 12 (one tree with j = 1; 2 trees at 13, all j = 1),
fails in T with every j (hub with two legs of length 3 and any number of leaves).
## 4. Step form (`rooted.cpp`)
PORT(X, j): for every S, root v with at least j leaf children, and every other vertex w of S, some X-buildable line has v on an end
dot and a port for w (v staying on its end). LAST(X, j): for every T, root v, leaf y != the only spare, some X-line of T with v on an
end whose last move (single or pair) adds y; j = leaf children of v other than y.
Expected: PORT(A, 1) fails at about 8, PORT(A, 2) at about 10, PORT(A, j) for j >= 3 or 4 may hold as far as we can see;
LAST(A, 1) holds to 13.
Actual (m <= 12): PORT fails with j = 1 at 5 dots, j = 2 at 9, j = 3 at 10 (N) and 12 (B); none missing in A with j >= 3 to 12.
LAST(A, 1) fails first at 12 (one triple), LAST(B, 1) at 10; LAST(A, 2) and LAST(B, 2): 0 misses to 12.
## 5. Root fixed for the whole chain (`FIX=1 ./rooted`)
Same tables, only counting chains that start on an edge at v and keep v on its end dot at every line. If this holds for j >= J it is a
clean induction hypothesis: (S, v) with at least J spare leaves at v, every other leaf y can be added last.
Expected: same as the free tables for j >= 2 or 3 (v with leaves can never need to be covered); a few more misses at j = 1.
Runs to 14. Expected: LAST(A, 2) holds at 13, first miss at 14 if a parity family exists.
Actual (FIX, m <= 13): identical to the free tables, every line counted with each end as root (lines exactly double). This is a lemma,
argument in WRITEUP (fixed-end lemma): v never has to be covered.
## 6. Rooted hypothesis on big trees (`rbig.cpp`, v pinned to its end from the first edge)
H1 at 50 dots: 20 random trees, random v having a leaf child, class A, 20 s each. Expected: 20 of 20. LAST(A, 2) at 50: 20 random trees
on 48 dots with 2 extra leaves put on a random v, random other leaf y last. Expected: 18 to 20 found (rest undecided).
Actual: H1 at 50 random 16/16, LAST(A,2) at 50 random 16/16 (mean 1 s); spiders 10/16 and 9/16 in 6 s, rest undecided; 100 dots random 1/8 each
in 20 s, undecided stop 1 to 11 short. m = 14 table: LAST(A,2) 0 misses, PORT(A,3) 0 misses, LAST(A,1) 2, PORT(A,2) 5.
## 7. Attack on the survivors: the double-star family F(j; a, b) = v with j leaves and one more child c, c joined to hubs P (a leaves) and
Q (b leaves); w = P (or Q), y = a new leaf on it. Exhaustive decision with v fixed.
Expected: LAST(A, 2) and PORT(A, 3) hold; if a miss appears it is at j = 3, a = 0, b even >= 8.
Actual: F(2;a,b) LAST in A found for all a <= 4, b <= 9 except F(2;1,9) undecided at 50 s; F(3;a,b) single last insert found for all a <= 4,
b <= 9 (hardest F(3;0,8), 25 s). No break.
## 8. Is M really "enough spare at an end"? (`mine.cpp`)
All lines reachable, all trees n = 11, 12, classes N and A: P(live) by e = larger demand of the two end dots and i = largest interior
demand, at fixed number r of missing dots. Expected if spare leaves are the mechanism: P(live) rises with e and saturates at e = 2 or 3,
near 1, and at fixed e falls only mildly with i; the comparison e >= i (rule M) adds little once e >= 3.
Actual: half right. At fixed r, P(live) rises with e, but the largest interior demand i matters as much (class A, n = 11, r = 4: i = 1
gives 93, 99, 97, 94 % for e = 0..3; e = 1 gives 99, 85, 61 % for i = 1, 2, 3). M holds a line in the good corner of both.
## 9. Normal forms of M-chains (extra rules on top of M, all trees, classes A and N)
asc / desc: the children of every dot are placed in order of increasing / decreasing branch size.  clean: when the heavy role passes from
an end u to its child c, u has no other missing vertex.  startcen: the start edge contains a centroid.  startleaf: it contains a leaf.
W=k: at most k interior dots are waiting.  Expected: asc dies about 9, desc about 10, clean about 9, startcen holds a while (12+),
startleaf dies at 8 or so, W=1 dies at 10, W=2 at 13, W=3 beyond 15.
Actual: wrong in the good direction. M with asc, desc, clean, startcen, W=2 or W=3 each hold for all trees to 14 in A (N: only the X tree fails).
startleaf fails at 10 (A), W=1 at 13 (A, spider S(4,4,4)). Conjunction NF = M,asc,clean,startcen,W=2 holds to 14 in A; desc with clean fails at 14.
## 10. NF further: n = 15, 16, 17 exhaustive, 30 and 50 dots by search.  Expected: NF fails at 15 or 16; NF without W=2 at 17 or beyond;
at 50 dots M,asc,clean,startcen finds chains for most random trees, W=2 kills it.
Actual: NF holds for every tree with n = 15 (7,741) and n = 16 (19,320), with and without W=2. The big search tool showed one BADCHAIN: its first restart falls back
to edge 0 when the centre edge breaks the start rule (caught by the re-check); own driver (`rbig`, v = -1) from here on.
## 11. 50 dots, 30 random trees each, class A
Expected: M 30/30; M,asc,clean,startcen 28+; NF with W=2 about 18; W=3 about 25; LAST(A,2) 30/30; PORT(A,3) (last move single) 28+; H1 30/30.
Actual: M 30/30, H1 30/30, LAST(A,2) 30/30 (means 0.3, 0.3, 0.7 s), PORT(A,3) 28/30, NF without W 27/30, W=3 27/30, W=2 19/30; the rest undecided.
Lobsters LAST(A,2) 12/12; spiders 7/12 in 20 s, 5 undecided, 1 to 3 dots short.
## 12. Static against buildable (`static.cpp`): rooted trees with no graceful line at all with the root on an end.
Expected: the same list as class A up to 11, minus the path at 12. Actual: the same to 9; at 10 A misses 6, static 4; at 11, 7 against 5.
All misses of both kinds have no leaf child at the root (m <= 11).
## 13. NF at 17 (class A), P1 in N at 15, NF in B to 16. Expected: NF holds at 17; P1 holds; NF in B fails at 15 or 16.
Actual: NF holds at 17 in A (48,629 of 48,629), in B at 14, 15, 16; P1 holds in N at 15 (7,741).
## 14. Control: fixed random orders (`order.cpp`), class A, exhaustively decided
A random tree on R dots, v a random dot, j leaves put on v and placed first, then the other dots in a random growing order (a move adds the
next one or two of the order). Expected: j = 0: 60 % buildable at R = 10, 30 % at R = 14; rising with j to 95 % at j = 4.
Actual: wrong on both counts. One random fixed order is buildable in A far more often than expected: R = 8, 12, 16 with j = 0: 196/200, 181/200, 72/100. Spare
leaves placed first do NOT raise it (R = 16: 72, 67, 62, 63, 61 for j = 0..4).
## 15. How many lines does one fixed order keep? (`width.cpp`) Number of distinct lines (up to mirror) reachable at each size m along one fixed random
order of a 24-dot random tree, class A, N, and the fraction of orders still alive. Expected: median about constant or slowly shrinking in A
(1 to 10 lines), dying by 12 in N.
Actual (R = 16, 100 orders, class A / N buildable): rand 72/48, dfs 50/40, bfs 86/67, asc 38/31, flat 38/31 (flat = smallest demand first; on a centroid
start it picks the same orders as asc), **walk 99/92**: the fixed order "from a centroid, hang the next dot on the placed dot of largest demand, smallest
branch first", with no condition on the line. Median lines kept at m = 14 in A: walk 68, rand 9, flat 1. Not expected at all.
## 16. Variants of the largest-demand order. walk2: largest demand, LARGEST branch first. big: next dot = the one with the largest branch.
walkr: largest demand from a random start dot.  Sizes 16, 24, 32 (at most 300 lines kept per size, so failures there are upper bounds).
Expected: walk2 and big worse than walk (80 %), walkr about 90 %. At 24 and 32 walk stays above 95 % in A with the width growing.
Actual at 16 (A/N): walk 99/92, walk2 100/96, big 100/94, walkr 98/86. At 24 (at most 300 lines kept): walk 35/40, rand 12/40; at 32 (at most
200): walk 6/16, rand 0/16.
## 17. Rule BIG, all trees: root T at a centroid; at every line no missing dot has a larger branch (subtree size) than a placed dot.
I.e. dots are placed in decreasing order of branch size, only ties are free. Expected: holds to 12 or 13 in A, fails at 14 to 15 (README:
fixed orders read from the tree fail by n = 15), fails in N at 10 to 12.
Actual: BIG holds to 15 in A, B AND N (7,741 trees at 15), the X tree included; far better than expected. chkbig.py re-checks the N chains.
At 50 dots (30 random trees, spiders, lobsters): expected N 20/30 in 10 s, A 28/30.
Rooted table at m = 15: LAST(A, j) 0 misses for j >= 1 (125 at j = 0); LAST(B, j) likewise; PORT(A, 3) 0 misses, PORT(A, 2) 8; PORT(B, 4) 1.
chkbig.py (separate code): 1,301 + 3,159 chains in N under BIG re-checked, 0 bad.
Actual at 50: BIG FAILS (search exhausted): A 26 found, 4 NONE of 30; N 8 found, 14 NONE, 8 undecided; plain N in 6 s: 19 of 30.
## 18. Slack. BIG=s: every missing branch <= smallest placed branch + s.  Expected: A 30/30 from s = 2 on; N 20/30 at s = 2, best near s = 3 to 5.
Actual: A at 50: s = 1: 28/30, s = 2, 3, 5: 30/30 (0.19, 0.18, 0.12 s mean). N at 50 (5 s): s = 1, 2, 4: 12, 10, 8 (1 NONE at s = 1 and 2): slack does not help N.
## 19. 100 dots, class A, BIG=s on the 20 random bigbuild trees (bigbuild: 13/20 in 30 s). Expected: s = 3 to 5: 17/20 in 10 s.
Actual: 9 s at 100 dots: s = 3: 1/20, s = 6, 12: 0/20, M: 0/20 (undecided, 83 to 99 dots reached). BIG gives no gain at 100.
## 20. BIG at 16 and 17 in A, 16 in N; M and BIG together in A to 15. Expected: A holds at both; N fails at 16; M,BIG holds to 15.
Actual: BIG holds in N at 16 (19,320) and in A at 17 (48,629); in N at 17 it FAILS on exactly one tree (1-0 1-2 0-10 2-3 3-4 3-7 4-5 4-6 7-8 7-9
10-11 11-12 12-13 12-15 13-14 15-16; NONE after 496 nodes; M in N fails on it too; BIG=1 in N finds a chain). M and BIG together FAIL at 12 in A
(6 trees): expected 15. So the two rules are separate routes. Exhaustive dives on very bushy trees can stall for minutes (tie order), hence
ex2.sh: 1 s dive, then randomised restarts.
BIG in B: holds at 17 (48,629) and 18 (123,867).
