# Fresh eyes 3 (stuck vs free, two unlabelled groups at 8 points), key points (7 Dec)

* Recognised graceful trees. Found the separating property as "cannot be shrunk by deleting a leaf and closing the gap": 87 of 90 correct (it did not think of removing a two-edge path, which accounts for the 3 misses and for its 166 vs our 142).
* Stuck objects always have at least two brackets at 0 and at the top label.
* **A one-bracket change frees 43 of the 45 stuck objects** (most often: bracket of length 6 moved from (1,7) to (0,6), leaving 7 dangling from 0). This is a bracket jump: independent support for merging jumps with add/remove.
* Share with no removable leaf (complete enumeration): 10, 18, 22, 28, 32 % at 5..9 edges (ours with 2-legs also allowed: 10, 15, 19, 24, 29 %).
