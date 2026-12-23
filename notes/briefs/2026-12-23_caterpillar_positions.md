# Brief: every position of every node of a caterpillar (target A, first unit by a new route)

*Helm, 23 Dec 2026. Author: "Backlog first, then A". The backlog is done (rows 217 to 219).*

## Why this and not the old route

`src/deg3` attacked the slots Conjecture (README §41) for all trees with at most 3 edges per node by taking
leaves off; it stopped at double requests (root on slot t AND node u at an end of its side). This unit does
not shrink trees. It asks for a complete answer on the one family where every α-labelling is understood, and
where the answer is exactly the input our other tools need.

## The claim to attack

**For a caterpillar C and any node v of C, which positions (depths, in Kotzig's and Cattell's word) can v
take in an α-labelling?** Cattell 2007 Thm 2 answers it for paths: every position, with five exceptions
(three printed; the centres of the paths of 5 and 9 nodes are missing from the print, rows 208, 218; the 1983
paper of Flandrin, Fournier, Germa is correct, row 215). Conjectured answer for caterpillars with at most 3
edges per node: every position the balance rule allows, from some size on (that is the slots Conjecture
restricted to caterpillars). For caterpillars with wide nodes the wide-node rule (README §41) forbids more.

## Missing step, exactly

A constructive rule: given C, v and an allowed position t, write down the α-labelling. Cattell's proof for
paths joins two smaller paths by Kotzig's joining rule; the same induction along the spine, with a leaf or
not at each spine node, is the natural attempt. Theorem J and Corollary V (machine-checked,
`lean/Graceful/TheoremJ.lean`) do the joining; what is missing is the base cases and the bookkeeping of which
spine pieces are full.

## Steps

1. Table first: for all caterpillars to 16 or 18 nodes, every node, the set of positions in α-labellings.
   Look in the scratch store and in `src/slots`, `src/deg3`, `lean/Graceful/test` for an existing table of
   root positions before building. Then the exceptions to "every position balance allows": list them by
   shape. Expectation to write down before looking: finitely many small exceptions for at most 3 edges per
   node; infinite but describable families when a node has many leaves.
2. State the theorem the table suggests, for at most 3 edges per node first. Prove it along the spine.
3. If it holds: what does it give with Theorem J? "Every tree built by hanging full caterpillars is full"
   needs only this. Count which trees with at most 3 edges per node to 16 nodes are reached that way.
4. Throw the construction at caterpillars of 100, 500 nodes, every node, every allowed position.
5. A fifth of the unit: your own lead.

## Ends the attempt if

The exceptions among caterpillars with at most 3 edges per node do not stop (new shapes at every size to 18),
or the spine induction needs requests on two nodes at once as in `src/deg3`.

## Hits from our notes and the literature (helm's search)

* Cattell 2007 (read, row 206): paths only; p. 3169 single-edge move.
* Rosa 1967, Huang–Kotzig–Rosa 1982 (read, row 204): caterpillars have α-labellings; diameter 4 exactly
  when a caterpillar. Rosa 1977 (row 212): which node of a path takes 0; L1 for the two ends.
* Kotzig 1973 (UNREAD, requested): defines depth sets; may contain caterpillar results. Say plainly that any
  theorem found here is unchecked against it.
* `src/slots/WRITEUP.md` §6 and `src/e2e`: "caterpillar-like" rows of the builder tables reach 100 percent,
  by search not rule. `src/layout` §1 and referee A's wider equal-branches rule (row 217) use roots at a
  chosen depth in each branch: this unit supplies exactly that.
* Literature names to search first (twenty minutes, report hits): "depth set", "α-labelling with prescribed
  vertex label", "0-rotatable" and "0-centred" (Van Bussel 2004, in our notes), "rotatable caterpillars",
  "strongly graceful", Bloom's "ubiquitously graceful".

Scratch store authorised (tree names and counters only, nothing personal). Keep the table there and say how
to rebuild it. Write-up in `src/catpos/` with a Words table. Interim after step 1, final at the end.
