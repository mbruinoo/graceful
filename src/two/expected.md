# Expected before the runs, and what came out

## Setting
v on slot 0, slots 1..t taken, new slots t+1..t+M, M = a+b; two paths of a and b nodes, first nodes joined to v; lengths 1..M once each.
A *run* = a zigzag piece of a leg whose lengths go up or down by 1. The two arcs at v are counted apart (for t >= 1 they never continue a run).
A *pattern* = order of the runs' length blocks and slot blocks, with parities. All numbers in a pattern are linear in the run sizes, so each pattern
is a family with some number of free sizes ("freedom"). (a, b, t) has three. Patterns of freedom 3 can fill a solid region of the (a, b, t) space.

## Run 1 (mine.cpp): all fillings with at most R runs, M = 8 to 18, freedom of each pattern
Guess: freedom 3 needs at least 4 runs (besides the two arcs at v); there are some dozens of such patterns; together they cover most t up to M/2 but not t near M-2.
Found (run 1): wrong. With up to 6 runs and M = 8 to 18 the freedom is never above 1. Zigzag formulas with few runs are rigid; no finite list of them can fill a region.

## Run 2 (front.cpp): narrow fronts
Seen from the new slots 1..M alone: longest lengths first, every arc joins a slot near the left front to a slot near the right front (window W). The arcs at v are three
"events" (the skipped length q, and the slots c = M-t and d = q-t that are taken from the start). Between events both legs may take part, so the share of leg a can vary freely.
Guess: window 3 or 4 is enough for all a, b, t at M = 30 except near t = M-2; one q per case is enough.
Found (run 2): W = 3 reaches every a for every t tried at M = 20 and 50 (guess about right, even near t = M-2). M = 50: one or two values of q are usually enough. Work is linear in M.
Window 4, at most 3 open ends, d = 1 already does every a for t near 2M/3.

## Run 3 (shell.cpp): shells with permuted joining arcs
Cut the legs into k pieces, nest the pieces like shells (each a bare path with a throat, the innermost any graceful path). Inside lengths of the shells leave free exactly
n0 = M, n1, ..., n(k-1), the sizes still open before each shell. The k joining arcs must use these, in ANY order. "One after another" is the identity order.
k = 2, the two arcs at v swapped (outer leg b takes length a, inner leg a takes length M): works for max(near(b), a - far(b)) <= t < a, by hand.
Guess: k = 3 covers most of the rest, k = 4 everything from some size on.
Found (run 3): better than guessed. At most 4 shells fill EVERY case M = 4 to 48, 2 <= a <= b, 0 <= t <= M-2, except (2,2,t=2) and (3,3,t=4), which have no filling at all.
At most 3 shells leave 338 of 4851 cases at M = 100, on thin strips.

## Run 4 (lasttwo.py in the final builder of src/e2e, 100 nodes, 60 trees per kind)
Guess (written before the run): legs-only 86.7 to 95 %, thin 95 to 98 %, the others unchanged; most of the 7 "v, no order fits" built.
Found: legs-only 86.7 to 91.7, thin 95 to 96.7, others unchanged (5 trees). Most remaining "no order fits" are NOT allowed even by counting with the
last two together, because one huge branch (48 to 82 nodes) must go in early, or a middling branch is not bare (keep and swap need its slots).

## Run 5 (k whole branches at once, one shell each, arcs at v in any order, k = 3 to 6)
Guess: builds half of the 9 trees left after run 4.  Found: none of them (the code is right: 1,173 of 1,173 lines it finds on small trees check).

## Run 6 (the same builder at 200 nodes, 30 trees per kind; guess written before reading it)
Guess: legs-only +5 to +10 points, thin +3, others +0 to +3.
Found (run 6): no change at 200 nodes (0 trees use it); the failures there are mostly "q, no slot at all" (9) and crowds of leaves (4). Guess too high.

## Run 7 (isl, all sizes; guess before)
Guess: the 4-shell patterns found at a + b = 27 to 30 cover every class for all sizes, the two impossible cases aside.  Found: yes, all 8 parity classes (tables/isl_classes.txt).
