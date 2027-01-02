# Brief: close the gap in Theorem M (route C, the shift by one)

2 Jan 2027 UTC, acting helm. Target: Van Bussel's conjecture for every large tree. Model: the stronger one (a local repair inside a long proof). Up to two hours.

**The gap.** [Referee A](../../tools/meet/referee/theoremM_A.md) §1: in route C of [`zero_middle_case.md`](../zero_middle_case.md), "W is inside", sum over W odd, the shift by one asks for a place to be paid by a spare that does not exist when m is small (fails for m = 2, 5, 6, 9, 10, 13, … 22). The statement has no counterexample. §2 there: spares x₁, y and those of "W is inside" must be declared start sites.

1. Repair it. Ideas, none checked: the referee's (leave Q when a short start of §2 exists, far paths pay); put t elsewhere than right m−1; move another node of W than q_m; change the parity at the outset by which neighbour of v goes first, or by 0 and N exchanged; for m ≤ 22 a finite list of starts of its own; or an argument that in route C with W short, routes A or B apply.
2. Write the three declarations of §2 in, and check that items 8 and steps 2 to 5 of the finish still hold.
3. The sums: every m, and both parities of N. By hand for all m from some size on; a list for the rest, by a program that takes real trees (degrees 1 and 3 and up), not "every later node has a spare".
4. Parity in the enumeration of §3 rows A and B is only sampled by the referee (3%). Is there an argument, or a cheaper formulation (the parity as a second run over starts found without it), that makes a complete second check possible in an hour?

**Write** the repaired text into `zero_middle_case.md` (mark the changed lines), and `notes/zero_middle_repair.md` with the repair alone, for the next reader.

**Ends the attempt:** a large tree of the middle case with an inner node that cannot carry 0.
