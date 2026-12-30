"""Off-the-shelf compressors and a grammar compressor (Re-Pair) on the chosen pile and a random pile.
python3 piles.py DIR M   (DIR written by ./compress M dump DIR; needs zstandard and pyppmd, both optional)"""
import sys,lzma,bz2,zlib,math,collections,random
D,M=sys.argv[1],int(sys.argv[2])
def load(f): 
    out=[]
    for line in open(f):
        a=list(map(int,line.split())); out.append(tuple(b-c for c,b in zip(a,a[1:])))
    return out
Z={'lzma':lambda b:len(lzma.compress(b,preset=9|lzma.PRESET_EXTREME))-60,'bz2':lambda b:len(bz2.compress(b,9)),'zlib':lambda b:len(zlib.compress(b,9))}
try:
    import zstandard; Z['zstd']=lambda b:len(zstandard.ZstdCompressor(level=22).compress(b))
except ImportError: pass
try:
    import pyppmd; Z['ppmd']=lambda b:len(pyppmd.compress(b,max_order=6,mem_size=1<<26))
except ImportError: pass
def repair(S,minc=5):
    S=[list(s) for s in S]; rules={}; nxt=1000
    while True:
        C=collections.Counter()
        for s in S:
            i=0; last=None
            while i<len(s)-1:
                p=(s[i],s[i+1]); C[p]+=1
                if i+2<len(s) and s[i]==s[i+1]==s[i+2]: i+=1
                i+=1
        if not C: break
        p,c=max(C.items(),key=lambda x:(x[1],x[0]))
        if c<minc: break
        rules[nxt]=p
        for s in S:
            i=0
            while i<len(s)-1:
                if s[i]==p[0] and s[i+1]==p[1]: s[i:i+2]=[nxt]
                i+=1
        nxt+=1
    return S,rules
def expand(x,R): return [x] if x<1000 else expand(R[x][0],R)+expand(R[x][1],R)
files=[('chosen, 1 step','chosen%d_c1.txt'%M),('chosen, 2 steps','chosen%d_c2.txt'%M),('random','random%d.txt'%M)]
floor=math.log2(len(load(D+'/random%d.txt'%M)))
print(M,'nodes, floor %.2f bits per tree (sorting the pile is free: a set has no order)'%floor)
for name,f in files:
    S=load(D+'/'+f); n=len(S)
    for srt in (0,1):
        T=sorted(S) if srt else S
        b=b''.join(bytes(t+64 for t in s) for s in T)
        print('%-16s %-8s'%(name,'sorted' if srt else 'as is'),' '.join('%s %.2f'%(k,8*z(b)/n) for k,z in Z.items()))
    G,R=repair(S)
    sym=collections.Counter(x for s in G for x in s); tot=sum(sym.values())
    bits=-sum(c*math.log2(c/tot) for c in sym.values())+len(R)*2*math.log2(len(R)+30)
    print('%-16s Re-Pair: %d rules, %.2f bits per tree'%(name,len(R),bits/n))
    if name!='random':
        use=collections.Counter()
        for x in (x for s in G for x in s):
            if x>=1000: use[tuple(expand(x,R))]+=1
        print('   phrases used most (steps of the left end, longest edge first; count):',[(' '.join(map(str,k)),c) for k,c in use.most_common(8)])
        js=collections.Counter()
        for s in S:
            for i,t in enumerate(s):
                if t not in(0,1): js[t]+=1
        print('   jumps by size:',sorted(js.items()),'; trees with no jump',sum(all(t in(0,1) for t in s) for s in S))
