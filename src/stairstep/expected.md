# Expected, written before the runs (22 Dec 2026)

Contract the outer staircase to one point O. Inside are lam slots 0..lam-1; brackets 1..lam; left margin L >= 1, right margin R >= 1.
Each inner slot owns the bracket towards O. "Owner" walk back from lam: e1 owns lam, e2 owns length e1, e3 owns length e2, ...
It must end at slot 0 (0 is the only slot that is not a length). Let i be the first index with slot 0 below (or equal to) e_i.
i = 1 is the goal. Moving length e_{i-1} to (0, e_{i-1}) lowers i unless slot e_{i-1} is itself below e_i.

1. The local claim (block count) holds for every inner state to lam = 8, all margins: expected 0 failures.
2. The index i can always be lowered: expected 0 failures, in at most 4 jumps; the bad case needs 2 or 3.
3. Canonical targets. With margins 1 a length c < lam has four safe seats: 0~c, (lam-1-c)~(lam-1), (c-1)~O, (lam-c)~O.
   Guess: from any inner tree whatever (even with lengths pasted on arbitrarily) jumps to safe seats alone reach the goal; I expect a few small failures for the arbitrary version.
4. New potential e. Say lam sits on e~(e+lam), e >= 1 (mirror otherwise). Goal: jumps of shorter brackets until a slot below e is in lam's block B; then lam moves left. Guess: 0 failures, at most 3 jumps before lam moves.
5. "Any holes": F any set of k slots on 0..N, all other slots glued to one hub, brackets 1..k. Is the jump graph on spanning trees of F + hub connected for every F?
   If yes it is an induction hypothesis (fix the longest bracket, delete its slot from F). Guess: fails for some F with few hub slots; true when the hub holds both ends.
6. Potential deg(0) on whole lines (no staircase): jumps can always raise the number of brackets at slot 0. The two-bracket step does it in one double step. Guess: few or no failures, at most 4 or 5 jumps.
7. Short cast. To slide lam from e it is enough to move bracket 1, the brackets on the way out of slot e-1, and the brackets on the way out of the owner of 1 (rule 67). True for all small boxes tried. Guess: true at all sizes; the variant with only the top bracket of the block of e-1 (rule 97) too, perhaps with rare failures.
8. Peeling. In the bad case (x = e_i owns length a, both 0 and slot a below x, D = everything below x) jumps of brackets owned inside D are enough to lower i. With margins >= lam this is argued. Guess for small margins: rare failures, when long brackets cannot leave.
9. Potential deg(N) alone. If slot N is a leaf, induction on size finishes. Any other seat of a bracket at N lowers deg(N), so a bracket c at N is frozen only if its branch C is a union of whole classes mod c inside 1..N-1, without the class of 0.
   Guess: 0 failures; most frozen lines need 2 jumps, never more than 4.
10. Words. If R >= lam, push every piece right (bracket g of a piece with top slot u goes to u~u+g). Ends at a "word": slot v owns f(v) and hangs on v+f(v). Every permutation f is a word.
    A smaller length k at v and a larger g at v+k can trade places in two jumps; with the lengths below k parked between, k passes g. So all words are joined. Expected: 0 bad jumps at any size.
11. Hill-climb on "lines looked at before a winning jump" for the slide of lam, 20 to 200 slots. Expected: depth grows from 2 to 3 or 4, no failure.
12. Boxes. Box (lam; L, R): lam inner slots, L and R outer slots, all glued. Claim X: if L+R >= 2 and not L=R=1, jumps reach a tree in which one of the extreme outer slots (-L if L>=1, lam-1+R if R>=1) holds no inner bracket (R only when L=0).
    Then all boxes are joined, by induction. Guess: 0 failures, at most 3 or 4 jumps.
