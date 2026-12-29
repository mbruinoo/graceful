from ref14 import *
def missing(X,Y,S,lo,hi,extra=False):
    out=[];z=lo;st={}
    while z<=hi:
        ok=covered(X,Y,S,z,w,st)
        if not ok and extra:
            B=X+Y+4
            for ts in (Q(1,2),Q(1),Q(7,2),Q(18,5)):
                for nm,Bg in bees(X,Y,z-ts-1,S+1):
                    if check(inside(Bg,two(S,ts),w),z,B+S+1) is True: ok=True;break
                if ok: break
        if not ok: out.append(z)
        z+=Q(1,20)
    return out
def iv(l):
    r=[]
    for z in l:
        if r and z-r[-1][1]==Q(1,20): r[-1][1]=z
        else: r.append([z,z])
    return [(float(a),float(b)) for a,b in r]
for X,Y,S in [(220,164,16),(272,164,16),(800,500,100)]:
    X,Y,S=Q(X),Q(Y),Q(S); B=X+Y+4
    for name,c,a,b in (('|B|-S',B-S,-9,5),('|B|',B,-13,13)):
        for ex in (False,True):
            print(int(X),int(Y),int(S),name,'extra t' if ex else 'as written',[(round(p-float(c),2),round(q-float(c),2)) for p,q in iv(missing(X,Y,S,c+a,c+b,ex))])
