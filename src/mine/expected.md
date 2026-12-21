# Expectations, written before the reading of each result

1. **Broad mining of the 400,000 stored 12-dot openings (features singly, then pairs, then triples).**
   Expected: no single feature implies live with large support beyond trivialities (few dots missing); the best dead
   certificates are "the move generator is empty" and "some waiting dot never gets a port". Best single separator:
   something about ports beats Q for dead rows; I expect P(live) spread of at most 0.9 / 0.1 at 8 dots.
   Actual: single best separator is the NUMBER OF LEGAL MOVES from the line (AUC 0.86 class A, 0.80 class N at 8 dots),
   ahead of Q (0.71, 0.69) and of every port feature; the zero-exception rules with large support are near-trivial
   (at most 2 dots missing, no moves, waiting dots without a move).
2. **A boosted-tree score trained on stored 12-dot rows, tested on trees it has not seen and on random trees of 16 to 30 dots.**
   Expected: AUC 0.95 on unseen 12-dot trees, about 0.85 at 16 to 30 dots; Q alone about 0.70.
   Actual: 0.957 (A) and 0.958 (N) on unseen 12-dot trees, 0.949 and 0.933 on random 16..30 (better than expected); Q 0.72 / 0.69
   and 0.66 / 0.68. Most useful after the move count: E (all demand on one end and the rest a caterpillar hung there), then
   SHORTDEM, the demand on the two dots of the length-1 bracket, and KMAX (is there a gap under every bracket?).
3. **The turn-over.** On a line with a gap under every bracket (all brackets cross one place), reverse the left block and
   reverse the right block. Every length d becomes m - d, so the line stays graceful, and the two dots of the length-1
   bracket become the two end dots. Test: is the verdict the same for a line and its turned-over line?
   Expected: equal in 85 to 95 % of cases (moves that keep a common gap correspond one to one, the others do not); not exact.
   Actual: one row per picture (merging lines that differ by an automorphism of T; the raw 0.66 at n = 10 was near-stars counted
   thousands of times), n = 10: agree 0.87 to 1.00 in A, 0.85 to 1.00 in N; random 16..30 dots 0.95 and 0.93. Never exact, but
   the two kinds of disagreement are EQUAL in every exact row: the reachable common-gap lines are closed under the turn-over (n <= 10).
4. **Q's twin.** If the turn-over nearly keeps the verdict, "largest demand on a dot of the length-1 bracket of a common-gap line"
   (Q*) should predict live about as well as Q. Expected at 8 of 12 dots, class A: live 0.8 with Q* only, 0.35 with neither.
   Actual (one row per picture, store, 7-8 of 12 dots, class A): Q only 0.86, Q* only 0.92, both 0.99, neither 0.41. In class N 0.55 / 0.81 /
   0.89 / 0.21. Random 16..30 dots, 9-14 placed: A 0.82 (Q only) against 0.99 (Q* only); N 0.53 against 0.75. Q* beats Q everywhere
   except the 3-6 dot rows of A, where both are above 0.96.
5. **Chain rule M2: on every line Q or Q* holds** (weaker than M). Class N: M first fails at 14 (the X tree).
   Expected: M2 passes 14 and 15 in N, and fails somewhere at 16 to 18.
   Actual: wrong. M2 fails at 14 on the same X tree as M (one tree). The X tree kills rules of this kind as a family.
6. **Tournament of line rules, classes N and A, all trees n = 8..15.** Expected: "a dot of largest demand has a port" survives N to 15 (known);
   "at most t waiting dots away from the four special places" fails early for t = 0, later for t = 1, 2; most first failures fall on
   few trees (X tree, S(4,4,4)-like spiders, double and triple stars).
   Actual: half right. In N most kills at 14 are the X tree (6 rules at once), at 15 the triple star with 4,4,3 leaves, at 9 the
   hub with four 2-legs and the triple star (2,2,1), at 13 the spider S(4,4,4). NEW and not expected: "largest demand on an end dot
   OR on a dot of the length-1 bracket" (no common gap asked) passes the X tree and every tree to 15 in N (one tree of 15 undecided),
   and in class A "largest demand on a dot of the length-1 bracket" ALONE holds to 15 (one undecided).
7. **The same two rules one size up (16) and on random trees of 20 to 30 dots.** Expected: both hold at 16; at 20 to 30, found for 80 %
   within 2 s, never NONE.
   Actual (partly): N, Q/Qshort: 15 now complete (7,741 of 7,741); 16 has 2 trees with no chain and 4 undecided. The universal list
   killed it in 2 s without that sweep (S(3,10,11), 25 dots).
8. **Universal list against the class A survivors.** Expected: most class A survivors die on S(3,10,11), X(8) or Tri2(3,3,3).
9. **Dead rule from the pool: only a bare path is missing (one missing leaf, r >= 3) and it hangs neither on an end dot nor on a
   length-1-bracket dot of a common-gap line => dead** (472 of 472 class A rows). A path can only be added by single inserts, so the
   class does not matter. Expected: true for all sizes for r large; r = 3 may have exceptions beyond 12 dots.
   Actual: stronger than expected. On EVERY graceful line with m <= 11 dots (155,632 lines at 11) every dot takes a bare path of length
   0, 1, 2 or for ever (tested to 12), nothing in between, and "for ever" happens exactly on the end dots and on the length-1-bracket dots of a
   common-gap line. No exception at r = 3.
10. **Two bare paths at once.** For a line and two dots v, w, which pairs (a, b) of path lengths can both be hung (moves may alternate)?
    Expected, after the path law: each pair of dots has either a bounded set (say a + b <= 6) or infinite strips "one of them is special".
    In class A the two-leaf move adds one dot to each path at once, so I expect more, maybe unbounded, sets there.
    Actual (T, m <= 7, K up to 10): next to an endless path the buried dot still gets at most 3; two paths at two buried dots at most 4 together;
    two paths on the same end dot: the shorter one gets at most 3 except on one line. Class A (m = 5, 6): two buried dots can both run past K.
    So the two-leaf move is what lets buried dots carry long legs. Stronger split than expected.
11. **Q* as a search guide.** Class A, 100-dot benchmark, bigbuild's dfs with a soft bonus of 1,000 for Q (known: 94, 93 of 120 against 86) against the
    same bonus for "Q or Q*". Expected: 1 to 4 more trees than Q alone out of 60; within noise for random trees.
    Actual: no gain, 35 against 37 of 60 (one seed, cap 15 s; the baseline without a bonus found 29, but ran beside other jobs).
12. **Lines reachable under M (121,293 pictures, A, n = 9..11).** Expected: no invariant beyond consequences of the definition.
    Actual: as expected; every tight inequality found (centroid distance <= end demand - 1, ...) follows from Q.
13. **Class T: how deep can a branch still missing at a buried (non-special) dot be, on a live line?** The two-path table says a buried
    dot gets at most 3 next to one other path. Expected: on live T lines the depth missing at buried dots is at most 3 at every size; in N, B, A
    it grows with n.
    Actual: T: 3 is reached (rarely), 4 almost never (one live row, 7 dots missing, found on the second look: the table
    above it had rounded it to 0.00), so "at most 3 in class T" Fails. The depth missing at buried dots is the best readable predictor
    found: depth 0 (every waiting dot at a special place) is live in 0.97 to 0.99 (A), 0.93 to 0.99 (N) of all rows, sizes 8 to 30.
14. **How deep at a buried dot, given r dots missing?** By the path law steps 3, 4, .. at a buried dot need a partner. Expected: on live lines
    2 * depth <= r + 2 in every class.
    Actual: Fails. N has live lines with r = 5 and depth 4; T has one with r = 7 and depth 4.
15. **What one companion buys.** A buried dot v alone takes at most 2 (path law). Let ONE further leaf be hung somewhere, at any moment. How long a path
    can v take then? Expected: at most 4 in T and N, sometimes for ever in A (the pair can make v's tip an end).
    Actual: no dot is ever freed. One companion: T at most 3, A at most 5 on every line with m = 6, 7, 8; two companions: A up to 7 (box 10 and 12). Expected
    "for ever" was wrong. Reading: 2, 5, 8, ..: between companion moves at most 2 single steps, and each companion move carries one.
16. **Buried stays buried.** Claim (argument in PATHLAW.md): in any class a move never makes a buried dot special, and a leaf hung on a
    buried dot is buried. Then on a live line a branch of depth h missing below a buried dot satisfies 4h <= 3r + 2 (T: 3h <= 2r + 2).
    Expected: no exception anywhere.
    Actual (16): no violation on 2,105,838 class A moves; no live row beyond the bound.
17. **Buried depth as a search guide** (class A, 100 dots, cap 15 s, 60 benchmark trees, score minus W times the deepest branch missing below a buried dot).
    Expected: +5 to +10 trees over the baseline with W = 100 to 1,000; spiders gain most.
    Actual: +6 (W = 100), +4 (W = 1,000), so no better than Q (+8); lobsters gain (3 to 10 of 10), spiders do not.
18. **Chain rule "every branch missing below a buried dot has depth at most d".** d = 0 means only the spine ever waits. Expected: d = 0 fails at 7 to 9;
    d = 1 around 12; d = 2 holds to 15 in A (S(4,4,4) or S(5,5,5) the first danger, since legs must be started before being buried).
    Actual: d = 0 fails at 9, d = 1 at 13 on S(4,4,4), d = 2 at 16 on S(5,5,5), d = 3 on S(5,9,11,24).
19. **"At most two buried dots wait" (`burone=2`) in class A.** It passed the 41 hard trees (at most one buried dot waiting fails at 13). Expected: a failure at 14 to 16,
    since two is a small number; if it holds to 16, then random trees at 20 to 30 dots should pass too. With Q as well: expected to fail by 15.
    Actual: both hold to 15 and on 60 random trees of 20 to 30 dots. burone=2 dies on S(12,12,12,17), 54 dots, and on Sep4, 67 dots.
20. **Buried dots waiting against pathwidth.** If at most w placed dots wait after every move, at most w + 1 wait after every single leaf, so the pathwidth is at most w + 1:
    every rule "at most w wait" must fail, at the latest on the smallest tree of pathwidth w + 2. Expected: the scaled rule "buried waiting at most the pathwidth" holds on
    random trees of 40 to 60 dots, together with Q.
    Actual: Fails, S(12,12,12,17) has pathwidth 2 and needs three buried dots waiting. With Q it fails earlier, because Q fails (21).
21. **(Found before it was predicted.)** Q in class A, i.e. rule M of `src/opening`, was expected to hold everywhere; a control run at 40 to 60 dots returned NONE on S(13,18,22).
    Expected next: small balanced three-legged spiders already fail (yes: S(4,12,12)); an independent program agrees (first run: no, because it also allowed a two-dot path at once;
    with the README's class A: yes). Expected of the graded rules "an end dot has at least t % of the largest demand": t = 50 survives, t = 80 does not.
    Actual: t = 90, 75, 50 and even 25 fail (S(4,9,19)).
22. **W: some class A chain never has more than pathwidth + 1 dots waiting.** Expected: holds to 15 dots (caterpillars with 2 waiting, the rest with 3), 1 to 3 kills among the 4-legged spiders of
    40 to 60 dots, and too slow to decide on Sep4.
    Actual: no kill at all. All trees to 15 dots, all decided; 60 of 60 large ones either found or undecided. "At most pathwidth" fails at 11, on S(2,2,2,2,2). Sep4 undecided with 5 waiting, NONE with 4.
23. **Stored chains (39, 30 dots, from src/laststep and src/bareleaf).** Expected: few buried dots waiting, two-leaf moves mostly forced.
    Actual: neither. Up to 11 buried dots wait, Q holds on 154 of 688 lines, and 195 of 404 two-leaf moves split into two single inserts.
