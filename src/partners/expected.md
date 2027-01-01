# Expected, written before any run (1 Jan 2027)

k = fewest differing nodes that lets every labelling of T - y have its own partner; k(T) = least over leaves y.

| question | expected |
|---|---|
| all trees to 10 nodes, largest k(T) | 4 or 5, about half the nodes |
| all trees, largest k(T) from 8 to 13 nodes | grows about 1 for every 2 nodes |
| paths, k at 6 / 8 / 10 / 12 / 14 / 16 nodes | 2 / 3 / 4 / 5 / 6 / 7 (grows, not bounded) |
| k from "every f gets its own g" against "every f has some g" | equal or one more: the obstacle is isolated f, not sharing |
| differing nodes inside one connected part of size k | much worse, close to n - 2 |
| few lengths instead of few nodes | also grows, about 1 for every 2 nodes |
| all leaves summed (each g used at most once per leaf) | same k as the best leaf, or one less |
| a partner pattern a person can say | none beyond "put the new leaf on 0 or n - 1 next to it" (0 differences), covering a small share |
