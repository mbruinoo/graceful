# list all realizations of a multiset (brute force, small D), printing cycles
import itertools, sys
X = sorted(map(int, sys.argv[1:])); D = len(X); n = 0
for p in itertools.permutations(range(1, D+1)):
    if sorted(p[i]-i-1 for i in range(D)) == X:
        n += 1
        if n <= int(__import__('os').environ.get('SHOW', '20')):
            seen=set(); cyc=[]
            for s in range(1,D+1):
                if s in seen: continue
                c=[s]; seen.add(s); x=p[s-1]
                while x!=s: c.append(x); seen.add(x); x=p[x-1]
                cyc.append(c)
            print(p, [p[i]-i-1 for i in range(D)], cyc)
print("count", n)
