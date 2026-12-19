# Same candidate on the hard family: D'(a,b,L) (two stars with a and b leaves joined through w, bare path of L edges
# hung at w, end v) plus a leaf on v.  Where v cannot carry 0, d = n-1 is impossible, so d must be 1 or 2.
#   python3 peelD.py AMAX LMAX TL
import sys
sys.argv_keep=sys.argv; A,LM,TL0=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
src=open('peel12n.py').read().split("cnt={")[0].replace("N,TR,TL=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])","N,TR,TL=0,0,float(%s)"%TL0).replace("random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 1)","")
exec(src)
tot=hard=dead=unk=0
for a in range(1,A+1):
    for b in range(a,A+1):
        for L in range(0,LM+1):
            E=[(0,1),(0,2)]; k=3
            for h,c in ((1,a),(2,b)):
                for _ in range(c): E.append((h,k)); k+=1
            v=0
            for _ in range(L): E.append((v,k)); v=k; k+=1
            leaf=k; E.append((v,leaf)); n=k+1; tot+=1
            r={nm:solve(E,n,leaf,v,d) for nm,d in (('top',n-1),('1',1),('2',2))}
            if r['top']!='yes': hard+=1
            tag=''
            if 'yes' not in r.values(): 
                if '?' in r.values(): unk+=1; tag=' undecided'
                else: dead+=1; tag=' KILLED'
            if r['top']!='yes' or tag: print('D(%d,%d) L=%d n=%d:'%(a,b,L,n),r,tag,flush=True)
print('cases',tot,'; d=n-1 not available in',hard,'; refuted',dead,'; undecided',unk)
