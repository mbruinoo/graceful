# Expected, written before each run (src/w3)

W3: v of degree 3 or more, T not a star at v: some graceful line with v on slot 0 has a leaf, not on v, that comes off alone.

1. The undecided cases (108 hub trees, 4 random): all will turn out YES once a finder built for the purpose is used. Expect no NO.
2. Three-legged spiders a, b, c with the centre on 0: no NO; the end of the longest leg nearly always comes off, the end of the shortest often not.
   Expect legs of length 1 or 2 to be the ones that cannot come off.
3. Hub families without a leaf on v at degree 3 (hub of k leaves, two more small arms): counts small, perhaps 1 or 2, never 0. If a zero comes, here.
4. Rule for the leaf: "deepest leaf" fails at a few small trees; "a leaf whose parent has another leaf" fails (not always there); "leaf of the biggest
   arm" best of the simple ones. I expect every single shape rule to have a few exceptions to 15 nodes at degree 3, none at degree 4 or more (E4).
5. At degree 3 the wrong parents p are leaves of v or nodes next to v, in trees where the other two arms are small and one of them has a big hub.

Later, before the runs (after the list of the 11 zeros at degree 3, T' on at most 15 nodes, p not v):
6. All 11 have p a leaf of T' and some node other than v with 2 or more leaves. Expected: at large sizes no zero with p of degree 2 or more
   (statement R: "deg v >= 3, p not v, p not a leaf of T' : some line is ready at p"). I give R about 60 % on one-hub trees to 50 nodes.
7. Zeros with p a leaf: only when a big hub sits within 3 steps of v and p within 2; expect more families, all with one parity of k.
8. Statement S: deg v >= 3 and no node of T' other than v has 2 or more leaves: every p other than v is right. Expected to hold; thin trees are easy for the finder.
9. Big hub next to v, v "even": the construction gives a ready line for every large k. Expect 0 wrong; if wrong, two slots coincide.
10. Joint lines (y and a leaf a on another node w both come off alone in one line; then every larger hub on w is settled for y by the sibling lemma):
    expected for most (T, y, a) with p not a leaf at 12 nodes, say 80 %, missing for the parity families of single lines.
