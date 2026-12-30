# The three longest edges cannot always be chosen freely (reader B, 30 Dec 2026)

## Statement

For L >= 1 let T_L be the tree with a node c, L legs c - p_i - q_i, a further arm c - a - b, and two leaves x and y at b.
It has n = 2L + 5 nodes, of which L + 3 are non-leaf nodes (c, a, b and the p_i). Put N = n - 1 = 2L + 4, and make the **choice**

    b = 0,  a = N,  x = N - 1,  y = N - 2.

This places the three longest edges: a - b of length N, b - x of length N - 1, b - y of length N - 2. The longest edge a - b joins two non-leaf nodes.

**Theorem.**
1. Parity allows the choice, for every L >= 1.
2. For every L >= 2, no graceful labelling of T_L extends the choice.
3. For L = 1 one does: c = 3, a = 6, b = 0, x = 5, y = 4, p_1 = 1, q_1 = 2 (lengths: a - b 6, b - x 5, b - y 4, a - c 3, c - p_1 2, p_1 - q_1 1).

So, however large g is, there is a tree with at least g non-leaf nodes and a choice of its three longest edges, the longest between two non-leaf nodes, that parity allows and no graceful labelling realises.

## Proof

After the choice, the numbers still to be placed are 1, ..., N - 3 (that is 2L + 1 numbers, on the 2L + 1 nodes c, p_i, q_i), and the lengths still to be made are 1, ..., N - 3, on the edges a - c, c - p_i, p_i - q_i.

**1. Parity.** In a graceful labelling f each length |f(u) - f(v)| is congruent to f(u) + f(v) modulo 2. Summed over the edges, the lengths are therefore congruent to the sum of deg(v) f(v),
hence to the sum of f over the nodes of odd degree. The lengths 1, ..., N add to the same total as all the numbers 0, ..., N. Subtracting: **the numbers on the nodes of even degree add to an even number.**
This is the parity condition. In T_L the node p_1 has even degree (2) and q_1 has odd degree (1), and neither is numbered by the choice.
Take any way of placing 1, ..., N - 3 on c, p_i, q_i that gives p_1 and q_1 the numbers 1 and 2. Exchanging these two changes the sum over the nodes of even degree by exactly 1, so one of the two placings satisfies the condition.
Thus the condition does not rule out the choice. (This is about parity only; part 2 shows that no placing is graceful when L >= 2.)

**2. No graceful labelling for L >= 2.** Here N >= 8. Suppose one extends the choice.

* **Length N - 3.** An edge c - p_i or p_i - q_i joins two numbers of 1, ..., N - 3, so its length is at most N - 4. So length N - 3 is on a - c: N - c = N - 3, and **c = 3**.
* **Edges at c.** A number in 1, ..., N - 3 is at distance at most max(3 - 1, (N - 3) - 3) = max(2, N - 6) = N - 6 from 3. So every edge c - p_i has length at most N - 6.
* **Length N - 4.** It is longer than N - 6 and a - c already has length N - 3, so it is on a leg edge p_i - q_i. The only two numbers of 1, ..., N - 3 that differ by N - 4 are **{1, N - 3}**.
* **Length N - 5.** It is positive, longer than N - 6, and not the length of a - c, so it too is on a leg edge p_j - q_j. Its numbers are {1, N - 4} or {2, N - 3}.

The two leg edges have different lengths, so they are different edges, and different leg edges of T_L have no node in common. But both possibilities for p_j - q_j share a number with {1, N - 3} (the number 1, or N - 3), and each number is on one node only. Contradiction.

**3. L = 1** is the labelling in the statement: the numbers are 0, ..., 6 and the lengths 1, ..., 6, each once. (The proof above stops at "Edges at c": N = 6 and an edge c - p_1 can have length N - 4 = 2.) ∎

The argument is entirely by hand; no computation is used in it. The program in [`check_fork_B/`](check_fork_B/) is a check of it (`sh notes/proofs/check_fork_B/run.sh`).

## Words

| Word | Plain meaning | Example |
|---|---|---|
| choice (of the three longest edges) | which edges get the lengths N, N - 1, N - 2, and the numbers on their ends | b = 0, a = 14, x = 13, y = 12 at 15 nodes |
| parity allows | the numbers on the even-degree nodes can still add to an even number | swap 1 and 2 between p_1 and q_1 to get the right sum |
