import re,sys,collections
def parse(line):
    parts=line.strip().split('|'); c=int(parts[0].split('=')[1]); st=[]
    for p in parts[1:]:
        t=p.split(); st.append((int(t[1]),int(t[3]),[int(x) for x in t[5:]]))
    return c,st
def rel(x,m,K=8):
    if x<=K: return str(x)
    if x>=m-K: return 'm' if x==m else f'm-{m-x}'
    return '*'
def sig(c,st,m):
    s=sorted([(rel(a,m),rel(b,m)) for a,b,_ in st])
    return f'c={rel(c,m)} '+' '.join(f'(mid {a},hub {b})' for a,b in s)
def main():
    res={}
    for M in range(1,9):
        m=3*M+6; d=collections.Counter()
        for line in open(f'sol{M}.txt'):
            c,st=parse(line); d[sig(c,st,m)]+=1
        res[M]=d
    for par in (0,1):
        Ms=[M for M in range(1,9) if M%2==par and M>=3]
        common=set.intersection(*[set(res[M]) for M in Ms])
        print('parity',par,'Ms',Ms,'common signatures:',len(common))
        for s in sorted(common): print('  ',s,[res[M][s] for M in Ms])

if __name__=="__main__": main()
