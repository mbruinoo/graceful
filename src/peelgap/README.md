# peelgap: sorted gaps of graceful lines

Gap g (0..n) is just before slot g. A gap is **sorted** if the brackets over it are exactly the k longest (lengths n-k..n-1).
Inserting a new leaf at gap g with no repair gives a graceful line of tree+leaf exactly when g is sorted with k crossing
brackets and the parent dot ends at distance n-k from slot g after the insertion.

Scripts (python3, needs networkx; they import `src/leafpeel.py`):
`peelgap.py M v` checks the rule against direct checking; `mine.py M` distributions and candidates; `mine2.py M` leaf and
branch-dot candidates; `classical.py M` classical lines and caterpillars. Results and ranges are in the commit message
and in the worker report; nothing here is proved.
