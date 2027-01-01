# smallest p for which the two length sets k1{1..t1}, k2{1..t2} are disjoint and fit in 1..p+t1+t2
bad = 0
for t1 in range(1, 41):
    for t2 in range(1, 41):
        top = (max(t1, t2) + 2) ** 2 // max(1, min(t1, t2)) + max(t1, t2) + 3
        top = max(t1, t2) + 3
        best = min(max(k1 * t1, k2 * t2) - t1 - t2
                   for k1 in range(1, top + 1) for k2 in range(1, top + 1)
                   if not {k1 * x for x in range(1, t1 + 1)} & {k2 * x for x in range(1, t2 + 1)})
        best = max(best, 0)
        if best != max(0, t1 * t2 - max(t1, t2)):
            bad += 1
            if bad < 8:
                print("differs", t1, t2, best, t1 * t2 - max(t1, t2))
print("pairs t1,t2 <= 40 where the arithmetic minimum differs from max(0, t1*t2 - max):", bad)
