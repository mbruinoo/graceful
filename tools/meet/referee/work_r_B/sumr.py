# sumr.py DIR N0 N1 : reads the rows of r.cpp; zeros, R*, and the reduced lists the write-up used at 16
import sys; D,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); tot=0
for n in range(a,b+1):
    c=dict(rows=0,inner=0,leafok=0,exc=0,z_inner=0,z_leafok=0,z_exc=0,red_inner=0,red_leaf=0); Z=[]; mn=9**9
    for l in open(f'{D}/t{n}'):
        t,d,lf,mo,I=l.split(); d,lf,mo,I=int(d),int(lf),int(mo),int(I); k='inner' if not lf else 'exc' if mo>=2 else 'leafok'
        c['rows']+=1; c[k]+=1
        if I==0: c['z_'+k]+=1; Z.append(t)
        if k!='exc': mn=min(mn,I)
        # reduced: deg v = 3 or no leaf on v (p itself is written [] so it is not counted); p with at most one leaf of its own
        dep=0; vleaf=False; pl=0; inp=False
        for i,ch in enumerate(t):
            if ch in '([':
                if dep==1 and t[i:i+2]=='()': vleaf=True
                if ch=='[': inp=True; pd=dep
                elif inp and dep==pd+1 and t[i:i+2]=='()': pl+=1
                dep+=1
            else:
                dep-=1
                if ch==']': inp=False
        if (d==3 or not vleaf) and pl<=1: c['red_leaf' if lf else 'red_inner']+=1
    tot+=c['inner']; print(n,c,'least count outside the exception',mn,'inner so far',tot); print('   zeros',*Z)
