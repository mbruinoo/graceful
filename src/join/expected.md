# Written before the runs (22 Dec 2026)

* Zeros with p a tip and deg v of 3 or more, to 15 nodes: 10, all with p at distance 1 or 2 from v (known from src/w3). I expect "a tip at distance 3 or more is always ready" to survive to 16 nodes and to die on big hubs (60 %).
* Order "legs of 2 or more first, longest first; single leaves last": every tip step falls in the safe part of R*, by argument; 0 exceptions to 14 nodes.
* Order "leaves on the busiest node last" alone: fails, near 9 nodes, because it does not say when tips come.
* Arbitrary order with deg v of 4 or more: 0 exceptions (E4).
* Every zero has a one-step detour: put y on before the last leaf of the hub. Adding a leaf and the tip together from one line: works for all.
* "All single leaves come off one after another from ONE line, down to the legs-only tree": fails near 10 to 12 nodes.
* Legs-only trees (every leaf but those on v on a node of degree 2): the tip count is large, never below 3 or so after 9 nodes.
* Gluing covers under half of the zeros; the hanging rule covers none (its arms need 11 nodes); v leaves slot 0.
