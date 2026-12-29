# Weak places expected, written before reading the code (referee A on 0123abcde, 29 Dec 2026)

1. Letter `3` changes the adding rule (`d`+`c` = `3`): a shared-node join or the word description may miss it, or allow an addition that is not a letter.
2. Words: a spine node whose two branches are a single leaf and a 3-leaf branch, when the spine is re-chosen at an end, may leave the class of words (branch run on into the spine).
3. The walk's handling of the addition (what may already sit on the current node with a block ending there on place 0), now with more splits.
4. Dropping: node count and parity kind in the state; a cap on the count that is too low for the trees checked directly (at most 27 nodes must be really checked for these letters).
5. Exceptions: the list of 201 is quoted for a class without saying which belong to it; some class tree of 15 to 27 nodes may lack rows.
6. Parity: does `3` make a new parity tree? By degrees a `3` node has 4 edges (even) and its 3-leaf branch node has 4 edges (even too): expected no.
7. The small table was grown to make the walk close; rows with a place above 31 are dropped by one walk; a wrong or unread row.
