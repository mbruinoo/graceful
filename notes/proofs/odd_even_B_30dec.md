# The odd-even law (reader B, 30 Dec 2026)

**Theorem (Proved).** Let T be a tree on n nodes with exactly two nodes u, w that have an even number of edges. Then n is even, and in every graceful labelling f the numbers f(u) and f(w) have the same parity. So if u and w are neighbours, the edge uw has even length; in particular it is never the longest edge (length n - 1).

**Proof.** The number of nodes with an odd number of edges is even (the numbers of edges add up to twice the number of edges). There are n - 2 of them here, so n is even.
Take a graceful labelling f with numbers 0, ..., n - 1. The lengths are exactly 1, ..., n - 1, so they have the same sum as the numbers. Modulo 2, |f(x) - f(y)| = f(x) + f(y). Adding over all edges, each node x is counted deg(x) times:

    sum over x of f(x) = sum of the lengths = sum over x of deg(x) f(x)   (mod 2).

Hence the sum of (deg(x) - 1) f(x) is even. Modulo 2, deg(x) - 1 is 1 when deg(x) is even and 0 when it is odd. So the numbers on the nodes with an even number of edges add up to an even number. Here that is f(u) + f(w), so f(u) and f(w) have the same parity and |f(u) - f(w)| is even. Since n is even, n - 1 is odd, so this difference is not n - 1. QED.

The proof uses no computation.

**Example.** The path a - b - c - d: b and c have two edges each. It is gracefully labelled by 0, 3, 1, 2 (lengths 3, 2, 1): the middle edge bc has length 2.

## Words

| handle | plain meaning |
|---|---|
| even node | a node with an even number of edges (path a-b-c-d: b and c) |
| longest edge | the edge of length n - 1, joining the numbers 0 and n - 1 (in 0, 3, 1, 2: the edge ab) |

## Credit
The count is that of Anick 2016 (Lemma 2, and Theorem 3 for one node with an even number of edges), as cited in [the write-up](../../src/zeronode/WRITEUP.md); the law follows at once from it. The paper was not opened by this reader.

## Check
`sh notes/proofs/check_odd_even_B/run.sh` (about 7 minutes; its own program, standard library only). All trees on 2 to 11 nodes: every graceful labelling of every tree was run; the trees meeting the hypothesis with u, w neighbours number 1, 2, 7, 18 at n = 4, 6, 8, 10 (none at odd n). No violation.
Three false variants fail, as they must: "another edge is never the longest" (path of 4 nodes), the same claim for two neighbouring even nodes when there are more than two (path of 5 nodes), and for an edge with only one even end (path of 3 nodes).
Dropping only "neighbours" is not a control: the parity statement holds for non-neighbours too.
