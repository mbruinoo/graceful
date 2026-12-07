import sys
from fam import *
H=int(sys.argv[1])
fails={}; applied={}
def chk(name,h,s,sig):
    ok = sig is not None and is_cp(h,s,sig)
    applied[name]=applied.get(name,0)+1
    if not ok: fails.setdefault(name,[]).append(h)
for h in range(1,H+1):
    chk('rot',h,0,rot(h))
    chk('ident_s=h',h,h,ident(h,h)); chk('ident_s=h+1',h,h+1,ident(h,h+1))
    chk('bous_s=h-1',h,h-1,bous(h)) if h>=1 else None
    chk('s1',h,1,s1(h)); chk('s2',h,2,s2(h))
    for s in range(1,h+2):
        sg=bq(h,s)
        if sg is not None: chk('BQ',h,s,sg)
print("h range 1..",H)
for k in applied: print(k,"applied",applied[k],"fail h:",fails.get(k,[]))
