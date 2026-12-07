import collections
S=collections.defaultdict(list)
for line in open('sols3.out'):
    if '|' not in line: continue
    L=int(line.split()[0]); legs=[list(map(int,p.split())) for p in line.split('|')[1:]]
    m=L+6
    if sorted(map(len,legs))!=sorted([L,2,2,2]): continue
    short=sorted([(a-m,c) for a,c in legs if False] if False else [(l[0]-m,l[1]) for l in legs if len(l)==2])
    if [a for a,c in short]==[-2,-1,0]:
        S[L].append(tuple(c for a,c in short))
for L in range(30,221):
    m=L+6
    print(L, m%3, [tuple(3*c-2*m for c in s) for s in S[L]])
