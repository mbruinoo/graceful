import sys
from fam import *
M=int(sys.argv[1])
lines={}   # (family-label, frame) -> list of (m, s, k)
cover={}; coverNoBQ={}; bad=[]; nneg=0
def ranges(ms):
    ms=sorted(ms); out=[]; a=b=ms[0]
    for x in ms[1:]:
        if x==b+1: b=x
        else: out.append((a,b)); a=b=x
    out.append((a,b)); return out
for m in range(1,M+1):
    ex=explicit(m)
    ks=set(); ksn=set()
    for s,lst in ex.items():
        for name,sig in lst:
            if not is_cp(m,s,sig): continue   # table not valid at this m
            if s>=1:
                L=lower(m,s,sig)
                if len(L)==2*m+1+s and valid_block(m,L):
                    lines.setdefault((name,'lower'),[]).append((m,s,len(L)))
                    if 2*m+2<=len(L)<=4*m+2:
                        ks.add(len(L)); 
                        if name!='BQ': ksn.add(len(L))
                else: bad.append((m,s,name,'L'))
            if s<=m:
                U=upper(m,s,sig)
                if len(U)==4*m+2-s and valid_block(m,U):
                    lines.setdefault((name,'upper'),[]).append((m,s,len(U)))
                    ks.add(len(U))
                    if name!='BQ': ksn.add(len(U))
                else: bad.append((m,s,name,'U'))
            # negative control: non-solution (sum multiset broken by swapping) must give invalid
            if len(sig)>=2 and s>=0:
                sg=sig[:]; sg[0],sg[1]=sg[1],sg[0]
                if not is_cp(m,s,sg):
                    for fn,okk in ((lower,s>=1),(upper,s<=m)):
                        if okk:
                            nneg+=1
                            try: v=valid_block(m,fn(m,s,sg))
                            except Exception: v=False
                            if v: bad.append((m,s,name,'NEG'))
    band=set(range(2*m+2,4*m+3))
    cover[m]=sorted(band-ks); coverNoBQ[m]=sorted(band-ksn)
print("failures:",bad,"negative controls run:",nneg)
for key in sorted(lines):
    d={}
    for m,s,k in lines[key]: d.setdefault(s if False else None,[]).append(m)
    # describe by s-rule
    print(key, "count",len(lines[key]))
import collections
# per family/frame, describe k as function of m by examining s relation
for key in sorted(lines):
    if key[0]=='BQ': continue
    ms=sorted(set(m for m,s,k in lines[key]))
    # group by (s-m offset or const)
    grp=collections.defaultdict(list)
    for m,s,k in lines[key]:
        rel='s=%d'%s if s<=2 and not (s==m or s==m+1 or s==m-1) else None
        if rel is None: rel='s=m%+d'%(s-m)
        grp[rel].append((m,k))
    for rel,v in grp.items():
        mm=[x for x,_ in v]; kk=v[0][1]
        print(key,rel,"m-ranges",ranges(mm),"e.g. m=%d k=%d"%v[0])
bq=lines.get(('BQ','lower'),[])+lines.get(('BQ','upper'),[])
print("BQ blocks total",len(bq),"distinct (m,k)",len(set((m,k) for m,s,k in bq)))
print("m=40 BQ s:",sorted(set(s for m,s,k in bq if m==40)))
full=[m for m in cover if not cover[m]]
fullN=[m for m in coverNoBQ if not coverNoBQ[m]]
print("band fully covered by all explicit lines incl BQ, m<=%d:"%M,full)
print("band fully covered excluding BQ:",fullN)
for m in (5,6,8,9,10,12,20,40): print("m",m,"uncovered (all incl BQ):",cover[m] if len(cover[m])<12 else (len(cover[m]),cover[m][:3],'...'))
