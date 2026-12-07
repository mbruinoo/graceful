import collections,sys
fn=sys.argv[1]; k=int(sys.argv[2])
S=collections.defaultdict(list)
for line in open(fn):
    if '|' not in line: continue
    L=int(line.split()[0]); legs=[list(map(int,p.split())) for p in line.split('|')[1:]]
    m=L+2*k
    if sorted(map(len,legs))!=sorted([L]+[2]*k): continue
    short=[l for l in legs if len(l)==2]; long_=max(legs,key=len)
    seq=[0]+long_
    zig=all((seq[i+1]-seq[i])*(seq[i]-seq[i-1])<0 for i in range(1,len(seq)-1))
    S[L].append((zig,sorted([(a-m, c, c-a) for a,c in short])))
if __name__=="__main__":
    for L in map(int,sys.argv[3:]):
        print(L, L+2*k)
        for z,s in S[L]: print('  ',z,s)
