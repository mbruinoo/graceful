# legsB.py SMAX: v on slot 0, two legs of length 2, s spares: all graceful lines, with the number of tips that peel alone (rule T1, checked by closing the slot too)
import sys, itertools
def ok(n,E): return sorted(abs(a-b) for a,b in E)==list(range(1,n))
def cut(n,E,y): f=lambda s:s-(s>y); return n-1,[(f(a),f(b)) for a,b in E if y not in(a,b)]
for s in range(int(sys.argv[1])+1):
    n=s+5; c=[0,0,0]; ex=None
    for u1,y1,u2,y2 in itertools.permutations(range(1,n),4):
        if u1>u2 or {y1,y2}!={abs(u1-y1),abs(u2-y2)}: continue
        E=[(0,x) for x in range(1,n) if x not in(y1,y2)]+[(u1,y1),(u2,y2)]
        if not ok(n,E): continue
        k=ok(*cut(n,E,y1))+ok(*cut(n,E,y2)); c[k]+=1
        if k==1 and ex is None: ex=sorted(E)
    print('spares',s,'n',n,'lines with 0/1/2 tips alone',c,'first with one:',ex)
