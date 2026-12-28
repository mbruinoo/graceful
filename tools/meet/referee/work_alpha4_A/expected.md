# Expected weak places, written before reading any code (referee A, ALPHA4)
1. Words: choice of spine when a branch can be read as spine; short spines (path, star, spider) with no inner letter; an end of the spine of degree 1 forced; letter 3+ branch at a node appearing only for one spine choice.
2. Shared-node join: edge sums after colour-offset may not interleave; reversal of a row that used the cap; which place is "from which end".
3. Dominance: state must carry parity kind and node count; a smaller state with node count >= 28 covering one with < 28 or other parity kind would excuse/accept differently.
4. Acceptance: far end leaf alone must be a stored row or a rule; "place" condition for it; words whose only labelling needs the cap stretch.
5. Parity excuse: the walk may excuse more than the trees with the property (parity kind recorded from the word, not the tree).
6. <=27: rests on two programs only up to 21 nodes; 22-27 one enumeration repeated by second.cpp.
7. Rows file: rows accepted by check_rows may still be read with another meaning by auto.cpp (parsing).
