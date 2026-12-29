"""python3 words.py short MAXNODES LETTERS  : every word v e of at most MAXNODES nodes (cap included).
python3 words.py random N LO HI LETTERS SEED : N random words of LO..HI nodes."""
import sys, random
WT = dict(zip("eabcdfghijk", [1,2,3,4,4,5,5,6,6,7,8]))
if sys.argv[1] == "short":
    N, A = int(sys.argv[2]), sys.argv[3]
    def go(v, n):
        print(v + "e")
        for c in A:
            if n + WT[c] <= N: go(v + c, n + WT[c])
    go("", 2)
else:
    n, lo, hi, A, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], int(sys.argv[6])
    r = random.Random(seed)
    for _ in range(n):
        t = r.randint(lo, hi); w = [r.random() ** 3 + .01 for _ in A]; v = ""; m = 2
        while m < t:
            c = r.choices(A, w)[0]; v += c; m += WT[c]
        print(v + "e")
